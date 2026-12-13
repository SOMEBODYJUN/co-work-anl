#!/usr/bin/env bash
# Run from research/B/20261213_quant_study after setup_qlib.sh.
set -euo pipefail
Q=$(realpath "${1:?path to new scratch directory containing build/}")
D=../../../data/current
V="$Q/build/venv/bin"
time cp -R methods/adapter "$Q/pkg"
time "$V/python" -m pip install --no-build-isolation --no-deps "$Q/pkg"
"$V/python" -m pip check
"$V/python" -m pip freeze --all | sed -E 's|^college-entry-qlib @ file:.*|college-entry-qlib==0.1.0|' >"$Q/installed.txt"
"$V/python" -B - <<'PY'
import sys, platform, entryqlib, qlib
from importlib.metadata import version
print(sys.version, platform.platform(), version("college-entry-qlib"), entryqlib.__file__, qlib.__version__, qlib.__file__)
PY
time PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 "$V/python" -B -m pytest -q -p no:cacheprovider "$Q/pkg/tests"
time "$V/entryqlib" entry/initial "$Q/replay"
time diff -ru methods/adapter/results "$Q/replay"
time "$V/python" -B -m entryqlib.support entry/initial "$D/application_analysis_wide.csv" "$Q/support"
time "$V/python" -B methods/adapter/check_sources.py "$D/current_fusion.sqlite" "$Q/support"
time diff -ru methods/adapter/support "$Q/support"
(cd "$Q"; sha256sum replay/* support/* > replicated.sha256)
