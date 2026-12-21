"""One 256² Set12 deblurring check with a pretrained CelebA-HQ diffusion prior."""
import argparse
import json
import platform
from pathlib import Path

import diffusers
import numpy as np
import torch

from benchmarks.data import load, prepare
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.denoisers.diffusion import _MODELS
from mdph_pnp.operators import make_operator
from mdph_pnp.solvers import MDPHPnPSolver


@torch.inference_mode()
def run(cache, device, threads):
    torch.set_num_threads(threads)
    seed, index, size, noise = 102, 2, 256, .01
    prepare(cache, ["photo"])
    x = load(cache, "photo", index, size).to(device)
    op = make_operator("blur", size, device=device)
    y = op.simulate(x, noise, seed)
    net = load_denoiser("diffusion256", cache, device=device)
    name = "ddpm-ema-celebahq-256"
    report = dict(model="google/" + name, revision=_MODELS[name][0],
                  task="blur", size=size, noise=noise, seed=seed, photo_index=index,
                  device=device, threads=threads, torch=torch.__version__,
                  diffusers=diffusers.__version__, shared_warmup_nfe=1,
                  platform=platform.system(), trials=[])
    net(y, .03)
    images = {"reference": x.cpu().numpy(), "blur": y.cpu().numpy()}
    for method in ("dpir", "drs1.6", "mdph"):
        solver = MDPHPnPSolver(op, net, method=method, noise=noise, lam=4., sigma=.03)
        result = solver.solve(y, max_nfe=5)
        trial = dict(method=method, nfe=result.nfe, elapsed_ms=result.elapsed_ms,
                     status=result.status, history=result.history)
        report["trials"].append(trial)
        images[method] = result.x.cpu().numpy()
        print(method, result.status, result.nfe, result.elapsed_ms, flush=True)
    if platform.system() == "Linux":
        import resource
        report["process_peak_rss_mib_before_metrics"] = resource.getrusage(
            resource.RUSAGE_SELF).ru_maxrss / 1024
    return report, images


def write_scores(report, images, path):
    from benchmarks.metrics import make_lpips, score

    metric = make_lpips("cpu")
    ref = torch.from_numpy(images["reference"])
    report["observation"] = score(torch.from_numpy(images["blur"]), ref, metric)
    for trial in report["trials"]:
        trial.update(score(torch.from_numpy(images[trial["method"]]), ref, metric))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(path)


def plot(report, images, folder):
    """Use the same intensity and absolute-error scales for all methods."""
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.colors import Normalize

    folder.mkdir(parents=True, exist_ok=True)
    ink, muted = "#192d3d", "#435f72"
    labels = ("Reference", "Measurement", "HQS · DDPM", "DRS · α = 1.6", "MDPH · DDPM")
    keys = ("reference", "blur", "dpir", "drs1.6", "mdph")
    scores = {trial["method"]: trial for trial in report["trials"]}
    scores["blur"] = report["observation"]
    norm = Normalize(0, 0.2)
    with plt.rc_context({"font.family": "DejaVu Sans", "pdf.fonttype": 42}):
        fig, axes = plt.subplots(2, 5, figsize=(12.5, 6.1))
        fig.subplots_adjust(left=.014, right=.986, top=.82, bottom=.035, hspace=.035, wspace=.032)
        fig.text(.015, .95, "Gaussian deblurring with a pretrained DDPM", fontsize=16,
                 fontweight="bold", color=ink)
        fig.text(.015, .906, "Set12  ·  03.png     /     256 × 256     /     "
                 "noise σ = 0.01     /     5 network evaluations per reconstruction",
                 fontsize=11, color=muted)
        for i, (ax, err, k, label) in enumerate(zip(axes[0], axes[1], keys, labels)):
            ax.set_axis_off()
            err.set_axis_off()
            ax.set_title(label, fontsize=11, fontweight="bold", color=ink, pad=6)
            clipped = images[k].clip(0, 1)
            ax.imshow(clipped, cmap="gray", vmin=0, vmax=1, interpolation="nearest")
            if i == 0:
                continue
            m = scores[k]
            heat = err.imshow(np.abs(clipped - images["reference"]), cmap="magma",
                              norm=norm, interpolation="nearest")
            err.text(0.5, -0.078, f"{m['psnr']:.2f} dB   /   {m['ssim']:.3f}   /   {m['lpips']:.3f}",
                     transform=err.transAxes, ha="center", color=ink, fontsize=10)
        legend = axes[1, 0]
        legend.text(.04, .80, "Absolute error", transform=legend.transAxes,
                    color=ink, fontsize=11, fontweight="bold")
        cb = fig.colorbar(heat, cax=legend.inset_axes([.04, .63, .87, .065]),
                          orientation="horizontal", extend="max",
                          ticks=[0, .05, .10, .15, .20])
        cb.outline.set_visible(False)
        cb.ax.tick_params(colors=muted, labelsize=9, length=3)
        legend.text(.04, .28, "Scores", transform=legend.transAxes, color=ink,
                    fontsize=11, fontweight="bold")
        legend.text(.04, .15, "PSNR  /  SSIM  /  LPIPS", transform=legend.transAxes,
                    color=muted, fontsize=10)
        for suffix in ("png", "pdf"):
            fig.savefig(folder / f"ddpm256.{suffix}", dpi=300, bbox_inches="tight", pad_inches=.09,
                        metadata={"CreationDate": None} if suffix=="pdf" else None)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path(".cache"))
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--out", type=Path, default=Path("results/diffusion256.json"))
    parser.add_argument("--figures", type=Path, default=Path("figures"))
    args = parser.parse_args()
    report, images = run(args.cache, args.device, args.threads)
    scratch = args.cache / "diffusion256"
    scratch.mkdir(parents=True, exist_ok=True)
    np.savez(scratch / "estimates.npz", **images)
    (scratch / "run.json").write_text(json.dumps(report, indent=2, allow_nan=False))
    write_scores(report, images, args.out)
    plot(report, images, args.figures)


if __name__ == "__main__":
    main()
