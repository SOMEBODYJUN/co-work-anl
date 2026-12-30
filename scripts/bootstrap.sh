#!/bin/sh
set -eu
if [ "$#" -eq 0 ]; then set -- doctor; fi
exec python3 -I -X utf8 "$(dirname "$0")/workstation.py" "$@"
