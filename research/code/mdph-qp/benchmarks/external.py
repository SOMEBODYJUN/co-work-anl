"""Native sparse QP baselines. See docs/external.md for conventions and settings."""

from importlib import import_module

import numpy as np
from scipy import sparse


def _result(status, iterations, x=None, y=None):
    # Native buffers can be reused by the next solve. Keep each observation stable.
    return {
        "status": str(status),
        "iterations": int(iterations),
        "x": None if x is None else np.array(x, dtype=float, copy=True),
        "y": None if y is None else np.array(y, dtype=float, copy=True),
    }


class _Adapter:
    def __init__(self, name, P, A, tol, max_iter):
        self.api = import_module("highspy" if name == "highs" else name)
        self.name = name
        self.A = sparse.csc_matrix(A, dtype=float)
        self.m, self.n = self.A.shape
        if P.shape != (self.n, self.n):
            raise ValueError("P and A have incompatible shapes")
        triangle = sparse.tril if name == "highs" else sparse.triu
        self.P = triangle(sparse.csc_matrix(P, dtype=float), format="csc")
        self.tol, self.max_iter = float(tol), int(max_iter)
        if not np.isfinite(self.tol) or self.tol <= 0 or self.max_iter < 1:
            raise ValueError("tol and max_iter must be positive")
        self.solver = None

    def update(self, q, l, u):
        q, l, u = (np.ascontiguousarray(v, dtype=float) for v in (q, l, u))
        if q.shape != (self.n,) or l.shape != (self.m,) or u.shape != (self.m,):
            raise ValueError("expected q[n] and l[m], u[m]")
        # OSQP.update can silently retain the old vectors on invalid input.
        if not np.isfinite(q).all() or not ((l <= u) & (l < np.inf) & (u > -np.inf)).all():
            raise ValueError("expected finite q and valid ordered bounds")
        self._set_vectors(q, l, u)


class _OSQP(_Adapter):
    reuse = "OSQP.update(q,l,u) + warm start"

    def _set_vectors(self, q, l, u):
        if self.solver is None:
            self.solver = self.api.OSQP()
            self.solver.setup(
                P=self.P, q=q, A=self.A, l=l, u=u,
                eps_abs=self.tol, eps_rel=self.tol, max_iter=self.max_iter,
                warm_starting=True, verbose=False,
            )
        else:
            self.solver.update(q=q, l=l, u=u)

    def solve(self):
        s = self.solver.solve(raise_error=False)
        if s.info.status in ("solved", "solved inaccurate"):
            return _result(s.info.status, s.info.iter, s.x, s.y)
        return _result(s.info.status, s.info.iter)


class _Conic(_Adapter):
    """Stack equalities, upper bounds, and negated lower bounds, in that order."""

    def _set_vectors(self, q, l, u):
        eq = l == u
        rows = (eq, np.isfinite(u) & ~eq, np.isfinite(l) & ~eq)
        b = np.concatenate((l[eq], u[rows[1]], -l[rows[2]]))
        # SCS needs at least one row. The tautology 0 <= 1 adds no restriction.
        dummy = self.name == "scs" and b.size == 0
        if dummy:
            b = np.ones(1)

        if self.solver is not None and all(
            np.array_equal(old, new) for old, new in zip(self.rows, rows)
        ):
            if self.name == "clarabel":
                self.solver.update(q=q, b=b)
            else:
                self.solver.update(c=q, b=b)
            self.reuse = self.update_mode
            return

        matrix = (
            sparse.csc_matrix((1, self.n)) if dummy
            else sparse.vstack((self.A[eq], self.A[rows[1]], -self.A[rows[2]]), format="csc")
        )
        ne = int(eq.sum())
        ni = b.size - ne
        rebuild = self.solver is not None
        if self.name == "clarabel":
            settings = self.api.DefaultSettings()
            settings.verbose = False
            settings.max_threads = 1
            settings.max_iter = self.max_iter
            settings.tol_feas = settings.tol_gap_abs = settings.tol_gap_rel = self.tol
            settings.presolve_enable = settings.chordal_decomposition_enable = False
            cones = []
            if ne:
                cones.append(self.api.ZeroConeT(ne))
            if ni:
                cones.append(self.api.NonnegativeConeT(ni))
            self.solver = self.api.DefaultSolver(self.P, q, matrix, b, cones, settings)
            self.update_mode = "Clarabel.update(q,b)"
        else:
            self.solver = self.api.SCS(
                {"P": self.P, "c": q, "A": matrix, "b": b}, {"z": ne, "l": ni},
                eps_abs=self.tol, eps_rel=self.tol, max_iters=self.max_iter, verbose=False,
            )
            self.update_mode = "SCS.update(c,b) + warm start"
        self.rows = rows
        self.reuse = "rebuild (constraint layout changed)" if rebuild else self.update_mode

    def solve(self):
        if self.name == "clarabel":
            s = self.solver.solve()
            status, iterations = str(s.status), s.iterations
            if status not in ("Solved", "AlmostSolved"):
                return _result(status, iterations)
            x, dual = s.x, np.asarray(s.z)
        else:
            s = self.solver.solve(warm_start=True)
            info = s["info"]
            status, iterations = info["status"], info["iter"]
            if info["status_val"] not in (self.api.SOLVED, self.api.SOLVED_INACCURATE):
                return _result(status, iterations)
            x, dual = s["x"], s["y"]

        eq, upper, lower = self.rows
        i = eq.sum()
        j = i + upper.sum()
        y = np.zeros(self.m)
        y[eq] = dual[:i]
        y[upper] = dual[i:j]
        y[lower] -= dual[j:j + lower.sum()]
        return _result(status, iterations, x, y)


