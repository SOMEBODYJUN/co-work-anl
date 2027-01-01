"""Count rank constraints, with no sampling of missing people or scores."""
from decimal import Decimal as D, ROUND_HALF_UP
import json
import sys

with open(sys.argv[1], encoding="utf8") as f:
    c = json.load(f)
with open(sys.argv[2], encoding="utf8") as f:
    d = json.load(f)

a, b, k = d["A"], d["B"], d["seats"]
w, u = D(d["weight"]), D(d["other_weight"]) / d["divisor"]
ga, gb = D(a["gpa"]), D(b["gpa"])
sa, sb = w * ga + u * a["credit"], w * gb + u * b["credit"]
assert a["rank_final"] == k and b["rank_final"] == k + 1
assert gb > ga and sa > sb and b["credit"] == 0 and w > 0 and u > 0
above, between = b["rank_gpa"] - 1, a["rank_gpa"] - b["rank_gpa"] - 1
assert between == 1 and above < k - 1
assert c["pool"] in ("identical", "subset")
rows = []
for absent in range(above + 1):
    for present in (0, 1):
        if c["pool"] == "identical" and (absent or not present):
            continue
        ahead = above - absent
        # B has no bonus, so all participating students above B must still beat B.
        lower_beating_b = k - ahead
        rank_a = ahead + 2 + present
        rank_b = ahead + 1
        # The single intermediate GPA can place above A or below B, never in between.
        for intermediate_wins in range(present + 1):
            below_a_wins = lower_beating_b - 1 - intermediate_wins
            if below_a_wins < 0:
                continue
            # Extra GPA seats below A (if any) may overlap the actual winners below A.
            pure_slots = max(0, k - rank_a)
            already_shared = ahead + intermediate_wins + int(rank_a <= k)
            lo = k - already_shared - min(pure_slots, below_a_wins)
            hi = k - already_shared
            rows.append({"absent_above_B":absent,"present_between":present,
                         "intermediate_wins":intermediate_wins,"rank_a":rank_a,"rank_b":rank_b,
                         "over_B":lower_beating_b,"below_A_wins":below_a_wins,
                         "changes_min":lo,"changes_max":hi})
# When the printed GPAs are nearest to five decimals, use the full error width.
gap = sa - sb
err = w * (D(1).scaleb(ga.as_tuple().exponent) + D(1).scaleb(gb.as_tuple().exponent)) / 2
metrics = {"score_A":float(sa),"score_B":float(sb),"gap":float(gap),
           "net_credit_for_tie":float(w * (gb - ga) / u),
           "zero_credit_gpa_tie":float(sa / w),
           "min_gap_from_gpa_display":float(gap-err),"max_gap_from_gpa_display":float(gap+err),
           "min_overtakers":min(r["over_B"] for r in rows),
           "min_members_changed_each_side":min(r["changes_min"] for r in rows),
           "max_members_changed_each_side":max(r["changes_max"] for r in rows),
           "B_always_returns":int(all(r["rank_b"] <= k for r in rows)),
           "A_always_loses":int(all(r["rank_a"] > k for r in rows))}
for n in c["round_digits"]:
    unit = D(1).scaleb(-n)
    metrics["round_gap_"+str(n)] = float(sa.quantize(unit, rounding=ROUND_HALF_UP) -
                                            sb.quantize(unit, rounding=ROUND_HALF_UP))
print(json.dumps({"metrics":metrics, "examples":[r for r in rows if r["absent_above_B"] <= 1],
                  "scope":"Bounds allow arbitrarily many unobserved applicants below A. Cases are not frequencies."}))
