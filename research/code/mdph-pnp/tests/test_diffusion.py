"""Offline checks for the single-prediction DDPM adapter."""

import pytest
import torch

from mdph_pnp.denoisers.diffusion import SingleStepDDPM, _prepare, load_diffusion


class NoisePredictor(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.calls = 0

    def forward(self, x, t, *, return_dict):
        self.calls += 1
        self.input = x
        self.t = t
        assert not return_dict
        return (torch.tensor([0.25, 0.5, 0.75])[:, None, None].expand_as(x),)


def model():
    return SingleStepDDPM(NoisePredictor(), torch.tensor([0.99, 0.8, 0.5]), 8)


def test_single_call_noise_to_image_and_padding():
    prior = model()
    x = torch.linspace(0, 1, 35).view(5, 7).requires_grad_(True)
    prediction = prior(x, 0.25)
    assert prior.network.calls == 1
    assert prior.network.t == 1
    assert prior.network.input.shape == (1, 3, 8, 8)
    torch.testing.assert_close(prior.network.input[0, 0, :5, :7], (2 * x - 1) * 0.8**0.5)
    torch.testing.assert_close(prediction, x - 0.125)
    prediction.sum().backward()
    torch.testing.assert_close(x.grad, torch.ones_like(x))


@pytest.mark.parametrize("sigma", [-1.0, float("inf"), float("nan")])
def test_reject_bad_sigma(sigma):
    with pytest.raises(ValueError):
        model()(torch.zeros((8, 8)), sigma)


def test_nearest_effective_sigma_including_endpoints():
    prior = model()
    assert prior.timestep(0.0) == 0
    assert prior.timestep(0.24) == 1
    assert prior.timestep(0.47) == 2
    assert prior.timestep(5.0) == 2


def test_only_pinned_models(tmp_path):
    with pytest.raises(ValueError):
        load_diffusion(tmp_path, name="random")


def test_bad_download_cannot_replace_cached_bytes(tmp_path, monkeypatch):
    import io

    name = "ddpm-cifar10-32"
    folder = tmp_path / name
    folder.mkdir()
    original = folder / "config.json"
    original.write_bytes(b"old")
    monkeypatch.setattr("mdph_pnp.denoisers.diffusion.urlopen",
                        lambda *args, **kwargs: io.BytesIO(b"damaged"))
    with pytest.raises(ValueError, match="SHA-256"):
        _prepare(tmp_path, name)
    assert list(folder.iterdir()) == [original]
    assert original.read_bytes() == b"old"
