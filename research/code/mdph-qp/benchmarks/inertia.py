"""运行 python -m benchmarks.inertia，写出不定组合 QP 的检验结果。"""

import json
import platform
from pathlib import Path
from time import perf_counter

import numpy as np
import osqp
import scipy
from scipy import sparse

from mdph_qp.inertia import EqualityInertia
from mdph_qp import Solver


def _inf(x):
    return float(np.linalg.norm(x, np.inf))


def original_kkt(problem, q, b, lo, hi, x, eta, z):
    """只用原模型的系数、持仓和乘子，独立于提升后的松弛量和终止判据。"""
    d, F, U, E = problem.d, problem.F, problem.U, problem.E
    grad = d * x + F @ (F.T @ x) - U @ (U.T @ x) + q
    return {
        "primal_inf": max(_inf(E @ x - b), _inf(x - np.clip(x, lo, hi))),
        "stationarity_inf": _inf(grad + E.T @ eta + z),
        "box_normal_inf": _inf(x - np.clip(x + z, lo, hi)),
        "complementarity_inf": max(_inf(np.maximum(z, 0) * (hi - x)),
                                   _inf(np.minimum(z, 0) * (x - lo))),
    }


def experiment(n=6000, seed=714):
    if n < 32 or n % 8:
        raise ValueError("持仓个数需为不小于 32 的 8 的倍数")
    rng = np.random.default_rng(seed)
    # 八行业等配。预算加前七行业等式，避免八行业总和与预算重复。
    sector = np.arange(n) % 8
    E = np.vstack((np.ones(n), (sector == np.arange(7)[:, None]).astype(float)))
    b = np.r_[1.0, np.full(7, 0.125)]
    x0 = np.ones(n) / n
    lo, hi = np.zeros(n), 3 * x0
    d = np.ones(n)
    Z = rng.normal(size=(n, 14))
    for j in range(8):
        Z[sector == j] -= Z[sector == j].mean(axis=0)
    basis = np.linalg.qr(Z, mode="reduced")[0]
    F = basis[:, 2:] * np.linspace(0.5, 1.6, 12)
    normals = np.column_stack((np.ones(n), (-1.) ** sector)) / np.sqrt(n)
    q = -(1 + rng.normal(size=n)) / n
    output = {
        "n": n, "seed": seed, "positive_rank": 12, "negative_update_rank": 2,
        "equalities": len(b), "osqp_tolerance": 1e-10,
        "versions": {"python": platform.python_version(), "numpy": np.__version__,
                     "scipy": scipy.__version__, "osqp": osqp.__version__},
        "cases": [],
    }
    for label, share in (("normal", 0.), ("mixed", 0.2), ("tangent", 1.)):
        # 两个减项的范数固定。第一列是 P 的负特征方向，第二列仍为正曲率。
        U = (np.sqrt(1 - share) * normals + np.sqrt(share) * basis[:, :2]) * np.sqrt([1.02, 0.62])
        start = perf_counter()
        p = EqualityInertia(d, F, U, E)
        analysis_time = perf_counter() - start
        case = {
            "case": label, "route": p.route,
            "negative_rayleigh": float(U[:, 0] @ p.matvec(U[:, 0]) / (U[:, 0] @ U[:, 0])),
            "full_max": p.full_max, "tangent_max": p.tangent_max,
            "analysis_s": analysis_time,
        }
        output["cases"].append(case)
        if label == "tangent":
            if p.route != "tangent_negative":
                raise RuntimeError("未检出负曲率方向")
            # 令等配点梯度为零。沿切向负曲率移动，同时保留严格的上下界余量。
            q0 = -p.matvec(x0)
            w = p.direction
            step = 0.8 / (n * _inf(w))
            x1 = x0 + step * w
            delta = (0.5 * x1 @ p.matvec(x1) + q0 @ x1) - (0.5 * x0 @ p.matvec(x0) + q0 @ x0)
            case.update(
                stationary_kkt=original_kkt(p, q0, b, lo, hi, x0, np.zeros(len(b)), lo),
                witness_tangency_inf=_inf(E @ w), witness_curvature=float(w @ p.matvec(w)),
                step=float(step), objective_change=float(delta),
                next_primal_inf=max(_inf(E @ x1 - b), _inf(x1 - np.clip(x1, lo, hi))),
            )
            if delta >= 0 or case["next_primal_inf"] > 1e-10:
                raise RuntimeError("未验证可行下降")
            continue
        data, offset = p.lift(q, b, lo, hi)
        data["P"] = sparse.triu(data["P"], format="csc")
        before_setup = perf_counter()
        solver = osqp.OSQP()
        solver.setup(**data, verbose=False, eps_abs=1e-10, eps_rel=1e-10,
                     max_iter=30000, polishing=True)
        before_solve = perf_counter()
        res = solver.solve(raise_error=False)
        end = perf_counter()
        if res.info.status != "solved":
            raise RuntimeError(res.info.status)
        ours = Solver().setup(**data, assume_psd=True, eps_abs=1e-10, eps_rel=1e-10, max_iter=30000)
        ours_result = ours.solve()
        xm, em, zm = p.recover(ours_result.x, ours_result.y)
        case["mdph"] = dict(status=ours_result.info.status, calls=ours_result.info.iter,
                             over2=ours_result.info.over2, original_kkt=original_kkt(p,q,b,lo,hi,xm,em,zm),
                             original_objective=float(.5*xm@p.matvec(xm)+q@xm),
                             max_holdings_diff=float(np.max(abs(xm-res.x[:n]))))
        x, eta, z = p.recover(res.x, res.y)
        obj = float(0.5 * x @ p.matvec(x) + q @ x)
        case.update(
            variables=data["A"].shape[1], constraints=data["A"].shape[0],
            P_triu_nnz=data["P"].nnz, A_nnz=data["A"].nnz,
            lift_s=before_setup - start - analysis_time, setup_s=before_solve - before_setup,
            solve_s=end - before_solve, status=res.info.status, iterations=int(res.info.iter),
            original_kkt=original_kkt(p, q, b, lo, hi, x, eta, z),
            objective=obj, objective_mismatch=abs(obj - (res.info.obj_val + offset)),
            lower_active=int(np.sum(x <= lo + 1e-9)), upper_active=int(np.sum(x >= hi - 1e-9)),
        )
        if not max(case["original_kkt"].values()) < 1e-8 or not case["objective_mismatch"] < 1e-9:
            raise RuntimeError("原模型残差或目标回代不通过")
    return output


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "results" / "inertia.json"
    report = experiment()
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(path)
