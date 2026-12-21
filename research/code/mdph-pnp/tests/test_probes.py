import pytest
import torch

from mdph_pnp.denoisers.probes import pair_metrics, probe_jacobian, probe_pairs


def test_krylov_reproduces_dense_spectrum_and_pair_witness():
    matrix = torch.tensor([[-0.3, 1.2], [-0.7, 1.7]], dtype=torch.float64)
    x = torch.tensor([0.4, 0.6], dtype=torch.float64)

    def denoise(v):
        return matrix @ v + 0.25

    stats, directions = probe_jacobian(denoise, x)
    sym = (matrix + matrix.T) / 2
    assert stats["rayleigh_min"] == pytest.approx(float(torch.linalg.eigvalsh(sym).min()))
    assert stats["gain_max"] == pytest.approx(float(torch.linalg.svdvals(matrix).max()))
    assert stats["firm_margin_min"] == pytest.approx(
        float(torch.linalg.eigvalsh(sym - matrix.T @ matrix).min())
    )
    assert stats["skew_max"] == pytest.approx(1.9)
    assert stats["adjoint_max_error"] < 1e-13
    for kind, target, key in (
        ("min_slope", "rayleigh_min", "rayleigh"),
        ("max_gain", "gain_max", "gain"),
        ("min_firm", "firm_margin_min", "firm_margin"),
    ):
        for row in probe_pairs(denoise, x, directions[kind]):
            assert row[key] == pytest.approx(stats[target], abs=1e-10)


def test_asymmetry_alone_is_not_a_violation():
    # A firm contraction with a non-symmetric Jacobian.
    matrix = torch.tensor([[0.5, -0.2], [0.2, 0.5]], dtype=torch.float64)
    x = torch.ones(2, dtype=torch.float64)
    stats, _ = probe_jacobian(lambda v: matrix @ v, x)
    assert stats["skew_max"] > 0.3
    assert stats["rayleigh_min"] > 0
    assert stats["gain_max"] < 1
    assert stats["firm_margin_min"] > 0


def test_uninformative_differences_are_rejected():
    with pytest.raises(ValueError):
        pair_metrics(torch.zeros(2), torch.ones(2))
    with pytest.raises(ValueError):
        probe_pairs(torch.sin, torch.ones(2), torch.zeros(2))
    with pytest.raises(ValueError):
        probe_jacobian(lambda u: u.detach(), torch.ones(2))
