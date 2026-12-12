#!/usr/bin/env python3
"""Inspect frozen source rows by ID, optionally the entire thread. No mutation."""
import argparse
import json
import sqlite3
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("source_id")
p.add_argument("--thread", action="store_true")
a = p.parse_args()
db = Path(__file__).resolve().parents[1] / "data/current/current_fusion.sqlite"
with sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True) as c:
    c.row_factory = sqlite3.Row
    row = c.execute("SELECT * FROM source_documents WHERE source_id=?", (a.source_id,)).fetchone()
    if row is None:
        p.error("source_id not found")
    rows = (c.execute("SELECT * FROM source_documents WHERE thread_id=? ORDER BY CASE kind WHEN 'article' THEN 0 ELSE 1 END,source_id", (row["thread_id"],)) if a.thread else [row])
    for r in rows:
        print(json.dumps(dict(r), ensure_ascii=False))
