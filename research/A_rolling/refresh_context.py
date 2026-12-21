#!/usr/bin/env python3
"""Create a compact Main-context refresh checkpoint."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge  # noqa: E402

CANONICAL = (
    Path("RUN_A.md"), Path("research/A_rolling/START_WORK.md"),
    Path("research/A_rolling/GRAPH.md"), Path("research/A_rolling/DATA_TOOLS.md"),
    Path("research/A_rolling/prompts/main_orchestrator.md"),
    Path("research/knowledge_transfer/06_现实推断操作.md"),
    Path("research/knowledge_transfer/07_Claim判断传承.md"),
    Path("research/A_rolling/cognition_packet.md"),
    Path("research/A_rolling/context/RESEARCH_GUIDE.md"),
)

def digest(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--reason", default="periodic_10_article_refresh")
    args = parser.parse_args()
    db = args.db if args.db.is_absolute() else ROOT / args.db
    out = args.out if args.out.is_absolute() else ROOT / args.out
    missing = [str(ROOT / p) for p in CANONICAL if not (ROOT / p).is_file()]
    if missing:
        raise SystemExit("Missing canonical cognition files: " + ", ".join(missing))
    with knowledge.connect(db, False) as connection:
        status = knowledge.status(connection)
    payload = {
        "schema": 1,
        "refreshed_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "reason": args.reason,
        "production_db": str(db),
        "status": status,
        "canonical_files": [digest(ROOT / p) for p in CANONICAL],
        "resume_rule": "Read this refresh, RUN_A.md, status, and the current run directory before dispatching any seat.",
        "scope_rule": "This is a control-plane refresh; article/report bodies remain in SQLite and are read by ID on demand.",
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"out": str(out), "last_round": status["last_round"],
                      "completed_articles": status["completed_articles"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
