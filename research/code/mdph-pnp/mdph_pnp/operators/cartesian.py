"""Single-coil Cartesian acquisition, real image space, unitary unshifted Fourier data."""
import math

import torch
from torch.fft import fft2, ifft2

from .base import PhysicsOperator


def _mask(size, acceleration, seed):
    if not math.isfinite(acceleration) or not 1 <= acceleration <= size:
        raise ValueError("acceleration must be in [1,size]")
    target = round(size / acceleration)
    mask = torch.zeros(size, dtype=torch.bool)
    mask[0] = True
    if target % 2 == 0:
        # Keep exactly the requested number of lines, including the Nyquist singleton.
        if size % 2 == 0:
            mask[size // 2] = True
        else:
            target -= 1
    pairs = (target - 1) // 2
    center = pairs // 4
    idx = torch.arange(1, (size - 1) // 2 + 1)
    mask[idx[:center]] = True
    if pairs > center:
        gen = torch.Generator().manual_seed(int(seed))
        remaining = idx[center:]
        weights = (1.0 + (remaining.double() / (0.15 * size)) ** 2).reciprocal()
        chosen = torch.multinomial(weights, pairs - center, generator=gen)
        mask[remaining[chosen]] = True
    mask[-idx] = mask[idx]
    return mask[:, None].expand(size, size).clone()


class CartesianMRI(PhysicsOperator):
    """Custom masks are unshifted, including DC at [0,0]."""

    complex_data = True

    def __init__(self, size, acceleration=4, device="cpu", seed=42, mask=None):
        super().__init__(size, device)
        if mask is None:
            mask = _mask(size, acceleration, seed)
        mask = torch.as_tensor(mask, device=self.device)
        if mask.shape != self.image_shape or not ((mask == 0) | (mask == 1)).all():
            raise ValueError("mask must be a binary square array matching the image")
        self.mask = mask.bool().clone()
        reverse = -torch.arange(size, device=self.device)
        opposite = self.mask[reverse[:, None], reverse[None, :]]
        # A*A on the real image domain uses conjugate-averaged weights.
        self._normal = (self.mask.float() + opposite.float()) / 2

    def forward(self, x):
        self._check(x)
        return fft2(x, norm="ortho") * self.mask

    def adjoint(self, y):
        self._check(y, observed=True)
        return ifft2(y * self.mask, norm="ortho").real

    def simulate(self, x, noise, seed=42):
        return super().simulate(x, noise, seed) * self.mask

    def prox(self, z, y, lam, warm=None):
        self._check_step(z, y, lam)
        num = fft2(z, norm="ortho") + lam * self.mask * y
        return ifft2(num / (1 + lam * self._normal.to(z.dtype)), norm="ortho").real
