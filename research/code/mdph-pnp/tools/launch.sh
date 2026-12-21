#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/python -m pip install ".[app,bench]"
exec .venv/bin/mdph-recon web --cache .cache
