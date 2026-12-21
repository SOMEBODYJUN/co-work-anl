"""Independent checks of adjoints, normal equations and radial interpolation."""
import argparse
import json
from pathlib import Path

import torch

from benchmarks.data import load, prepare
from mdph_pnp.operators import RadialMRI, make_operator


def direct_error(op, x):
    """Compare 32 uniformly spaced measurement indices with the direct Fourier sum."""
    n = x.shape[0]
    j = torch.arange(n, device=x.device) - n // 2
    yy, xx = torch.meshgrid(j, j, indexing="ij")
    idx = torch.linspace(0, op.fy.numel() - 1, 32, device=x.device).long()
    phase = (op.fy.flatten()[idx, None] * yy.flatten()
             + op.fx.flatten()[idx, None] * xx.flatten())
    exact = torch.exp(-2j * torch.pi * phase) @ x.flatten().cdouble() / n
    samples = op.forward(x).flatten()[idx]
    return float((samples - exact).norm() / exact.norm())


@torch.no_grad()
def audit(cache, task, family, size, device):
    op = make_operator(task, size, device=device, seed=42)
    x = load(cache, family, 2, size).to(device=device, dtype=torch.float64)
    gen = torch.Generator().manual_seed(23)
    z = torch.randn(x.shape, generator=gen, dtype=x.dtype).to(device)
    ax = op.forward(z)
    v = torch.randn(ax.shape, generator=gen, dtype=ax.dtype).to(device)
    adj_err = float(abs((ax.conj() * v).sum().real - (z * op.adjoint(v)).sum())
                    / (ax.norm() * v.norm()))
    row = dict(task=task, reference=family, index=2, size=size, noise=.01, mask_seed=42,
               noise_seed=33, adjoint_seed=23, rel_adjoint=adj_err,
               measurements=list(ax.shape), cg_steps=getattr(op, "cg_steps", None))
    if isinstance(op, RadialMRI):
        row["rel_direct_32"] = direct_error(op, z)
    y = op.simulate(x, .01, seed=33)
    # The reconstruction inputs below are derived exclusively from measurements.
    start = op.init(y)
    row["normal_equations"] = []
    for lam in (4., 256.):
        u = op.prox(start, y, lam)
        record = dict(lam=lam, relative_residual=op.prox_error(u, start, y, lam))
        if hasattr(op, "cg_steps"):
            warm = op.prox(start, y, lam, warm=u)
            record["relative_after_restart"] = op.prox_error(warm, start, y, lam)
        row["normal_equations"].append(record)
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path, default=Path(".cache"))
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--out", type=Path, default=Path("results/physics_audit.json"))
    args = ap.parse_args()
    torch.set_num_threads(1)
    groups = {"mri": ["mri4", "mri8", "radial4", "radial8"],
              "ct": ["ct30", "ct60"], "photo": ["motion", "blur", "sr2"]}
    prepare(args.cache, list(groups))
    rows = [audit(args.cache, task, family, 256, args.device)
            for family in groups for task in groups[family]]
    args.out.parent.mkdir(exist_ok=True, parents=True)
    result = dict(device=args.device, torch_version=torch.__version__, dtype="float64", rows=rows)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
