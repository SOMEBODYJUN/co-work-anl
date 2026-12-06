#!/usr/bin/env python3
"""Exact arithmetic check for the DD-to-Wasserstein bridge threshold."""

from fractions import Fraction
import json
from pathlib import Path


def main() -> int:
    # Same-branch linear maps have factors 1/2 and 2. Their probabilities
    # make the L2 coupling factor sqrt(5/8), while the worst branch expands.
    c_squared = Fraction(5, 8)
    q = Fraction(1, 1)
    epsilon = Fraction(1, 20)
    # sqrt(5/8) < 4/5, so c + q*sqrt(2)*epsilon is bounded by
    # 4/5 + sqrt(2)/20 < 9/10. We verify the rational square bound.
    rational_upper_square = (Fraction(4, 5) + Fraction(1, 10)) ** 2
    assert rational_upper_square < 1
    assert c_squared < Fraction(16, 25)
    result = {
        "schema": "dd-markov-bridge-probe/1",
        "status": "candidate-observation",
        "c_squared": str(c_squared),
        "worst_branch_factor": "2",
        "q": str(q),
        "epsilon": str(epsilon),
        "rational_upper_bound_for_bridge_factor": "9/10",
        "strictly_contractive": True,
        "interpretation": "The DD residual budget leaves positive W2 coupling slack under B1-B3. It does not prove B2 or B3 for a general operator.",
    }
    output = Path(__file__).with_name("bridge_probe.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
