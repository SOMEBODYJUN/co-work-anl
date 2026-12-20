#!/usr/bin/env python3
"""Deterministic checks for the complete nonlinear skew-coupled VI."""
from __future__ import annotations
import json, math
from pathlib import Path

MU, BETA, GAMMA, LAM = 1.0, 1.0, 3.0, 0.5
RHO_H = 1.0 / math.sqrt((1 + LAM * MU) ** 2 + (LAM * GAMMA) ** 2)
RHO_SC = 1.0 / (1 + LAM * MU)

def output_radius(x_radius: float) -> float:
    def value(r: float) -> float:
        g = MU + BETA * r * r
        return r * math.sqrt((1 + LAM * g) ** 2 + (LAM * GAMMA) ** 2)
    lo, hi = 0.0, max(1.0, x_radius)
    while value(hi) < x_radius:
        hi *= 2.0
    for _ in range(120):
        mid = (lo + hi) / 2.0
        if value(mid) < x_radius:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0

def curvature_witness():
    mu = gamma = lam = 1.0
    L = 1.0 / math.sqrt(mu * mu + gamma * gamma)
    kappa = gamma * gamma / (mu * mu + gamma * gamma)
    curvature_rate = L / math.sqrt(1.0 + kappa + L * L)
    scalar_rate = L / math.sqrt(1.0 + L * L)
    return {"curvature_rate": curvature_rate, "scalar_rate": scalar_rate}


def run(r0=2.0, eps=1e-8):
    radius = r0
    ratios = []
    steps = 0
    while radius > eps:
        nxt = output_radius(radius)
        ratios.append(nxt / radius)
        radius = nxt
        steps += 1
    return {
        "rho_H": RHO_H,
        "rho_scalar": RHO_SC,
        "rho_observed_max": max(ratios),
        "steps_actual": steps,
        "steps_H_certificate": math.ceil(math.log(r0 / eps) / (-math.log(RHO_H))),
        "steps_scalar_certificate": math.ceil(math.log(r0 / eps) / (-math.log(RHO_SC))),
        "final_radius": radius,
    }

if __name__ == "__main__":
    out = run()
    out["nontrivial_zero_set"] = curvature_witness()
    assert out["rho_observed_max"] <= out["rho_H"] + 1e-12
    assert out["rho_H"] < out["rho_scalar"]
    assert out["steps_H_certificate"] == 26
    assert out["steps_scalar_certificate"] == 48
    assert abs(out["nontrivial_zero_set"]["curvature_rate"] - 0.5) < 1e-12
    assert out["nontrivial_zero_set"]["curvature_rate"] < out["nontrivial_zero_set"]["scalar_rate"]
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    print("PASS: complete nonlinear resolvent and same-oracle rate checks")
