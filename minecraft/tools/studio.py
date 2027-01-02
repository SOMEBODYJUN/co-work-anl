"""Resumable design desk. Agents create content, SQLite coordinates the work."""
from __future__ import annotations

import argparse
from graphlib import CycleError, TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import sqlite3
import sys
import tempfile
import time
import unicodedata


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB = ROOT / ".state/studio-v1/desk.sqlite3"
KINDS = ("sources", "knowledge", "designs", "tasks")
SCHEMA = "studio-v1"
DDL = """
CREATE TABLE IF NOT EXISTS cards (
    id TEXT PRIMARY KEY, kind TEXT NOT NULL, body TEXT NOT NULL,
    supersedes TEXT UNIQUE REFERENCES cards(id) DEFERRABLE INITIALLY DEFERRED,
    source_digest TEXT UNIQUE
);
CREATE TABLE IF NOT EXISTS edges (
    src TEXT REFERENCES cards(id), dst TEXT REFERENCES cards(id), rel TEXT,
    PRIMARY KEY (src,dst,rel)
);
CREATE INDEX IF NOT EXISTS reverse_links ON edges(dst);
CREATE TABLE IF NOT EXISTS jobs (
    id TEXT PRIMARY KEY REFERENCES cards(id),
    state TEXT NOT NULL DEFAULT 'ready'
        CHECK(state IN ('ready','running','blocked','done','archived')),
    attempts INTEGER NOT NULL DEFAULT 0, reason TEXT,
    worker TEXT, lease TEXT, deadline INTEGER, receipt TEXT
);
CREATE TABLE IF NOT EXISTS readings (
    source TEXT REFERENCES cards(id), locator TEXT, version TEXT,
    job TEXT REFERENCES jobs(id), PRIMARY KEY(source,locator,version)
);
CREATE TABLE IF NOT EXISTS events (
    at INTEGER NOT NULL, job TEXT REFERENCES jobs(id), action TEXT NOT NULL,
    worker TEXT, note TEXT
);
CREATE VIEW IF NOT EXISTS queue AS
SELECT j.*, c.body,
       CASE WHEN state='ready' AND EXISTS(
            SELECT 1 FROM edges e JOIN jobs p ON p.id=e.dst
            WHERE e.src=j.id AND e.rel='depends_on' AND p.state NOT IN ('done','archived')
       ) THEN 'waiting' ELSE state END AS stage
FROM jobs j JOIN cards c USING(id);
"""


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    def unique(pairs):
        result = dict(pairs)
        check(len(pairs) == len(result), "duplicate JSON key")
        return result
    return json.loads(sys.stdin.read() if path == "-" else Path(path).read_text("utf-8"),
                      object_pairs_hook=unique)


def required(item, *fields):
    check(isinstance(item, dict), "expected a JSON object")
    for key in fields:
        check(isinstance(item.get(key), str) and item[key].strip(), f"missing string {key}")
    if "id" in fields:
        check(not re.search(r"\s", item["id"]), "IDs must not contain whitespace")


def sequence(item, key):
    values = item.get(key, [])
    check(isinstance(values, list), f"{key} must be an array")
    return values


def strings(item, key):
    values = sequence(item, key)
    check(all(isinstance(v, str) and v.strip() for v in values), f"invalid {key}")
    return values


def natural(value, low=1, high=2**31-1):
    check(type(value) is int and low <= value <= high, f"expected integer in {low}..{high}")
    return value


def validate(kind, item):
    required(item, "id", "title", "lane" if kind == "tasks" else "summary")
    strings(item, "tags")
    strings(item, "refs")
    if "supersedes" in item:
        required(item, "supersedes")
        check(kind != "tasks", "revise a task via a new follow-up task")
    if kind == "sources":
        required(item, "kind", "locator")
        if "sha256" in item:
            required(item, "sha256")
            check(re.fullmatch(r"[a-fA-F0-9]{64}", item["sha256"]), "invalid source sha256")
    elif kind == "tasks":
        natural(item.get("priority", 50), 0, 100)
        natural(item.get("max_attempts", 3))
        strings(item, "depends_on")
        if "read_version" in item:
            required(item, "read_version")
        if "target_design" in item:
            required(item, "target_design")
        for part in sequence(item, "reads"):
            required(part, "source", "locator")
    elif kind == "designs":
        for need in sequence(item, "needs"):
            required(need, "id", "title", "lane")


def event(db, job, action, worker=None, note=None):
    db.execute("INSERT INTO events VALUES(?,?,?,?,?)", (int(time.time()), job, action, worker, note))


