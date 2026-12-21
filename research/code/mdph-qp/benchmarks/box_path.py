"""固定因子风险、盒约束和敞口约束，比较三种步长策略。运行 python -m benchmarks.box_path。"""

from collections import Counter
import json
import os
from pathlib import Path
import platform
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[var] = "1"
    sys.path.insert(0, str(ROOT))

import numpy as np
import scipy

from benchmarks.portfolio import build
from mdph_qp import Solver

N, K, SEED = 5000, 20, 20260626
POLICIES = ("fixed", "cert", "trial")
RHOS = (0.05, 0.5, 5.0)
REPEATS = 3
TOL = 1e-6
OPTIONS = dict(sigma=1e-6, eps_abs=TOL, eps_rel=TOL, max_iter=4000,
               check_every=10, trial_budget=32, alpha_max=3.2)


def data():
    p = build(N, K, SEED)
    rng = np.random.default_rng(SEED + 1)
    # 共同以等权为基准。x = 0 可行，但从未将其当作已知最优解。
    sector = (np.arange(9)[:, None] == p.sector).astype(float)
    sector /= np.linalg.norm(sector, axis=1, keepdims=True)
    B = np.vstack([np.full(N, 1 / np.sqrt(N)), sector, p.style.T])
    l = np.r_[np.full(N, -1.), np.zeros(10), np.full(3, -0.1)]
    u = np.r_[np.full(N, 1.5), np.zeros(10), np.full(3, 0.1)]
    assert np.all(l <= 0) and np.all(0 <= u)
    # 400 个随机名称分别叠加正、负的大信号，所有策略看到同一路径。
    spikes = np.zeros(N)
    spikes[rng.choice(N, 400, replace=False)] = np.repeat([-4., 4.], 200)
    signals = np.stack([p.day(t)[0][:N] + spikes for t in range(p.days)])
    d = {"balanced": p.d, "spread": rng.permutation(np.geomspace(.05, 10., N))}
    return d, p.F, p.Sigma, B, l, u, signals


def inf(x):
    return float(np.max(np.abs(x)))


def audit(problem, q, result):
    """直接重建乘积，独立于求解器缓存、停止状态和已知解。"""
    d, F, Sigma, B, l, u = problem
    x, y, z = result.x, result.y, result.z
    Px = d * x + F @ (Sigma @ (F.T @ x))
    Ax = np.r_[x, B @ x]
    Aty = y[:N] + B.T @ y[N:]
    primal = inf(Ax - z)
    dual = inf(Px + q + Aty)
    natural = inf(Ax - np.clip(Ax + y, l, u))
    ep = TOL * (1 + max(inf(Ax), inf(z)))
    ed = TOL * (1 + max(inf(Px), inf(q), inf(Aty)))
    ratio = max(primal / ep, dual / ed, natural / ep)
    return dict(
        passed=bool(np.isfinite([primal, dual, natural, ratio]).all() and ratio <= 1),
        primal_inf=primal, stationarity_inf=dual, natural_inf=natural,
        violation_inf=inf(Ax - np.clip(Ax, l, u)), kkt_ratio=ratio,
        objective=float(x @ (0.5 * Px + q)),
        box_lower=int(np.sum(x <= l[:N] + ep)),
        box_upper=int(np.sum(x >= u[:N] - ep)),
    )


def setup(problem, q, rho, policy):
    d, F, Sigma, B, l, u = problem
    start = perf_counter()
    solver = Solver().setup_factor(d, F, Sigma, B, q, l, u, rho=rho, policy=policy, **OPTIONS)
    return solver, (perf_counter() - start) * 1000


def solve(solver, problem, q):
    start = perf_counter()
    result = solver.solve()
    elapsed = (perf_counter() - start) * 1000
    i = result.info
    return dict(status=i.status, calls=i.iter, over2=i.over2, bound_over2=i.bound_over2,
                trials=i.trials, rollbacks=i.rollbacks, max_proposed=i.max_proposed,
                solve_ms=elapsed, **audit(problem, q, result))


def rotate(t):
    j = t % len(POLICIES)
    return POLICIES[j:] + POLICIES[:j]


def cold(problem, q, rho):
    rows = {policy: [] for policy in POLICIES}
    for rep in range(REPEATS):
        for policy in rotate(rep):
            solver, setup_ms = setup(problem, q, rho, policy)
            row = solve(solver, problem, q)
            row["setup_ms"] = setup_ms
            rows[policy].append(row)
    for policy, runs in rows.items():
        # 除时间外应为确定性数据。若各次迭代轨迹有差异，不静默合并结果。
        metrics = [{k: v for k, v in r.items() if not k.endswith("_ms")} for r in runs]
        if any(m != metrics[0] for m in metrics):
            raise RuntimeError("non-reproducible cold solve")
        yield dict(policy=policy, rho=rho, **metrics[0],
                   setup_median_ms=float(np.median([r["setup_ms"] for r in runs])),
                   solve_median_ms=float(np.median([r["solve_ms"] for r in runs])),
                   solve_samples_ms=[r["solve_ms"] for r in runs])


def path(problem, signals, rho):
    setups = {p: setup(problem, signals[0], rho, p) for p in POLICIES}
    rows = {p: [] for p in POLICIES}
    for t, q in enumerate(signals):
        for policy in rotate(t):
            solver, _ = setups[policy]
            start = perf_counter()
            if t:
                solver.update(q=q)
            update_ms = (perf_counter() - start) * 1000 if t else 0.
            rows[policy].append(dict(update_ms=update_ms, **solve(solver, problem, q)))
    for policy, runs in rows.items():
        totals = {key: sum(r[key] for r in runs) for key in
                  ("calls", "over2", "bound_over2", "trials", "rollbacks", "solve_ms", "update_ms")}
        worst = {key: max(r[key] for r in runs) for key in
                 ("primal_inf", "stationarity_inf", "natural_inf", "violation_inf", "kkt_ratio")}
        times = [r["solve_ms"] for r in runs]
        yield dict(policy=policy, rho=rho, setup_ms=setups[policy][1],
                   statuses=dict(Counter(r["status"] for r in runs)),
                   days_passed=sum(r["passed"] for r in runs),
                   days_over2=sum(r["over2"] > 0 for r in runs),
                   calls_median=float(np.median([r["calls"] for r in runs])),
                   solve_median_ms=float(np.median(times)),
                   solve_p95_ms=float(np.percentile(times, 95)),
                   totals=totals, worst=worst)


def main():
    diagonals, F, Sigma, B, l, u, signals = data()
    report = dict(n=N, k=K, seed=SEED, options=OPTIONS, blas_threads_requested=1,
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  cold_repeats=REPEATS, cold=[], path_days=len(signals), path_model="balanced")
    # 一次非计时预热。三种步长均以全新对象开始正式冷启动。
    common = (F, Sigma, B, l, u)
    base = (diagonals["balanced"], *common)
    setup(base, signals[0], RHOS[1], "fixed")[0].solve()
    for name, d in diagonals.items():
        for rho in RHOS:
            rows = list(cold((d, *common), signals[0], rho))
            report["cold"].extend(dict(model=name, **r) for r in rows)
            print(name, rho, [(r["policy"], r["calls"], r["over2"], r["passed"]) for r in rows],
                  flush=True)
    report["path"] = list(path(base, signals, RHOS[1]))
    output = ROOT / "results" / "box_path.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
