#!/usr/bin/env python3
"""Small exploratory probe for single-valued and multi-root implicit steps."""

from __future__ import annotations

import json
import math
from pathlib import Path


def norm(vector: tuple[float, ...]) -> float:
    return math.sqrt(sum(value * value for value in vector))


def laplacian_step(x: tuple[float, float], lam: float) -> tuple[float, float]:
    """Solve (I + lam L)y=x for the two-node Laplacian L."""
    a = 1.0 + lam
    b = -lam
    determinant = a * a - b * b
    return ((a * x[0] - b * x[1]) / determinant,
            (-b * x[0] + a * x[1]) / determinant)


def laplacian_value(y: tuple[float, float]) -> tuple[float, float]:
    return (y[0] - y[1], y[1] - y[0])


def residual(x: tuple[float, float], y: tuple[float, float], w: tuple[float, float], lam: float) -> float:
    return norm((x[0] - y[0] - lam * w[0], x[1] - y[1] - lam * w[1]))


def single_valued_probe() -> dict:
    lam = 1.0
    x = (1.0, -1.0)
    y = laplacian_step(x, lam)
    w = laplacian_value(y)
    full = {
        "input": x,
        "output": y,
        "true_graph_value": w,
        "E": residual(x, y, w, lam),
        "s": lam * norm(w),
        "scope": "complete two-node Laplacian graph",
        "payload_units": 2,
    }

    paired = []
    for noise in (0.25, -0.25):
        noisy_x = (x[0] + noise, x[1] - noise)
        noisy_y = laplacian_step(noisy_x, lam)
        noisy_w = laplacian_value(noisy_y)
        paired.append({
            "noise": noise,
            "input": noisy_x,
            "output": noisy_y,
            "E": residual(noisy_x, noisy_y, noisy_w, lam),
            "s": lam * norm(noisy_w),
            "payload_units": 1,
        })
    mean_noise = sum(item["noise"] for item in paired) / len(paired)
    return {
        "lambda": lam,
        "full_precision": full,
        "antithetic_input_noise": {
            "samples": paired,
            "mean_noise": mean_noise,
            "mean_E": sum(item["E"] for item in paired) / len(paired),
            "mean_s": sum(item["s"] for item in paired) / len(paired),
            "note": "The perturbation is applied before solving the same graph. This is an observation, not a stochastic convergence proof.",
        },
    }


def multi_root_probe() -> dict:
    """Use F(y)={y-1,y+1} to expose two exact roots of one implicit step."""
    x = 0.0
    lam = 1.0
    roots = []
    for branch in (-1.0, 1.0):
        y = (x + lam * branch) / (1.0 + lam)
        w = y - branch
        e = abs(x - y - lam * w)
        roots.append({
            "branch_zero": branch,
            "output": y,
            "true_graph_value": w,
            "E": e,
            "scope": f"branch zero at {branch:+.0f}",
        })
    return {
        "input": x,
        "lambda": lam,
        "relation": "F(y)={y-1,y+1}",
        "roots": roots,
        "same_residual": all(root["E"] < 1e-12 for root in roots),
        "output_separation": abs(roots[0]["output"] - roots[1]["output"]),
        "note": "A zero residual does not select a branch. Scope and branch identity must travel with the certificate.",
    }


def main() -> int:
    result = {
        "schema": "ppa-implicit-probe/1",
        "status": "candidate-observation",
        "single_valued": single_valued_probe(),
        "multi_root": multi_root_probe(),
    }
    output = Path(__file__).with_name("two_node_implicit_probe.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
