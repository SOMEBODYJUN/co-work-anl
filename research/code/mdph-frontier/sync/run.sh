#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cxx=${CXX:-g++}
"$cxx" -O3 -march=native -std=c++17 -Wall -Wextra sync.cpp -o sync
out=${1:-raw.csv}
: > "$out"
run_case(){
  local skip=1
  if [[ ! -s "$out" ]]; then skip=0; fi
  echo "$*" >&2
  ./sync "$@" | tail -n "+$((skip+1))" >> "$out"
}
for n in 2000 10000; do
  for family in random outliers bipartite loop corridor; do
    for seed in 11 29 47 71 97; do
       run_case "$family" "$n" "$seed" 1200 1e-7 1
    done
  done
done
for seed in 11 29 47; do
   run_case random 50000 "$seed" 1200 1e-7 1
   run_case outliers 50000 "$seed" 1200 1e-7 1
done
python3 summary.py "$out"

"$cxx" -O3 -march=native -std=c++17 -Wall -Wextra check.cpp -o check
./check > probe.csv
