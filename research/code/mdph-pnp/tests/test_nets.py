"""Offline checks. Set MDPH_TEST_WEIGHTS to a populated cache for parity runs."""
import os
from pathlib import Path

import pytest
import torch

from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.denoisers.weights import WEIGHTS


def test_bilateral_constants_and_zero(tmp_path):
    d = load_denoiser("bilateral", tmp_path)
    constant = torch.full((17, 21), 0.5)
    torch.testing.assert_close(d(constant, 0.05), constant)
    impulse = torch.eye(13)
    torch.testing.assert_close(d(impulse, 0), impulse)
    assert not list(tmp_path.iterdir())


def test_bilateral_validation(tmp_path):
    d = load_denoiser("bilateral", tmp_path)
    with pytest.raises(ValueError):
        d(torch.zeros(10, 10), float("nan"))
    with pytest.raises(ValueError):
        d(torch.zeros(10, 10, 3), 0.05)
    with pytest.raises(ValueError):
        load_denoiser("unknown", tmp_path)


def test_corrupted_cache_fails_closed(tmp_path):
    (tmp_path / WEIGHTS["ffdnet"][1]).write_bytes(b"truncated checkpoint")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_denoiser("ffdnet", tmp_path)


@pytest.mark.parametrize("name", sorted(WEIGHTS))
def test_cached_weight_smoke(name):
    cache = os.environ.get("MDPH_TEST_WEIGHTS")
    if not cache:
        pytest.skip("Enable real checkpoint tests with MDPH_TEST_WEIGHTS")
    assert (Path(cache) / WEIGHTS[name][1]).is_file()
    net = load_denoiser(name, cache)
    assert not net.training and all(not p.requires_grad for p in net.parameters())
    generator = torch.Generator().manual_seed(48)
    sigma = (2 if name in ("spectral", "dncnn2") else 15) / 255
    x = (0.5 + torch.randn((41, 39), generator=generator) * sigma).requires_grad_()
    y = net(x, sigma)
    assert y.shape == x.shape
    assert (y - 0.5).square().mean() < (x - 0.5).square().mean()
    grad = torch.autograd.grad(y.sum(), x)[0]
    assert torch.isfinite(grad).all()
    if name not in ("ffdnet", "fdncnn", "drunet"):
        torch.testing.assert_close(net(x.detach(), 0), y.detach())