def card(db, key):
    row = db.execute("SELECT body FROM cards WHERE id=?", (key,)).fetchone()
    check(row, f"unknown card: {key}")
    return json.loads(row[0])


def job(db, key):
    row = db.execute("SELECT * FROM queue WHERE id=?", (key,)).fetchone()
    check(row, f"unknown task: {key}")
    return row


def span(locator):
    match = re.fullmatch(r"u([1-9]\d*):(?:page|p([1-9]\d*)(?:-([1-9]\d*))?)", locator)
    if match:
        unit, first, last = match.groups()
        if not first:
            return int(unit), 1, float("inf")
        check(int(first) <= int(last or first), f"reversed reading range: {locator}")
        return int(unit), int(first), int(last or first)


def normalize(locator):
    return " ".join(unicodedata.normalize("NFKC", locator).casefold().split())


def reserve_reading(db, task, part):
    source = part["source"]
    locator = normalize(part["locator"])
    version = task.get("read_version", "v1")
    link(db, task["id"], source, "reads")
    interval = span(locator)
    if interval:
        unit, first, last = interval
        units = card(db, source).get("structure", {})
        if isinstance(units, dict) and isinstance(units.get("unit_count"), int):
            check(unit <= units["unit_count"], f"{source}: no unit {unit}")
        rows = db.execute("SELECT locator,job FROM readings WHERE source=? AND version=? AND locator GLOB ?",
                          (source, version, f"u{unit}:*"))
        for prev, job_id in rows:
            active = span(prev)
            if active and first <= active[2] and active[1] <= last:
                raise ValueError(f"{source} {locator}: overlaps {prev} in {job_id}")
    db.execute("INSERT INTO readings VALUES(?,?,?,?)", (source, locator, version, task["id"]))


def link(db, key, target, relation):
    row = db.execute("SELECT kind FROM cards WHERE id=?", (target,)).fetchone()
    check(row, f"{key} has unresolved {relation}: {target}")
    if relation == "depends_on":
        check(row[0] == "tasks", f"{target} is not a task")
    elif relation == "reads":
        check(row[0] == "sources", f"{target} is not a source")
    else:
        check(row[0] != "tasks", f"use depends_on for task {target}")
    check(key != target, f"self reference: {key}")
    db.execute("INSERT OR IGNORE INTO edges VALUES(?,?,?)", (key, target, relation))


def load(db, batch):
    """Insert immutable objects first, then resolve links (including forward references)."""
    if isinstance(batch, list):
        batch = {"sources": batch}
    check(isinstance(batch, dict) and set(batch) <= set(KINDS), "unknown key in load batch")
    added = {kind: [] for kind in KINDS}
    for kind in KINDS:
        for item in sequence(batch, kind):
            validate(kind, item)
            key, body = item["id"], canonical(item)
            old = db.execute("SELECT kind,body FROM cards WHERE id=?", (key,)).fetchone()
            if old:
                check(tuple(old) == (kind, body), f"{key} already exists; use a new ID")
                continue
            fingerprint = item.get("sha256", "").lower() if kind == "sources" else ""
            if fingerprint:
                match = db.execute("SELECT id FROM cards WHERE source_digest=?", (fingerprint,)).fetchone()
                if match:
                    raise ValueError(f"{key}: source contents already registered as {match[0]}")
            db.execute("INSERT INTO cards VALUES(?,?,?,?,?)",
                       (key, kind, body, item.get("supersedes"), fingerprint or None))
            if kind == "tasks":
                db.execute("INSERT INTO jobs (id) VALUES(?)", (key,))
            added[kind].append(key)
    for kind, keys in added.items():
        for key in keys:
            item = card(db, key)
            for ref in strings(item, "refs"):
                link(db, key, ref, "refs")
            if "supersedes" in item:
                prev = item["supersedes"]
                link(db, key, prev, "supersedes")
                check(db.execute("SELECT kind FROM cards WHERE id=?", (prev,)).fetchone()[0] == kind,
                      "revision must match its predecessor's type")
            if kind != "tasks":
                continue
            for dep in strings(item, "depends_on"):
                link(db, key, dep, "depends_on")
            for part in sequence(item, "reads"):
                reserve_reading(db, item, part)
    # Cross-links between designs can be cyclic. Only prerequisites and revisions must be acyclic.
    for relation in ("depends_on", "supersedes"):
        graph = TopologicalSorter()
        for src, dst in db.execute("SELECT src,dst FROM edges WHERE rel=?", (relation,)):
            graph.add(src, dst)
        try:
            graph.prepare()
        except CycleError as exc:
            raise ValueError(f"cycle in {relation}: {exc.args[1]}") from exc
    return added


