#!/bin/bash
set -u
cd "$(dirname "$(realpath "$0")")/.."
A="$PWD/run/input/repository/research/A/20261212_language_study"
record(){
 local id="$1" start code
 shift
 start=$(date +%s%N)
 printf '%s\t%s\t' "$id" "$start" >&3
 printf '%q ' "$@" >&3
 "$@" >"optional/$id.out" 2>"optional/$id.err"
 code=$?
 printf '\t%s\t%s\n' "$code" "$(date +%s%N)" >&3
 echo "$id => $code"
 cat "optional/$id.err"
}
exec 3>>optional/calls.tsv
record author python3 -B "$A/tools/corpus.py" --db "$PWD/run/a-cache.sqlite" search --seed ZH-01FABC8710 --mask none --origin guided --limit 3
record bare_near python3 -B "$A/tools/corpus.py" --db "$PWD/run/a-cache.sqlite" search 导师 名额 --channel near --mask none --distinct-threads --limit 3 --origin guided
record full_enrich python3 -B "$A/tools/corpus.py" --db "$PWD/run/a-cache.sqlite" enrich
record prep_near python3 -B "$PWD/optional/near_only.py" "$A/tools" "$PWD/run/fallback-near.sqlite"
record recovered python3 -B "$A/tools/corpus.py" --db "$PWD/run/fallback-near.sqlite" search 导师 名额 --channel near --mask none --distinct-threads --limit 3 --origin guided
