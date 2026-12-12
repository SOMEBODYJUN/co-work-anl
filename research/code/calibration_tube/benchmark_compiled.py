"""Independent timings of compiled cached-scan comparators.

Build the shared object as described in calibration_scan.cpp and run
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python benchmark_compiled.py covtype.data.gz > compiled_runs.json
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

import numpy as np
from threadpoolctl import threadpool_info

from calibration_common import COVTYPE_SHA256, calibration_path, load_model, newton, plain_map
from compiled_scans import CompiledScan, CompiledExpiry


def audit(A, ys, targets):
    return float(max(np.max(np.abs(plain_map(A, point) - target)) for point, target in zip(ys, targets)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('archive')
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--cpu', type=int, default=None)
    args = parser.parse_args()
    if hasattr(os, 'sched_setaffinity'):
        allowed = sorted(os.sched_getaffinity(0))
        cpu = args.cpu if args.cpu is not None else allowed[-1]
        os.sched_setaffinity(0, {cpu})
    else:
        cpu = None
    A = load_model(args.archive)
    models = (CompiledScan, CompiledExpiry)
    cases = ((64, 0., True), (64, .001, True), (64, .015, True), (64, .15, True),
             (64, .001, False), (64, .15, False), (192, .001, True), (192, .001, False))
    report = dict(source_sha256=COVTYPE_SHA256, matrix_sha256=hashlib.sha256(A.tobytes()).hexdigest(),
                  python=platform.python_version(), numpy=np.__version__, machine=platform.machine(),
                  compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
                  cpu=cpu, threadpools=[{k: item[k] for k in ('internal_api', 'num_threads', 'version')}
                                        for item in threadpool_info()], tol=1e-10, cases=[])
    for trial, (count, epsilon, ordered) in enumerate(cases):
        anchor, v, _, targets = calibration_path(A, count=count, epsilon=epsilon, ordered=ordered)
        results = {model.__name__: [] for model in models}
        for rep in range(args.repeats):
            for model in models[::1 if (trial + rep) % 2 == 0 else -1]:
                tic = time.perf_counter()
                oracle = model(A, anchor)
                ys = newton(oracle, anchor, targets)
                elapsed = time.perf_counter() - tic
                residual = audit(A, ys, targets)
                if residual > 1.001e-10:
                    raise RuntimeError((count, epsilon, ordered, model.__name__, residual))
                results[model.__name__].append(dict(
                    seconds=elapsed, calls=oracle.calls, matrix_rows=oracle.rows,
                    scalar_deadline_checks=(oracle.calls-1)*len(A) if model is CompiledExpiry else 0,
                    changed=oracle.changed, max_abs_residual=residual))
                del oracle
        medians = {key: float(np.median([r['seconds'] for r in val])) for key, val in results.items()}
        print((count, epsilon, ordered), medians, file=sys.stderr, flush=True)
        report['cases'].append(dict(count=count, epsilon=epsilon, ordered=ordered,
                                    median_seconds=medians, runs=results))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