def status(db):
    states = {r[0]: r[1] for r in db.execute("SELECT stage,count(*) FROM queue GROUP BY stage")}
    totals = {r[0]: r[1] for r in db.execute("SELECT kind,count(*) FROM cards GROUP BY kind")}
    ready = db.execute("SELECT id FROM queue WHERE stage='ready' ORDER BY "
                       "coalesce(json_extract(body,'$.priority'),50) DESC,id LIMIT 20")
    issues = db.execute("SELECT id,stage,attempts,worker,deadline,reason FROM queue "
                        "WHERE stage IN ('blocked','running') ORDER BY id")
    return {"counts": {k: totals.get(k, 0) for k in KINDS}, "states": states,
            "ready": [r[0] for r in ready], "attention": [dict(r) for r in issues]}


def impact(db, key):
    card(db, key)
    rows = db.execute("""
        WITH RECURSIVE affected(id) AS (
            VALUES(?) UNION SELECT e.src FROM affected a JOIN edges e ON e.dst=a.id
        ) SELECT id,kind FROM affected JOIN cards USING(id) WHERE id!=? ORDER BY id""", (key, key))
    return {"id": key, "referenced_by": [dict(r) for r in rows]}


def progress(db, key):
    source = db.execute("SELECT source_digest FROM cards WHERE id=? AND kind='sources'", (key,)).fetchone()
    check(source, f"unknown source: {key}")
    windows = []
    for row in db.execute("""SELECT r.job,r.version,r.locator,q.stage,q.receipt FROM readings r
                             JOIN queue q ON q.id=r.job WHERE r.source=? ORDER BY r.version,r.locator""", (key,)):
        receipt = json.loads(row["receipt"]) if row["receipt"] else {}
        coverage = receipt.get("notes", {}).get("coverage")
        if isinstance(coverage, list) and all(isinstance(c, dict) and "source" in c and
                                              isinstance(c.get("locator"), str) for c in coverage):
            coverage = [c for c in coverage if c["source"] == key and normalize(c["locator"]) == row["locator"]]
        windows.append({"task": row["job"], "read_version": row["version"], "locator": row["locator"],
                        "stage": row["stage"], "coverage": coverage})
    return {"source": key, "sha256": source[0], "windows": windows}


def search(db, query, limit):
    rows = db.execute("""
        SELECT c.id,c.kind,c.body,q.stage,newer.id AS replaced_by FROM cards c
        LEFT JOIN queue q USING(id) LEFT JOIN cards newer ON newer.supersedes=c.id
        WHERE instr(lower(c.body),lower(?)) ORDER BY newer.id IS NOT NULL,c.id LIMIT ?""", (query, limit))
    return [{"id": r["id"], "kind": r["kind"], "title": json.loads(r["body"])["title"],
             "stage": r["stage"], "replaced_by": r["replaced_by"]} for r in rows]


def context(db, key):
    task = card(db, key)
    state = job(db, key)
    refs = list(dict.fromkeys(task.get("refs", []) + [r["source"] for r in task.get("reads", [])]))
    history = []
    for dep in task.get("depends_on", []):
        previous = job(db, dep)
        history.append({"id": dep, "stage": previous["stage"]})
        if previous["receipt"]:
            receipt = json.loads(previous["receipt"])
            history[-1]["summary"] = receipt["summary"]
            for kind in ("knowledge", "designs", "sources"):
                refs.extend(receipt["outputs"][kind])
    refs = list(dict.fromkeys(refs))
    tags = set(task.get("tags", []))
    successors = {}
    for ref in refs:
        tags.update(card(db, ref).get("tags", []))
        newer = db.execute("SELECT id FROM cards WHERE supersedes=?", (ref,)).fetchone()
        if newer:
            successors[ref] = newer[0]
    related = []
    if tags:
        for row in db.execute("SELECT id,body FROM cards c WHERE kind IN ('designs','knowledge') "
                              "AND NOT EXISTS(SELECT 1 FROM cards n WHERE n.supersedes=c.id)"):
            if row["id"] not in refs:
                value = json.loads(row["body"])
                rank = len(tags.intersection(value.get("tags", [])))
                if rank:
                    related.append((-rank, row["id"], value["summary"][:240]))
    recent = db.execute("SELECT receipt FROM events JOIN jobs ON jobs.id=events.job "
                        "WHERE action='finish' ORDER BY events.rowid DESC LIMIT 3")
    return {"project": "Minecraft Java 1.21.1 / NeoForge 21.1.269，一人一狗探索中国古墓。"
                       "地上约20世纪末，追求未知、恐怖与自由探索。菠萝模型冻结。"
                       "读原件时同步分类、创作、比较旧设计、明确MC交互与下一步。",
            "read_first": ["AGENTS.md", "README.md", "minecraft/HANDOFF.md", "minecraft/README.md",
                           *["minecraft/design/studio-v1/" + name + ".md"
                             for name in ("README", "CONTEXT", "ROLES", "SPEC")]],
            "task": task, "stage": state["stage"], "reason": state["reason"],
            "dependencies": history, "cards": [card(db, ref) for ref in refs[:20]],
            "additional_ids": refs[20:], "superseded_inputs": successors,
            "related": [{"id": r[1], "summary": r[2]} for r in sorted(related)[:6]],
            "recent": [{"id": r["id"], "summary": r["summary"][:240]}
                       for r in (json.loads(row[0]) for row in recent)]}


