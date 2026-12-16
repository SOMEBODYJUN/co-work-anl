"""Replay English preparation coverage with the recorded gate denominators."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BODY = ROOT / "data/sources/articles.jsonl"
MODULES = "GPTW"


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="|"))


def write(path, rows):
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def evidence_rows(anchors, by_id):
    wanted = {row["source"] for row in by_id.values()}
    with BODY.open(encoding="utf-8") as handle:
        sources = {doc["source_id"]: doc for doc in map(json.loads, handle)
                   if doc["source_id"] in wanted}
    for row in anchors:
        doc = sources[by_id[row["id"]]["source"]]
        assert doc["text"].count(row["quote"]) == 1, (row["id"], row["quote"])
        start = doc["text"].index(row["quote"])
        yield dict(**row, source=doc["source_id"], sha=doc["sha"],
                   start=start, end=start + len(row["quote"]))


def run(out):
    cases = read("observations.psv")
    by_id = {row["id"]: row for row in cases}
    assert len(by_id) == len(cases)
    anchors = list(evidence_rows(read("anchors.psv"), by_id))
    assert set(by_id) == {row["id"] for row in anchors}
    formal = [row for row in cases if row["modules"] != "?"]
    assert all(set(row["modules"].split("+")) <= set(MODULES) for row in formal)

    counts = Counter(module for row in formal for module in row["modules"].split("+"))
    rows = []
    for pair in combinations(MODULES, 2):
        by_source = defaultdict(list)
        both = 0
        any_task = 0
        total = 0
        for row in formal:
            known = set(row["modules"].split("+"))
            covered = len(known.intersection(pair))
            by_source[row["source"]].append(covered)
            total += covered
            both += covered == len(known)
            any_task += covered > 0
        rows.append(dict(rehearsals="+".join(pair), gates=len(formal),
                         sources=len(by_source), observed_modules=sum(counts.values()),
                         modules_covered=total, gates_any_covered=any_task,
                         gates_all_reported_covered=both,
                         mean_modules_covered_per_source=round(
                             mean(mean(scores) for scores in by_source.values()), 6)))

    availability = [
        ("cycle_rank_and_cet_reported",
         lambda row: bool(row["rank_cycle"] and row["cet_cycle"])),
        ("gate_rank_and_cet_already_available",
         lambda row: row["rank_available"] == row["cet_available"] == "1"),
        ("cet_certainly_not_yet_available", lambda row: row["cet_available"] == "0"),
        ("rank_and_cet_receipt_confirmed", lambda row: row["received_certificate"] == "1"),
        ("english_question_on_applicant_work", lambda row: row["own_work_target"] == "1"),
        ("personal_module_score", lambda row: row["personal_module_score"] == "1"),
    ]
    support = []
    for endpoint, present in availability:
        observed = [row for row in formal if present(row)]
        support.append(dict(endpoint=endpoint, all_gates=len(formal),
                            observed_gates=len(observed),
                            observed_sources=len({row["source"] for row in observed})))

    out.mkdir()
    write(out / "matrix.csv", cases)
    write(out / "anchors.csv", anchors)
    write(out / "fixed_rehearsals.csv", rows)
    write(out / "credential_support.csv", support)
    inputs = dict.fromkeys((BODY, HERE / "run.py", HERE / "anchors.psv",
                           HERE / "observations.psv"))
    manifest = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                for path in inputs}
    (out / "inputs.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
