#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dep=${DEPS:-"$PWD"}
src=${GRAPH_DATA:-"$dep/ext"}/maks
eigen=$dep/mathlib/cmeel.prefix/include/eigen3
inc=$dep/mkllib/mkl_include-2025.3.0.data/data/include
lib=$dep/mkllib/mkl-2025.3.0.data/data/lib
g++ -std=c++17 -O3 -march=native -DNDEBUG -DEIGEN_USE_MKL_ALL -DMKL_DIRECT_CALL \
  -I"$eigen" -I"$src/include" -I"$inc" native/maks_driver.cpp "$src"/src/{linalg,ravg,io,err}.cpp \
  -L"$lib" -Wl,-rpath,"$lib" -Wl,--no-as-needed -l:libmkl_intel_lp64.so.2 \
  -l:libmkl_sequential.so.2 -l:libmkl_core.so.2 -lpthread -lm -ldl -o native/maks_new
mv native/maks_new native/maks_driver
g++ -O3 -shared -fPIC native/check_spd.cpp -I"$inc" -L"$lib" -Wl,-rpath,"$lib" \
  -Wl,--no-as-needed -l:libmkl_intel_lp64.so.2 -l:libmkl_sequential.so.2 -l:libmkl_core.so.2 \
  -lpthread -lm -ldl -o native/libcheck.so
