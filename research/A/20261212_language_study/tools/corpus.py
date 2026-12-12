#!/usr/bin/env python3
"""Query original documents only. Source offsets are Python slices, [start,end)."""
import argparse
import re
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import time
from functools import lru_cache

ROOT = Path(__file__).resolve().parents[4]
SOURCES = ROOT / "data" / "sources"
INPUTS = {
    "articles": "a7f7aa3dbdb5cea42fb825e6316002e785de5fc9739849f15092662e849346e5",
    "comments": "362c43f6805b85f2e98fa268c1cdd2ce06fdf695f2ec1e341bf054eb6158e3ae",
}
PUBLIC = "source_id,thread_id,kind,sha,year,title"
MAX_KEY = 20
VERSION = 1


def read_source(name):
    check = hashlib.sha256()
    with (SOURCES / (name + ".jsonl")).open("rb") as f:
        for line in f:
            check.update(line)
            row = json.loads(line)
            if isinstance(row["meta"], str):
                row["meta"] = json.loads(row["meta"])
            yield row
    if check.hexdigest() != INPUTS[name]:
        raise ValueError("frozen file checksum mismatch: " + name)


def documents():
    # Dataset-local keys only, not platform hashes. Never exported or used for comments.
    groups = {}
    for name in INPUTS:
        for row in read_source(name):
            meta = row.pop("meta")
            user = meta.get("author_key_hash")
            platform = meta.get("platform")
            group = groups.setdefault((platform, user), len(groups) + 1) if (
                row["kind"] == "article" and user and platform) else None
            yield {**row, "grp": group}


def initialize(db):
    db.executescript(f"""
        PRAGMA user_version={VERSION};
        CREATE TABLE docs(source_id TEXT UNIQUE NOT NULL, thread_id TEXT NOT NULL,
          kind TEXT NOT NULL, sha TEXT NOT NULL, year INTEGER, title TEXT, text TEXT, grp INTEGER);
        CREATE INDEX thread ON docs(thread_id);
        CREATE INDEX author ON docs(grp);
        CREATE VIRTUAL TABLE words USING fts5(title,text,content='docs',
          tokenize='trigram case_sensitive 1');
    """)


def append(db, rows):
    begin = db.execute("SELECT coalesce(max(rowid),0) FROM docs").fetchone()[0]
    db.executemany("INSERT INTO docs VALUES(:source_id,:thread_id,:kind,:sha,:year,:title,:text,:grp)", rows)
    db.execute("INSERT INTO words(rowid,title,text) SELECT rowid,title,text FROM docs WHERE rowid>?", (begin,))


def inventory(db):
    return {r[0]: dict(sources=r[1], text_chars=r[2], empty_texts=r[3], keys_present=r[4])
            for r in db.execute("""SELECT kind,count(*),sum(length(text)),sum(text=''),count(grp)
                                 FROM docs GROUP BY kind""")}


def build(path):
    # Never overwrite any file. Delete only our own incomplete cache on error.
    path.touch(exist_ok=False, mode=0o600)
    db = None
    try:
        db = sqlite3.connect(path)
        initialize(db)
        with db:
            append(db, documents())
            db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
        counts = inventory(db)
        if {k: v["sources"] for k, v in counts.items()} != {"article": 2234, "comment": 6254}:
            raise ValueError("unexpected source count")
        if db.execute("""SELECT count(*) FROM docs d WHERE NOT EXISTS
                (SELECT 1 FROM docs a WHERE a.source_id=d.thread_id AND a.kind='article')""").fetchone()[0]:
            raise ValueError("missing article")
        return dict(files=INPUTS, sqlite=sqlite3.sqlite_version, fts_integrity="ok",
                    counts=counts, cache_bytes=path.stat().st_size)
    except Exception:
        path.unlink(missing_ok=True)
        raise
    finally:
        if db:
            db.close()


def open_cache(path):
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    if db.execute("PRAGMA user_version").fetchone()[0] != VERSION:
        raise ValueError("incompatible cache, build a new one")
    return db


def root_of(db, source):
    row = db.execute("SELECT thread_id FROM docs WHERE source_id=?", (source,)).fetchone()
    if not row:
        raise ValueError("unknown source_id: " + source)
    return row[0]


