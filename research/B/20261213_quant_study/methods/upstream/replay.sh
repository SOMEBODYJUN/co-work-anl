#!/usr/bin/env bash
set -euo pipefail
target=$(realpath "${1:?pass the build directory used by setup_qlib.sh}")
py="$target/venv/bin/python"
cd "$target/src"
export HOME="$target/home"
dest="$HOME/.qlib/qlib_data/cn_data_simple"
mkdir -p "$dest"
zip="$target/simple.zip"
if ! test -f "$zip"; then
    curl -fLsS --max-time 180 https://github.com/SunsetWolf/qlib_dataset/releases/download/v2/qlib_data_simple_cn_1d_0.9.zip -o "$zip"
fi
echo "9e6b768063fa682846826e5d7df5bdbe40a64d3e901d3671753ef61d32e02cc6  $zip" | sha256sum -c -
"$py" -m zipfile -e "$zip" "$dest"
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MLFLOW_ALLOW_FILE_STORE=true "$py" -m pytest -v --disable-warnings --no-header \
    tests/data_mid_layer_tests/test_handler.py tests/data_mid_layer_tests/test_processor.py \
    tests/test_workflow.py tests/misc/test_index_data.py
