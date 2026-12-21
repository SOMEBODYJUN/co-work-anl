"""Offline only. The optimization modules have no dependency on this file."""
import hashlib
from pathlib import Path

import torch
from skimage.metrics import structural_similarity


def make_lpips(device="cpu"):
    import lpips
    # Only read the exact, packaged v0.1 calibration. Legacy PyTorch serialization.
    path = Path(lpips.__file__).parent / "weights" / "v0.1" / "squeeze.pth"
    if hashlib.sha256(path.read_bytes()).hexdigest() != "4a5350f23600cb79923ce65bb07cbf57dca461329894153e05a1346bd531cf76":
        raise ValueError("Expected lpips==0.1.4, calibrated SqueezeNet v0.1")
    net = lpips.LPIPS(net="squeeze", pretrained=False, verbose=False)
    state = torch.load(path, weights_only=False, map_location="cpu")
    if len(state) != 7 or set(state) - set(net.state_dict()):
        raise ValueError("Invalid LPIPS calibration")
    net.load_state_dict(state, strict=False)
    return net.eval().requires_grad_(False).to(device)


def psnr(x, ref):
    return -10 * (x.clamp(0,1) - ref).square().mean().clamp_min(1e-16).log10().item()


@torch.inference_mode()
def score(x, ref, metric):
    a, b = x.clamp(0,1), ref
    def color(t):
        return t.expand(1,3,-1,-1) * 2 - 1
    return dict(psnr=psnr(a,b), ssim=float(structural_similarity(
        a.cpu().numpy(),b.cpu().numpy(),data_range=1.)),
        lpips=float(metric(color(a),color(b)).item()))