@lru_cache(maxsize=2)
def _frozen_mask(mask, manifest_bytes):
    """Compute families in the frozen full source universe, never a partial cache."""
    phases = {"holdout", "dev2"} if mask == "future" else {"holdout"}
    hidden = {m["source_id"] for m in json.loads(manifest_bytes)["materials"]
              if m["phase"] in phases}
    buckets = {}
    # read_source also checks the original file SHA. A missing bridge in an
    # incremental batch must not break isolation of the family it belongs to.
    for row in read_source("articles"):
        source, text, meta = row["source_id"], row["text"], row["meta"]
        if meta.get("platform") and meta.get("author_key_hash"):
            group = ("author", meta["platform"], meta["author_key_hash"])
            buckets.setdefault(group, set()).add(source)
        if text.strip():
            key = ("text", hashlib.sha256(re.sub(r"\s+", "", text).encode()).digest())
            buckets.setdefault(key, set()).add(source)
    while True:
        n = len(hidden)
        for bucket in buckets.values():
            if hidden.intersection(bucket):
                hidden.update(bucket)
        if n == len(hidden):
            return frozenset(hidden)


def masked_threads(db, mask):
    """Stable across batch/arrival caches; db is kept for API compatibility."""
    if mask == "none":
        return set()
    if mask not in ("holdout", "future"):
        raise ValueError("unknown mask: " + str(mask))
    manifest = Path(__file__).resolve().parents[1] / "protocol/materials.json"
    return set(_frozen_mask(mask, manifest.read_bytes()))


def thread(db, source):
    root = root_of(db, source)
    rows = db.execute(f"SELECT {PUBLIC},text FROM docs WHERE thread_id=? ORDER BY rowid", (root,))
    return dict(thread_id=root, documents=[dict(r) for r in rows])


def span(field, text, pos, size):
    return dict(field=field, start=pos, end=pos+size, match=text[pos:pos+size],
                context=text[max(0, pos-32):pos+size+32])


def public(row):
    return {field: row[field] for field in PUBLIC.split(",")}


def literal(db, terms, scope, kind, any_term):
    fields = ["title", "text"] if scope == "both" else [scope]
    long = [t for t in terms if len(t) >= 3]
    # A disjunction with a short term must scan the whole corpus.
    fts = long and (not any_term or len(long) == len(terms))
    sql = f"SELECT {PUBLIC},text"
    params = []
    if fts:
        # Both title and text live in words. Disambiguate column names via a subquery.
        expr = (" OR " if any_term else " AND ").join('"' + t.replace('"', '""') + '"' for t in long)
        sql += """,rank FROM docs JOIN (
              SELECT rowid AS id,bm25(words,4.0,1.0) AS rank FROM words WHERE words MATCH ?
              ) ON docs.rowid=id WHERE 1"""
        params.append(expr)
    else:
        sql += ",0 AS rank FROM docs WHERE 1"
    if kind != "both":
        sql += " AND kind=?"
        params.append(kind)
    hits = []
    for r in db.execute(sql, params):
        spans = []
        for field in fields:
            for t in terms:
                pos = r[field].find(t)
                if pos >= 0:
                    spans.append(span(field, r[field], pos, len(t)))
        matches = {s["match"] for s in spans}
        if not matches or (not any_term and not matches.issuperset(terms)):
            continue
        hits.append({**public(r), "channels": ["literal"], "evidence": spans,
                     "matched_terms": len(matches), "bm25": r["rank"] if fts else None})
    hits.sort(key=lambda h: (-h["matched_terms"], h["bm25"] or 0,
                             -sum(s["field"] == "title" for s in h["evidence"]), h["source_id"]))
    return hits, {"engine": "fts5_trigram+verify" if fts else "scan", "scope": scope,
                  "kind": kind, "operator": "any" if any_term else "all"}


def group_status(db, root):
    group = db.execute("SELECT grp FROM docs WHERE source_id=?", (root,)).fetchone()[0]
    if group is None:
        return None, "missing_key"
    count = db.execute("SELECT count(*) FROM docs WHERE grp=?", (group,)).fetchone()[0]
    if count > MAX_KEY:
        return None, "high_frequency_suppressed"
    return group, "singleton" if count == 1 else "eligible"


