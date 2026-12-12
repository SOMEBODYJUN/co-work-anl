"""Time repeated QP solutions and audit the complete original KKT system."""

import argparse
import json
import os
from pathlib import Path
import platform
from statistics import median
from time import perf_counter

import numpy as np

from calibration_common import (
    ActiveScan, ExpiryScan, FlatExpiryScan, FullScan, calibration_path, load_model, newton,
)
from tube import TubeScan


CASES = (
    ("axis-ordered", 0.0, True),
    ("thin-ordered", 0.001, True),
    ("thin-shuffled", 0.001, False),
    ("mid-ordered", 0.015, True),
    ("wide-ordered", 0.15, True),
    ("wide-shuffled", 0.15, False),
)


def audit(a, points, targets):
    export_seconds = 0.0
    equality = stationarity = bounds = 0.0
    for y, b in zip(points, targets):
        start = perf_counter()
        projected = 1.0 + a @ y
        w = np.clip(projected, 0.5, 2.0)
        export_seconds += perf_counter() - start
        equality = max(equality, float(np.max(np.abs(a.T @ w / len(a) - b))))
        stationarity = max(
            stationarity,
            float(np.max(np.abs(w - np.clip(w - (w - projected), 0.5, 2.0)))),
        )
        bounds = max(bounds, float(max(0.0, 0.5-w.min(), w.max()-2.0)))
    assert max(equality, stationarity, bounds) <= 1.01e-10, (equality, stationarity, bounds)
    return export_seconds, equality, stationarity, bounds


def one_run(a, anchor, direction, targets, method):
    initializers = {
        "full": lambda: FullScan(a, anchor),
        "active": lambda: ActiveScan(a, anchor),
        "expiry": lambda: ExpiryScan(a, anchor),
        "flat_expiry": lambda: FlatExpiryScan(a, anchor),
        "tube": lambda: TubeScan(a, anchor, direction),
        "guarded_tube": lambda: TubeScan(a, anchor, direction, r_limit=0.03),
    }
    if method in ("compiled_active", "compiled_expiry"):
        from compiled_scans import CompiledExpiry, CompiledScan
        initializers.update(
            compiled_active=lambda: CompiledScan(a, anchor),
            compiled_expiry=lambda: CompiledExpiry(a, anchor),
        )
    start = perf_counter()
    oracle = initializers[method]()
    setup = perf_counter() - start
    points = newton(oracle, anchor, targets)
    solve = perf_counter() - start - setup
    export, equality, stationarity, bounds = audit(a, points, targets)
    item = dict(
        setup_s=setup,
        solve_s=solve,
        export_s=export,
        total_s=setup + solve + export,
        calls=oracle.calls,
        rows=int(oracle.rows),
        rows_per_evaluation=oracle.rows / (len(a) * oracle.calls),
        fallbacks=getattr(oracle, "fallbacks", 0),
        equality_inf=equality,
        projected_stationarity_inf=stationarity,
        box_violation_inf=bounds,
    )
    return item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    parser.add_argument("--count", type=int, default=64)
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--seed", type=int, default=20261212)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--cpu", type=int, help="pin the benchmark to this CPU")
    parser.add_argument("--cases", nargs="+", choices=[case[0] for case in CASES])
    methods = ("full", "active", "expiry", "flat_expiry", "tube")
    parser.add_argument("--methods", nargs="+", choices=(*methods, "guarded_tube", "compiled_active", "compiled_expiry"), default=methods)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.cpu is not None:
        os.sched_setaffinity(0, {args.cpu})
    a = load_model(args.archive)
    if args.limit:
        a = a[:args.limit].copy()
    records = {}
    summary = {}
    methods = args.methods
    env = {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "platform": platform.platform(),
        "affinity": len(os.sched_getaffinity(0)),
        "openblas_threads": os.getenv("OPENBLAS_NUM_THREADS"),
        "omp_threads": os.getenv("OMP_NUM_THREADS"),
    }
    for case, epsilon, ordered in CASES:
        if args.cases and case not in args.cases:
            continue
        anchor, v, _, targets = calibration_path(a, args.count, epsilon, ordered, args.seed)
        records[case] = {method: [] for method in methods}
        for repeat in range(args.repeat):
            rotated = np.roll(np.asarray(methods), -repeat)
            for method in rotated:
                item = one_run(a, anchor, v, targets, method)
                records[case][method].append(item)
        summary[case] = {
            method: {field: median([run[field] for run in runs]) for field in runs[0]}
            for method, runs in records[case].items()
        }
        print(case, {k: round(v["total_s"], 4) for k, v in summary[case].items()}, flush=True)
        result = dict(
            environment=env, n=len(a), d=a.shape[1], count=args.count, seed=args.seed,
            measurements=records, summary=summary,
        )
        args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
