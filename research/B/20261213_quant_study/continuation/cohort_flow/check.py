"""Exercise saved numeric claims using alternative counting constructions."""
import csv
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys


def load(directory, name):
    with (directory / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def run(directory):
    bounds = {(r["scenario"],r["metric"]):(F(r["lower"]), F(r["upper"]))
              for r in load(directory,"bounds.csv")}
    assert bounds["reported","intake_per_interview"] == (F(25,60),)*2
    assert bounds["both_loss_groups","qualified_per_sat"] == (F(55,99),F(55,56))
    assert bounds["same_invitation_scope","minimum_relative_discrepancy"] == (F(14,125),)*2
    for c in range(11,20):
        # Relabel the 11 excellent students as 0..10. Select each compatible final list.
        freq = {sum(i < 11 for i in entry) for entry in combinations(range(c),11)}
        assert set(range(min(freq), max(freq)+1)) == freq
        assert bounds[f"same_pool_{c}","both_excellent_and_provisional"] == (min(freq),max(freq))
    cap = load(directory,"capacity.csv")
    assert len(cap) == len({(r["academic_withdrawals"],r["transfers"]) for r in cap}) == 1105
    for w in range(106):
        rows = [r for r in cap if int(r["academic_withdrawals"]) == w]
        assigned = {int(r["best_served"]) for r in rows}
        # Directly search feasible academic placements given 10 professional applicants.
        best = {max(a+10+t for a in range(61) if a+t <= 105-w)
                for t in range(38) if t <= 105-w}
        assert min(assigned) == min(105-w,60)+10 and max(assigned) == max(best)
        assert min(int(r["minimum_unserved"]) for r in rows) == max(0,8-w)
    subgroup = load(directory,"subgroup.csv")
    assert len(subgroup) == 19
    for r in subgroup:
        h = int(r["home_admitted_to_camp"])
        delta = F(r["gap"])
        assert (delta>0) == (h<=43)
        # Minimal nonattendance comes entirely from the lower-rate group.
        if delta>0:
            need = next(n for n in range(65-h-14+1) if 2*(65-h-n) < h)
        else:
            need = next((n for n in range(h-28+1) if 2*(65-h) > h-n), "")
        assert str(need) == r["min_absences_for_strict_reversal"]
    print("OK: 2 baseline bounds, 9 overlap pools, 106 withdrawal levels, 19 subgroup counts")


if __name__ == "__main__":
    run(Path(sys.argv[1]))
