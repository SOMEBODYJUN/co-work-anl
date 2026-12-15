"""Measure the consequences of eligibility and uncertain overlap at dated choices."""

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "evidence_budget"))
from option_budget import ROOT, SOURCES, decision, measure, read_csv, summaries, write_csv
from option_budget import __file__ as option_replay


def run(output):
    inputs = (HERE / "states.psv", HERE / "evidence.psv", SOURCES / "articles.jsonl",
              Path(__file__).resolve(), Path(option_replay))
    states, anchored = {}, {}
    for row in read_csv(inputs[0], "|"):
        key = (row["source_id"], row["moment"])
        states.setdefault(key, []).append(row)
    evidence = read_csv(inputs[1], "|")
    required = {row["source_id"] for row in evidence}
    with inputs[2].open(encoding="utf-8") as stream:
        for line in stream:
            doc = json.loads(line)
            if doc["source_id"] in required:
                anchored[doc["source_id"]] = doc
    lookup = {}
    for row in evidence:
        doc = anchored[row["source_id"]]
        anchor = row["anchor"]
        assert doc["text"].count(anchor) == 1, row["key"]
        start = doc["text"].index(anchor)
        row.update(source_sha=doc["sha"], start=start, end=start + len(anchor))
        assert row["key"] not in lookup
        lookup[row["key"]] = row
    moments, answers = [], []
    fields = ("formal_min", "formal_max", "acceptable_min", "acceptable_max")
    for (source, moment), rows in states.items():
        for row in rows:
            assert all(lookup[key]["source_id"] == source for key in row["evidence"].split())
        variables, worlds = measure(rows)
        positive_count = sum(int(row["positive"]) for row in rows)
        identity = dict(source_id=source, moment=moment)
        moments.append(dict(**identity, positive=positive_count, **dict(zip(fields, summaries(worlds))),
                            at_least_two=decision([world[2] for world in worlds], 2)))
        for idx, key in enumerate(variables):
            partitions = defaultdict(list)
            for world in worlds:
                partitions[world[0][idx]].append(world)
            for value, subset in sorted(partitions.items()):
                answers.append(dict(**identity, key=key, answer=value, **dict(zip(fields, summaries(subset))),
                                    at_least_two=decision([world[2] for world in subset], 2)))
    output.mkdir(parents=True, exist_ok=False)
    write_csv(output / "moments.csv", moments)
    write_csv(output / "answers.csv", answers)
    write_csv(output / "evidence.csv", evidence)
    manifest = {path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in inputs}
    (output / "inputs.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
