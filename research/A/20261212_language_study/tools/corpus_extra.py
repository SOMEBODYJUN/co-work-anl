"""Country-specific terms are supplied by readers. Compute only retrieval candidates."""
from collections import Counter, defaultdict
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
import re
import time
import unicodedata

import corpus

WINDOW = 5
CHUNK = 256
OVERLAP = 32
FEATURES = 2**21
BLOCKS = ("author_block", "title_block", "text_block")
SORTED = "sorted_title"
METHODS = BLOCKS + (SORTED,)
CONFIG = dict(window=WINDOW, chunk=CHUNK, overlap=OVERLAP, features=FEATURES,
              max_key=corpus.MAX_KEY, version=1)


def frame(db):
    import pandas as pd
    rows = []
    for sid, title, body, group in db.execute(
            "SELECT source_id,title,text,grp FROM docs WHERE kind='article' ORDER BY rowid"):
        title = "".join(c for c in unicodedata.normalize("NFKC", title).casefold() if c.isalnum())
        body = re.sub(r"\s+", "", body)
        rows.append((sid, group, title if len(title) >= 4 else None,
                     hashlib.sha256(body.encode()).hexdigest() if len(body) >= 20 else None))
    data = pd.DataFrame(rows, columns=["id", *BLOCKS]).set_index("id")
    data.loc[data.groupby("author_block")["author_block"].transform("size") > corpus.MAX_KEY,
             "author_block"] = None
    return data


