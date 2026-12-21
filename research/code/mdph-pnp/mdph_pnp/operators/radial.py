"""Radial single-coil acquisition with a Kaiser–Bessel gridding approximation."""
import math
from numbers import Integral

import torch

from .base import CGOperator


def _taps(freq, n, width, beta):
    """Indices and unnormalized Kaiser–Bessel samples on a periodic DFT grid."""
    s = freq.flatten() * n
    offsets = torch.arange(1 - width // 2, 1 + width // 2, device=s.device)
    idx = torch.floor(s)[:, None].long() + offsets
    d = 2 * (idx - s[:, None]) / width
    w = torch.special.i0(beta * (1 - d.square()).clamp_min(0).sqrt()) / torch.special.i0(beta)
    return idx.remainder(n), w


class RadialMRI(CGOperator):
    """Off-grid samples in centered subject coordinates; DC repeats on every spoke."""

    complex_data = True

    def __init__(self, size, acceleration=4, device="cpu", cg_steps=8):
        super().__init__(size, device, cg_steps)
        if not isinstance(acceleration, Integral) or not 1 <= acceleration <= size:
            raise ValueError("acceleration must be an integer in [1,size]")
        nspokes = round(size / acceleration)
        self.measurement_shape = (nspokes, size)
        t = torch.arange(nspokes, device=device, dtype=torch.float64)[:, None] * (math.pi / nspokes)
        centered = torch.arange(size, device=device, dtype=torch.float64) - size // 2
        radius = centered / size
        self.fy = t.sin() * radius
        self.fx = t.cos() * radius
        self.grid = m = 2 * size
        self._slice = slice(m // 2 - size // 2, m // 2 - size // 2 + size)
        width = 6
        beta = centered.new_tensor(math.pi * math.sqrt((0.75 * width) ** 2 - 0.8))
        iy, wy = _taps(self.fy, m, width, beta)
        ix, wx = _taps(self.fx, m, width, beta)
        self._indices = (m * iy[:, :, None] + ix[:, None, :]).flatten()
        self._weights = (wy[:, :, None] * wx[:, None, :]).flatten()
        arg = (beta.square() - (math.pi * width * centered / m).square()).sqrt()
        ft = width * arg.sinh() / (arg * torch.special.i0(beta))
        self._corr = (m / size) / torch.outer(ft, ft)
        self._ramp = math.pi * (size / nspokes) * radius.abs()
        self._ramp[size // 2] = math.pi / (4 * nspokes)
        self._weights32 = self._weights.float()
        self._corr32 = self._corr.float()

    def _params(self, x):
        if x.real.dtype == torch.float32:
            return self._weights32, self._corr32
        return self._weights, self._corr

    def forward(self, x):
        self._check(x)
        weight, corr = self._params(x)
        a = x.new_zeros((self.grid, self.grid))
        a[self._slice, self._slice] = corr * x
        grid = torch.fft.fft2(torch.fft.ifftshift(a), norm="ortho").flatten()
        samples = grid.index_select(0, self._indices) * weight
        return samples.view(*self.measurement_shape, -1).sum(-1)

    def adjoint(self, y):
        self._check(y, observed=True)
        weight, corr = self._params(y)
        values = (y.reshape(-1, 1) * weight.view(y.numel(), -1)).flatten()
        grid = y.new_zeros(self.grid**2).scatter_add_(0, self._indices, values)
        u = torch.fft.fftshift(torch.fft.ifft2(grid.view(self.grid, self.grid), norm="ortho"))
        return corr * u.real[self._slice, self._slice]

    def init(self, y):
        return self.adjoint(y * self._ramp.to(y.real.dtype))
