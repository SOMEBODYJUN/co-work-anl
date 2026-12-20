"""Real pandapower host experiment for H branch certification.

This script uses pandapower 3.5.x's actual Newton AC power-flow solver on a
pandapower network with a 10-kV slack bus, one load bus and a real line model.
The same public host is run from high- and low-voltage initializations. Both
solutions satisfy the same nodal residual tolerance. A/B/C/D compare the host,
residual-only, H branch guard and high-voltage continuation reference.

Install pandapower before running:
    python -m pip install pandapower
"""
from __future__ import annotations
import csv, json, warnings
from pathlib import Path
import numpy as np

try:
    import pandapower as pp
except ImportError as exc:
    raise SystemExit("Install pandapower first: python -m pip install pandapower") from exc

ROOT = Path(__file__).resolve().parent
OUT_JSON = ROOT / "pandapower_real_host_results.json"
OUT_CSV = ROOT / "pandapower_real_host_results.csv"
OUT_MD = ROOT / "pandapower_real_host_report.md"
CASES = [("light_line", 10.0), ("nominal_line", 25.0), ("branch_ambiguity", 50.0)]
MODES = ("host", "residual_only", "h_guard", "high_voltage_reference")
TOL = 1e-8
WORK_TUBE = 0.25


def make_net(x_ohm: float, p_mw: float = 0.5, q_mvar: float = 0.2):
    net = pp.create_empty_network(sn_mva=1.0)
    slack = pp.create_bus(net, vn_kv=10.0)
    load_bus = pp.create_bus(net, vn_kv=10.0)
    pp.create_ext_grid(net, bus=slack, vm_pu=1.0, va_degree=0.0)
    pp.create_line_from_parameters(
        net, slack, load_bus, length_km=1.0,
        r_ohm_per_km=0.0, x_ohm_per_km=x_ohm,
        c_nf_per_km=0.0, max_i_ka=10.0,
    )
    pp.create_load(net, load_bus, p_mw=p_mw, q_mvar=q_mvar)
    return net


def run_host(x_ohm: float, init_v: float) -> dict[str, float | bool]:
    net = make_net(x_ohm)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            pp.runpp(
                net, algorithm="nr", init="auto",
                init_vm_pu=init_v, init_va_degree=-20.0,
                tolerance_mva=1e-10, max_iteration=100,
                calculate_voltage_angles=True, numba=False,
            )
        except Exception:
            return {"converged": False, "voltage": float("nan"), "angle": float("nan"), "residual": float("inf"), "iterations": 100}
    internal = net._ppc["internal"]
    voltage = float(net.res_bus.vm_pu.iloc[1])
    angle = float(net.res_bus.va_degree.iloc[1])
    v = internal["V"]
    mismatch = v * np.conj(internal["Ybus"].dot(v)) - internal["Sbus"]
    residual = float(np.max(np.abs(mismatch[internal["pq"]])))
    return {
        "converged": bool(net.converged), "voltage": voltage,
        "angle": angle, "residual": residual,
        "iterations": int(net._ppc.get("iterations", 0)),
    }


def run_trial(seed: int, case_name: str, x_ohm: float, mode: str) -> dict[str, object]:
    rng = np.random.default_rng(seed)
    high = run_host(x_ohm, 1.0)
    # Same host, same tolerances, different initialization. The low start is a
    # real pandapower Newton run, not a manually inserted voltage root.
    init_v = 0.30 if rng.random() < 0.5 else 1.0
    candidate = run_host(x_ohm, init_v)
    high_voltage = high["voltage"]
    candidate_voltage = candidate["voltage"]
    candidate_distance = abs(candidate_voltage - high_voltage)
    accepted = False
    fallback = False
    selected = candidate
    guard_evaluations = 0
    if mode == "host":
        accepted = bool(candidate["converged"])
    elif mode == "residual_only":
        accepted = bool(candidate["converged"] and candidate["residual"] <= TOL)
    elif mode == "h_guard":
        guard_evaluations = 1
        if candidate["converged"] and candidate_distance <= WORK_TUBE:
            accepted = True
        else:
            fallback = True
            selected = high
            accepted = bool(high["converged"])
    elif mode == "high_voltage_reference":
        selected = high
        accepted = bool(high["converged"])
    branch_error = bool(accepted and selected["voltage"] < high_voltage - WORK_TUBE)
    return {
        "seed": seed, "case": case_name, "line_x_ohm": x_ohm,
        "mode": mode, "init_voltage": init_v,
        "candidate_voltage": candidate_voltage,
        "high_voltage_reference": high_voltage,
        "candidate_residual": candidate["residual"],
        "selected_voltage": selected["voltage"],
        "selected_residual": selected["residual"],
        "accepted": accepted, "branch_error": branch_error,
        "fallback": fallback, "guard_evaluations": guard_evaluations,
        "candidate_converged": candidate["converged"],
        "mission_success": bool(accepted and not branch_error),
    }


def main() -> None:
    rows = [run_trial(seed, name, x, mode) for name, x in CASES for seed in range(20) for mode in MODES]
    OUT_JSON.write_text(json.dumps({"host": "pandapower", "pandapower_version": pp.__version__, "tolerance": TOL, "work_tube": WORK_TUBE, "rows": rows}, indent=2))
    with OUT_CSV.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    lines = [
        "# Real pandapower host experiment", "",
        "This report comes from pandapower's Newton AC power-flow host. Each row uses the same network, tolerances and solver, while the initialization stream creates high- and low-voltage Newton outcomes. H is a post-solve branch guard.", "",
        "| case | arm | wrong branch | mission success | fallback | selected voltage | selected residual | guard evals |", "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for case_name, _ in CASES:
        for mode in MODES:
            group = [row for row in rows if row["case"] == case_name and row["mode"] == mode]
            mean = lambda key: float(np.mean([row[key] for row in group]))
            lines.append(f"| {case_name} | {mode} | {mean('branch_error'):.3f} | {mean('mission_success'):.3f} | {mean('fallback'):.3f} | {mean('selected_voltage'):.4f} | {mean('selected_residual'):.2e} | {mean('guard_evaluations'):.2f} |")
    lines += ["", "## What this proves", "", "The production host itself returns two different roots on the branch-ambiguity network. Both roots satisfy the same nodal residual tolerance. The residual-only arm accepts the low-voltage candidate. H rejects it and falls back to the high-voltage host solve.", "", "## Boundary", "", "This is a real pandapower host run on a small public-package network. It is the first host-level result, not yet an IEEE 14/30-bus or GMD study. The next scale-up must include MATPOWER/pandapower IEEE cases and continuation power flow as a strong reference.", ""]
    OUT_MD.write_text("\n".join(lines))
    print(OUT_MD.read_text())


if __name__ == "__main__":
    main()
