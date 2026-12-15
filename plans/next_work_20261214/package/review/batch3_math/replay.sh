#!/usr/bin/env bash
set -eu
: "${P:?path to plan}" "${R:?path to repo}" "${O:?fresh output}"
B=$R/research/B/20261213_quant_study
mkdir -p "$O"
if [[ ! -d $O/direction_replay ]]; then
  python3 -B "$P/tools/replay.py" direction --repo "$R" --out "$O/direction_replay"
fi
diff -rq "$P/evidence/experiments/direction/probe" "$O/direction_replay"
echo "B02 direction replay identical"
I=$B/continuation/interaction_next
python3 -B "$I/attribution.py" "$I/results" "$O/attribution_replay.json"
cmp "$I/attribution.json" "$O/attribution_replay.json"
echo "B03 frozen prediction attribution identical"
D=$B/continuation/options_joint_next
python3 -B "$D/run.py" "$O/options_replay"
python3 -B "$D/check.py" "$O/options_replay"
diff -rq "$D/results" "$O/options_replay"
echo "B04 options replay identical"
F=$B/final_conditions
python3 -B "$F/evaluate.py" "$O/conditions_replay"
python3 -B "$F/check.py" "$O/conditions_replay"
diff -rq "$F/results" "$O/conditions_replay"
echo "B04 conditions replay identical"
X=$B/final_decision
python3 -B "$X/evaluate.py" "$O/decision_replay"
diff -rq "$X/results" "$O/decision_replay"
echo "B04 decision replay identical"
