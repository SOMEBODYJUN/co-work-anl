#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 ]]; then
    echo 'Usage: bash build.sh QPALM_CHECKOUT BUILD_DIRECTORY' >&2
    exit 2
fi
qpalm_root=$(cd "$1" && pwd)
source_dir=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
build_dir=$(cd "$2" && pwd)
[[ $(git -C "$qpalm_root" rev-parse HEAD) = e373a44912b41c673f7c8b6597e6fae794e29406 ]]
[[ $(git -C "$qpalm_root/LADEL" rev-parse HEAD) = ba37f56684ff916c3a70ac0df925c0a6e6d11150 ]]
git -C "$qpalm_root" diff --quiet HEAD -- QPALM
git -C "$qpalm_root/LADEL" diff --quiet HEAD -- LADEL thirdparty
cd "$qpalm_root"
patch --batch --ignore-whitespace --fuzz=0 -s -o "$build_dir/dd_qpalm.c" QPALM/src/qpalm.c "$source_dir/qpalm-dd-hook.patch"
patch --batch --ignore-whitespace --fuzz=0 -s -o "$build_dir/sweep_qpalm.c" QPALM/src/qpalm.c "$source_dir/qpalm-dd-sweep.patch"
patch --batch --ignore-whitespace --fuzz=0 -s -o "$build_dir/qplib_qpalm.c" QPALM/src/qpalm.c "$source_dir/qpalm-dd-qplib.patch"

qpalm_sources=()
for file in QPALM/src/*.c; do
    if [[ $file != QPALM/src/qpalm.c ]]; then
        qpalm_sources+=("$file")
    fi
done

build() {
    "${CC:-cc}" -O3 -DNDEBUG \
        -DQPALM_USE_LADEL -DQPALM_NONCONVEX -DQPALM_TIMING -DQPALM_PRINTING \
        '-DQPALM_VERSION_STR="1.3.0"' -DQPALM_VERSION_MAJOR=1 -DQPALM_VERSION_MINOR=3 \
        -DQPALM_VERSION_PATCH=0 -DLADEL_64BIT_INDICES -DLADEL_SIMPLE_COL_COUNTS -DLADEL_USE_AMD \
        -IQPALM/include -ILADEL/LADEL/include -ILADEL/thirdparty/SuiteSparse/AMD/Include \
        -ILADEL/thirdparty/SuiteSparse/SuiteSparse_config \
        "${qpalm_sources[@]}" \
        LADEL/LADEL/src/*.c LADEL/thirdparty/SuiteSparse/AMD/Source/*.c \
        LADEL/thirdparty/SuiteSparse/SuiteSparse_config/SuiteSparse_config.c -lm "$@"
}

build -fPIC -shared QPALM/src/qpalm.c "$source_dir/probe.c" -o "$build_dir/baseline_probe.so"
build -fPIC -shared -DDD_EXPERIMENT "$build_dir/dd_qpalm.c" "$source_dir/probe.c" -o "$build_dir/dd_probe.so"
build -O2 -std=gnu11 "$build_dir/sweep_qpalm.c" "$source_dir/sweep_harness.c" -o "$build_dir/sweep_probe"
build -O2 -std=gnu11 "$build_dir/qplib_qpalm.c" "$source_dir/qplib_harness.c" -o "$build_dir/qplib_probe"
