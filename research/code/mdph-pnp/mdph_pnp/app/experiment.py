"""Shared execution path for the CLI and Streamlit. Score only after every solve."""
from dataclasses import asdict, dataclass
from io import BytesIO
import json
import math
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
from PIL import Image
import torch

from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.solvers import MDPHPnPSolver

METHODS = {"dpir": "DPIR", "drs1.6": "PnP-DRS · 1.6", "mdph": "MDPH-PnP"}
NETWORKS = {
    "ffdnet": "FFDNet · 快速",
    "drunet": "DRUNet",
    "fdncnn": "FDnCNN",
    "dncnn": "DnCNN · 15/255",
    "dncnn2": "DnCNN · 2/255",
    "spectral": "谱约束 DnCNN · 2/255",
    "diffusion": "扩散先验 · DDPM",
    "bilateral": "双边滤波 · 离线",
}
DEFAULT_CACHE = Path.home() / ".cache" / "mdph-pnp"


@dataclass(frozen=True)
class Config:
    denoiser: str = "bilateral"
    budget: int = 8
    lam: float = 4.
    sigma: float = .03
    noise: float = .01
    device: str = "cpu"
    hybrid: bool = False
    adaptive_budget: int | None = None
    hqs_lam: float | None = None

    def __post_init__(self):
        if self.adaptive_budget is not None and not 1 <= self.adaptive_budget <= self.budget:
            raise ValueError("自适应组的调用预算需要在 1 和基线预算之间。")
        if self.hqs_lam is not None and not 0 < self.hqs_lam < math.inf:
            raise ValueError("HQS 乘子必须为正有限数。")
        if self.denoiser not in NETWORKS or not 1 <= self.budget <= 100:
            raise ValueError("请选择可用的去噪器及 1–100 次网络调用。")
        if not all(math.isfinite(x) for x in (self.lam, self.sigma, self.noise)):
            raise ValueError("参数须为有限数。")
        if self.lam <= 0 or self.sigma <= 0 or self.noise <= 0:
            raise ValueError("λ、σ 和观测噪声标准差应大于零。")


def reconstruct(op, y, denoiser, config):
    """All compared methods see the same measurements, operator and denoiser."""
    solutions = {}
    with torch.inference_mode():
        for method in METHODS:
            chosen = "hybrid" if config.hybrid and method == "mdph" else method
            lam = config.hqs_lam if method == "dpir" and config.hqs_lam is not None else config.lam
            nfe = config.adaptive_budget if method == "mdph" and config.adaptive_budget else config.budget
            solver = MDPHPnPSolver(op, denoiser, method=chosen, lam=lam,
                                   sigma=config.sigma, noise=config.noise)
            solutions[chosen] = solver.solve(y, max_nfe=nfe)
    return solutions


def array(tensor):
    return tensor.detach().cpu().numpy().copy()


def score(image, reference):
    if reference is None or not np.isfinite(image).all():
        return {}
    from skimage.metrics import structural_similarity

    display = image.clip(0, 1)
    mse = np.square(display.astype(float) - reference).mean()
    return {
        "psnr_db": -10 * math.log10(mse) if mse > 0 else "infinity",
        "ssim": float(structural_similarity(reference, display, data_range=1)),
    }


def clean(obj):
    """Save nonfinite diagnostics as JSON null, while retaining the failure status."""
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean(x) for x in obj]
    if isinstance(obj, np.generic):
        return clean(obj.item())
    if isinstance(obj, float) and not math.isfinite(obj):
        return None
    return obj


@dataclass
class Run:
    images: dict
    info: dict


def compare(acquisition, config, cache=DEFAULT_CACHE):
    if config.device.startswith("cuda") and not torch.cuda.is_available():
        raise ValueError("CUDA 不可用，请选择 CPU。")
    cache = Path(cache).expanduser()
    if config.denoiser == "diffusion" and acquisition.info["size"] != 32:
        raise ValueError("演示使用 CIFAR-10 预训练 DDPM。请选择 32 × 32 的重建尺寸。")
    denoiser = load_denoiser(config.denoiser, cache, device=config.device)
    op, y = acquisition.operator, acquisition.y
    solutions = reconstruct(op, y, denoiser, config)
    images = {"observation": array(op.init(y)), "y": array(y)}
    if hasattr(op, "mask"):
        images["mask"] = array(op.mask)
    if acquisition.reference is not None:
        images["reference"] = array(acquisition.reference)
    metrics = {"observation": score(images["observation"], images.get("reference"))}
    for method, result in solutions.items():
        images[method] = array(result.x)
        row = dict(status=result.status, nfe=result.nfe, elapsed_ms=result.elapsed_ms,
                   history=result.history)
        if result.status not in ("diverged", "nonfinite"):
            row.update(score(images[method], images.get("reference")))
        metrics[method] = clean(row)
    # Count actual measurements only. This audit runs after every solve and never
    # enters a controller decision, including on uploaded observations.
    for key in metrics:
        if metrics[key].get("status") in ("diverged", "nonfinite"):
            continue
        estimate = torch.from_numpy(images[key]).to(y.device)
        residual = op.forward(estimate) - y
        if "mask" in images:
            residual = residual[op.mask]
        rms = torch.linalg.vector_norm(residual).item() / math.sqrt(residual.numel())
        metrics[key]["data_residual_rms"] = clean(rms)
    info = dict(acquisition=acquisition.info, config=asdict(config), metrics=metrics)
    return Run(images, info)


def display_image(image):
    return np.rint(image.clip(0, 1) * 255).astype(np.uint8)


def heatmap(image, reference):
    """Fixed absolute-error color axis [0, 0.2], shared across comparisons."""
    palette = np.array([[10, 20, 42], [26, 75, 111], [35, 178, 168],
                        [252, 212, 117], [248, 102, 68]], dtype=float)
    delta = np.abs(image.clip(0, 1) - reference).clip(0, .2)
    scale = np.linspace(0., .2, len(palette))
    return np.stack([np.interp(delta, scale, ch) for ch in palette.T],
                    axis=2).astype(np.uint8)


def archive(run):
    result = BytesIO()
    with ZipFile(result, "w", compression=ZIP_DEFLATED) as z:
        z.writestr("run.json", json.dumps(run.info, ensure_ascii=False, indent=2, allow_nan=False))
        for key, img in run.images.items():
            buf = BytesIO()
            np.save(buf, img, allow_pickle=False)
            z.writestr(key + ".npy", buf.getvalue())
            if key in ("y", "mask") or not np.isfinite(img).all():
                continue
            png = BytesIO()
            Image.fromarray(display_image(img)).save(png, format="PNG")
            z.writestr(key + ".png", png.getvalue())
            if "reference" in run.images and key != "reference":
                png = BytesIO()
                Image.fromarray(heatmap(img, run.images["reference"])).save(png, format="PNG")
                z.writestr(key + "_error.png", png.getvalue())
    return result.getvalue()