def structural(db, seed):
    root = root_of(db, seed)
    group, status = group_status(db, root)
    rows = db.execute(f"SELECT {PUBLIC} FROM docs WHERE grp=? AND source_id<>? ORDER BY source_id",
                      (group, root))
    return [dict(**public(r), channels=["author_block"], evidence=[]) for r in rows], {
        "seed_thread": root, "author_key": status, "key_limit": MAX_KEY,
        "basis": "Article metadata only. No text span or identity inference."}


def query(db, args):
    hidden = masked_threads(db, args.mask)
    if args.seed:
        if root_of(db, args.seed) in hidden:
            raise ValueError("masked seed")
        if args.terms or args.kind != "both" or args.scope != "both" or args.any:
            raise ValueError("use --seed on its own for structural candidates")
        if args.channel in (None, "author"):
            hits, info = structural(db, args.seed)
        elif args.channel in ("blocking", "sorted", "union"):
            import corpus_extra
            hits, info = corpus_extra.candidates(db, args.db, args.seed, args.channel)
        else:
            raise ValueError("use author, blocking, sorted or union with --seed")
    else:
        if not args.terms or not all(args.terms):
            raise ValueError("supply nonempty literal terms or --seed SOURCE_ID")
        if args.channel in (None, "literal"):
            hits, info = literal(db, list(dict.fromkeys(args.terms)), args.scope, args.kind, args.any)
        elif args.channel == "near" and not args.any:
            import corpus_extra
            hits, info = corpus_extra.near(db, args.db, args.terms, args.scope, args.kind)
        else:
            raise ValueError("use literal or near with query terms, --any applies only to literal")
    hits = [hit for hit in hits if hit["thread_id"] not in hidden]
    total = len(hits)
    threads = len({h["thread_id"] for h in hits})
    if args.distinct_threads:
        selected = {}
        for h in hits:
            selected.setdefault(h["thread_id"], h)
        hits = list(selected.values())
    return {**info, "mask": args.mask, "terms": args.terms, "seed": args.seed, "origin": args.origin,
            "parent_query": args.parent, "total_sources": total, "total_threads": threads,
            "distinct_threads": args.distinct_threads, "limit": args.limit, "offset": args.offset,
            "hits": hits[args.offset:args.offset+args.limit]}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--db", type=Path, default=os.environ.get("A_SEARCH_DB"))
    actions = cli.add_subparsers(dest="command", required=True)
    actions.add_parser("build")
    actions.add_parser("enrich")
    show = actions.add_parser("thread")
    show.add_argument("source_id")
    search = actions.add_parser("search")
    for action in (search, show):
        action.add_argument("--mask", choices=("none", "holdout", "future"), default="holdout",
                            help="hide holdout families (default), or future=dev2+holdout, or none")
    search.add_argument("terms", nargs="*")
    search.add_argument("--seed")
    search.add_argument("--channel", choices=("literal", "near", "author", "blocking", "sorted", "union"))
    search.add_argument("--kind", choices=("article", "comment", "both"), default="both")
    search.add_argument("--scope", choices=("title", "text", "both"), default="both")
    search.add_argument("--any", action="store_true")
    search.add_argument("--distinct-threads", action="store_true")
    search.add_argument("--limit", type=int, default=10)
    search.add_argument("--offset", type=int, default=0)
    search.add_argument("--origin", help="reader, guided, follow-up, etc. Supplied by researcher.")
    search.add_argument("--parent", help="previous query ID for follow-up investigation")
    args = cli.parse_args()
    if not args.db:
        cli.error("set --db PATH or A_SEARCH_DB")
    start = time.perf_counter()
    try:
        if args.command == "build":
            result = build(args.db)
        else:
            db = open_cache(args.db)
            if args.command == "enrich":
                import corpus_extra
                result = corpus_extra.enrich(db, args.db)
            elif args.command == "thread":
                if root_of(db, args.source_id) in masked_threads(db, args.mask):
                    raise ValueError("masked thread")
                result = thread(db, args.source_id)
                result["mask"] = args.mask
            else:
                if args.limit < 0 or args.offset < 0:
                    cli.error("negative limit/offset")
                result = query(db, args)
            db.close()
    except (ValueError, OSError, sqlite3.Error, ImportError) as e:
        cli.error(str(e))
    result["seconds"] = round(time.perf_counter() - start, 6)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
