"""A deterministic single epsilon-to-x0 prediction for plug-and-play methods."""
from __future__ import annotations

import hashlib
import math
import os
from bisect import bisect_left
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import torch
from torch import nn


# Pinned Hub revisions, configuration and weight hashes. No remote Python code.
_MODELS = {
    "ddpm-cifar10-32": (
        "267b167dc01f0e4e61923ea244e8b988f84deb80",
        {
            "config.json": "49579448cd5728fb83f14186de12464eee143d2f5dccb11b8e13744d712eae9d",
            "scheduler_config.json": "da5d9d26605d2aab854e8f2f2b26d3a407618de17b948bdb7d3846fb0561c7d3",
            "diffusion_pytorch_model.safetensors": "1558dbe3fb093b0857d473e376b711eeda1b186c557be5e85b3a56300cd49f0f",
        },
    ),
    "ddpm-ema-celebahq-256": (
        "4cb6117472e6e4f45c5afe606b101858c27c3802",
        {
            "config.json": "32b2f0534ffcea4231d844a85087e1fd67d8f4d067e41c2149c38b079d8afaf5",
            "scheduler_config.json": "af2d0e17f61f358ffe9e671f285334b9a01c3bc8740834e3709b1efd5a4cdae5",
            "diffusion_pytorch_model.bin": "3ec1b462abd49605d4f7cddfe453626e9aea1edc8c2449450a1c054efb863abf",
        },
    ),
}


def _digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _prepare(cache: Path, name: str) -> Path:
    revision, files = _MODELS[name]
    dest = cache / name
    dest.mkdir(parents=True, exist_ok=True)
    for filename, checksum in files.items():
        final = dest / filename
        if final.is_file() and _digest(final) == checksum:
            continue
        url = f"https://huggingface.co/google/{name}/resolve/{revision}/{filename}"
        with NamedTemporaryFile(delete=False, dir=dest) as tmp:
            staged = Path(tmp.name)
        try:
            with urlopen(url, timeout=120) as response, staged.open("wb") as stream:
                for chunk in iter(lambda: response.read(1 << 20), b""):
                    stream.write(chunk)
            if _digest(staged) != checksum:
                raise ValueError(f"Unexpected SHA-256 for {filename}")
            os.replace(staged, final)
        finally:
            staged.unlink(missing_ok=True)
    return dest


class SingleStepDDPM(nn.Module):
    """One deterministic UNet evaluation, no reverse chain or injected noise."""

    def __init__(self, network: nn.Module, alpha_bar: torch.Tensor, down_factor: int):
        super().__init__()
        self.network = network
        # Keep scalar lookups on CPU to avoid synchronizing the GPU per call.
        self.scales = tuple(math.sqrt(v) for v in alpha_bar.detach().cpu().tolist())
        self.std = tuple(math.sqrt(1 / (s * s) - 1) for s in self.scales)
        self.down_factor = down_factor

    def timestep(self, sigma: float) -> int:
        """Match the effective noise std after the [0,1] to [-1,1] conversion."""
        noise = 2 * float(sigma)
        if not math.isfinite(noise) or noise < 0:
            raise ValueError("Expected a finite nonnegative sigma.")
        idx = min(bisect_left(self.std, noise), len(self.std) - 1)
        if idx > 0 and noise - self.std[idx - 1] < self.std[idx] - noise:
            return idx - 1
        return idx

    def forward(self, x: torch.Tensor, sigma: float) -> torch.Tensor:
        if x.ndim != 2 or not x.is_floating_point() or x.numel() == 0:
            raise ValueError("Expected a nonempty real floating point H×W image.")
        t = self.timestep(sigma)
        h, w = x.shape
        rgb = (2 * x - 1).expand(1, 3, h, w)
        ph, pw = -h % self.down_factor, -w % self.down_factor
        if ph or pw:
            rgb = nn.functional.pad(rgb, (0, pw, 0, ph), mode="replicate")
        inp = (rgb * self.scales[t]).contiguous(memory_format=torch.channels_last)
        eps = self.network(inp, t, return_dict=False)[0]
        # Unclipped estimate in original units. The caller owns any display clipping.
        return x - (self.std[t] / 2) * eps[0, :, :h, :w].mean(0)


def load_diffusion(cache, device="cpu", *, name="ddpm-cifar10-32"):
    """Load a Google DDPM; accepts ddpm-cifar10-32 and ddpm-ema-celebahq-256."""
    if name not in _MODELS:
        raise ValueError(f"Unknown DDPM {name!r}, expected one of {tuple(_MODELS)}")
    from diffusers import DDPMScheduler, UNet2DModel

    path = _prepare(Path(cache), name)
    network = UNet2DModel.from_pretrained(
        str(path), local_files_only=True, low_cpu_mem_usage=False,
        use_safetensors=name == "ddpm-cifar10-32",
    )
    scheduler = DDPMScheduler.from_pretrained(str(path), local_files_only=True)
    if scheduler.config.prediction_type != "epsilon":
        raise ValueError("The denoiser needs a noise-predicting DDPM.")
    network.to(device=device, memory_format=torch.channels_last).requires_grad_(False)
    factor = 2 ** (len(network.config.block_out_channels) - 1)
    return SingleStepDDPM(network, scheduler.alphas_cumprod, factor).eval()
