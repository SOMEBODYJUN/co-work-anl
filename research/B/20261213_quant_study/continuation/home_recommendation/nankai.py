"""Replay public recommendation aggregates without exporting names or student numbers."""
import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal
from hashlib import sha256
from itertools import combinations
import json
from math import sqrt
from pathlib import Path
from urllib.request import urlopen

from openpyxl import load_workbook
from scipy.stats import kendalltau

HERE = Path(__file__).resolve().parent
GPA_WEIGHT = Decimal(".95")
MERIT_WEIGHT = Decimal(".002")


def decimal(value):
    return Decimal(str(value))


def read_workbook(path, data_only=True):
    book = load_workbook(path, read_only=True, data_only=data_only)
    try:
        return {
            str(line[0]): (number, line)
            for number, line in enumerate(book.active.values, 1)
            if str(line[0]).isdigit()
        }
    finally:
        book.close()


def official_input(path, download):
    files = json.loads((HERE / "official_sources.json").read_text())
    for key, source in files.items():
        local = path / f"nankai-{key}.xlsx"
        if download and not local.exists():
            with urlopen(source["url"], timeout=30) as response:
                payload = response.read()
            if sha256(payload).hexdigest() != source["sha256"]:
                raise ValueError(f"Changed download: {key}")
            local.write_bytes(payload)
        if sha256(local.read_bytes()).hexdigest() != source["sha256"]:
            raise ValueError(f"Changed input: {key}")
    return files


def compare_top(rows, selected, value, quota):
    ordered = sorted((r[value] for r in rows), reverse=True)
    cutoff = ordered[quota - 1]
    above = {r["key"] for r in rows if r[value] > cutoff}
    tied = {r["key"] for r in rows if r[value] == cutoff}
    available = quota - len(above)
    n_tied_selected = len(tied & selected)
    low = len(above & selected) + max(0, available - (len(tied) - n_tied_selected))
    high = len(above & selected) + min(available, n_tied_selected)
    return low, high, cutoff, len(tied)


def concordance(rows):
    pair_counts = Counter()
    for left, right in combinations(rows, 2):
        gpa = left["bcd"] - right["bcd"]
        score = left["score"] - right["score"]
        if gpa and score:
            pair_counts["same" if gpa * score > 0 else "reversed"] += 1
        elif gpa:
            pair_counts["score_tie"] += 1
        elif score:
            pair_counts["bcd_tie"] += 1
        else:
            pair_counts["both_tied"] += 1
    comparable = pair_counts["same"] + pair_counts["reversed"]
    numerator = pair_counts["same"] - pair_counts["reversed"]
    denominator = sqrt((comparable + pair_counts["score_tie"]) *
                       (comparable + pair_counts["bcd_tie"]))
    tau = kendalltau([float(r["bcd"]) for r in rows], [float(r["score"]) for r in rows]).statistic
    assert abs(tau - numerator / denominator) < 1e-12
    return dict(pair_counts, tau_b=round(tau, 10), comparable=comparable)


