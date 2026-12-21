"""Real square images with the real part of the complex measurement pairing."""
import math
from abc import ABC, abstractmethod
from numbers import Integral

import torch


class PhysicsOperator(ABC):
    """A fixed linear measurement map; the prior receives real, single-channel images."""

    def __init__(self, size, device="cpu"):
        if not isinstance(size, Integral) or isinstance(size, bool) or size < 4:
            raise ValueError("size must be an integer >= 4")
        self.size = int(size)
        self.device = torch.empty(0, device=device).device
        self.image_shape = (self.size, self.size)
        self.measurement_shape = self.image_shape

    def _check(self, a, *, observed=False):
        shape = self.measurement_shape if observed else self.image_shape
        if tuple(a.shape) != shape:
            raise ValueError(f"expected shape {shape}, got {tuple(a.shape)}")
        if a.device != self.device:
            raise ValueError(f"expected {self.device}, got {a.device}")
        allowed = (torch.float32, torch.float64)
        if observed and self.complex_data:
            allowed += (torch.complex64, torch.complex128)
        if a.dtype not in allowed:
            raise TypeError(f"invalid dtype {a.dtype}, expected one of {allowed}")

    complex_data = False

    def _check_step(self, z, y, lam):
        self._check(z)
        self._check(y, observed=True)
        if not math.isfinite(lam) or lam < 0:
            raise ValueError("lam must be finite and nonnegative")

    @abstractmethod
    def forward(self, x):
        """Return A x."""

    @abstractmethod
    def adjoint(self, y):
        """Return the real adjoint A* y."""

    @abstractmethod
    def prox(self, z, y, lam, warm=None):
        """Solve (I + lam A* A) u = z + lam A* y, exactly or by documented CG."""

    def init(self, y):
        return self.adjoint(y)

    def simulate(self, x, noise, seed=42):
        """Gaussian noise with RMS 'noise' per measured real or complex sample."""
        if not math.isfinite(noise) or noise < 0:
            raise ValueError("noise must be finite and nonnegative")
        signal = self.forward(x)
        # Generate on CPU to use the same noise sequence for CPU and CUDA.
        gen = torch.Generator(device="cpu").manual_seed(int(seed))
        noise_field = torch.randn(signal.shape, dtype=signal.dtype, device="cpu", generator=gen)
        return signal + noise * noise_field.to(signal.device)

    def prox_error(self, u, z, y, lam):
        """Relative residual of the normal equations; intended for offline auditing."""
        rhs = z + lam * self.adjoint(y)
        diff = u + lam * self.adjoint(self.forward(u)) - rhs
        return float(diff.norm() / rhs.norm().clamp_min(torch.finfo(z.dtype).eps))


class CGOperator(PhysicsOperator):
    """Deterministic CG budget. No image is cached across independent solves."""

    def __init__(self, size, device="cpu", cg_steps=4):
        super().__init__(size, device)
        if not isinstance(cg_steps, Integral) or cg_steps < 1:
            raise ValueError("cg_steps must be a positive integer")
        self.cg_steps = int(cg_steps)

    def prox(self, z, y, lam, warm=None):
        self._check_step(z, y, lam)
        if lam == 0:
            return z.clone()
        x = z if warm is None else warm
        self._check(x)
        r = z - x + lam * self.adjoint(y - self.forward(x))
        p = r
        rr = r.square().sum()
        # Mask exhausted directions on device; no per-iteration GPU synchronization.
        tiny = torch.finfo(rr.dtype).tiny
        for _ in range(self.cg_steps):
            h = p + lam * self.adjoint(self.forward(p))
            step = rr / (p * h).sum().clamp_min(tiny)
            x = x + step * p
            r = r - step * h
            new_rr = r.square().sum()
            p = r + (new_rr / rr.clamp_min(tiny)) * p
            rr = new_rr
        return x
