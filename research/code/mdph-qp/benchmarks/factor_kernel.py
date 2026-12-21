"""单线程测试 Woodbury 线性系统。只测分解和回代，不运行 QP 迭代。"""

import json
import os
from pathlib import Path
import platform
import sys
from time import perf_counter_ns

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    # 先设环境变量，再加载 NumPy 和 SciPy。
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[key] = "1"
    sys.path.insert(0, str(ROOT))

import numpy as np
import scipy

from mdph_qp.factor import FactorSystem


SIZES = (500, 1000, 2000, 5000, 10000, 20000, 50000)
SEED, K, B_ROWS = 20260626, 32, 8
SETUPS, SOLVES = 5, 21


def measure(n):
    rng = np.random.default_rng(SEED + n)
    d = rng.uniform(0.01, 0.05, n)
    F = rng.standard_normal((n, K))
    R = rng.standard_normal((K, K))
    Sigma = 0.002 * (R @ R.T / K + 0.1 * np.eye(K))
    B = rng.standard_normal((B_ROWS, n))
    B[0] = 1.0
    for row in range(1, 5):
        B[row] = (np.arange(n) % 4 == row - 1)
    B /= np.linalg.norm(B, axis=1, keepdims=True)
    rho = rng.uniform(0.05, 0.2, n + B_ROWS)
    rho[n] = 3.0
    sigma = 1e-6
    rhs = rng.standard_normal((SOLVES, n))
    args = d, F, Sigma, B, rho, sigma

    FactorSystem(*args).solve(rhs[0])
    setup_ms = []
    for i in range(SETUPS):
        start = perf_counter_ns()
        system = FactorSystem(*args)
        setup_ms.append((perf_counter_ns() - start) / 1e6)
        if i < SETUPS - 1:
            del system
    system.solve(rhs[0])
    solve_ms = []
    residuals = []
    for v in rhs:
        start = perf_counter_ns()
        x = system.solve(v)
        solve_ms.append((perf_counter_ns() - start) / 1e6)
        # 直接从输入量重建 Hx，不调用待测类的 matvec，不计入回代耗时。
        Hx = ((d + rho[:n] + sigma) * x + F @ (Sigma @ (F.T @ x))
              + B.T @ (rho[n:] * (B @ x)))
        residuals.append(np.linalg.norm(Hx - v) / np.linalg.norm(v))
    maximum = float(np.max(residuals))
    if not maximum <= 1e-9:
        raise RuntimeError(f"relative residual {maximum} for n={n}")
    return {
        "n": n,
        "width": system.width,
        "cached_bytes": system.nbytes,
        "setup_median_ms": float(np.median(setup_ms)),
        "solve_median_ms": float(np.median(solve_ms)),
        "solve_p95_ms": float(np.percentile(solve_ms, 95)),
        "max_relative_l2_residual": maximum,
    }


def main():
    summary = {
        "scope": "Linear system only. No QP iterations, convergence or optimality tests.",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "machine": platform.machine(),
        "blas_threads_requested": 1,
        "dtype": "float64",
        "rng_seed_plus_n": SEED,
        "factors": K,
        "exposure_rows": B_ROWS,
        "timed_setups": SETUPS,
        "timed_solves": SOLVES,
        "rows": [measure(n) for n in SIZES],
    }
    path = ROOT / "results" / "factor_kernel.json"
    path.parent.mkdir(exist_ok=True)
    data = json.dumps(summary, indent=2, allow_nan=False)
    path.write_text(data + "\n", encoding="utf-8")
    print(data)


if __name__ == "__main__":
    main()
