#!/bin/bash
set -eu
DEST="$(dirname "$(realpath "$0")")"
LOG="$DEST/log"
RUN_ROOT="$DEST/run"
REPO_ROOT="$RUN_ROOT/input/repository"
export A_SEARCH_DB="$RUN_ROOT/a-cache.sqlite"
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
for id in $(python3 -B -c 'import json,sys;print(" ".join(r["thread_id"] for r in json.load(open(sys.argv[1]))["hits"]))' "$LOG/search.out"); do
record "$id" python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" thread "$id" --mask none
done
