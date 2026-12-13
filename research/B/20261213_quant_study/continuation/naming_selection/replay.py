"""Rebuild naming and entry estimands from reported totals and exact spans."""
import argparse
import csv
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, isclose

import scipy
from scipy.stats import hypergeom

from frame import HERE, ROOT, checksum, read_inputs, write


def measured_file(name):
    with (HERE / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="|"))


def span(row, docs):
    doc = docs[row["source_id"]]
    anchor = row["anchor"]
    if doc["text"].count(anchor) != 1:
        raise ValueError(f"Expected one anchor in {row['source_id']}: {anchor}")
    start = doc["text"].index(anchor)
    return {**row, "source_sha": doc["sha"], "kind": doc["kind"], "field": "text",
            "start": start, "end": start + len(anchor)}


def exact_mix(bags, names):
    table = []
    for row in bags:
        scoped = [r for r in names if r["bag"] == row["bag"]]
        if row["N_lo"] != row["N_hi"] or row["K_lo"] != row["K_hi"]:
            raise ValueError(f"Need exact totals for {row['bag']}")
        n, k = int(row["N_lo"]), int(row["K_lo"])
        yes = sum(int(r["entry"]) for r in scoped)
        no = len(scoped) - yes
        if not 0 <= yes <= k <= n or not 0 <= no <= n-k:
            raise ValueError(f"Incompatible counts for {row['bag']}")
        table.append(dict(bag=row["bag"], source_id=row["source_id"], family=row["family"],
                          phase=row["phase"], unit=row["unit"], N=n, K=k, named_yes=yes, named_no=no,
                          unnamed_yes=k-yes, unnamed_no=n-k-no))
    return table


def rate(numerator, denominator):
    return round(numerator / denominator, 10) if denominator else None


def conditional_tail(table):
    # Fix each reported total and number of names. Under exchangeability,
    # the number of named entries follows the hypergeometric law per report scope.
    distribution = {0: Fraction(1)}
    expected = Fraction(0)
    for row in table:
        total, success = row["N"], row["K"]
        named = row["named_yes"] + row["named_no"]
        support = range(max(0, named - total + success), min(success, named) + 1)
        expected += Fraction(named * success, total)
        masses = {j: Fraction(comb(success, j) * comb(total - success, named - j), comb(total, named))
                  for j in support}
        for j, mass in masses.items():
            assert isclose(float(mass), hypergeom.pmf(j, total, success, named), abs_tol=1e-12)
        next_distribution = {}
        for a, b in product(distribution, masses):
            next_distribution[a + b] = next_distribution.get(a + b, Fraction(0)) + distribution[a] * masses[b]
        distribution = next_distribution
    assert sum(distribution.values()) == 1
    observed = sum(row["named_yes"] for row in table)
    tail = sum((mass for j, mass in distribution.items() if j >= observed), Fraction(0))
    return float(expected), float(tail)


def summarize(label, table):
    cols = ("N", "K", "named_yes", "named_no", "unnamed_yes", "unnamed_no")
    counts = {col: sum(row[col] for row in table) for col in cols}
    expected, tail = conditional_tail(table)
    total, success, named_y, named_n, unnamed_y, unnamed_n = counts.values()
    named = named_n + named_y
    return dict(cohort=label, scopes=len(table), families=len({r["family"] for r in table}),
                informative_scopes=sum(0 < r["K"] < r["N"] and 0 < (r["named_yes"] + r["named_no"]) < r["N"]
                                       for r in table),
                **counts, total_entry=rate(success, total), named_entry=rate(named_y, named),
                unnamed_entry=rate(unnamed_y, unnamed_y+unnamed_n),
                positive_naming=rate(named_y, success), nonentry_naming=rate(named_n, total-success),
                exchangeable_expected_named_entry=expected, exchangeable_upper_tail=tail)


def bounds(bags, names):
    for label in ("H", "I"):
        bag = next(r for r in bags if r["bag"] == label)
        for mode in ("supported", "without_inferred_nonentry"):
            scoped = [n for n in names if n["bag"] == label
                      and (mode == "supported" or n["reading"] != "context")]
            named = len(scoped)
            yes = sum(int(row["entry"]) for row in scoped)
            named_share = rate(yes, named)
            n_lo, k_lo, k_hi = map(int, (bag["N_lo"], bag["K_lo"], bag["K_hi"]))
            n_hi = int(bag["N_hi"]) if bag["N_hi"] else None
            lower_share = Fraction(k_lo, n_hi) if n_hi else Fraction(0)
            upper_share = Fraction(k_hi, n_lo)
            equal_n = Fraction(k_lo * named, yes) if yes and n_hi is None and k_lo == k_hi else None
            yield dict(bag=label, mode=mode, named=named, named_yes=yes, named_entry=named_share,
                       entry_infimum=float(lower_share), entry_supremum=float(upper_share),
                       infimum_attained=bool(n_hi), n_at_equal=None if equal_n is None else str(equal_n))


def main(output):
    docs, keys, _, _ = read_inputs(ROOT)
    with (HERE / "locked/review.csv").open(encoding="utf-8", newline="") as source:
        frame = list(csv.DictReader(source))
    review = measured_file("review.psv")
    assert [r["review_order"] for r in frame] == [r["review_order"] for r in review]
    review = [{**a, **b} for a, b in zip(frame, review)]
    for row in review:
        assert row["source_sha"] == docs[row["source_id"]]["sha"]

    bags = [{**span(r, docs), "family": keys[r["source_id"]]["family"]} for r in measured_file("bags.psv")]
    names = [span(r, docs) for r in measured_file("names.psv")]
    family_by_bag = {r["bag"]: r["family"] for r in bags}
    assert len(family_by_bag) == len(bags)
    assert len({(r["bag"], r["target"]) for r in names}) == len(names)
    assert all(keys[r["source_id"]]["family"] == family_by_bag[r["bag"]] for r in names)

    base = [r for r in bags if r["tier"] == "exact"]
    all_fixed = [r for r in bags if r["tier"] in {"exact", "snapshot"}]
    phase_group = [r for r in base if r["bag"] in {"B", "C"}]
    comparison = {}
    sensitivity_sets = (
        ("exact_main", base, names),
        ("include_comment_snapshot", all_fixed, names),
        ("only_fully_time_linked_names", base, [r for r in names if r["reading"] != "context"]),
        ("exclude_possible_promotion", [r for r in base if r["bag"] != "G"], names),
        ("same_reporter_two_phases", phase_group, names),
        ("not_in_b9_counts", [r for r in base if r["prior_count"].startswith("V1:")], names),
    )
    for label, subset, scoped_names in sensitivity_sets:
        comparison[label] = exact_mix(subset, scoped_names)

    output.mkdir(parents=True, exist_ok=False)
    write(output / "candidate_dispositions.csv", review)
    write(output / "scoped_totals.csv", bags)
    write(output / "name_evidence.csv", names)
    write(output / "naming_by_scope.csv", comparison["include_comment_snapshot"])
    write(output / "summary.csv", [summarize(label, table) for label, table in comparison.items()])
    write(output / "bounds.csv", list(bounds(bags, names)))
    reviewed = dict(sorted(Counter(r["disposition"] for r in review).items()))
    inputs = ["bags.psv", "names.psv", "review.psv", "locked/review.csv", "replay.py"]
    manifest = dict(scipy=scipy.__version__, dispositions=reviewed,
                    inputs={name: checksum(HERE / name) for name in inputs})
    (output / "run.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    from pathlib import Path
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
