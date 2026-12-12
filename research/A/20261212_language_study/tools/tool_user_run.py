"""Independent user of corpus.py. Run in an isolated process, with a fresh workspace."""
import argparse
import contextlib
import datetime
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import sys
import time

import corpus
import corpus_extra as extra

STUDY = Path(__file__).resolve().parents[1]
OUT, LOG = (STUDY / d / "tool_user" for d in ("outputs", "logs"))
CHANNELS = ("literal", "near", "blocking", "sorted", "union")


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text())


def dump(p, data):
    with p.open("x") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def split(full):
    dev = {r["source_id"] for r in load(STUDY / "protocol/materials.json")["materials"]
           if r["phase"] == "dev1"}
    return {k for (k,) in full.execute("SELECT source_id FROM docs WHERE kind='article'")
            if k not in dev and int(hashlib.sha256(k.encode()).hexdigest(), 16) % 3 == 0}


def build_batch(path, full, add):
    held = split(full)
    t = time.perf_counter()
    start = now()
    if not add:
        path.touch(mode=0o600, exist_ok=False)
    db = sqlite3.connect(path)
    if add:
        dest, info = extra.manifest(db, path)
        base = load(dest / "pairs.json")
        edges = {k: set(map(tuple, v)) for k, v in base.items()}
        last = db.execute("SELECT max(rowid) FROM docs").fetchone()[0]
        old = {k: digest(dest / k) for k in ("0.npz", "0.json")}
    else:
        corpus.initialize(db)
    with db:
        corpus.append(db, (r for r in full.execute("SELECT * FROM docs ORDER BY rowid")
                           if (r["thread_id"] in held) == add))
        db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
    if add:
        pairs = extra.index(extra.frame(db), new=held, existing=edges)
        shards = info["shards"] + [extra.shard(db, dest, last)]
        added = extra.publish(db, dest, pairs, shards)
        elapsed = time.perf_counter() - t
        assert all(digest(dest / k) == h for k, h in old.items())
        reference = load(extra.directory(path.parent / "all.sqlite") / "pairs.json")
        assert all(pairs[k] == set(map(tuple, v)) for k, v in reference.items())
        assert corpus.inventory(db) == corpus.inventory(full)
        added.update(unchanged_shards=old, equal_full_edges=True,
                     withdrawn={k: len(edges[k] - pairs[k]) for k in pairs},
                     inserted={k: len(pairs[k] - edges[k]) for k in pairs})
    else:
        added = extra.enrich(db, path)
        elapsed = time.perf_counter() - t
    hidden = corpus.masked_threads(full, "future")
    local = corpus.masked_threads(db, "future")
    available = {k for (k,) in db.execute("SELECT source_id FROM docs WHERE kind='article'")}
    info = dict(started=start, completed=now(), elapsed_index_seconds=elapsed, counts=corpus.inventory(db),
                incoming_threads=len(held), hidden_full=len(hidden),
                hidden_full_in_batch=len(hidden & available),
                hidden_local_in_batch=len(local & available),
                local_mask_gap=len((hidden - local) & available), index=added)
    dump(LOG / ("append.json" if add else "old.json"), info)
    print({k: v for k, v in info.items() if k != "index"})
    db.close()


def cli(path, args, hidden):
    # Always intersect available results with the precomputed full future mask.
    # Without it a temporarily absent source can break an author/repost chain.
    original = corpus.masked_threads
    def guard(db, mask):
        assert mask == "future"
        return hidden | original(db, mask)
    old = sys.argv
    corpus.masked_threads = guard
    try:
        sys.argv = ["corpus.py", "--db", str(path), *args, "--mask", "future"]
        with contextlib.redirect_stdout(io.StringIO()) as f:
            corpus.main()
        result = json.loads(f.getvalue())
        assert result["mask"] == "future"
        assert not any(r["thread_id"] in hidden for r in result.get("hits", []))
        assert result.get("thread_id") not in hidden
        return result
    finally:
        sys.argv = old
        corpus.masked_threads = original


