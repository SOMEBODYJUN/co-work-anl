"""Grayscale noise priors. All inputs and outputs are single H by W images."""
import math
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F

from .weights import WEIGHTS, get_state


def _image(image, sigma):
    if image.ndim != 2 or not image.is_floating_point() or image.numel() == 0:
        raise ValueError("Expected a nonempty real floating point H by W tensor")
    if not math.isfinite(sigma) or sigma < 0:
        raise ValueError("Expected finite, nonnegative noise standard deviation")
    return image[None, None]


def _condition(image, sigma):
    return torch.cat((image, torch.full_like(image, sigma)), dim=1)


class _RyuPrior(nn.Module):
    """Inference architecture for the original and RealSN checkpoint pairs."""

    def __init__(self, depth):
        super().__init__()
        layers = []
        for i in range(depth):
            n_in = 1 if i == 0 else 64
            n_out = 1 if i == depth - 1 else 64
            layers.append(nn.Conv2d(n_in, n_out, 3, padding=1, bias=False))
            if depth == 17 and 0 < i < depth - 1:
                layers.append(nn.BatchNorm2d(64))
            if i < depth - 1:
                layers.append(nn.ReLU())
        self.dncnn = nn.Sequential(*layers)

    def forward(self, x, sigma):
        return x - self.dncnn(_image(x, sigma))[0, 0]


def _stack(first, last, depth):
    channels = [first] + [64] * (depth - 1) + [last]
    layers = []
    for i in range(depth):
        layers.append(nn.Conv2d(channels[i], channels[i + 1], 3, padding=1))
        if i + 1 < depth:
            layers.append(nn.ReLU())
    return nn.Sequential(*layers)


class FFDNet(nn.Module):
    """Grayscale noise-conditioned network with 2x pixel unshuffle."""

    def __init__(self):
        super().__init__()
        self.model = _stack(5, 4, 15)

    def forward(self, x, sigma):
        image = _image(x, sigma)
        h, w = x.shape
        if h % 2 or w % 2:
            image = F.pad(image, (0, w % 2, 0, h % 2), mode="replicate")
        packed = F.pixel_unshuffle(image, 2)
        noise = packed.new_full((1, 1, *packed.shape[-2:]), sigma)
        output = self.model(torch.cat((packed, noise), dim=1))
        return F.pixel_shuffle(output, 2)[0, 0, :h, :w]


class DnCNN(nn.Module):
    """Noise prediction with KAIR DnCNN or image prediction with FDnCNN."""

    def __init__(self, conditioned=False):
        super().__init__()
        self.conditioned = conditioned
        self.model = _stack(2, 1, 20) if conditioned else _stack(1, 1, 17)

    def forward(self, x, sigma):
        batch = _image(x, sigma)
        if self.conditioned:
            return self.model(_condition(batch, sigma))[0, 0]
        return x - self.model(batch)[0, 0]


class _MatchedDnCNN(nn.Module):
    """DeepInverse 20-layer residual denoiser at sigma=2/255."""

    def __init__(self):
        super().__init__()
        self.in_conv = nn.Conv2d(1, 64, 3, padding=1)
        self.conv_list = nn.ModuleList(nn.Conv2d(64, 64, 3, padding=1) for _ in range(18))
        self.out_conv = nn.Conv2d(64, 1, 3, padding=1)

    def forward(self, x, sigma):
        hidden = self.in_conv(_image(x, sigma)).relu()
        for conv in self.conv_list:
            hidden = conv(hidden).relu()
        return x + self.out_conv(hidden)[0, 0]


def _conv(n_in, n_out):
    return nn.Conv2d(n_in, n_out, 3, padding=1, bias=False)


class _Block(nn.Module):
    def __init__(self, width):
        super().__init__()
        self.res = nn.Sequential(_conv(width, width), nn.ReLU(), _conv(width, width))

    def forward(self, x):
        return x + self.res(x)


def _blocks(width):
    return [_Block(width) for _ in range(4)]


class DRUNet(nn.Module):
    """Four-scale residual U-Net matching the grayscale DPIR checkpoint."""

    def __init__(self):
        super().__init__()
        self.m_head = _conv(2, 64)
        self.m_body = nn.Sequential(*_blocks(512))
        for level, width in enumerate((64, 128, 256), start=1):
            down = nn.Conv2d(width, width * 2, kernel_size=2, stride=2, bias=False)
            up = nn.ConvTranspose2d(width * 2, width, kernel_size=2, stride=2, bias=False)
            setattr(self, f"m_down{level}", nn.Sequential(*_blocks(width), down))
            setattr(self, f"m_up{level}", nn.Sequential(up, *_blocks(width)))
        self.m_tail = _conv(64, 1)

    def forward(self, x, sigma):
        batch = _condition(_image(x, sigma), sigma)
        h, w = x.shape
        if h % 8 or w % 8:
            batch = F.pad(batch, (0, -w % 8, 0, -h % 8), mode="replicate")
        skips = [self.m_head(batch)]
        for down in (self.m_down1, self.m_down2, self.m_down3):
            skips.append(down(skips[-1]))
        features = self.m_body(skips[-1])
        for up in (self.m_up3, self.m_up2, self.m_up1):
            features = up(features + skips.pop())
        return self.m_tail(features + skips.pop())[0, 0, :h, :w]


class Bilateral(nn.Module):
    """Local 5x5 bilateral filter requiring only the package's torch runtime."""

    def forward(self, x, sigma):
        batch = _image(x, sigma)
        if sigma == 0:
            return x
        neighbors = F.pad(batch, (2, 2, 2, 2), mode="replicate").unfold(2, 5, 1).unfold(3, 5, 1)
        indices = torch.arange(-2, 3, device=x.device, dtype=x.dtype).square()
        space = (indices[:, None] + indices[None, :]) / (2 * 1.5**2)
        variation = ((neighbors - x[..., None, None]) / (2 * sigma)).square() / 2
        weights = torch.exp(-space - variation)
        return ((neighbors * weights).sum((-2, -1)) / weights.sum((-2, -1)))[0, 0]


def load_denoiser(name, cache="~/.cache/mdph-pnp", device="cpu"):
    """Load an evaluation-mode prior. Network weights stay frozen during inference."""
    cache = Path(cache).expanduser()
    if name in ("diffusion", "diffusion256"):
        from .diffusion import load_diffusion
        if name == "diffusion256":
            return load_diffusion(cache, device, name="ddpm-ema-celebahq-256")
        return load_diffusion(cache, device)
    if name == "bilateral":
        return Bilateral().to(device).eval()
    if name not in WEIGHTS:
        raise ValueError(f"Unknown prior {name!r}")
    with torch.device("meta"):
        if name in ("dncnn", "fdncnn"):
            net = DnCNN(conditioned=name == "fdncnn")
        elif name in ("plaincnn", "realsn", "plain17", "realsn17"):
            net = _RyuPrior(17 if name.endswith("17") else 4)
        elif name == "ffdnet":
            net = FFDNet()
        elif name == "drunet":
            net = DRUNet()
        else:
            net = _MatchedDnCNN()
    net.load_state_dict(get_state(name, cache), strict=True, assign=True)
    return net.eval().requires_grad_(False).to(device=device, memory_format=torch.channels_last)
