"""Look up current claims by evidence and render the preparation notes."""

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def read_rows(path):
    with path.open(encoding="utf-8") as stream:
        return list(map(json.loads, stream))


def current_claims(rows, key=None):
    versions = {(row["claim_id"], row["version"]) for row in rows}
    if len(versions) != len(rows):
        raise ValueError("duplicate claim version")
    for row in rows:
        parent = row["parent_version"]
        if parent and (row["claim_id"], parent) not in versions:
            raise ValueError(f"missing parent: {row['claim_id']}/{parent}")
    current = {row["claim_id"]: row for row in rows if row["status"] == "current"}
    if len(current) != len({row["claim_id"] for row in rows}) or len(current) != sum(
        row["status"] == "current" for row in rows
    ):
        raise ValueError("each claim requires one current version")
    if key is None:
        return list(current.values())
    matched = {row["claim_id"] for row in rows if key == row["claim_id"] or any(
        ref["source_id"] == key for ref in row["evidence"]
    )}
    return [row for claim_id, row in current.items() if claim_id in matched]


def check_evidence(rows):
    sources = {}
    for name in ("articles", "comments"):
        sources.update((source["source_id"], source) for source in read_rows(
            ROOT / "data/sources" / f"{name}.jsonl"
        ))
    for row in rows:
        for ref in row["evidence"]:
            source = sources[ref["source_id"]]
            quote = source[ref["field"]][ref["start"]:ref["end"]]
            if quote != ref["quote"] or source["sha"] != ref["sha"]:
                raise ValueError(f"source mismatch: {ref}")


def render(rows):
    lines = ["# 从原文判断怎样准备和核实机会", ""]
    for row in rows:
        judgment = row.get("strongest_judgment") or row["statement"]
        implication = row.get("decision_implication") or row["action"]
        boundary = row.get("boundary") or row["unresolved"]
        lines.extend([f"## {row['title']}", "",
                      f"**当前判断**　{judgment}", "",
                      f"**行动**　{implication}", "",
                      f"**边界**　{boundary}", "",
                      f"依据 `{row['claim_id']}.{row['version']}`。", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", help="exact claim ID or source ID, including historical evidence")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    rows = read_rows(HERE / "claims.jsonl")
    check_evidence(rows)
    current = current_claims(rows, args.key)
    if not current:
        raise SystemExit("no matching claim or evidence ID")
    if args.format == "markdown":
        print(render(current), end="")
    else:
        print(json.dumps(current, ensure_ascii=False, indent=2))
