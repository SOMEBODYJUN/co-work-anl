"""Reallocate the cohort's remaining verification budget after the first answer."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "evidence_budget"))
from rank_budget import RANKS, group_policy, read_csv


def allocate(left, right, budget):
    """Convolve worst-case widths for disjoint groups under an at-most budget."""
    return [
        min(left[before] + right[total - before] for before in range(total + 1))
        for total in range(budget + 1)
    ]


def curve(residual, state, lengths, limit):
    counts_open = sum(length - yes - no for length, (yes, no) in zip(lengths, state, strict=True))
    return [residual(state, min(k, counts_open)) for k in range(limit + 1)]


def run(output):
    saved = defaultdict(list)
    for row in read_csv(HERE.parent / "evidence_budget/rules/cohort_curve.csv"):
        saved[row["cohort"]].append(int(row["worst_width"]))
    variable = defaultdict(list)
    for row in read_csv(RANKS):
        if row["omitted"]:
            continue
        initial, blocks, bounds, questions, residual = group_policy(row["sequence"], int(row["listed"]))
        low, high = bounds(initial)
        if low < high:
            variable[row["key"]].append((row["first"], blocks, initial, questions, residual))

    rows = []
    for key, fixed in saved.items():
        limit = len(fixed) - 1
        groups = variable[key]
        padded = []
        for _, blocks, initial, _, residual in groups:
            lengths = tuple(map(len, blocks))
            padded.append(curve(residual, initial, lengths, limit))
        recomputed = [0] * (limit + 1)
        for group_curve in padded:
            recomputed = allocate(recomputed, group_curve, limit)
        assert recomputed == fixed, key

        choices = defaultdict(list)
        for i, (first, blocks, initial, questions, residual) in enumerate(groups):
            other_groups = [0] * limit
            for j, group_curve in enumerate(padded):
                if i != j:
                    other_groups = allocate(other_groups, group_curve, limit - 1)
            lengths = tuple(map(len, blocks))
            for block_index, branches in questions(initial):
                yes, no = [allocate(other_groups, curve(residual, state, lengths, limit - 1),
                                    limit - 1) for state in branches]
                question = first + ":" + "/".join(str(rank) for rank in blocks[block_index])
                for budget in range(1, limit + 1):
                    choices[budget].append((max(yes[budget - 1], no[budget - 1]), question,
                                            yes[budget - 1], no[budget - 1]))
        for budget, fixed_width in enumerate(fixed):
            proposal = min(choices[budget], default=(fixed_width, "", "", ""))
            width, first_query, yes_width, no_width = proposal
            assert width <= fixed_width, (key, budget, proposal)
            rows.append(dict(cohort=key, budget=budget, fixed_initial_width=fixed_width,
                             width_with_reallocation=width, reduction=fixed_width - width,
                             optimal_first_query=first_query, yes_width=yes_width, no_width=no_width))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
