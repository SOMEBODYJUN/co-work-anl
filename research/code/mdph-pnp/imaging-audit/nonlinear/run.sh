#!/usr/bin/env bash
# Run on a disposable copy. The archived logs will be replaced by regenerated logs.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/..${PYTHONPATH:+:$PYTHONPATH}"
export SAR_THREADS="${SAR_THREADS:-2}"
export OMP_NUM_THREADS="$SAR_THREADS" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS="$SAR_THREADS"
python checks.py | tee checks.txt
python sar.py pilot
python sar.py test
python simulate.py
python probe.py
python summary.py
