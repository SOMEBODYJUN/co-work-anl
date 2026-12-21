"""Quotient ADMM on two sparse equality QPs. Run python -m benchmarks.flow."""
import argparse
import json
import os
import platform
import random
from pathlib import Path
from time import perf_counter

for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS",
            "OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[var] = "1"

import numpy as np
import osqp
import scipy
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from mdph_qp.checks import check
from mdph_qp.controller import Schedule

RHOS = (0.03, 0.1, 1., 10., 100.)
MODES = ("alpha1.6", "alpha1.95", "cert")


def graph(name, seed):
    rng = np.random.default_rng(seed)
    if name == "cube9":
        ids = np.arange(512)
        edges = np.vstack([np.column_stack((ids, ids ^ (1 << d))) for d in range(9)])
        edges = edges[edges[:, 0] < edges[:, 1]]
    elif name == "torus32":
        ids = np.arange(1024).reshape(32, 32)
        edges = np.vstack([np.column_stack((ids.ravel(), np.roll(ids, -1, d).ravel()))
                           for d in range(2)])
    else:
        raise ValueError(name)
    m, n = ids.size, len(edges)
    A = sp.csc_matrix((np.tile([-1., 1.], n), (edges.ravel(), np.repeat(np.arange(n), 2))),
                      shape=(m, n))
    D = rng.uniform(1., 2., n)
    q = rng.normal(size=n)
    demand = A @ rng.normal(size=n)
    return D, q, A, demand


def solve(data, mode, rho, tol, limit):
    D, q, A, demand = data
    t0 = perf_counter()
    extra = {}
    if mode == "osqp":
        model = osqp.OSQP()
        model.setup(P=sp.diags(D, format="csc"), q=q, A=A, l=demand, u=demand,
                    eps_abs=tol, eps_rel=tol, max_iter=limit, verbose=False)
        t1 = perf_counter()
        result = model.solve(raise_error=False)
        x, p = result.x, result.y
        status, it = result.info.status, result.info.iter
        extra.update(rho_updates=result.info.rho_updates,
                     adaptive_rho=int(model.settings.adaptive_rho),
                     check_every=int(model.settings.check_termination))
    else:
        m = A.shape[0]
        At = A.T.tocsr()
        L = (A @ sp.diags(1. / D) @ At).tocsc()
        f = demand + A @ (q / D)
        if mode == "direct":
            # Remove a single nodal potential to fix the constant null space.
            lu = splu(L[:-1, :-1].tocsc())
            t1 = perf_counter()
            p = np.r_[lu.solve(-f[:-1]), 0.]
            x = -(q + At @ p) / D
            status, it = "direct", 1
        else:
            lu = splu(sp.eye(m, format="csc") + rho * L)
            b = demand.copy()  # zero initial multiplier
            eta = float(D.min() / (2 * np.max(np.abs(A).sum(axis=1)) * rho))
            schedule = Schedule("cert", 3.2, 0)
            alpha = None if mode == "cert" else float(mode[5:])
            over, peak = 0, 0.
            t1 = perf_counter()
            status = "iteration_limit"
            for it in range(1, limit + 1):
                p = rho * (b - demand)
                y = lu.solve(p - rho * f)
                x = -(q + At @ y) / D
                e = demand - A @ x
                # Check the original PPPA shadow pair (x,p), not the auxiliary y.
                if it == 1 or it % 5 == 0 or it == limit:
                    if check(D*x, q, A, demand, demand, x, p, tol, tol)["passed"]:
                        status = "solved"
                        break
                if it == limit:
                    break
                if mode == "cert":
                    alpha, trial = schedule.propose(np.sqrt(rho)*e, eta, None)
                    if trial or alpha >= 2*(1 + eta):
                        raise ArithmeticError("invalid relaxation")
                over += int(alpha > 2)
                peak = max(peak, alpha)
                b -= alpha * e
            extra.update(eta_bound=eta, over2=over, max_alpha=peak, updates=it-1,
                         check_every=5)
    t2 = perf_counter()
    if mode != "osqp":
        extra.update(factor_nnz=int(lu.L.nnz + lu.U.nnz))
    stats = dict(passed=False)
    if x is not None and p is not None and np.isfinite(x).all() and np.isfinite(p).all():
        stats = check(D*x, q, A, demand, demand, x, p, tol, tol)
    stats["passed"] = stats["passed"] and status in {"solved", "direct"}
    return dict(status=status, iterations=it, setup_s=t1-t0, solve_s=t2-t1,
                wall_s=t2-t0, **extra, **stats)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="results/flow.json")
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--max-iter", type=int, default=1500)
    parser.add_argument("--tol", type=float, default=1e-6)
    parser.add_argument("--seed", type=int, default=42)
    opts = parser.parse_args()
    if min(opts.repeat, opts.max_iter, opts.tol) <= 0:
        parser.error("repeat, max-iter and tol must be positive")
    runs = []
    rng = random.Random(opts.seed)
    cases = {}
    for name in ["cube9", "torus32"]:
        data = graph(name, opts.seed)
        D, q, A, c = data
        cases[name] = dict(n=A.shape[1], m=A.shape[0], nnz=A.nnz, min_diag=float(min(D)))
        for rep in range(opts.repeat):
            tasks = [(mode, rho) for rho in RHOS for mode in MODES]
            tasks += [("osqp", None), ("direct", None)]
            rng.shuffle(tasks)
            for mode, rho in tasks:
                try:
                    result = solve(data, mode, rho, opts.tol, opts.max_iter)
                    json.dumps(result, allow_nan=False)
                except Exception as exc:
                    result = dict(status="error", passed=False, error=repr(exc))
                runs.append(dict(name=name, rep=rep, mode=mode, rho=rho, **result))
            print(name, rep, sum(r["passed"] for r in runs[-len(tasks):]),
                  "/", len(tasks), flush=True)
    metadata = dict(python=platform.python_version(), scipy=scipy.__version__,
                    numpy=np.__version__, osqp=osqp.__version__, threads=1,
                    repeat=opts.repeat, seed=opts.seed, tol=opts.tol,
                    max_iter=opts.max_iter, rhos=RHOS, cases=cases)
    with Path(opts.out).open("x", encoding="utf8") as out:
        json.dump(dict(metadata=metadata, runs=runs), out, indent=2, allow_nan=False)
        out.write("\n")


if __name__ == "__main__":
    main()