def relinquish(db, row, reason, action, force=False):
    exhausted = row["attempts"] >= json.loads(row["body"]).get("max_attempts", 3)
    state = "blocked" if force or exhausted else "ready"
    db.execute("UPDATE jobs SET state=?,reason=?,worker=NULL,lease=NULL,deadline=NULL WHERE id=?",
               (state, reason, row["id"]))
    event(db, row["id"], action, row["worker"], reason)
    return {"id": row["id"], "stage": state, "reason": reason}


def claim(db, args, now):
    required(vars(args), "worker")
    row = db.execute("""
        SELECT * FROM queue WHERE stage='ready'
        AND (:id IS NULL OR id=:id) AND (:lane IS NULL OR json_extract(body,'$.lane')=:lane)
        ORDER BY coalesce(json_extract(body,'$.priority'),50) DESC,id LIMIT 1""",
        {"id": args.id, "lane": args.lane}).fetchone()
    if not row:
        if args.id:
            raise ValueError(f"{args.id}: task is {job(db, args.id)['stage']} or lane does not match")
        return {"task": None, "reason": "no matching ready task"}
    key, token = row["id"], secrets.token_hex(16)
    deadline = now + natural(args.ttl)
    db.execute("UPDATE jobs SET state='running',attempts=attempts+1,worker=?,lease=?,deadline=? WHERE id=?",
               (args.worker, token, deadline, key))
    event(db, key, "claim", args.worker)
    return {"lease": token, "deadline": deadline, "worker": args.worker,
            "task": json.loads(row["body"]), "context": context(db, key)}


def finish(db, row, result, now):
    required(result, "summary")
    key = row["id"]
    check("tasks" not in result, "use gaps for follow-up tasks")
    batch = {kind: sequence(result, kind) for kind in KINDS[:-1]}
    batch["tasks"] = sequence(result, "gaps")
    added = load(db, batch)
    outputs = {kind: [item["id"] for item in values] for kind, values in batch.items()}
    check(key not in outputs["tasks"], "task cannot generate itself")
    target = json.loads(row["body"]).get("target_design")
    if target:
        check(target in outputs["designs"], f"missing design output: {target}")
    receipt = {"id": key, "worker": row["worker"], "finished": now, "summary": result["summary"],
               "result_sha256": digest(result), "outputs": outputs, "added": added}
    # Keep result annotations (e.g. decisions, interrupted ranges), without duplicating the cards.
    receipt["notes"] = {k: v for k, v in result.items() if k not in (*KINDS, "summary", "gaps")}
    db.execute("UPDATE jobs SET state='done',receipt=?,worker=NULL,lease=NULL,deadline=NULL,reason=NULL "
               "WHERE id=?", (canonical(receipt), key))
    event(db, key, "finish", row["worker"], receipt["result_sha256"])
    return receipt


