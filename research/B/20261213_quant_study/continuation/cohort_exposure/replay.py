"""Compute exact finite-cohort bounds from auditable reports of nested counts."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import json
from math import ceil, floor
from pathlib import Path
import sys

from screen import HERE, ROOT

METRICS = ("entry", "attendance", "outcome", "invite_to_attend",
           "outcome_per_invited", "outcome_per_attendee",
           "attendance_adjustment", "competition_multiplier")
CONDITIONAL = {
    "ambiguous_nine": "assume_nine_fixed_places",
    "roster_scope_unclear": "assume_42_are_at_risk",
    "rank_pool": "assume_rank_pool_equals_attendees",
}


def load(path, delimiter="|"):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def restrict(mark, tolerance=None, cap=None):
    """Return a closed range, or None if there is no usable finite bound."""
    if not mark:
        return (0, cap) if cap is not None else None
    if mark.isdecimal():
        return (int(mark), int(mark))
    if mark.endswith("+"):
        if cap is None:
            return None
        return (int(mark[:-1]) + 1 if tolerance is not None else 0, cap)
    if "-" in mark:
        if tolerance is None:
            return (0, cap) if cap is not None else None
        lower, upper = map(int, mark.split("-"))
        return lower, upper
    if mark[:1] not in ("~", "<"):
        raise ValueError(mark)
    if tolerance is None:
        return (0, cap) if cap is not None else None
    center = int(mark[1:])
    lower = ceil(center * (1 - tolerance))
    upper = center - 1 if mark.startswith("<") else floor(center * (1 + tolerance))
    return (lower, upper)


def between(bounds):
    return range(bounds[0], bounds[1] + 1) if bounds else (None,)


def feasible(entry, attendance, outcome, *, tolerance=None, absent=0, failed=0):
    """Yield sufficient extremal states. All output metrics are monotone in K for fixed N and A."""
    entry_range = restrict(entry, tolerance)
    for n in between(entry_range):
        a_range = restrict(attendance, tolerance, n)
        for a in between(a_range):
            if n is not None and a is not None and n - a < absent:
                continue
            if a is not None and a < failed:
                continue
            if not outcome or (tolerance is None and not outcome.isdecimal()):
                yield n, a, None
                continue
            k_range = restrict(outcome, tolerance, a)
            if k_range is None:
                raise ValueError("Outcome has no finite bound")
            k_min, k_max = k_range
            if a is not None:
                k_max = min(k_max, a - failed)
            if k_min <= k_max:
                yield n, a, k_min
                if k_max != k_min:
                    yield n, a, k_max


def measure_states(states):
    """Summarize feasible tuples with exact rational arithmetic."""
    values = {name: set() for name in METRICS}
    for n, a, k in states:
        if n is not None:
            values["entry"].add(n)
        if a is not None:
            values["attendance"].add(a)
        if k is not None:
            values["outcome"].add(k)
        if n and k is not None:
            values["outcome_per_invited"].add(Fraction(k, n))
        if a and k is not None:
            values["outcome_per_attendee"].add(Fraction(k, a))
        if n and a is not None:
            values["invite_to_attend"].add(Fraction(a, n))
        if a and n:
            values["competition_multiplier"].add(Fraction(n, a))
            if k is not None:
                values["attendance_adjustment"].add(Fraction(k, a) - Fraction(k, n))
    if not any(values.values()):
        raise ValueError("No finite observation or no compatible state")
    return {key: (min(v), max(v)) if v else (None, None) for key, v in values.items()}


def anchor(text, phrase):
    start = text.find(phrase)
    if start < 0 or text.find(phrase, start + 1) >= 0:
        raise ValueError(f"Expected one exact original span: {phrase!r}")
    return start, start + len(phrase)



def portfolio(output, path, doc):
    """Compare a portfolio summary with its named list and official interview evidence."""
    rows = load(path)
    summary_anchor = "投了50+吧，入营12个，好多冲突了，最后参加面试的只有6个"
    start, end = anchor(doc["text"], summary_anchor)
    annotations = [dict(id="portfolio-summary", source_id=doc["source_id"], source_sha=doc["sha"],
                        start=start, end=end, evidence=summary_anchor,
                        note="自述的约数、入口数、面试数，各自按原口径保留。")]
    for row in rows:
        listed_start, listed_end = anchor(doc["text"], row["listed"])
        start, end = anchor(doc["text"], row["evidence"])
        row.update(listed_start=listed_start, listed_end=listed_end, evidence_start=start,
                   evidence_end=end, source_id=doc["source_id"], source_sha=doc["sha"])
        if row["formal_attend"] == "1" and row["formal_entry"] != "1":
            raise ValueError(f"Signed official attendance conflicts with entry for {row['target']}")
    save(output / "portfolio_matrix.csv", rows)
    opened = sum(r["formal_attend"] == "1" for r in rows)
    results = [
        dict(mode="author_summary", opportunities_low=12, opportunities_high=12,
             attend=6, ratio_low=Fraction(6, 12), ratio_high=Fraction(6, 12)),
        dict(mode="author_named_list", opportunities_low=len(rows), opportunities_high=len(rows),
             attend=opened, ratio_low=Fraction(opened, len(rows)), ratio_high=Fraction(opened, len(rows))),
    ]
    for column in ("formal_entry", "entry_if_collision_support"):
        low = sum(r[column] == "1" for r in rows)
        high = low + sum(r[column] == "?" for r in rows)
        results.append(dict(mode=column, opportunities_low=low, opportunities_high=high,
                            attend=opened, ratio_low=Fraction(opened, high),
                            ratio_high=Fraction(opened, low)))
    save(output / "portfolio_bounds.csv", results)
    return annotations


def run(output):
    output.mkdir(parents=True, exist_ok=True)
    paths = [HERE / f for f in ("counts.psv", "followup.psv", "exclusions.psv",
                               "dispositions.psv", "locked/candidates.csv")]
    cases, feedback, exclusions, dispositions = map(load, paths[:4])
    candidates = load(paths[4], ",")
    if {r["source_id"] for r in candidates} != {r["source_id"] for r in dispositions}:
        raise ValueError("Review must cover every locked candidate")
    if len(candidates) != len(dispositions):
        raise ValueError("Expected one review per locked candidate")
    portfolio_path = HERE / "portfolio.psv"
    portfolio_id = "ZH-729109FDD8"
    wanted = {r["source_id"] for r in cases + exclusions} | {portfolio_id}
    source_path = ROOT / "data/sources/articles.jsonl"
    with source_path.open(encoding="utf-8") as ref:
        docs = {doc["source_id"]: doc for line in ref if (doc := json.loads(line))["source_id"] in wanted}
    case_refs = {r["id"]: r["source_id"] for r in cases}
    if len(case_refs) != len(cases):
        raise ValueError("Duplicate cohort observation ID")
    annotated = []
    for row in cases + exclusions + feedback:
        sid = row.get("source_id") or case_refs[row["id"]]
        doc = docs[sid]
        start, end = anchor(doc["text"], row["evidence"])
        annotated.append(dict(id=row.get("id", ""), source_id=sid, source_sha=doc["sha"],
                              start=start, end=end, evidence=row["evidence"],
                              note=row.get("meaning") or row.get("disposition") or row["note"]))
    annotated.extend(portfolio(output, portfolio_path, docs[portfolio_id]))
    save(output / "anchors.csv", annotated)

    results = []
    for row in cases:
        n, a, k = (row[key] for key in ("entry", "attendance", "outcome"))
        assumptions = []
        for key in ("attendance_kind", "outcome_kind"):
            if row[key] in CONDITIONAL:
                assumptions.append(CONDITIONAL[row[key]])
        if row["basis"] == "secondary_summary":
            assumptions.append("assume_offline_and_award_cohorts_match")
        assumption = "|".join(assumptions)
        configs = []
        if not assumptions and sum(v.isdecimal() for v in (n, a, k)) >= 2:
            configs.extend((("entry_and_result_only", None, 0, 0, n, "", k),
                            ("exact_counts", None, 0, 0, n, a, k)) if n.isdecimal()
                           else (("exact_counts", None, 0, 0, n, a, k),))
        for reread in feedback:
            if reread["id"] == row["id"]:
                configs.append(("with_narrative_constraints", None, int(reread["absent_min"]),
                                int(reread["failed_min"]), n, a, k))
        if assumptions and all(v.isdecimal() or not v for v in (n, a, k)):
            configs.append(("conditional_exact", None, 0, 0, n, a, k))
        if any(v and not v.isdecimal() for v in (n, a, k)):
            for percent in (5, 10):
                configs.append((f"reported_approx_{percent}pct", Fraction(percent, 100), 0, 0, n, a, k))
        if row["id"] == "xmu22":
            configs.append(("conditional_exact", None, 0, 0, "", a, k))
        if row["id"] == "ruc-eng":
            # The invitation/attendance record is usable without interpreting 9.
            configs.append(("denominators_only", None, 0, 0, n, a, ""))
        for mode, tolerance, absent, failed, ni, ai, ki in configs:
            states = feasible(ni, ai, ki, tolerance=tolerance, absent=absent, failed=failed)
            try:
                summary = measure_states(states)
            except ValueError as exc:
                raise ValueError(f"{row['id']}, {mode}: {exc}") from exc
            if mode == "entry_and_result_only":
                assumptions_used = "structural_bounds"
            elif mode == "with_narrative_constraints":
                assumptions_used = "absence_and_failure_groups_disjoint"
            elif mode == "denominators_only":
                assumptions_used = ""
            else:
                assumptions_used = assumption
            result = dict(id=row["id"], cohort=row["cohort"], scope=row["scope"],
                          attendance_kind=row["attendance_kind"], outcome_kind=row["outcome_kind"],
                          mode=mode, assumptions=assumptions_used)
            for key, (low, high) in summary.items():
                result.update({f"{key}_low": low, f"{key}_high": high})
            results.append(result)
    save(output / "bounds.csv", results)
    inputs = (*paths, portfolio_path, source_path)
    (output / "run.json").write_text(json.dumps(dict(
        python=".".join(map(str, sys.version_info[:3])),
        observations=len(cases), cohorts=len({r["cohort"] for r in cases}),
        sources=len({r["source_id"] for r in cases}), locked_candidates=len(candidates),
        inputs={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in inputs}
    ), ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
