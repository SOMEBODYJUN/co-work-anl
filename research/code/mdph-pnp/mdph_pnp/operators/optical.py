"""Periodic convolution and blur followed by integer-factor decimation."""
import math
from numbers import Integral

import torch
import torch.nn.functional as F
from torch.fft import fft2, ifft2, ifftshift

from .base import PhysicsOperator


class Deblur(PhysicsOperator):
    def __init__(self, size, kind="gaussian", device="cpu", sigma=2.0):
        super().__init__(size, device)
        grid = torch.arange(size, dtype=torch.float64, device=device) - size // 2
        y, x = torch.meshgrid(grid, grid, indexing="ij")
        if kind == "gaussian":
            if not math.isfinite(sigma) or sigma <= 0:
                raise ValueError("sigma must be positive")
            support = torch.maximum(x.abs(), y.abs()) <= math.ceil(3 * sigma)
            psf = torch.exp(-(x.square() + y.square()) / (2 * sigma**2)) * support
        elif kind == "motion":
            t = math.pi / 6
            along = x * math.cos(t) + y * math.sin(t)
            across = y * math.cos(t) - x * math.sin(t)
            psf = (along.abs() <= 8.5) * torch.exp(-0.5 * (across / 0.55).square())
        else:
            raise ValueError("kind must be gaussian or motion")
        self.psf = psf / psf.sum()
        self._kernel = fft2(ifftshift(self.psf))
        self._kernel32 = self._kernel.cfloat()

    def _response(self, a):
        return self._kernel32 if a.dtype == torch.float32 else self._kernel

    def forward(self, x):
        self._check(x)
        return ifft2(fft2(x) * self._response(x)).real

    def adjoint(self, y):
        self._check(y, observed=True)
        return ifft2(fft2(y) * self._response(y).conj()).real

    def init(self, y):
        self._check(y, observed=True)
        return y.clone()

    def prox(self, z, y, lam, warm=None):
        self._check_step(z, y, lam)
        h = self._response(z)
        return ifft2((fft2(z) + lam * h.conj() * fft2(y)) / (1 + lam * h.abs().square())).real


class SuperRes(PhysicsOperator):
    """Convolution by a circular Gaussian followed by sampling at phase (0,0)."""

    def __init__(self, size, scale=2, device="cpu"):
        super().__init__(size, device)
        if not isinstance(scale, Integral) or scale < 2 or size % scale:
            raise ValueError("scale must be an integer >=2 dividing size")
        self.scale = scale
        self.blur = Deblur(size, device=device, sigma=1.2)
        m = size // scale
        self.measurement_shape = (m, m)
        self._eigs = self.blur._kernel.abs().square().reshape(scale, m, scale, m).mean((0, 2))

    def forward(self, x):
        return self.blur.forward(x)[::self.scale, ::self.scale]

    def adjoint(self, y):
        self._check(y, observed=True)
        up = y.new_zeros(self.image_shape)
        up[::self.scale, ::self.scale] = y
        return self.blur.adjoint(up)

    def init(self, y):
        self._check(y, observed=True)
        # Interpolate the recorded grid at its actual phase, with periodic endpoints.
        padded = F.pad(y[None, None], (0, 1, 0, 1), mode="circular")
        up = F.interpolate(padded, size=self.size + 1, mode="bicubic", align_corners=True)
        return up[0, 0, :-1, :-1]

    def prox(self, z, y, lam, warm=None):
        self._check_step(z, y, lam)
        # Solve in observation space, where AA* is a circular convolution.
        diff = y - self.forward(z)
        solved = ifft2(fft2(diff) / (1 + lam * self._eigs.to(z.dtype))).real
        return z + lam * self.adjoint(solved)
