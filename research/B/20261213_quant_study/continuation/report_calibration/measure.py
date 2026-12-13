"""Verify source offsets and materialize evidence for the newly screened lists."""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path

import profile as scoring

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def read(path, separator=","):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=separator))


def load_sources(path):
    with path.open(encoding="utf-8") as stream:
        return {row["source_id"]: row for row in map(json.loads, stream)}


def locate(doc, quote):
    if not quote:
        return ("", "")
    start = doc["text"].find(quote)
    if start < 0:
        raise ValueError(f"{doc['source_id']} has no match for {quote!r}")
    return (start, start + len(quote))


def main(output):
    path = HERE / "fresh"
    locked = HERE / "locked/queue.csv"
    queue = {row["rank"]: row for row in read(locked)}
    corpus = ROOT / "data/sources"
    body = load_sources(corpus / "articles.jsonl")
    comments = load_sources(corpus / "comments.jsonl")
    for row in queue.values():
        if row["sha"] != body[row["source_id"]]["sha"]:
            raise ValueError(f"Corpus differs from locked source {row['source_id']}")
    dispositions = read(path / "dispositions.psv", "|")
    if Counter(row["rank"] for row in dispositions) != Counter(queue.keys()):
        raise ValueError("Every locked source needs exactly one disposition")
    measured_ranks = {row["rank"] for row in dispositions if row["decision"] == "fresh"}
    items = read(path / "items.psv", "|")
    overrides = {(r["rank"], r["target"]): r for r in read(path / "entry_overrides.psv", "|")}
    measurements = []
    for row in items:
        selected = queue[row["rank"]]
        doc = body[selected["source_id"]]
        if row["rank"] not in measured_ranks:
            raise ValueError(f"Row is outside the documented measurement scope: {row}")
        detail = row["detail"] if row["detail"] != "0" else ""
        evidence = locate(doc, row["evidence"])
        table = locate(doc, row["table_anchor"])
        section = locate(doc, detail)
        override = overrides.pop((row["rank"], row["target"]), {})
        entry_proof = locate(doc, override.get("anchor", ""))
        entry = override.get("entry", row["table_e"])
        started = row["body_a"] or row["table_a"]
        if started == "1" and entry == "?":
            entry = "1"
        if (entry, started) == ("0", "1") or set((entry, started)) - {"0", "1", "?"}:
            raise ValueError(f"Invalid standard-path status: {row}")
        if entry == "0":
            started = "0"
        measurements.append(dict(**row, source_id=selected["source_id"], sha=selected["sha"],
            family=selected["family"], prior=selected["prior"], expanded=int(bool(detail)),
            strict_e=entry, strict_a=started, table_start=table[0], table_end=table[1],
            entry_proof=override.get("anchor", ""), entry_start=entry_proof[0], entry_end=entry_proof[1],
            evidence_start=evidence[0], evidence_end=evidence[1], section_start=section[0], section_end=section[1]))
    if overrides or {row["rank"] for row in measurements} != measured_ranks:
        raise ValueError("Unconsumed source evidence")
    if len({(row["scope"], row["target"]) for row in measurements}) != len(measurements):
        raise ValueError("Repeated target in one scope")
    bypass = []
    for row in read(path / "bypass.psv", "|"):
        selected = queue[row["rank"]]
        doc = body[selected["source_id"]]
        a = locate(doc, row["anchor_1"])
        b = locate(doc, row["anchor_2"])
        bypass.append(dict(**row, source_id=selected["source_id"], sha=selected["sha"],
                           start_1=a[0], end_1=a[1], start_2=b[0], end_2=b[1]))
    formal = [row for row in measurements if row["use"] == "formal"]
    coverage = []
    groups = defaultdict(list)
    for row in formal:
        groups[row["scope"]].append(row)
    for scope, rows in sorted(groups.items()):
        coverage.append(dict(scope=scope, source_id=rows[0]["source_id"], prior=rows[0]["prior"], listed=len(rows),
            known_before=sum("?" not in (r["table_e"], r["table_a"]) for r in rows),
            known_after=sum("?" not in (r["strict_e"], r["strict_a"]) for r in rows),
            entry_low=sum(r["strict_e"] == "1" for r in rows),
            entry_high=sum(r["strict_e"] != "0" for r in rows),
            detailed=sum(r["expanded"] for r in rows)))
    comment_threads = {queue[rank]["source_id"] for rank in queue}
    thread_comments = [dict(source_id=d["source_id"], thread=d["thread_id"], sha=d["sha"]) for d in comments.values()
                       if d["thread_id"] in comment_threads]
    output.mkdir(parents=True)
    for name, table in (("matrix", measurements), ("formal", formal), ("coverage", coverage),
                        ("bypass", bypass), ("comment_ids", thread_comments)):
        scoring.source.write(output / f"{name}.csv", table)
    inputs = [*sorted(path.glob("*.psv")), locked, *(corpus / f"{name}.jsonl" for name in ("articles", "comments"))]
    (output / "run.json").write_text(json.dumps(dict(inputs={str(p.relative_to(ROOT)):
        sha256(p.read_bytes()).hexdigest() for p in inputs},
        candidate_sources=len(queue), flagged_paths=len(bypass), formal=len(formal),
        scopes=len(coverage), jointly_known_before=sum(r["known_before"] for r in coverage),
        jointly_known_after=sum(r["known_after"] for r in coverage)),
        indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    main(cli.parse_args().output)
