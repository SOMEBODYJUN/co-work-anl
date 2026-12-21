"""Inference-only PnP solvers. All timings include rejected proposals."""
from dataclasses import dataclass
from time import perf_counter
import math

import torch

from ..controller import MDPHController


@dataclass
class Reconstruction:
    x: torch.Tensor
    nfe: int
    elapsed_ms: float
    status: str
    history: list[dict]
    snapshots: dict[int, torch.Tensor]


def sync(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


class Anderson:
    """Constrained ridge LS, affine mixing of relaxed fixed-point images."""

    def __init__(self, memory):
        self.memory = memory
        self.z, self.r = [], []

    def mix(self, z, r, alpha):
        self.z.append(z)
        self.r.append(r)
        if len(self.z) > self.memory:
            self.z.pop(0)
            self.r.pop(0)
        if len(self.z) == 1:
            return z - alpha * r
        residuals = torch.stack(self.r).flatten(1)
        gram = residuals @ residuals.T
        ridge = gram.diag().mean().clamp_min(1e-20) * 1e-4
        gram.diagonal().add_(ridge)
        weights = torch.linalg.solve(gram, torch.ones_like(gram[0]))
        weights = weights / weights.sum()
        return (weights @ (torch.stack(self.z).flatten(1) - alpha * residuals)).view_as(z)


class MDPHPnPSolver:
    """A new solve resets all AA and safeguard state.

    Physics: init(y), prox(z,y,lam,warm=...). Denoiser: D(real_HW, sigma).
    'dpir' uses a finite-horizon geometric HQS schedule. The optional horizon
    fixes the continuation even when inspecting early prefixes.
    """
    def __init__(self, operator, denoiser, *, method="mdph", lam=4., sigma=.03, noise=.01,
                 cap=2.8, growth=1.18, aggressive_steps=10, horizon=None, sigma_start=.19):
        if method.startswith("drs"):
            alpha = float(method[3:])
            if not 0 < alpha <= 4:
                raise ValueError("Invalid fixed relaxation")
        elif method not in {"dpir","mdph","aa3","aa5","aa5fixed","hybrid","uncapped_guard_off"}:
            raise ValueError("Unknown method")
        if any(not math.isfinite(x) or x <= 0 for x in (lam, sigma, sigma_start)) or not 0 <= noise < math.inf:
            raise ValueError("Invalid data or noise scale")
        if horizon is not None and (not isinstance(horizon, int) or horizon < 1):
            raise ValueError("horizon must be a positive integer")
        self.method, self.op, self.denoiser = method, operator, denoiser
        self.lam, self.sigma, self.noise = lam, sigma, noise
        self.horizon, self.sigma_start = horizon, sigma_start
        self.options = dict(cap=cap, growth=growth, aggressive_steps=aggressive_steps)

    @torch.inference_mode()
    def solve(self, y, max_nfe=15, *, capture=()):
        if isinstance(max_nfe, bool) or not isinstance(max_nfe, int) or max_nfe < 1:
            raise ValueError("max_nfe must be a positive integer")
        if not torch.isfinite(y).all():
            raise ValueError("Measurement contains nonfinite values")
        capture = set(capture)
        sync(y.device)
        start = perf_counter()
        z = self.op.init(y)
        if not torch.isfinite(z).all():
            raise ValueError("Invalid initial reconstruction")
        out = z
        ctrl = MDPHController(**self.options)
        adaptive = self.method in ("mdph","hybrid","uncapped_guard_off")
        memory = {"aa3":3,"aa5":5,"aa5fixed":5,"hybrid":5}.get(self.method)
        aa = Anderson(memory) if memory else None
        warm = pending = None
        log, snapshots = [], {}
        status = "budget"
        first = None
        horizon = self.horizon or max_nfe
        for nfe in range(1,max_nfe+1):
            lam, sigma = self.lam, self.sigma
            hqs = self.method == "dpir"
            if hqs:
                frac = 1. if horizon == 1 else min(1.,(nfe-1)/(horizon-1))
                sigma *= (self.sigma_start / self.sigma)**(1-frac)
                lam = min(1e6, self.lam * (sigma / max(self.noise,1/255))**2)
            u = self.op.prox(z,y,lam,warm=warm)
            arg = u if hqs else 2*u-z
            sync(y.device)
            before = perf_counter()
            w = self.denoiser(arg,sigma)
            sync(y.device)
            net_ms = (perf_counter()-before)*1000
            if w.shape != z.shape:
                raise ValueError("Denoiser must preserve image shape")
            r = z-w if hqs else u-w
            norm = float(torch.linalg.vector_norm(r))
            if first is None:
                first = max(norm,1e-6)
            before = perf_counter()
            rejected = bool(ctrl.reject(norm, pending is not None))
            alpha = eta = ema = None
            if rejected:
                z, warm = pending
                pending = None
                if aa is not None:
                    aa = Anderson(memory)
            elif not math.isfinite(norm):
                status = "nonfinite"
            elif norm > 100 * first:
                status = "diverged"
            else:
                warm, out = u, w
                pending = None
                if hqs:
                    z = w
                else:
                    if adaptive:
                        d = ctrl.choose(r,z-r,norm,nfe)
                        alpha, eta, ema = d.alpha,d.secant,d.ema
                    elif aa is not None:
                        alpha = 1.6 if self.method=="aa5fixed" else 1.
                    else:
                        alpha = float(self.method[3:])
                    if adaptive and self.method != "uncapped_guard_off" and (alpha > 1.8 or aa is not None):
                        pending = (z-ctrl.fallback*r,u)
                    z = aa.mix(z,r,alpha) if aa is not None else z-alpha*r
            sync(y.device)
            update_ms = (perf_counter()-before)*1000
            if nfe in capture:
                snapshots[nfe] = out
            log.append(dict(nfe=nfe, alpha=alpha, residual=norm if math.isfinite(norm) else None,
                            rejected=rejected, eta=eta, ema=ema, sigma=sigma, lam=lam,
                            net_ms=net_ms, update_ms=update_ms, elapsed_ms=(perf_counter()-start)*1000))
            if status != "budget":
                break
        return Reconstruction(out,nfe,log[-1]["elapsed_ms"],status,log,snapshots)