def run(xlsx_path, out_path, download):
    xlsx_path.mkdir(parents=True, exist_ok=True)
    files = official_input(xlsx_path, download)
    scores = read_workbook(xlsx_path / "nankai-scores.xlsx")
    formulas = read_workbook(xlsx_path / "nankai-scores.xlsx", data_only=False)
    merits = read_workbook(xlsx_path / "nankai-merits.xlsx")
    recs = read_workbook(xlsx_path / "nankai-recommendations.xlsx")
    assert scores.keys() == formulas.keys() == merits.keys()
    assert recs.keys() <= scores.keys()
    rows_by_pool = defaultdict(list)
    quotas = Counter(r[2] for _, r in recs.values())
    merit_conflicts = []
    for key, (n, entry) in scores.items():
        bcd, merit, score = map(decimal, entry[5:8])
        assert entry[2] == merits[key][1][2]
        listed_merit = merits[key][1][13]
        alternate_merit = decimal(listed_merit) if listed_merit is not None else Decimal(0)
        if merit != alternate_merit:
            merit_conflicts.append(dict(pool=entry[2], score_sheet=str(merit),
                                        detail_sheet=str(alternate_merit),
                                        recommended=key in recs))
        assert score == GPA_WEIGHT * bcd + MERIT_WEIGHT * merit
        assert formulas[key][1][7] == f"=F{n}*0.95+G{n}*0.05/25"
        if key in recs:
            rec = recs[key][1]
            assert rec[2] == entry[2] and decimal(rec[6]) == score and rec[5] == entry[4]
        rows_by_pool[entry[2]].append(dict(
            key=key, score=score, bcd=bcd, merit=merit,
            required_gpa=decimal(entry[3]), required_rank=entry[4],
            unscaled=GPA_WEIGHT * bcd + Decimal(".05") * merit,
            detail_merit_score=GPA_WEIGHT * bcd + MERIT_WEIGHT * alternate_merit,
        ))

    matches = []
    summary = {}
    for pool, rows in sorted(rows_by_pool.items()):
        quota = quotas[pool]
        selected = {r["key"] for r in rows if r["key"] in recs}
        summary[pool] = dict(applicants=len(rows), recommended=quota,
                             concordance=concordance(rows))
        for field in ("score", "bcd", "required_gpa", "unscaled", "detail_merit_score"):
            low, high, cutoff, tie = compare_top(rows, selected, field, quota)
            matches.append(dict(pool=pool, score_basis=field, size=len(rows), quota=quota,
                                overlap_lower=low, overlap_upper=high, boundary_ties=tie,
                                replacement_lower=quota-high, replacement_upper=quota-low))
            if field == "score":
                assert low == high == quota
                summary[pool]["score_cutoff"] = str(cutoff)

    rows = [r for pool in rows_by_pool.values() for r in pool]
    quota = len(recs)
    low, high, _, tie = compare_top(rows, recs.keys(), "score", quota)
    matches.append(dict(pool="错误合并两组", score_basis="score", size=len(rows), quota=quota,
                        overlap_lower=low, overlap_upper=high, boundary_ties=tie,
                        replacement_lower=quota-high, replacement_upper=quota-low))
    rows = rows_by_pool["数学类"]
    accepted = min((r for r in rows if r["key"] in recs), key=lambda r: r["score"])
    rejected = max((r for r in rows if r["key"] not in recs), key=lambda r: r["score"])
    bcd_gap = rejected["bcd"] - accepted["bcd"]
    margin = accepted["score"] - rejected["score"]
    assert (accepted["bcd"], rejected["bcd"], accepted["merit"], rejected["merit"]) == (
        Decimal("3.74392"), Decimal("3.76488"), Decimal(10), Decimal(0))
    cutoff = {
        "score_gap": str(margin),
        "merit_equivalent_bcd_gap": str(round((accepted["merit"] - rejected["merit"]) *
                                            MERIT_WEIGHT / GPA_WEIGHT, 10)),
        "bcd_rank_bounds_in_published_applicants": [
            [1 + sum(r["bcd"] > case["bcd"] for r in rows),
             sum(r["bcd"] >= case["bcd"] for r in rows)] for case in (accepted, rejected)
        ],
        "required_course_ranks_according_to_workbook": [case["required_rank"] for case in (accepted, rejected)],
        "bcd_gap": str(bcd_gap),
        "minimum_merit_points_for_strict_overtake_given_other_scores": str(round(bcd_gap * GPA_WEIGHT /
                                                                                MERIT_WEIGHT, 6)),
        "bcd_to_tie_actual_cutoff_with_zero_merit": str(round(accepted["score"] / GPA_WEIGHT, 10)),
    }
    out_path.mkdir(parents=True, exist_ok=True)
    payload = dict(pools=summary, public_pair=cutoff, matched_score_formula=len(scores),
                   matched_merit_total=len(merits) - len(merit_conflicts),
                   merit_conflicts=merit_conflicts, files=files)
    (out_path / "nankai.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    with (out_path / "score_baselines.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=matches[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xlsx", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    run(args.xlsx, args.output, args.download)


if __name__ == "__main__":
    main()