def index(data, new=None, existing=None):
    """Dedup or add a batch. In the delta path never submit old-vs-old to RL."""
    from recordlinkage.index import Block, SortedNeighbourhood
    keys = sorted(data.title_block.dropna().unique())
    ranks = {value: i for i, value in enumerate(keys)}
    algorithms = {col: Block(col) for col in BLOCKS}
    algorithms[SORTED] = SortedNeighbourhood("title_block", window=WINDOW, sorting_key_values=keys)
    result = {}
    if existing is not None:
        mask = data.index.isin(new)
        arrived = data.loc[mask]
        old = data.loc[~mask]
        title = data.title_block.to_dict()
        allowed = set(data.author_block.dropna().index)
    for channel, algorithm in algorithms.items():
        if existing is None:
            pairs = set()
            batches = [(data,)]
        else:
            pairs = existing[channel].copy()
            # New distinct keys can displace old neighbours. New authors can hit the cap.
            if channel == SORTED:
                pairs = {(a, b) for a, b in pairs
                         if abs(ranks[title[a]] - ranks[title[b]]) <= WINDOW // 2}
            if channel == "author_block":
                pairs = {(a, b) for a, b in pairs if a in allowed and b in allowed}
            batches = [(arrived, old), (arrived,)]
        for frames in batches:
            if all(len(f) for f in frames):
                pairs.update(tuple(sorted(p)) for p in algorithm.index(*frames))
        result[channel] = pairs
    return result


def counts(edges):
    union = set().union(*edges.values())
    block = set().union(*(edges[ch] for ch in BLOCKS))
    degree = Counter(x for pair in union for x in pair)
    return {**{ch: len(p) for ch, p in edges.items()}, "blocking": len(block),
            "sorted_only": len(union - block), "blocking_only": len(union - edges[SORTED]),
            "in_both": len(block & edges[SORTED]), "union": len(union),
            "sources_with_candidates": len(degree), "max_candidates": max(degree.values(), default=0)}


def signature(db):
    # Both FTS and sparse shards use local rowids, so verify source order as well as content.
    h = hashlib.sha256()
    for rid, sid, sha in db.execute("SELECT rowid,source_id,sha FROM docs ORDER BY rowid"):
        h.update(f"{rid}|{sid}|{sha}\n".encode())
    return h.hexdigest()


def directory(path):
    return Path(str(path) + ".extra")


def vectorizer():
    from sklearn.feature_extraction.text import HashingVectorizer
    import numpy as np
    return HashingVectorizer(analyzer="char", ngram_range=(2, 3), n_features=FEATURES,
                             lowercase=False, alternate_sign=False, norm="l2", dtype=np.float32)


def shard(db, dest, start_rowid=0):
    """Write one independent sparse matrix for these new sources only."""
    from scipy.sparse import save_npz
    chunks, spans = [], []
    for rid, title, body in db.execute(
            "SELECT rowid,title,text FROM docs WHERE rowid>? ORDER BY rowid", (start_rowid,)):
        for field, raw in (("title", title), ("text", body)):
            for start in range(0, len(raw), CHUNK - OVERLAP):
                piece = raw[start:start + CHUNK]
                if len(piece) >= 2:
                    spans.append((rid, field, start))
                    chunks.append(piece)
                if start + CHUNK >= len(raw):
                    break
    if not spans:
        return {"chunks": 0}
    matrix = vectorizer().transform(chunks)
    path = dest / f"{start_rowid}.npz"
    if path.exists():
        raise FileExistsError(path)
    save_npz(path, matrix, compressed=False)
    path.with_suffix(".json").write_text(json.dumps(spans, separators=(",", ":")))
    return {"file": path.name, "chunks": len(spans), "nnz": matrix.nnz, "matrix_bytes": path.stat().st_size}


def publish(db, dest, edges, shards):
    info = {"config": CONFIG, "signature": signature(db), "shards": shards,
            "counts": counts(edges)}
    (dest / "pairs.json").write_text(json.dumps({k: sorted(v) for k, v in edges.items()}))
    (dest / "manifest.json").write_text(json.dumps(info))
    return info


def enrich(db, path):
    dest = directory(path)
    dest.mkdir(mode=0o700)
    t = time.perf_counter()
    data = frame(db)
    edges = index(data)
    t1 = time.perf_counter()
    parts = [shard(db, dest)]
    result = publish(db, dest, edges, parts)
    result.update(structure_seconds=t1-t, sparse_seconds=time.perf_counter()-t1,
                  articles=len(data), all_possible_pairs=len(data)*(len(data)-1)//2,
                  extra_bytes=sum(p.stat().st_size for p in dest.iterdir()))
    return result


def manifest(db, path):
    dest = directory(path)
    info = json.loads((dest / "manifest.json").read_text())
    if signature(db) != info["signature"] or info["config"] != CONFIG:
        raise ValueError("cache signature or configuration mismatch")
    return dest, info


def candidates(db, path, seed, method):
    root = corpus.root_of(db, seed)
    dest, info = manifest(db, path)
    edges = json.loads((dest / "pairs.json").read_text())
    channels = {"blocking": BLOCKS, "sorted": (SORTED,), "union": METHODS}[method]
    by_article = defaultdict(list)
    for name in channels:
        for a, b in edges[name]:
            if root in (a, b):
                by_article[b if root == a else a].append(name)
    hits = []
    for sid, via in by_article.items():
        r = db.execute(f"SELECT {corpus.PUBLIC} FROM docs WHERE source_id=?", (sid,)).fetchone()
        hits.append({**corpus.public(r), "channels": via, "evidence": []})
    hits.sort(key=lambda r: (-len(r["channels"]), "author_block" not in r["channels"], r["source_id"]))
    return hits, {"seed_thread": root, "method": method, "author_key": corpus.group_status(db, root)[1],
                  "basis": "Article keys only. No identity inference or quoted text span.",
                  "config": info["config"]}


def near(db, path, terms, scope, kind):
    """Cosine retrieval with at least one verified raw adjacent character pair."""
    from scipy.sparse import load_npz
    dest, info = manifest(db, path)
    q = " ".join(terms)
    if not any(len(t) >= 2 for t in terms):
        raise ValueError("near needs at least one term with two characters, use literal for single characters")
    vec = vectorizer().transform([q])
    rows = {r["rowid"]: r for r in db.execute(f"SELECT rowid,{corpus.PUBLIC},text FROM docs")}
    hits = {}
    rejected = 0
    for part in info["shards"]:
        if not part.get("chunks"):
            continue
        p = dest / part["file"]
        spans = json.loads(p.with_suffix(".json").read_text())
        scores = (load_npz(p) @ vec.T).toarray().ravel()
        if len(spans) != len(scores):
            raise ValueError("inconsistent chunk index")
        for i in (-scores).argsort(kind="stable"):
            score = float(scores[i])
            if score <= 0:
                break
            rid, field, start = spans[i]
            row = rows[rid]
            if scope not in ("both", field) or kind not in ("both", row["kind"]):
                continue
            if rid in hits and hits[rid]["cosine"] >= score:
                continue
            raw = row[field][start:start + CHUNK]
            match = max((SequenceMatcher(None, raw, t, autojunk=False).find_longest_match()
                         for t in terms), key=lambda m: m.size)
            if match.size < 2:
                rejected += 1
                continue
            anchor = corpus.span(field, row[field], start + match.a, match.size)
            hits[rid] = {**corpus.public(row), "channels": ["near"], "cosine": score,
                         "chunk": [start, start+len(raw)], "evidence": [anchor]}
    return sorted(hits.values(), key=lambda r: (-r["cosine"], r["source_id"])), {
        "engine": "char_2_3_hash_cosine", "config": info["config"], "scope": scope, "kind": kind,
        "scored_query": q, "operator": "similarity", "rejected_unverified_chunks": rejected}
