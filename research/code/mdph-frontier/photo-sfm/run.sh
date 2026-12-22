#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/deps:$PWD/../native${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p results
for name in fountain herzjesu; do
  python frontend.py "data/${name}_dense/urd" "data/${name}.npz" 1280 | tee "results/${name}-matches.log"
done
python experiment.py sweep
python extra.py
python experiment.py demo
python refresh_cuts.py
for name in fountain herzjesu; do
  python colmap_bridge.py "$name"
  python stock_mapper.py "$name"
  python stock_mapper.py "$name" --records
  for seed in 1301 1601 2609 5009; do
      STRESS_SEED="$seed" python stock_mapper.py "$name" --holdout
  done
done
python repair_cut.py
python cert_fixtures.py
python check_certificate.py results/certificates/*.json > results/interval.jsonl
python build_viewer.py
python summarize.py | tee results/summary.txt
