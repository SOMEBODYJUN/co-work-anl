#!/bin/bash
set -u
P="$1"
R="$2"
mkdir "$3" || exit 1
cd "$3" || exit 2
A="$R/research/A/20261212_language_study/tools"
V="$P/evidence/experiments/reading/logs/claim_versions.json"
runrecord() {
  local n="$1";shift
  printf "%s\t%s\t" "$n" "$(date +%s%N)" >>calls.tsv
  "$@" >"$n".stdout 2>"$n".stderr
  local result=$?
  printf "%s\t%s\t" "$(date +%s%N)" "$result" >>calls.tsv
  printf "%q " "$@" >>calls.tsv
  printf "\n" >>calls.tsv
}
runrecord direction python3 -B "$P/tools/replay.py" direction --repo "$R" --out "$PWD/direction"
runrecord P03 python3 -B "$P/tools/claim_lookup.py" "$V" 就业推荐表
runrecord P09 python3 -B "$P/tools/claim_lookup.py" "$V" P09
runrecord b3 python3 -B "$P/review/batch3_math/check_targets.py" "$R" "$PWD/target-checks"
runrecord near_cache python3 -B "$P/tools/near_only.py" "$A" "$PWD/near.sqlite"
runrecord near_search python3 -B "$A/corpus.py" --db "$PWD/near.sqlite" search 导师 名额 --channel near --mask none --distinct-threads --limit 3 --origin guided
runrecord term_search python3 -B "$A/corpus.py" --db "$PWD/near.sqlite" search 导师 名额 --mask none --distinct-threads --limit 3 --origin guided
runrecord term_read python3 -B "$A/corpus.py" --db "$PWD/near.sqlite" thread ZH-01FABC8710 --mask none
cat calls.tsv
cat *.stderr
