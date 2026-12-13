"""Recalculate which targeted source facts control the new panel's conclusion."""
import argparse
from fractions import Fraction
import itertools
import json
from math import log
from pathlib import Path

from measure import ROOT, load_sources, locate, read
import profile as scoring

HERE = Path(__file__).resolve().parent
QUESTIONS = (
    ("AI26P", "中科院自动化所"),
    ("AI26P", "浙大AI"),
    ("AI26S", "北大人工智能研究院"),
)


def main(matrix, output):
    rows = read(matrix)
    output.mkdir(parents=True)
    targets = read(HERE / "fresh/followup.psv", "|")
    articles = load_sources(ROOT / "data/sources/articles.jsonl")
    comments = load_sources(ROOT / "data/sources/comments.jsonl")
    evidence = []
    for row in targets:
        doc = (articles | comments)[row["related_source"]]
        start, end = locate(doc, row["anchor"])
        evidence.append(dict(**row, sha=doc["sha"], start=start, end=end))
    scenarios = []
    for assignments in itertools.product((0, 1), repeat=len(QUESTIONS)):
        forced = dict(zip(QUESTIONS, assignments))
        revised = []
        for row in rows:
            value = forced.get((row["scope"], row["target"]))
            if value is None:
                revised.append(row)
                continue
            if (row["strict_e"], row["strict_a"]) != ("1", "?"):
                raise ValueError(f"Pressure test requests a state already settled: {row}")
            revised.append(dict(row, strict_a=str(value)))
        scopes = scoring.scope_margins(revised, "scope", "strict_e", "strict_a", "family")
        slope_low, slope_high = scoring.aggregate(scopes, lambda margin: scoring.slope(*margin))
        low, high = scoring.intervals(scopes, log(2))
        scenarios.append(dict(auto_started=assignments[0], zju_started=assignments[1], pku_started=assignments[2],
                              slope_low=str(slope_low), slope_high=str(slope_high), odds_2_low=low, odds_2_high=high))
    scopes = scoring.scope_margins(rows, "scope", "strict_e", "strict_a", "family")
    low, high = scoring.aggregate(scopes, lambda margin: scoring.slope(*margin))
    assert min(Fraction(r["slope_low"]) for r in scenarios) == low
    assert max(Fraction(r["slope_high"]) for r in scenarios) == high
    scoring.source.write(output / "linked_evidence.csv", evidence)
    scoring.source.write(output / "branch_scores.csv", scenarios)
    (output / "questions.json").write_text(json.dumps(QUESTIONS, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("matrix", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    main(args.matrix, args.output)