def transition(db, args, now):
    row = job(db, args.id)
    if args.action == "archive":
        check(row["state"] in ("done", "archived"), "archive requires completed work")
        if row["state"] == "done":
            db.execute("UPDATE jobs SET state='archived' WHERE id=?", (args.id,))
            event(db, args.id, "archive")
        return {"id": args.id, "stage": "archived"}
    if args.action == "retry":
        required(vars(args), "reason")
        check(row["state"] == "blocked", "retry requires blocked work")
        db.execute("UPDATE jobs SET state='ready',attempts=0,reason=? WHERE id=?", (args.reason, args.id))
        event(db, args.id, "retry", note=args.reason)
        return {"id": args.id, "stage": "ready"}
    if args.action == "finish":
        result = args.data
        if row["receipt"]:
            receipt = json.loads(row["receipt"])
            check(receipt["worker"] == args.worker and receipt["result_sha256"] == digest(result),
                  "conflicting replay: task already finished")
            return receipt
    check(row["state"] == "running" and row["worker"] == args.worker and
          row["lease"] == args.lease and row["deadline"] > now, "invalid or expired lease")
    if args.action == "finish":
        return finish(db, row, result, now)
    if args.action == "renew":
        deadline = now + natural(args.ttl)
        db.execute("UPDATE jobs SET deadline=? WHERE id=?", (deadline, args.id))
        event(db, args.id, "renew", args.worker)
        return {"id": args.id, "deadline": deadline}
    required(vars(args), "reason")
    return relinquish(db, row, args.reason, "release", args.block)


def scan_gaps(db, enqueue):
    """Find missing explicit design targets. No natural-language inference here."""
    needed = {}
    for row in db.execute("SELECT body FROM cards c WHERE kind='designs' AND "
                          "NOT EXISTS(SELECT 1 FROM cards n WHERE n.supersedes=c.id) ORDER BY id"):
        owner = json.loads(row[0])
        for need in owner.get("needs", []):
            target = need["id"]
            if db.execute("SELECT 1 FROM cards WHERE id=? AND kind='designs'", (target,)).fetchone():
                continue
            task = needed.setdefault(target, {"id": "gap-" + target, "target_design": target,
                                             "lane": need["lane"], "title": need["title"], "refs": []})
            if owner["id"] not in task["refs"]:
                task["refs"].append(owner["id"])
    missing = list(needed.values())
    assigned = {row[0] for row in db.execute("SELECT json_extract(body,'$.target_design') FROM cards "
                                            "WHERE kind='tasks'")}
    fresh = [t for t in missing if t["target_design"] not in assigned]
    return {"missing": missing, "enqueued": load(db, {"tasks": fresh})["tasks"] if enqueue else []}


def snapshot(db, path):
    record = {"schema": SCHEMA, "cards": {kind: [] for kind in KINDS}, "jobs": [], "events": []}
    for row in db.execute("SELECT kind,body FROM cards ORDER BY id"):
        record["cards"][row["kind"]].append(json.loads(row["body"]))
    for row in db.execute("SELECT id,state,attempts,reason,receipt FROM jobs ORDER BY id"):
        data = dict(row)
        if data["receipt"]:
            data["receipt"] = json.loads(data["receipt"])
        # Never publish the token or silently reissue a live assignment on another machine.
        if data["state"] == "running":
            data.update(state="blocked", reason="interrupted by snapshot; confirm original worker stopped")
        record["jobs"].append(data)
    record["events"] = [dict(row) for row in db.execute("SELECT * FROM events ORDER BY rowid")]
    record["sha256"] = digest(record)
    check(not path.exists() or not path.samefile(db.execute("PRAGMA database_list").fetchone()[2]),
          "cannot overwrite database")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as tmp:
        json.dump(record, tmp, ensure_ascii=False, sort_keys=True, indent=2)
        tmp.write("\n")
    try:
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    return {"sha256": record["sha256"], "jobs": len(record["jobs"])}


