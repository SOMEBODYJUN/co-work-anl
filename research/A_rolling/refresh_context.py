#!/usr/bin/env python3
"""Assemble live Main reading material independently of historic receipt files."""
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
    Path("RUN_A.md"), Path("research/knowledge_transfer/01_研究认知传承.md"), Path("research/A_rolling/START_WORK.md"),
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
    parser.add_argument("--out", type=Path)
    parser.add_argument("--reason", default="periodic_10_article_refresh")
    args = parser.parse_args()
    db = args.db if args.db.is_absolute() else ROOT / args.db
    missing = [str(ROOT / p) for p in CANONICAL if not (ROOT / p).is_file()]
    if missing:
        raise SystemExit("Missing canonical cognition files: " + ", ".join(missing))
    with knowledge.connect(db, False) as connection:
        connection.execute("BEGIN")
        status = knowledge.status(connection)
        latest = status["last_round"]
        previous = knowledge.one(connection,"SELECT seq,kind,thread,handoff FROM rounds WHERE seq=?",(latest,))
        if previous:
            previous["handoff"]=json.loads(previous["handoff"])
        index = knowledge.records(connection, "SELECT id,version,title,report_id,report_version FROM current_claims ORDER BY id")
        recent = knowledge.records(connection,"SELECT seq,kind,thread,changes FROM rounds ORDER BY seq DESC LIMIT 10")
        for row in recent:
            changes=json.loads(row.pop("changes"))
            row.update({key:changes.get(key) for key in ("claims","reports","semantic_records","observations")})
    now=dt.datetime.now(dt.timezone.utc)
    out=args.out or db.parent/"refreshes"/f"K{latest:06d}_{now:%Y%m%dT%H%M%S%fZ}_main_refresh.json"
    if not out.is_absolute():out=ROOT/out
    reader=out.with_suffix(".md")
    payload = {
        "schema": 2, "event":"assembled_for_reading", "reader": reader.name,
        "previous":previous, "last_ten_rounds":recent, "current_index":index,
        "assembled_at_utc": now.isoformat(),
        "reason": args.reason,
        "production_db": str(db),
        "status": status,
        "canonical_files": [digest(ROOT / p) for p in CANONICAL],
        "resume_rule": "Read this refresh, RUN_A.md, status, and the current run directory before dispatching any seat.",
        "scope_rule": "This is a control-plane refresh; article/report bodies remain in SQLite and are read by ID on demand.",
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    parts=["# 本次 Main 必读材料", "组装不代表已读。先核接续范围、上轮交接和研究判断，再读下面的现行全文。", knowledge.dump(payload)]
    for path in CANONICAL:
        parts.extend(["# "+str(path),(ROOT/path).read_text(encoding="utf-8")])
    reader.write_text("\n\n".join(parts),encoding="utf-8")
    payload["reader_sha256"]=hashlib.sha256(reader.read_bytes()).hexdigest()
    knowledge.save(out,payload)
    print(json.dumps({"out": str(out), "read_now": str(reader), "last_round": status["last_round"],
                      "completed_articles": status["completed_articles"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
