"""Verify the actual discrete operators, including non-Hermitian data."""
import pytest
import torch

from mdph_pnp.operators import CartesianMRI, CT, RadialMRI, SuperRes, make_operator


TASKS = ("mri4", "mri8", "ct30", "ct60", "blur", "motion", "sr2", "radial4", "radial8")


@pytest.mark.parametrize("task", TASKS)
@pytest.mark.parametrize("dtype", [torch.float64, torch.float32])
def test_adjoint_and_proximal_step(task, dtype):
    gen = torch.Generator().manual_seed(40)
    op = make_operator(task, 32)
    x = torch.randn(op.image_shape, generator=gen, dtype=dtype)
    ax = op.forward(x)
    y = torch.randn(ax.shape, generator=gen, dtype=ax.dtype)
    z = torch.randn(x.shape, generator=gen, dtype=dtype)
    tol = 1e-11 if dtype == torch.float64 else 5e-6
    err = abs((x * op.adjoint(y)).sum() - (ax.conj() * y).sum().real)
    assert err <= tol * ax.norm() * y.norm()
    assert ax.shape == y.shape == op.measurement_shape
    assert op.init(y).shape == x.shape
    # lam=0.5 gives a well-conditioned CG audit independent of the data route.
    u = op.prox(z, y, 0.5)
    assert u.dtype == x.dtype and u.shape == x.shape
    prox_tol = 2e-4 if task.startswith(("ct", "radial")) else tol
    assert op.prox_error(u, z, y, 0.5) < prox_tol
    assert torch.allclose(op.prox(z, y, 0.0), z, rtol=tol, atol=tol)
    with pytest.raises(ValueError):
        op.prox(z, y, -0.1)


def test_unpaired_mask_real_domain():
    mask = torch.zeros((27, 27), dtype=torch.bool)
    mask[:9] = True
    op = CartesianMRI(27, mask=mask)
    x = torch.linspace(0, 1, 27**2, dtype=torch.float64).view(27, 27)
    y = op.simulate(x, 0.1, 2026)
    assert torch.count_nonzero(y[~mask]) == 0
    assert torch.equal(y, op.simulate(x, 0.1, 2026))
    z = 1.0 - x
    u = op.prox(z, y, 12.0)
    assert op.prox_error(u, z, y, 12.0) < 1e-12


@pytest.mark.parametrize("acceleration", [4, 8])
def test_cartesian_pairing(acceleration):
    op = CartesianMRI(256, acceleration)
    assert op.mask[0].all()
    assert op.mask[:, 0].sum() == 256 // acceleration
    assert torch.equal(op.mask, op.mask[-torch.arange(256)])


@pytest.mark.parametrize("op", [CT(32, views=30), RadialMRI(32, acceleration=4)])
def test_warm_cg(op):
    gen = torch.Generator().manual_seed(617)
    z = torch.randn(op.image_shape, generator=gen, dtype=torch.float64)
    y = op.simulate(z.sin(), 0.01, 0)
    a = op.prox(z, y, 12.0)
    b = op.prox(z, y, 12.0, warm=a)
    assert op.prox_error(b, z, y, 12.0) < op.prox_error(a, z, y, 12.0)
    assert op.prox_error(b, z, y, 12.0) < 2e-3
    zero = torch.zeros_like(z)
    assert torch.equal(op.prox(zero, op.forward(zero), 2), zero)


@pytest.mark.parametrize("size", [17, 32])
def test_radial_against_direct_transform(size):
    gen = torch.Generator().manual_seed(122)
    op = RadialMRI(size)
    x = torch.randn(op.image_shape, generator=gen, dtype=torch.float64)
    axis = torch.arange(size) - size // 2
    i, j = torch.meshgrid(axis, axis, indexing="ij")
    phase = op.fy.flatten()[:, None] * i.flatten() + op.fx.flatten()[:, None] * j.flatten()
    exact = torch.exp(-2j * torch.pi * phase) @ x.flatten().cdouble() / size
    assert (op.forward(x).flatten() - exact).norm() / exact.norm() < 2e-5


def test_ct_geometry_and_normalization():
    op = CT(64, 60)
    gen = torch.Generator().manual_seed(156)
    x = torch.randn(op.image_shape, generator=gen, dtype=torch.float64)
    # The 0 degree projection integrates down columns and the 90 degree across rows.
    projections = op.forward(x) / op.scale
    axis = torch.arange(op.bins) - op.bins // 2
    pixels = torch.arange(op.size) - (op.size - 1) / 2
    torch.testing.assert_close(projections.sum(1), x.sum().expand(op.views))
    torch.testing.assert_close((projections[0] * axis).sum(), (x.sum(0) * pixels).sum())
    torch.testing.assert_close((projections[30] * axis).sum(), (x.sum(1) * pixels).sum())
    assert op.forward(x).norm() <= x.norm()


@pytest.mark.parametrize("task", ("blur", "motion", "sr2"))
def test_optics_preserve_constant(task):
    op = make_operator(task, 48)
    x = torch.ones(op.image_shape)
    torch.testing.assert_close(op.forward(x), x.new_ones(op.measurement_shape))


def test_invalid_geometry():
    with pytest.raises(ValueError):
        SuperRes(17, 2)
    with pytest.raises(ValueError):
        CartesianMRI(32, mask=torch.eye(33))
    with pytest.raises(ValueError):
        CT(32, 0)
    with pytest.raises(ValueError):
        make_operator("unknown", 32)
