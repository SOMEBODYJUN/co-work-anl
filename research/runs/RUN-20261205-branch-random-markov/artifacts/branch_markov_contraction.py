#!/usr/bin/env python3
"""Exact finite-branch Markov/DD contraction probe."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


def main() -> int:
    branches = [
        {"name": "contracting", "probability": Fraction(9, 10), "factor": Fraction(1, 4)},
        {"name": "expanding", "probability": Fraction(1, 10), "factor": Fraction(4, 1)},
    ]
    rho = sum(branch["probability"] * branch["factor"] for branch in branches)
    worst_case = max(branch["factor"] for branch in branches)
    initial_v = Fraction(1, 1)
    rows = [{"k": k, "expected_V_bound": str(initial_v * rho**k)} for k in range(6)]
    result = {
        "schema": "ppa-branch-markov-probe/1",
        "status": "candidate-observation",
        "branches": [
            {"name": b["name"], "probability": str(b["probability"]), "V_factor": str(b["factor"])}
            for b in branches
        ],
        "weighted_factor": str(rho),
        "worst_branch_factor": str(worst_case),
        "initial_V": str(initial_v),
        "expected_V_bounds": rows,
        "interpretation": {
            "class_contract": "If sup_x sum_i p_i(x) a_i(x)=rho<1 and V(T_i(x))<=a_i(x)V(x), then E[V(X_k)]<=rho^k V(X_0).",
            "tail_bound": "P(sup_{j>=k} d(X_j,S)>=epsilon) <= rho^k V(X_0)/((1-rho) epsilon^2), under the same-domain and measurability conditions.",
            "advantage": "The weighted factor 5/8 is contractive while the worst branch factor 4 is expansive.",
            "boundary": "This is a finite exact probe. A theorem needs a measurable kernel, common zero set, integrability, domain invariance and a true DD residual budget.",
        },
    }
    assert rho == Fraction(5, 8)
    assert worst_case == Fraction(4, 1)
    output = Path(__file__).with_name("branch_markov_contraction.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
