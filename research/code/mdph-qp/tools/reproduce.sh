#!/usr/bin/env bash
# Run in a separate copy. Several diagnostics refresh their own result files.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
mkdir -p results
: "${MAROS_ZIP:?Set MAROS_ZIP to the verified Maros archive location}"
python -m benchmarks.maros "$MAROS_ZIP" > results/maros_manifest.jsonl
python -m benchmarks.run --out results/cold.jsonl --cases p:500 p:2000 --timeout 20
python -m benchmarks.run --days 250 --names mdph-fixed mdph-cert mdph-trial border-cert osqp clarabel scs highs --out results/rolling.jsonl --cases p:500 --tols 1e-4 --timeout 150
python -m benchmarks.run --cases p:5000 p:10000 p:20000 --tols 1e-4 --names mdph-cert border-cert osqp clarabel scs highs --timeout 14 --out results/large.jsonl
python -m benchmarks.run --cases p:5000 p:20000 --tols 1e-4 --names mdph-fixed mdph-cert border-cert osqp clarabel scs --timeout 50 --repetitions 3 --out results/repeats.jsonl
python -m benchmarks.penalty
python -m benchmarks.paired
python -m benchmarks.path
python -m benchmarks.refine
python -m benchmarks.tolerance
python -m benchmarks.inertia
python -m benchmarks.dc
python -m benchmarks.flow
python -m benchmarks.box_path
python benchmarks/factor_kernel.py
ulimit -c 0
python -m benchmarks.screen --jobs 4 --timeout 3
python -m benchmarks.summary
