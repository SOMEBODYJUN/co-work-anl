#!/usr/bin/env bash
# Run from any directory. Use an isolated location outside the project for compiled files.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
target=$(realpath -m "${1:?provide a new work directory outside the repository}")
mkdir -p "$(dirname "$target")"
mkdir "$target"
python3 -m venv "$target/venv"
py="$target/venv/bin/python"
"$py" -m pip install --disable-pip-version-check -r "$here/requirements.txt"
"$py" -m pip check
cd "$here/upstream"
echo "4e552de02aecbcd9b94688aad1b92ea3a16cf857cba99815a2ab43d917c9d791  qlib-source.tar.gz" | sha256sum -c -
mkdir "$target/src"
tar -xzf qlib-source.tar.gz -C "$target/src" --strip-components=1
cd "$target/src"
sha256sum -c "$here/upstream/upstream-files.sha256"
CC=${CC:-gcc} CXX=${CXX:-g++} SETUPTOOLS_SCM_PRETEND_VERSION=0.9.8 "$py" setup.py build_ext --inplace
printf '%s\n' "$PWD" > "$("$py" -c 'import site;print(site.getsitepackages()[0])')/qlib_local.pth"
cd "$target"
"$py" -c 'import qlib; from qlib.data.dataset import DatasetH; from qlib.workflow import R; print(qlib.__version__, qlib.__file__)'
