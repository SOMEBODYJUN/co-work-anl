"""Deterministic operational database setup for College Analysis.

This module is deliberately separate from the frozen data/current database.
It provides the writable schema, source/FTS projection and integration
registry needed by the later research workflow; it never starts a model.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sqlite3
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "data/schema"
INTEGRATION_MANIFEST = ROOT / "data/integrations/manifest.json"
GENESIS = "GENESIS"


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def digest(data: bytes | str) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def init(path: Path) -> None:
    with connect(path) as db:
        for sql_path in sorted(SCHEMA_DIR.glob("[0-9][0-9][0-9]_*.sql")):
            db.executescript(sql_path.read_text(encoding="utf-8"))


def _family_id(row: dict) -> str:
    return str(row.get("thread_id") or row.get("source_id"))


def import_sources(path: Path, articles: Path, comments: Path) -> dict:
    init(path)
    rows = []
    for source_path in (articles, comments):
        with source_path.open(encoding="utf-8") as stream:
            rows.extend(json.loads(line) for line in stream if line.strip())
    with connect(path) as db:
        timestamp = now()
        for row in rows:
            source_id = str(row["source_id"])
            family_id = _family_id(row)
            db.execute(
                "INSERT OR IGNORE INTO source_families "
                "(family_id,state,created_at,updated_at) VALUES (?, 'pending', ?, ?)",
                (family_id, timestamp, timestamp),
            )
            payload = json.dumps(row.get("meta") or {}, ensure_ascii=False, sort_keys=True)
            db.execute(
                """INSERT INTO source_documents
                (source_id,family_id,thread_id,kind,title,year,body,metadata_json,source_sha256,imported_at)
                VALUES (?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(source_id) DO UPDATE SET
                  family_id=excluded.family_id, thread_id=excluded.thread_id,
                  kind=excluded.kind, title=excluded.title, year=excluded.year,
                  body=excluded.body, metadata_json=excluded.metadata_json,
                  source_sha256=excluded.source_sha256, imported_at=excluded.imported_at""",
                (source_id, family_id, row.get("thread_id", family_id), row.get("kind", "other"),
                 row.get("title") or "", row.get("year"), row.get("text") or "", payload,
                 row.get("sha") or digest((row.get("text") or "").encode()), timestamp),
            )
        db.execute("UPDATE source_families SET source_count=(SELECT count(*) FROM source_documents d WHERE d.family_id=source_families.family_id), updated_at=?", (timestamp,))
        _rebuild_fts(db)
        return {"sources": len(rows), "families": db.execute("SELECT count(*) FROM source_families").fetchone()[0]}


def _rebuild_fts(db: sqlite3.Connection) -> None:
    # External-content FTS tables have no automatic triggers in this project.
    # Rebuild is explicit and deterministic after every source import.
    for table in ("source_search", "source_search_trigram"):
        db.execute(f"INSERT INTO {table}({table}) VALUES('rebuild')")


def rebuild_fts(path: Path) -> dict:
    init(path)
    with connect(path) as db:
        _rebuild_fts(db)
        return fts_check(db)


def fts_check(db: sqlite3.Connection) -> dict:
    checks = {}
    for table in ("source_search", "source_search_trigram"):
        db.execute(f"INSERT INTO {table}({table}) VALUES('integrity-check')")
        checks[table] = "ok"
    return checks


def _literal_rows(db: sqlite3.Connection, terms: list[str], limit: int) -> list[sqlite3.Row]:
    clauses = []
    args: list[str] = []
    for term in terms:
        clauses.append("(title LIKE ? OR body LIKE ?)")
        args.extend([f"%{term}%", f"%{term}%"])
    sql = "SELECT source_id,family_id,thread_id,kind,title,year,source_sha256 FROM source_documents WHERE " + " AND ".join(clauses) + " ORDER BY source_id LIMIT ?"
    args.append(str(limit))
    return db.execute(sql, args).fetchall()


def search(path: Path, terms: list[str], limit: int = 50) -> list[dict]:
    init(path)
    terms = [term for term in terms if term]
    if not terms:
        raise ValueError("at least one search term is required")
    with connect(path) as db:
        # FTS5 is used for normal terms; literal matching is required for
        # short Chinese terms and also acts as a deterministic verifier.
        if any(len(term) < 3 for term in terms):
            rows = _literal_rows(db, terms, limit)
        else:
            match = " AND ".join('"' + term.replace('"', '""') + '"' for term in terms)
            rows = db.execute(
                """SELECT d.source_id,d.family_id,d.thread_id,d.kind,d.title,d.year,d.source_sha256
                   FROM source_search s JOIN source_documents d ON d.rowid=s.rowid
                   WHERE source_search MATCH ? ORDER BY d.source_id LIMIT ?""", (match, limit)
            ).fetchall()
        return [dict(row) for row in rows]


def load_integrations(path: Path, manifest: Path = INTEGRATION_MANIFEST) -> dict:
    init(path)
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or not isinstance(data.get("integrations"), list):
        raise ValueError("invalid integration manifest")
    with connect(path) as db:
        for row in data["integrations"]:
            required = ("integration_id", "project_name", "upstream_url", "pinned_revision", "role", "source_path", "adapter_path", "status", "input_contract", "output_contract", "limitation")
            if any(not isinstance(row.get(key), str) for key in required):
                raise ValueError(f"integration missing required text: {row.get('integration_id')}")
            db.execute(
                """INSERT INTO integrations
                (integration_id,project_name,upstream_url,pinned_revision,version,license,role,source_path,adapter_path,status,input_contract,output_contract,limitation,updated_at)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(integration_id) DO UPDATE SET project_name=excluded.project_name,
                upstream_url=excluded.upstream_url,pinned_revision=excluded.pinned_revision,
                version=excluded.version,license=excluded.license,role=excluded.role,
                source_path=excluded.source_path,adapter_path=excluded.adapter_path,
                status=excluded.status,input_contract=excluded.input_contract,
                output_contract=excluded.output_contract,limitation=excluded.limitation,
                updated_at=excluded.updated_at""",
                tuple(row.get(key, "") for key in ("integration_id", "project_name", "upstream_url", "pinned_revision", "version", "license", "role", "source_path", "adapter_path", "status", "input_contract", "output_contract", "limitation", "updated_at")),
            )
        return {"integrations": db.execute("SELECT count(*) FROM integrations").fetchone()[0]}


def ingest_events(path: Path, events: Path) -> dict:
    init(path)
    entries = [json.loads(line) for line in events.read_text(encoding="utf-8").splitlines() if line.strip()]
    with connect(path) as db:
        expected = 1
        previous = GENESIS
        for event in entries:
            if event.get("seq") != expected or event.get("prev_sha256") != previous:
                raise ValueError("event chain is not contiguous")
            unsigned = {key: event[key] for key in event if key != "sha256"}
            if event.get("sha256") != digest(json.dumps(unsigned, ensure_ascii=False, sort_keys=True, separators=(",", ":"))):
                raise ValueError("event digest mismatch")
            payload = json.dumps(event.get("payload", {}), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            db.execute("INSERT OR REPLACE INTO event_log(seq,event_id,event_type,entity_type,entity_id,occurred_at,actor,payload_json,prev_sha256,sha256) VALUES (?,?,?,?,?,?,?,?,?,?)", (event["seq"], event["event_id"], event["event_type"], event["entity_type"], event["entity_id"], event["occurred_at"], event["actor"], payload, event["prev_sha256"], event["sha256"]))
            expected += 1
            previous = event["sha256"]
        return {"events": len(entries), "last_sha256": previous}


def status(path: Path) -> dict:
    init(path)
    with connect(path) as db:
        tables = [row["name"] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
        counts = {}
        for table in ("source_families", "source_documents", "exposures", "questions", "runs", "claims", "measurement_requests", "consumer_revisions", "integrations", "integration_runs", "event_log"):
            if table in tables:
                counts[table] = db.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        return {"schema": [dict(row) for row in db.execute("SELECT * FROM schema_meta ORDER BY schema_name")], "tables": len(tables), "counts": counts, "fts": fts_check(db)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "data/runtime/college_system.sqlite")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    imp = sub.add_parser("import-sources")
    imp.add_argument("--articles", type=Path, default=ROOT / "data/sources/articles.jsonl")
    imp.add_argument("--comments", type=Path, default=ROOT / "data/sources/comments.jsonl")
    sub.add_parser("rebuild-fts")
    srch = sub.add_parser("search"); srch.add_argument("terms", nargs="+"); srch.add_argument("--limit", type=int, default=50)
    reg = sub.add_parser("load-integrations"); reg.add_argument("--manifest", type=Path, default=INTEGRATION_MANIFEST)
    ev = sub.add_parser("ingest-events"); ev.add_argument("--events", type=Path, default=ROOT / "research/college_control/events.jsonl")
    sub.add_parser("status")
    args = parser.parse_args(argv)
    if args.command == "init": init(args.db); result = {"status": "initialized", "db": str(args.db)}
    elif args.command == "import-sources": result = import_sources(args.db, args.articles, args.comments)
    elif args.command == "rebuild-fts": result = rebuild_fts(args.db)
    elif args.command == "search": result = {"hits": search(args.db, args.terms, args.limit)}
    elif args.command == "load-integrations": result = load_integrations(args.db, args.manifest)
    elif args.command == "ingest-events": result = ingest_events(args.db, args.events)
    else: result = status(args.db)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
