"""Compare evidence of advance notice with the English introductions actually reported."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARTICLE = ROOT / "data/sources/articles.jsonl"
COMMENTS = ROOT / "data/sources/comments.jsonl"


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="|"))


def json_lines(path):
    with path.open(encoding="utf-8") as handle:
        yield from map(json.loads, handle)


def save(path, data):
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)


def compare(gates):
    for group in ("all", "notice", "third_party", "unknown"):
        selected = [gate for gate in gates if group in ("all", gate["advance_intro"])]
        counts = Counter(gate["intro_actual"] for gate in selected)
        assert sum(counts.values()) == len(selected)
        yield {
            "advance_evidence": group,
            "gates": len(selected),
            "direct": counts["direct"],
            "context": counts["context"],
            "unknown": counts["unknown"],
            "explicit_no": counts["no"],
            "strict_lower": counts["direct"],
            "context_lower": counts["direct"] + counts["context"],
            "upper": len(selected) - counts["no"],
        }


def run(output):
    gates = rows(HERE / "gates.psv")
    by_id = {gate["id"]: gate for gate in gates}
    ids = {gate["source_id"] for gate in gates}
    assert len(by_id) == len(ids) == len(gates)
    assert all(gate["advance_intro"] in {"notice", "third_party", "unknown"} for gate in gates)
    assert all(gate["intro_actual"] in {"direct", "context", "no", "unknown"} for gate in gates)
    docs = {doc["source_id"]: doc for doc in json_lines(ARTICLE) if doc["source_id"] in ids}
    comments = Counter(comment["thread_id"] for comment in json_lines(COMMENTS))
    anchors = []
    roles = {}
    for anchor in rows(HERE / "anchors.psv"):
        doc = docs[by_id[anchor["id"]]["source_id"]]
        quote = anchor["quote"]
        assert doc["text"].count(quote) == 1, anchor
        start = doc["text"].index(quote)
        anchors.append(dict(**anchor, source_id=doc["source_id"], sha=doc["sha"],
                            start=start, end=start + len(quote)))
        roles.setdefault(anchor["id"], set()).add(anchor["role"])
    for gate in gates:
        present = roles[gate["id"]]
        assert "actual_other" in present
        assert ("advance_intro" in present) == (gate["advance_intro"] != "unknown")
        assert ("actual_intro" in present) == (gate["intro_actual"] == "direct")
        assert ("actual_intro_context" in present) == (gate["intro_actual"] == "context")
    output.mkdir()
    save(output / "gates.csv", gates)
    save(output / "anchors.csv", anchors)
    save(output / "comparison.csv", list(compare(gates)))
    save(output / "sources.csv", [
        dict(source_id=doc["source_id"], sha=doc["sha"], characters=len(doc["text"]),
             comments=comments[doc["thread_id"]])
        for doc in docs.values()
    ])
    paths = [ARTICLE, COMMENTS, HERE / "gates.psv", HERE / "anchors.psv", HERE / "run.py"]
    manifest = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths}
    (output / "inputs.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
