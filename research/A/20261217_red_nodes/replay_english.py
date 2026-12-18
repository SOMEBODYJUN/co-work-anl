"""Read one saved B matrix; diagnose composition, without changing B assets.

This is a posteriori task-coverage arithmetic, not a training-effect estimate.
Run from any cwd; prints JSON to stdout. Only the caller chooses an output file.
"""
import csv
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MATRIX = ROOT / "research/B/20261214_restarted/joint_structure/results/matrix.csv"


def compare(rows):
    counts = Counter(row["family"] for row in rows)
    low = high = Fraction(0)
    for row in rows:
        options = row["options"].replace(
            "R", "V" if row["read_unit"] == "term" else "L"
        ).split("/")
        differences = [
            int(set(option) <= set("IV")) - int(set(option) <= set("IP"))
            for option in options
        ]
        weight = Fraction(1, len(counts) * counts[row["family"]])
        low += min(differences) * weight
        high += max(differences) * weight
    return {
        "sessions": len(rows),
        "source_families": len(counts),
        "row_ids": [row["id"] for row in rows],
        "coverage_difference_bounds_IV_minus_IP": [str(low), str(high)],
    }


def main():
    with MATRIX.open(encoding="utf-8", newline="") as stream:
        rows = [
            row for row in csv.DictReader(stream)
            if row["frame"] == "XH" and row["tier"] in {"experienced", "chosen"}
        ]
    xmu = {row["id"] for row in rows if "厦门大学数" in row["program"]}
    term = {row["id"] for row in rows if row["read_unit"] == "term"}
    if xmu != term or term != {"X10", "X20", "X25", "X28", "X31"}:
        raise ValueError("saved matrix no longer has the examined composition")
    print(json.dumps({
        "matrix": str(MATRIX.relative_to(ROOT)),
        "matrix_sha256": hashlib.sha256(MATRIX.read_bytes()).hexdigest(),
        "unit": "reported interview session; source-family equal weighting",
        "comparison": {"IV": "intro + terminology", "IP": "intro + professional/project English"},
        "all_selected": compare(rows),
        "without_XMU_math": compare([row for row in rows if row["id"] not in xmu]),
        "interpretation": "posterior composition sensitivity of reported-task coverage",
        "assumptions": [
            "same compatible task realization for both plans within each session",
            "equal cost per preparation module is a comparison assumption",
            "source-family weights recomputed after exclusion",
            "unreported tasks not added and not proven absent",
            "old semantic encoding used without full new source revalidation",
        ],
        "not_estimated": ["sampling confidence interval", "training gains", "admission effects", "new-source validation"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
