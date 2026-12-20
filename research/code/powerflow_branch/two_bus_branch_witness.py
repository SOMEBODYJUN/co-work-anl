#!/usr/bin/env python3
"""Reproduce the two-bus AC power-flow multiple-root witness.

This script is a branch-ambiguity witness. It is deliberately not an H
certificate. A production experiment must add the high-voltage branch chart and
work-tube checks described in research/ppa/candidate_powerflow.md.
"""

from __future__ import annotations

import json
from math import cos, sin, sqrt
from pathlib import Path


X = 0.5
P = 0.5
Q = 0.2
TOL = 1.0e-12
MAX_IT = 100
INITIAL_GUESSES = ((1.0, 0.0), (0.25, -1.0))


def mismatch(v: float, delta: float) -> tuple[float, float]:
    return (
        v * sin(delta) / X + P,
        (v * v - v * cos(delta)) / X + Q,
    )


def jacobian(v: float, delta: float) -> tuple[tuple[float, float], tuple[float, float]]:
    return (
        (sin(delta) / X, v * cos(delta) / X),
        ((2.0 * v - cos(delta)) / X, v * sin(delta) / X),
    )


def newton(initial: tuple[float, float]) -> dict[str, object]:
    v, delta = initial
    for iteration in range(1, MAX_IT + 1):
        f1, f2 = mismatch(v, delta)
        norm = sqrt(f1 * f1 + f2 * f2)
        if norm <= TOL:
            return {
                "initial": list(initial),
                "root": [v, delta],
                "residual_norm": norm,
                "iterations": iteration - 1,
                "converged": True,
            }
        (a, b), (c, d) = jacobian(v, delta)
        determinant = a * d - b * c
        if abs(determinant) < 1.0e-14:
            break
        # Solve J * step = f and take x_new = x - step.
        dv = (d * f1 - b * f2) / determinant
        dd = (-c * f1 + a * f2) / determinant
        v -= dv
        delta -= dd
    f1, f2 = mismatch(v, delta)
    return {
        "initial": list(initial),
        "root": [v, delta],
        "residual_norm": sqrt(f1 * f1 + f2 * f2),
        "iterations": MAX_IT,
        "converged": False,
    }


def main() -> None:
    results = {
        "model": {
            "line_reactance": X,
            "active_load": P,
            "reactive_load": Q,
            "equations": [
                "V*sin(delta)/X + P = 0",
                "(V^2 - V*cos(delta))/X + Q = 0",
            ],
        },
        "solves": [newton(guess) for guess in INITIAL_GUESSES],
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
