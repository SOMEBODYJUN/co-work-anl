"""Optional CVXPY 1.10 interface for continuous convex quadratic programs."""

from time import perf_counter

import cvxpy.settings as s
import numpy as np
from cvxpy.error import SolverError
from cvxpy.reductions.solution import Solution, failure_solution
from cvxpy.reductions.solvers import utilities
from cvxpy.reductions.solvers.qp_solvers.qp_solver import QpSolver
from scipy import sparse

from .solver import Solver


def _same_matrix(a, b):
    return a.shape == b.shape and (a != b).nnz == 0


class MDPH(QpSolver):
    """Use with problem.solve(solver=MDPH())."""

    REQUIRED_MODULES = ("qdldl",)
    MIP_CAPABLE = False
    BOUNDED_VARIABLES = False

    def name(self):
        return "MDPH"

    def import_solver(self):
        import qdldl  # noqa: F401

    def cite(self, data):
        return "@misc{mdph_qp, title={{MDPH-QP}}}"

    def solve_via_data(self, data, warm_start, verbose, solver_opts, solver_cache=None):
        start = perf_counter()
        # CVXPY converts bounds to ordinary inequality rows for this adapter.
        if any(data.get(k) is not None for k in (s.LOWER_BOUNDS, s.UPPER_BOUNDS)):
            raise SolverError("MDPH expects variable bounds as constraints")
        P, q = data[s.P], data[s.Q]
        A = sparse.vstack((data[s.A], data[s.F]), format="csc")
        b, g = data[s.B], data[s.G]
        l = np.concatenate((b, np.full(g.size, -np.inf)))
        u = np.concatenate((b, g))
        opts = dict(solver_opts)
        # CVXPY's DCP reduction has already established convexity.
        opts.setdefault("assume_psd", True)
        cached = solver_cache.get(self.name()) if warm_start and solver_cache is not None else None
        reuse = (cached is not None and cached[3] == opts
                 and _same_matrix(P, cached[1]) and _same_matrix(A, cached[2]))
        try:
            if reuse:
                solver = cached[0].update(q=q, l=l, u=u)
            else:
                solver = Solver().setup(P, q, A, l, u, **opts)
            setup_time = perf_counter() - start
            result = solver.solve()
        except (TypeError, ValueError, RuntimeError, ArithmeticError) as exc:
            raise SolverError(f"MDPH: {exc}") from exc
        result.info.setup_time = setup_time
        result.info.reused = reuse
        if solver_cache is not None:
            if result.info.status == "solved" and result.info.passed:
                if not reuse:
                    solver_cache[self.name()] = (solver, P.copy(), A.copy(), opts)
            else:
                solver_cache.pop(self.name(), None)
        return result

    def invert(self, solution, inverse_data):
        info = solution.info
        attr = {s.SOLVE_TIME: info.run_time, s.SETUP_TIME: info.setup_time,
                s.NUM_ITERS: info.iter, s.EXTRA_STATS: solution}
        # Approximate rays and unchecked iterates do not establish a CVXPY status.
        if info.status != "solved" or not info.passed:
            return failure_solution(s.SOLVER_ERROR, attr)
        constraints = inverse_data[self.EQ_CONSTR] + inverse_data[self.NEQ_CONSTR]
        duals = utilities.get_dual_values(solution.y, utilities.extract_dual_value, constraints)
        value = info.obj_val + inverse_data[s.OFFSET]
        return Solution(s.OPTIMAL, value, {self.VAR_ID: solution.x}, duals, attr)
