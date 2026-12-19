#!/usr/bin/env python3
"""Deterministic checks for the distance-profile manuscript.

The analytic proofs are in the manuscript.  This script only checks displayed
identities and reproduces the scalar critical Chambolle--Pock asymptotic.
"""
from __future__ import annotations

import json
import math
from pathlib import Path


def affine_profile_check() -> dict[str, float]:
    # S = R x {0}, y=(1,0), v=(2,1/4), lambda=1.
    y_normal = 1.0
    v_normal = 0.25
    lam = 1.0
    vnorm2 = 2.0**2 + v_normal**2
    a2 = y_normal**2
    x_normal = y_normal + lam * v_normal
    t2 = x_normal**2
    s2 = lam * lam * vnorm2
    # H is affine, so bar_m is the exact secant slope.
    bar_m = (t2 / vnorm2 - lam * lam - a2 / vnorm2) / lam
    lhs = t2 - a2
    rhs = vnorm2 * lam * (lam + bar_m)
    return {
        "identity_error": abs(lhs - rhs),
        "L": math.sqrt(a2 / vnorm2) / lam,
        "Q": t2 / vnorm2,
        "ratio": math.sqrt(a2 / t2),
        "s": math.sqrt(s2),
    }


def sharp_branches() -> dict[str, float]:
    L = 4.0 / math.sqrt(65.0)
    sigma = 12.0 / 5.0
    kappa = 64.0 / 65.0
    A = math.sqrt(1.0 - kappa)
    b = (A + math.sqrt(A * A + 4.0 * sigma)) / 2.0
    e = L * math.sqrt((1.0 + 2.0 * sigma) / (1.0 + kappa + L * L))
    return {"root_branch": L * b, "energy_branch": e, "target": 0.8}


def saddle_step() -> float:
    alpha, a, kappa, r = 1.0, 5.0, 7.0, 0.5
    D = math.sqrt(alpha * alpha + kappa * kappa)
    P = D * D - a * a
    return (a / r - alpha + math.sqrt((a / r - alpha) ** 2 + P * (r ** -2 - 1.0))) / P


def solve_b(t: float) -> float:
    # 5 t = 5 b/4 + b^2/(4(1+b)); the left side is strictly increasing in b.
    lo, hi = 0.0, max(1.0, 5.0 * t)
    while 1.25 * hi + hi * hi / (4.0 * (1.0 + hi)) < 5.0 * t:
        hi *= 2.0
    for _ in range(90):
        mid = (lo + hi) / 2.0
        value = 1.25 * mid + mid * mid / (4.0 * (1.0 + mid))
        if value < 5.0 * t:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def critical_cp_check(iterations: int = 5000) -> dict[str, float]:
    # Start with z^0=1.  The sign alternates and t_k=|z^k|.
    z = 1.0
    lengths_u = 0.0
    lengths_v = 0.0
    tail = []
    previous_t = abs(z)
    previous_b = None
    for _ in range(iterations):
        t = abs(z)
        b = solve_b(t)
        next_t = b - 3.0 * t
        if next_t <= 0.0:
            raise AssertionError("critical recurrence left the positive branch")
        # u^+ = 3z, and v^+ has the same sign as z, while z^+ changes sign.
        if previous_b is not None:
            lengths_u += 3.0 * (previous_t + t)
            lengths_v += previous_b + b
        tail.append((len(tail) + 1) * next_t)
        z = -math.copysign(next_t, z)
        previous_t = t
        previous_b = b
    return {
        "scaled_t_last": tail[-1],
        "predicted_scaled_t": 5.0 / 16.0,
        "reciprocal_increment_last": 1.0 / abs(z) - 1.0 / previous_t,
        "partial_u_length": lengths_u,
        "partial_v_length": lengths_v,
    }


def main() -> None:
    out = {
        "affine_profile": affine_profile_check(),
        "sharp_branches": sharp_branches(),
        "saddle_lambda_joint": saddle_step(),
        "critical_cp": critical_cp_check(),
    }
    assert out["affine_profile"]["identity_error"] < 1e-12
    assert abs(out["sharp_branches"]["root_branch"] - 0.8) < 1e-12
    assert abs(out["sharp_branches"]["energy_branch"] - 0.8) < 1e-12
    assert abs(out["saddle_lambda_joint"] - 0.8597) < 1e-3
    assert abs(out["critical_cp"]["scaled_t_last"] - 5.0 / 16.0) < 2e-3
    path = Path(__file__).with_name("results.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    print("PASS: deterministic profile and critical-splitting checks")


if __name__ == "__main__":
    main()
