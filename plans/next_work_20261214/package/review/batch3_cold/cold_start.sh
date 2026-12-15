#!/bin/bash
set -u
DEST="$(dirname "$(realpath "$0")")"
cd "$1" || exit 1
PLAN_ROOT="$PWD"
RUN_ROOT="$DEST/run"
LOG="$DEST/log"
mkdir -p "$LOG"
exec 3>>"$LOG/calls.tsv"
record() {
 local name="$1" start code
 shift
 start=$(date +%s%N)
 printf '%s\t%s\t' "$name" "$start" >&3
 printf '%q ' "$@" >&3
 "$@" >"$LOG/$name.out" 2>"$LOG/$name.err"
 code=$?
 printf '\t%s\t%s\n' "$code" "$(date +%s%N)" >&3
 echo "$name => $code"
 if [ "$code" != "0" ]; then cat "$LOG/$name.err"; fi
 return "$code"
}
echo "PLAN_ROOT=$PLAN_ROOT
RUN_ROOT=$RUN_ROOT
A_SEARCH_DB=$RUN_ROOT/a-cache.sqlite
python3=$(command -v python3)" > "$LOG/env.txt"
if [ "${2:-all}" != "read" ]; then
record input sha256sum "$PLAN_ROOT"/inputs/*.zip "$PLAN_ROOT"/tools/replay.py "$PLAN_ROOT"/evidence/experiments/{retrieval/replay,direction/direction_probe,workload/corpus_load_probe}.py
record unpack python3 -B "$PLAN_ROOT/tools/replay.py" unpack --out "$RUN_ROOT/input" || exit 1
record workload python3 -B "$PLAN_ROOT/tools/replay.py" workload --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/workload.json"
record direction python3 -B "$PLAN_ROOT/tools/replay.py" direction --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/direction"
record retrieval python3 -B "$PLAN_ROOT/tools/replay.py" retrieval --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/retrieval"
fi
if [ "${2:-all}" != probes ]; then
REPO_ROOT="$RUN_ROOT/input/repository"
export A_SEARCH_DB="$RUN_ROOT/a-cache.sqlite"
record build python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" build
record search python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" search 导师 名额 --mask none --distinct-threads --limit 3 --origin guided
record thread python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" thread XH-46433E12F2 --mask none
fi
