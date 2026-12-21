"""Offline denoiser diagnostics, isolated from reconstruction and stopping logic."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import torch
from torch.nn.attention import SDPBackend, sdpa_kernel

from benchmarks.data import load
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.denoisers.probes import probe_jacobian, probe_pairs

PRIORS = {
    "dncnn": 15/255, "drunet": 15/255, "fdncnn": 15/255, "ffdnet": 15/255,
    "dncnn2": 2/255, "spectral": 2/255,
    "realsn": 15/255, "plaincnn": 15/255, "realsn17": 15/255, "plain17": 15/255,
    "diffusion": 0.05,
}
OPERATING = {"ffdnet": (0.025, 0.035), "drunet": (0.025,), "diffusion": (0.04,)}
STRESS = {"fdncnn": (0.1, 0.2), "diffusion": (0.1, 0.2, 0.4)}
MARGIN = 0.001
SEED = 7301


def aggregate(pairs):
    # A witness must exceed the tolerance at all scales along the same direction.
    return {
        "rayleigh": min(max(r["rayleigh"] for r in samples) for samples in pairs.values()),
        "gain": max(min(r["gain"] for r in samples) for samples in pairs.values()),
        "firm_margin": min(max(r["firm_margin"] for r in samples) for samples in pairs.values()),
    }


def evaluate(name, cache, device, steps, archive=None, sigma_override=None, recheck=False):
    sigma = PRIORS[name] if sigma_override is None else sigma_override
    key_prefix = name
    if sigma_override is not None:
        digits = 2 if sigma >= 0.1 else 3
        key_prefix = f"{name}_{sigma:.{digits}f}"
    noise = sigma if sigma_override is None else 0.01
    size = 32 if name == "diffusion" else 64
    ref = load(cache, "photo", 0, size)
    noisy = ref + noise * torch.randn(ref.shape, generator=torch.Generator().manual_seed(SEED))
    x = noisy.clamp(0.01, 0.99).to(device)
    model = load_denoiser(name, cache, device)

    def fn(t):
        return model(t, sigma)

    arrays = {}
    if archive is None:
        stats, directions = probe_jacobian(fn, x, steps=steps, seed=SEED + 1)
        if stats["adjoint_max_error"] > 1e-4:
            raise ValueError(f"poor adjoint accuracy on {name}")
    else:
        stats = None
        directions = {key: torch.as_tensor(archive[f"{key_prefix}_{key}"], device=device)
                      for key in ("min_slope", "max_gain", "min_firm")}
    if recheck:
        x = x.double()
        model.double()
    pairs = {}
    for key, direction in directions.items():
        arrays[f"{key_prefix}_{key}"] = direction.cpu().numpy()
        pairs[key] = probe_pairs(
            fn, x, direction.to(x), radii=(0.001,) if recheck else (0.002, 0.001, 0.0005)
        )

    evidence = aggregate(pairs)
    violated = {
        "monotone": evidence["rayleigh"] < -MARGIN,
        "nonexpansive": evidence["gain"] > 1+MARGIN,
        "firmly_nonexpansive": evidence["firm_margin"] < -MARGIN,
    }
    row = dict(name=name, size=size, sigma=sigma, noise=noise, input_sha256=hashlib.sha256(
        x.contiguous().cpu().numpy().tobytes()).hexdigest(), jacobian=stats,
        pairs=pairs, conservative_pairs=evidence, violations=violated)
    print(key_prefix, "direct", evidence, flush=True)
    return row, arrays


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path.home()/".cache/mdph-pnp")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--steps", type=int, default=14)
    parser.add_argument("--output", type=Path, default=Path("results"))
    parser.add_argument("--names", nargs="+", choices=PRIORS, default=list(PRIORS))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--operating", action="store_true", help="Scan typical benchmark denoiser levels.")
    mode.add_argument("--stress", action="store_true",
                        help="Explore mismatched, high denoiser levels on a low-noise input.")
    checks = parser.add_mutually_exclusive_group()
    checks.add_argument("--recheck64", action="store_true",
                        help="Reevaluate saved directions in double at radius 0.001.")
    checks.add_argument("--replay", action="store_true",
                        help="Only recompute finite differences with the saved directions.")
    args = parser.parse_args()
    torch.set_num_threads(1)
    args.output.mkdir(parents=True, exist_ok=True)
    if args.stress:
        prefix, levels = "probe_stress", STRESS
    elif args.operating:
        prefix, levels = "probe_operating", OPERATING
    else:
        prefix, levels = "probe", {name: (None,) for name in PRIORS}
    jobs = [(name, sigma) for name in args.names for sigma in levels.get(name, ())]
    if not jobs:
        parser.error(f"choose at least one prior from {list(levels)}")
    dest = args.output/("probes.json" if prefix == "probe" else prefix+".json")
    vectors = args.output/(prefix+"_directions.npz")
    archive = np.load(vectors, allow_pickle=False) if args.replay or args.recheck64 else None
    previous = {}
    if args.replay:
        previous = {(r["name"], r["sigma"]): r for r in json.loads(dest.read_text())["rows"]}
    rows, all_vectors = [], {}
    with sdpa_kernel(backends=[SDPBackend.MATH]):
        for name, sigma in jobs:
            row, arrays = evaluate(name, args.cache.expanduser(), args.device,
                                   args.steps, archive, sigma, args.recheck64)
            rows.append(row)
            all_vectors.update(arrays)
            if args.replay:
                stored = previous[name, row["sigma"]]
                if stored["input_sha256"] != row["input_sha256"]:
                    raise ValueError(f"probe input drift on {name}")
                if stored["violations"] != row["violations"]:
                    raise ValueError(f"witness classification drift on {name}")
                for key, expected in stored["conservative_pairs"].items():
                    if abs(row["conservative_pairs"][key] - expected) > MARGIN:
                        raise ValueError(f"pair statistic drift on {name}: {key}")
    if args.replay:
        print("Reproduced all requested finite-pair classifications.")
        return
    if args.recheck64:
        result = dict(torch=torch.__version__, device=args.device, dtype="float64", threads=1,
                      margin=MARGIN, sample="photo:0", seed=SEED, rows=rows)
        (args.output/(prefix+"_fp64.json")).write_text(
            json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8"
        )
        return
    np.savez_compressed(vectors, **all_vectors)
    data = dict(torch=torch.__version__, device=args.device, dtype="float32", threads=1,
                margin=MARGIN, sample="photo:0", seed=SEED, steps=args.steps, rows=rows)
    dest.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
