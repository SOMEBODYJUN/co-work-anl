"""Sparse-view 2D parallel-beam CT on a linearly interpolated detector grid."""
import math
from numbers import Integral

import torch

from .base import CGOperator


class CT(CGOperator):
    """Forward pixel splatting and its exactly matched discrete transpose."""

    def __init__(self, size, views=30, device="cpu", cg_steps=4):
        super().__init__(size, device, cg_steps)
        if not isinstance(views, Integral) or views < 1:
            raise ValueError("views must be a positive integer")
        self.views = views
        self.bins = 2 * math.ceil(size / math.sqrt(2)) + 1
        self.measurement_shape = (views, self.bins)
        t = torch.arange(views, device=device, dtype=torch.float64)[:, None] * (math.pi / views)
        axis = torch.arange(size, device=device, dtype=torch.float64) - (size - 1) / 2
        y, x = torch.meshgrid(axis, axis, indexing="ij")
        s = t.cos() * x.flatten() + t.sin() * y.flatten() + self.bins // 2
        self._i = s.long()
        self._j = self._i + 1
        frac = s - self._i
        self._a = 1.0 - frac
        self._b = frac
        rows = s.new_zeros(self.measurement_shape)
        rows.scatter_add_(1, self._i, self._a)
        rows.scatter_add_(1, self._j, self._b)
        # A nonnegative matrix satisfies norm_2^2 <= norm_1 * norm_inf.
        self.scale = (views * rows.max().item()) ** -0.5
        self._a.mul_(self.scale)
        self._b.mul_(self.scale)
        self._a32 = self._a.float()
        self._b32 = self._b.float()

    def _weights(self, x):
        return (self._a32, self._b32) if x.dtype == torch.float32 else (self._a, self._b)

    def forward(self, x):
        self._check(x)
        a, b = self._weights(x)
        out = x.new_zeros(self.measurement_shape)
        out.scatter_add_(1, self._i, a * x.flatten())
        out.scatter_add_(1, self._j, b * x.flatten())
        return out

    def adjoint(self, y):
        self._check(y, observed=True)
        a, b = self._weights(y)
        v = y.gather(1, self._i).mul_(a)
        v.addcmul_(y.gather(1, self._j), b)
        return v.sum(0).view(self.image_shape)

    def init(self, y):
        """Ramp-filtered backprojection with 2x zero padding and Hann window."""
        self._check(y, observed=True)
        n = 2 * self.bins
        f = torch.fft.rfftfreq(n, device=y.device, dtype=y.dtype)
        h = f * (1.0 + torch.cos(2 * math.pi * f)) / 2
        fy = torch.fft.irfft(torch.fft.rfft(y, n=n) * h, n=n)[..., :self.bins]
        return self.adjoint(fy) * (math.pi / (self.views * self.scale**2))