def restore(db, path):
    check(not db.execute("SELECT 1 FROM cards").fetchone(), "restore requires an empty database")
    data = read_json(path)
    check(isinstance(data, dict) and data.get("schema") == SCHEMA, "unknown snapshot schema")
    check(data.pop("sha256", None) == digest(data), "snapshot digest mismatch")
    remaining = set(load(db, data["cards"])["tasks"])
    for row in data["jobs"]:
        key, receipt, state = row["id"], row["receipt"], row["state"]
        check(key in remaining and state != "running", "invalid job in snapshot")
        remaining.remove(key)
        natural(row["attempts"], 0)
        check((state in ("done", "archived")) == (receipt is not None), "invalid receipt state")
        if receipt is not None:
            required(receipt, "id", "summary", "worker", "result_sha256")
            check(receipt["id"] == key, "wrong task receipt")
            for kind in KINDS:
                outputs = receipt["outputs"][kind]
                check(set(receipt["added"][kind]) <= set(outputs), "invalid additions in receipt")
                for ref in outputs:
                    match = db.execute("SELECT kind FROM cards WHERE id=?", (ref,)).fetchone()
                    check(match and match[0] == kind, f"invalid receipt output: {ref}")
        db.execute("UPDATE jobs SET state=?,attempts=?,reason=?,receipt=? WHERE id=?",
                   (state, row["attempts"], row["reason"], canonical(receipt) if receipt else None, key))
    check(not remaining, "missing jobs in snapshot")
    check(not db.execute("""
        SELECT 1 FROM edges e JOIN jobs j ON j.id=e.src JOIN jobs dep ON dep.id=e.dst
        WHERE e.rel='depends_on' AND j.receipt IS NOT NULL AND dep.receipt IS NULL
        LIMIT 1""").fetchone(), "finished task has unfinished prerequisites")
    for row in data["events"]:
        db.execute("INSERT INTO events VALUES(:at,:job,:action,:worker,:note)", row)
    return status(db)


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--db", type=Path, default=DEFAULT_DB)
    subs = cli.add_subparsers(dest="action", required=True)
    for name in ("status", "init"):
        subs.add_parser(name)
    for name in ("load", "restore", "snapshot"):
        subs.add_parser(name).add_argument("path", type=Path)
    lookup = subs.add_parser("search")
    lookup.add_argument("query")
    lookup.add_argument("--limit", type=int, default=20)
    subs.add_parser("scan-gaps").add_argument("--enqueue", action="store_true")
    for name in ("claim", "context", "show", "progress", "impact", "finish", "renew", "release", "retry", "archive"):
        p = subs.add_parser(name)
        if name == "claim":
            p.add_argument("--id")
            p.add_argument("--lane")
        else:
            p.add_argument("id")
        if name in ("claim", "renew"):
            p.add_argument("--ttl", type=int, default=1800)
        if name in ("finish", "renew", "release", "claim"):
            p.add_argument("--worker", required=True)
        if name in ("finish", "renew", "release"):
            p.add_argument("--lease", required=True)
        if name in ("retry", "release"):
            p.add_argument("--reason", required=True)
        if name == "release":
            p.add_argument("--block", action="store_true")
        if name == "finish":
            p.add_argument("--result", required=True)
    return cli


def execute(db, args):
    now = int(time.time())
    for row in db.execute("SELECT * FROM queue WHERE state='running' AND deadline<=?", (now,)).fetchall():
        relinquish(db, row, "lease expired", "expire")
    if args.action in ("init", "status"):
        return status(db)
    if args.action == "load":
        return {"added": load(db, args.data)}
    if args.action == "claim":
        return claim(db, args, now)
    if args.action == "search":
        return search(db, args.query, natural(args.limit))
    if args.action == "context":
        return context(db, args.id)
    if args.action == "progress":
        return progress(db, args.id)
    if args.action == "show":
        obj = {"card": card(db, args.id)}
        row = db.execute("SELECT stage,reason,worker,attempts,deadline,receipt FROM queue WHERE id=?",
                         (args.id,)).fetchone()
        if row:
            obj["job"] = dict(row)
            obj["job"]["receipt"] = json.loads(row["receipt"]) if row["receipt"] else None
            obj["events"] = [dict(r) for r in db.execute("SELECT * FROM events WHERE job=? ORDER BY rowid",
                                                        (args.id,))]
        return obj
    if args.action == "impact":
        return impact(db, args.id)
    if args.action == "scan-gaps":
        return scan_gaps(db, args.enqueue)
    if args.action == "snapshot":
        return snapshot(db, args.path)
    if args.action == "restore":
        return restore(db, args.path)
    return transition(db, args, now)


def run(argv=None):
    args = parser().parse_args(argv)
    # Never hold the writer lock while waiting for a result or a pipe.
    if args.action in ("load", "finish"):
        args.data = read_json(args.result if args.action == "finish" else str(args.path))
    if args.action in ("load", "init", "restore"):
        args.db.parent.mkdir(parents=True, exist_ok=True)
    else:
        check(args.db.is_file(), "no studio database; initialize or restore first")
    db = sqlite3.connect(args.db, timeout=15)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA foreign_keys=ON")
        if args.action in ("load", "init", "restore"):
            db.executescript(DDL)
        with db:
            # Serialize the check and update, including receipt replay and lease expiry.
            db.execute("BEGIN IMMEDIATE")
            return execute(db, args)
    finally:
        db.close()


if __name__ == "__main__":
    try:
        print(json.dumps(run(), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error) as exc:
        print(canonical({"error": str(exc)}), file=sys.stderr)
        sys.exit(1)
