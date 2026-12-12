#!/usr/bin/env python3
"""Read-only integrity verification for the handoff baseline (not semantic validation)."""
import csv
import hashlib
import json
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []
with (root / "FILE_MANIFEST.csv").open(encoding="utf-8-sig", newline="") as f:
    manifest = list(csv.DictReader(f))
for row in manifest:
    p = root / row["path"]
    if not p.is_file():
        errors.append("missing: " + row["path"])
        continue
    if p.stat().st_size != int(row["bytes"]):
        errors.append("size: " + row["path"])
    if hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
        errors.append("sha256: " + row["path"])
expected = {
    "source_documents": 8488, "applications": 1229, "people": 486,
    "facts": 3462, "evidence": 4318, "application_state_claims": 6921,
    "frozen_b9_events": 1026, "frozen_model_rows": 314, "frozen_known_model_302": 302,
    "history_disposition": 101, "unresolved_review": 15, "projection_review": 36,
}
scopes = {
    "article": ("SELECT COUNT(*) FROM source_documents WHERE kind='article'", (2234,)),
    "comment": ("SELECT COUNT(*) FROM source_documents WHERE kind='comment'", (6254,)),
    "historical_supported": ("SELECT COUNT(*),COUNT(DISTINCT person_id) FROM application_analysis_wide WHERE include=1", (861,119)),
    "current_supported": ("SELECT COUNT(*),COUNT(DISTINCT person_id) FROM admission_entry_current_supported", (140,32)),
    "observed_only": ("SELECT COUNT(*),COUNT(DISTINCT person_id) FROM admission_entry_observed_only", (13,4)),
}
db = root / "data/current/current_fusion.sqlite"
observed = {}
if db.is_file():
    with sqlite3.connect(db.as_uri()+"?mode=ro&immutable=1", uri=True) as c:
        if c.execute("PRAGMA quick_check").fetchall() != [("ok",)]:
            errors.append("SQLite quick_check failed")
        for table, exp in expected.items():
            n = c.execute("SELECT COUNT(*) FROM " + table).fetchone()[0]
            observed[table] = n
            if n != exp:
                errors.append("count: " + table)
        for name, (sql, exp) in scopes.items():
            result = c.execute(sql).fetchone()
            observed[name] = result
            if result != exp:
                errors.append("scope: " + name)
        for kind, fname in [("article","articles.jsonl"),("comment","comments.jsonl")]:
            with (root / "data/sources" / fname).open(encoding="utf-8") as f:
                raw = [json.loads(l) for l in f]
            c.row_factory = sqlite3.Row
            dbrows = [dict(r) for r in c.execute("SELECT * FROM source_documents WHERE kind=? ORDER BY source_id,kind",(kind,))]
            if raw != dbrows:
                errors.append("source snapshot differs: " + fname)
print(json.dumps({"manifest_entries":len(manifest),"observed":observed,"errors":errors,"scope":"file hashes, SQLite integrity/counts and exact source export comparison; not semantic/model validation"},ensure_ascii=False,indent=2))
raise SystemExit(1 if errors else 0)