def retrieve(w, full, phase, key, parent, terms):
    path = w / "batch.sqlite"
    hidden = corpus.masked_threads(full, "future")
    plan = load(OUT / "query_plan.json")
    q = next(r for r in plan["questions"] if r["key"] == key)
    if parent:
        assert parent.startswith((key + ".old.", key + ".plus."))
        queries = [(parent.split(".")[-1], terms)]
    else:
        queries = [(k, q["query_terms"].split()) for k in CHANNELS]
    log = dict(start_utc=now(), phase=phase, key=key, queries=[], threads=[])
    for ch, words in queries:
        query_id = ".".join((key, phase, ch))
        args = ["search", "--channel", ch, "--limit", "6", "--distinct-threads"]
        args += ["--origin", "follow-up", "--parent", parent] if parent else ["--origin", "reader"]
        args += words if ch in ("literal", "near") else ["--seed", q["seed"]]
        result = cli(path, args, hidden)
        if phase == "plus":
            other = cli(w / "all.sqlite", args, hidden)
            other.pop("seconds")
            assert {k: v for k, v in result.items() if k != "seconds"} == other
            result["equal_full_query"] = True
        # Exact match location retained. The raw thread is available locally on rerun.
        for h in result["hits"]:
            h.pop("title")
            for e in h["evidence"]:
                e.pop("context")
        result["query_id"] = query_id
        log["queries"].append(result)
        print(query_id, result["total_sources"], result["total_threads"],
              " ".join(r["source_id"] for r in result["hits"]))
    already_read = {p.stem for p in (w / "reads").glob("*.json")}
    (w / "reads").mkdir(exist_ok=True)
    ids = list(dict.fromkeys(h["thread_id"] for r in log["queries"] for h in r["hits"]))
    for sid in ids:
        cached = w / "reads" / (sid + ".json")
        if not cached.exists():
            response = cli(path, ["thread", sid], hidden)
            dump(cached, response)
        else:
            response = load(cached)
        docs = response["documents"]
        assert docs[0]["kind"] == "article"
        assert sid not in hidden
        log["threads"].append(dict(thread_id=sid, reused=sid in already_read,
              cli_seconds=0 if sid in already_read else response["seconds"],
              ids_and_sha={r["source_id"]: r["sha"] for r in docs},
              title_chars=len(docs[0]["title"]), body_chars=len(docs[0]["text"]),
              comments=len(docs)-1, comment_chars=sum(len(r["text"]) for r in docs[1:])))
    log.update(completed_utc=now(), unique_threads=len(ids), first_fetches=len(set(ids)-already_read))
    out = OUT / (key + "." + phase + ".json")
    dump(out, log)
    print(log["unique_threads"], "threads,", sum(r["body_chars"]+r["comment_chars"]
          for r in log["threads"] if not r["reused"]), "additional body + comment characters")
    with (LOG / "retrieval_locks.jsonl").open("a") as f:
        f.write(json.dumps(dict(file=out.name, sha256=digest(out), locked=now())) + "\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("workspace", type=Path)
    p.add_argument("phase", choices=["split", "append", "old", "plus", "follow1", "follow2"])
    p.add_argument("key", nargs="?")
    p.add_argument("--parent")
    p.add_argument("--terms", nargs="+")
    a = p.parse_args()
    w = a.workspace.resolve()
    assert digest(OUT / "query_plan.json") == (LOG / "query_plan.sha256").read_text().split()[0]
    with (LOG / "commands.jsonl").open("a") as f:
        f.write(json.dumps(dict(utc=now(), argv=["tool_user_run.py", "$W", *sys.argv[2:]]),
                           ensure_ascii=False) + "\n")
    full = corpus.open_cache(w / "all.sqlite")
    if a.phase in ("split", "append"):
        build_batch(w / "batch.sqlite", full, a.phase == "append")
    else:
        retrieve(w, full, a.phase, a.key, a.parent, a.terms)
    full.close()


if __name__ == "__main__":
    main()
