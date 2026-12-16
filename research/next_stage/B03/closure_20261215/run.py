"""Reproduce the joint evidence counts for the targeted gate panel."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARTICLES = ROOT / "data/sources/articles.jsonl"
COMMENTS = ROOT / "data/sources/comments.jsonl"
RANK = r"(?:排名|rk|rank|综测|绩点)[^\n。；，]{0,21}?(?:\d+\s*/\s*\d+|第[一二三四五六七八九十\d]+|(?:前|top)\s*\d+\s*%|\d+\s*%)"
CET = r"(?:大[一二三][上下]?(?:学期)?[^\n。；]{0,30}(?:六级|CET[\s-]*6)|(?:六级|CET[\s-]*6)[^\n。；]{0,30}大[一二三][上下]?)"
ACTION = r"(?:主要|独立|我|本人|负责|自己)[^\n。；，]{0,10}(?:实现|写|设计|负责|搭建|调试|训练|跑|复现|处理|推导|做了|分工|收集|开发|用了|构建)"
QUESTION = r"(?:老师|面试|评委|教授|考官)[^\n。；]{0,45}(?:追问|问了|提问|问到)"

LADDER = {
    "rank_and_cet": ("rank", "cet"),
    "rank_cet_and_receipt": ("rank", "cet", "receipt"),
    "own_work_action_and_target": ("work", "action", "target"),
    "rank_cet_and_assessed_own_action": ("rank", "cet", "work", "action", "target"),
    "plus_individual_gate_outcome": ("rank", "cet", "work", "action", "target", "individual_gate_outcome"),
    "plus_individual_gate_outcome_and_receipt": (
        "rank", "cet", "receipt", "work", "action", "target", "individual_gate_outcome"
    ),
}


def read_psv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="|"))


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        yield from map(json.loads, stream)


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def coverage(cases):
    populations = {scope: [row for row in cases if row["scope"] == scope]
                   for scope in sorted({row["scope"] for row in cases})}
    populations["all"] = cases
    for scope, rows in populations.items():
        for measure, fields in LADDER.items():
            certain = [row for row in rows if all(row[key] == "1" for key in fields)]
            possible = [row for row in rows if all(row[key] != "0" for key in fields)]
            yield {"scope": scope, "measure": measure, "gates": len(rows),
                   "sources": len({row["source"] for row in rows}),
                   "confirmed_gates": len(certain), "possible_gates": len(possible),
                   "confirmed_sources": len({row["source"] for row in certain}),
                   "possible_sources": len({row["source"] for row in possible}),
                   "confirmed_ids": ";".join(row["id"] for row in certain),
                   "possible_ids": ";".join(row["id"] for row in possible)}


def bottlenecks(cases):
    fields = LADDER["plus_individual_gate_outcome"]
    for row in cases:
        absent = [key for key in fields if row[key] == "0"]
        unresolved = [key for key in fields if row[key] == "?"]
        yield {"id": row["id"], "source": row["source"], "scope": row["scope"],
               "minimum_unresolved_fields": "" if absent else len(unresolved),
               "unresolved_fields": ";".join(unresolved), "absent_fields": ";".join(absent)}


def evidence(anchors, cases, docs):
    by_id = {row["id"]: row for row in cases}
    assert len(by_id) == len(cases)
    assert set(by_id) == {row["id"] for row in anchors}
    for anchor in anchors:
        doc = docs[by_id[anchor["id"]]["source"]]
        text = doc["text"]
        assert text.count(anchor["quote"]) == 1, anchor
        start = text.index(anchor["quote"])
        yield {**anchor, "source": doc["source_id"], "source_sha": doc["sha"],
               "start": start, "end": start + len(anchor["quote"])}


def run(out):
    cases = read_psv("cases.psv")
    assert len({(row["source"], row["gate"]) for row in cases}) == len(cases)
    assert all(row[key] in {"0", "1", "?"} for row in cases
               for key in LADDER["plus_individual_gate_outcome_and_receipt"])
    docs = {doc["source_id"]: doc for doc in read_jsonl(ARTICLES)}
    wanted = {row["source"] for row in cases}
    comment_counts = Counter(row["thread_id"] for row in read_jsonl(COMMENTS))
    searches = {"credential_first": (RANK, CET, ACTION, QUESTION),
                "behaviour_first": (r"(?:手搓|负责后端|自己负责|独立完成|从头推导)", QUESTION,
                                    r"(?:出分|不再考|才通过|大一考|大一下|成绩更新)", r"(?:六级|CET[\s-]*6)")}
    hits = [{"search": name, "source": source, "in_panel": int(source in wanted)}
            for name, patterns in searches.items() for source, doc in sorted(docs.items())
            if all(re.search(pattern, doc["text"], re.I) for pattern in patterns)]
    anchors = list(evidence(read_psv("anchors.psv"), cases, docs))
    out.mkdir(parents=True, exist_ok=False)
    write_csv(out / "matrix.csv", cases)
    write_csv(out / "evidence.csv", anchors)
    write_csv(out / "coverage.csv", list(coverage(cases)))
    write_csv(out / "bottlenecks.csv", list(bottlenecks(cases)))
    write_csv(out / "queries.csv", hits)
    write_csv(out / "sources.csv", [{"source": source, "body_chars": len(docs[source]["text"]),
                                     "comments": comment_counts[source]} for source in sorted(wanted)])
    paths = [ARTICLES, COMMENTS, HERE / "cases.psv", HERE / "anchors.psv", Path(__file__).resolve()]
    inputs = {"corpus_articles": len(docs), "searches": searches,
              "sha256": {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}}
    (out / "inputs.json").write_text(json.dumps(inputs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
