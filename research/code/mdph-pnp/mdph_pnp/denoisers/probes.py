"""Matrix-free, offline tests on a frozen denoiser. Nothing here selects solver steps."""

from __future__ import annotations

from typing import Callable

import torch

TensorMap = Callable[[torch.Tensor], torch.Tensor]


def _dot(a: torch.Tensor, b: torch.Tensor) -> float:
    return float(torch.dot(a.flatten().double(), b.flatten().double()))


def pair_metrics(delta_x: torch.Tensor, delta_d: torch.Tensor) -> dict[str, float]:
    """Evaluate the three normalized two-point inequalities on actual differences."""
    if delta_d.shape != delta_x.shape or delta_x.is_complex() or delta_d.is_complex():
        raise ValueError("real differences of identical shape are required")
    if not torch.isfinite(delta_x).all() or not torch.isfinite(delta_d).all():
        raise ValueError("differences must be finite")
    denom = _dot(delta_x, delta_x)
    if denom <= 0:
        raise ValueError("distinct inputs required")
    slope = _dot(delta_x, delta_d) / denom
    gain_sq = _dot(delta_d, delta_d) / denom
    return {"rayleigh": slope, "gain": gain_sq**0.5, "firm_margin": slope - gain_sq}


def _linearize(fn: TensorMap, x: torch.Tensor) -> tuple[TensorMap, TensorMap]:
    # Reuse the same graph and activation pattern for all Jacobian products.
    x = x.detach().requires_grad_(True)
    f = fn(x)
    if f.shape != x.shape or f.is_complex() or not f.is_floating_point():
        raise ValueError("expected a real endomorphism")
    if not f.requires_grad:
        raise ValueError("the denoiser must allow gradients with respect to its input")
    cotangent = torch.ones_like(f, requires_grad=True)
    pullback = torch.autograd.grad(f, x, cotangent, create_graph=True)[0]

    def jvp(v):
        return torch.autograd.grad(pullback, cotangent, v.to(x), retain_graph=True)[0].detach()

    def vjp(v):
        return torch.autograd.grad(f, x, v.to(f), retain_graph=True)[0].detach()

    return jvp, vjp


@torch.enable_grad()
def probe_jacobian(
    fn: TensorMap, x: torch.Tensor, *, steps: int = 12, seed: int = 0
) -> tuple[dict[str, float | int], dict[str, torch.Tensor]]:
    """Search for bad directions. Ritz values concern a subspace, never global bounds.

    The first Krylov sequence uses the symmetric part of J, the second J.T @ J.
    All orthogonalizations and small eigenproblems use float64. The network
    keeps its original precision and computes matrix products via autodiff.
    """
    if x.numel() < 2 or not x.is_floating_point() or not torch.isfinite(x).all():
        raise ValueError("expected a finite real tensor with at least two entries")
    if steps < 2:
        raise ValueError("at least two Krylov steps required")
    x = x.detach()
    jvp, vjp = _linearize(fn, x)
    rng = torch.Generator(device="cpu").manual_seed(seed)
    basis = []
    images = []
    adjoint_images = []
    for mode, count in (("sym", steps), ("normal", max(2, steps // 2))):
        v = torch.randn(x.shape, generator=rng, dtype=torch.float64).to(x.device).flatten()
        for _ in range(count):
            if len(basis) == x.numel():
                break
            if basis:
                cols = torch.stack(basis, dim=1)
                for _ in range(2):
                    v -= cols @ (cols.T @ v)
            norm = torch.linalg.vector_norm(v)
            if not bool(torch.isfinite(norm)):
                raise ArithmeticError("nonfinite derivative or pivot")
            if norm < 1e-10:
                break
            v = v / norm
            jv = jvp(v.view_as(x)).double().flatten()
            jtv = vjp(v.view_as(x)).double().flatten()
            basis.append(v)
            images.append(jv)
            adjoint_images.append(jtv)
            if mode == "sym":
                v = (jv + jtv) / 2
            else:
                v = vjp(jv.view_as(x)).double().flatten()

    q = torch.stack(basis, dim=1)
    jq = torch.stack(images, dim=1)
    projected = q.T @ jq
    adjoint = torch.stack(adjoint_images, dim=1).T @ q
    adjoint_error = (projected - adjoint).abs().max()
    symmetric = (projected + projected.T) / 2
    gram = jq.T @ jq
    slope, svec = torch.linalg.eigh(symmetric)
    energy, gvec = torch.linalg.eigh(gram)
    firm, fvec = torch.linalg.eigh(symmetric - gram)
    skew = (projected - projected.T).abs()
    i, j = divmod(int(skew.argmax()), len(basis))
    stats = {
        "rank": len(basis),
        "adjoint_max_error": float(adjoint_error),
        "skew_max": float(skew[i, j]),
        "skew_dot_ij": float(projected[i, j]),
        "skew_dot_ji": float(projected[j, i]),
        "rayleigh_min": float(slope[0]),
        "rayleigh_max": float(slope[-1]),
        "gain_max": float(energy[-1].clamp_min(0).sqrt()),
        "firm_margin_min": float(firm[0]),
    }
    directions = {
        "min_slope": q @ svec[:, 0],
        "max_gain": q @ gvec[:, -1],
        "min_firm": q @ fvec[:, 0],
    }
    return stats, {name: v.view_as(x).to(x) for name, v in directions.items()}


@torch.no_grad()
def probe_pairs(
    fn: TensorMap,
    x: torch.Tensor,
    direction: torch.Tensor,
    *,
    radii: tuple[float, ...] = (0.002, 0.001, 0.0005),
) -> list[dict[str, float]]:
    """Test actual function values at two inputs, including at kinks of ReLU."""
    if direction.shape != x.shape or not radii or not torch.isfinite(direction).all():
        raise ValueError("expected a finite direction of input shape and nonempty radii")
    scale = direction.abs().max()
    if scale == 0 or min(radii) <= 0:
        raise ValueError("direction and radii must be nonzero, radii must be positive")
    unit = direction / scale
    rows = []
    for h in radii:
        plus, minus = x + h * unit, x - h * unit
        # Differences and reductions use double even for a float32 forward pass.
        diff = fn(plus).double() - fn(minus).double()
        values = pair_metrics(plus.double() - minus.double(), diff)
        rows.append({"radius_inf": h, **values})
    return rows
