"""Small deterministic helpers. JSONL records are separated by physical LF only."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


def read_jsonl(path):
    # str.splitlines() also splits literal U+2028/U+2029 inside valid JSON strings.
    with Path(path).open(encoding="utf-8", newline="") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def write_jsonl(path, values):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        for value in values:
            stream.write(json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
