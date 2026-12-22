#!/bin/sh
set -eu
cd "$(dirname "$0")"
g++ -std=c++17 -O3 -march=native -fopenmp -Wall -Wextra contact.cpp -o contact
run_set() {
  for scene in grasp stack jam slip; do
    tau=1600
    if [ "$scene" = slip ]; then tau=4; fi
    if [ "$1" = common ]; then tau=25; fi
    ./contact "$scene" 24 "$tau" 2000 "$2" 1e-5 6
  done | awk 'NR==1 || !/^scene,/'
}
run_set main 5 > results.csv
run_set common 1 > common.csv
echo "threads,method,rep,ok,steps,ms" > batch.csv
for n in 1 4; do
  OMP_NUM_THREADS=$n ./contact --batch 96 7 | sed "s/^/$n,/" >> batch.csv
done
for scene in grasp stack jam slip; do
  tau=1600
  if [ "$scene" = slip ]; then tau=4; fi
  ./contact "$scene" 3 "$tau" 2000 3 1e-5 0
done | awk 'NR==1 || !/^scene,/' > pilot.csv
OPENBLAS_NUM_THREADS=1 python3 verify.py
python3 summary.py
