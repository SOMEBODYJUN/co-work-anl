"""Exercise two genuine DDPM denoisers on a held-out Set12 image (one call)."""
import argparse
import json
import math
from pathlib import Path
from time import perf_counter

import diffusers
import torch
from skimage.metrics import structural_similarity

from benchmarks.data import load, prepare
from mdph_pnp.denoisers.diffusion import _MODELS, load_diffusion


def _metrics(reference, estimate):
    estimate = estimate.clamp(0, 1)
    return {
        "psnr_db": -10 * math.log10(float((reference - estimate).square().mean())),
        "ssim": float(structural_similarity(reference.numpy(), estimate.numpy(), data_range=1.0)),
    }


@torch.inference_mode()
def measure(name, size, cache, device):
    sigma = 0.05
    seed = 7
    index = 2
    x = load(cache, "photo", index, size)
    noise = torch.randn(x.shape, generator=torch.Generator().manual_seed(seed))
    observation = x + sigma * noise
    model = load_diffusion(cache, device, name=name)
    z = observation.to(device)
    if z.is_cuda:
        torch.cuda.synchronize(device)
    start = perf_counter()
    estimate = model(z, sigma)
    if z.is_cuda:
        torch.cuda.synchronize(device)
    elapsed = perf_counter() - start
    if estimate.shape != x.shape or not torch.isfinite(estimate).all():
        raise RuntimeError("invalid DDPM prediction")
    return {
        "model": "google/" + name,
        "revision": _MODELS[name][0],
        "photo_index": index, "size": size, "seed": seed, "sigma": sigma,
        "device": device, "threads": torch.get_num_threads(), "nfe": 1,
        "torch": torch.__version__, "diffusers": diffusers.__version__,
        "t": model.timestep(sigma), "matched_sigma": model.std[model.timestep(sigma)] / 2,
        "input": _metrics(x, observation), "output": _metrics(x, estimate.cpu()),
        "first_call_ms": 1000 * elapsed,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path(".cache"))
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--out", type=Path, default=Path("results/diffusion_smoke.json"))
    args = parser.parse_args()
    torch.set_num_threads(args.threads)
    prepare(args.cache, ["photo"])
    rows = [measure(model, size, args.cache, args.device) for model, size in
            (("ddpm-cifar10-32", 32), ("ddpm-ema-celebahq-256", 256))]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(rows, allow_nan=False, indent=2) + "\n")
    print(args.out)