class _Highs(_Adapter):
    def _check(self, status):
        if status == self.api.HighsStatus.kError:
            raise RuntimeError(f"HiGHS error: {self.solver.getModelStatus()}")

    def _set_vectors(self, q, l, u):
        if self.solver is not None:
            self._check(self.solver.changeColsCost(self.n, self.cols, q))
            if self.m:
                self._check(self.solver.changeRowsBounds(self.m, self.rows, l, u))
            return

        self.solver = h = self.api.Highs()
        self._check(h.setOptionValue("output_flag", False))
        self._check(h.setOptionValue("threads", 1))
        self._check(h.setOptionValue("qp_iteration_limit", self.max_iter))
        self._check(h.setOptionValue("primal_feasibility_tolerance", self.tol))
        self._check(h.setOptionValue("dual_feasibility_tolerance", self.tol))
        self.reuse = "HiGHS.changeColsCost/changeRowsBounds"
        if h.getOptionValue("qp_allow_hot_start")[0] == self.api.HighsStatus.kOk:
            self._check(h.setOptionValue("qp_allow_hot_start", True))
            self.reuse += " + qp_allow_hot_start"
        self.cols = np.arange(self.n, dtype=np.int32)
        self.rows = np.arange(self.m, dtype=np.int32)
        # Keep all variables unrestricted. Box constraints belong to the original A.
        model = self.api.HighsModel()
        lp = model.lp_
        lp.num_col_, lp.num_row_ = self.n, self.m
        lp.col_cost_ = q
        lp.col_lower_ = np.full(self.n, -np.inf)
        lp.col_upper_ = np.full(self.n, np.inf)
        lp.row_lower_, lp.row_upper_ = l, u
        a = lp.a_matrix_
        a.format_ = self.api.MatrixFormat.kColwise
        a.start_, a.index_, a.value_ = self.A.indptr, self.A.indices, self.A.data
        p = model.hessian_
        p.dim_, p.format_ = self.n, self.api.HessianFormat.kTriangular
        p.start_, p.index_, p.value_ = self.P.indptr, self.P.indices, self.P.data
        self._check(h.passModel(model))

    def solve(self):
        h = self.solver
        self._check(h.run())
        status = h.getModelStatus()
        label = h.modelStatusToString(status)
        info = h.getInfo()
        iterations = info.qp_iteration_count
        if not self.P.nnz:
            iterations = info.simplex_iteration_count + info.ipm_iteration_count
        sol = h.getSolution()
        if status == self.api.HighsModelStatus.kOptimal and sol.value_valid and sol.dual_valid:
            return _result(label, iterations, sol.col_value, -np.asarray(sol.row_dual))
        return _result(label, iterations)


def make(name, P, q, A, l, u, tol, max_iter):
    """Build one native adapter for 0.5*x'Px + q'x, l <= A*x <= u (full symmetric P)."""
    adapters = {"osqp": _OSQP, "clarabel": _Conic, "scs": _Conic, "highs": _Highs}
    if name not in adapters:
        raise ValueError(f"unknown solver: {name}")
    adapter = adapters[name](name, P, A, tol, max_iter)
    adapter.update(q, l, u)
    return adapter
