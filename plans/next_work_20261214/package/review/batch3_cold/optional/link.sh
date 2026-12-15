#!/bin/bash
set -eu
cd "$(dirname "$(realpath "$0")")/.."
A="$PWD/run/input/repository/research/A/20261212_language_study"
python3 -B "$A/tools/corpus.py" --db "$PWD/run/a-cache.sqlite" thread ZH-06E17F9CC0 --mask none >optional/linked.out 2>optional/linked.err
