"""Console entry point, with Streamlit imported only by the web subcommand."""
import argparse
import json
import os
from pathlib import Path
from zipfile import BadZipFile
import subprocess
import sys


def web(port, cache, headless):
    script = Path(__file__).with_name("web.py")
    env = dict(os.environ, MDPH_CACHE=str(cache.expanduser()))
    args = [sys.executable, "-m", "streamlit", "run", str(script),
            "--server.address=127.0.0.1", f"--server.port={port}",
            "--browser.gatherUsageStats=false", "--server.fileWatcherType=none",
            "--theme.base=light", "--theme.primaryColor=#056b60",
            "--theme.textColor=#142D3B", "--theme.backgroundColor=#FAFBFC",
            "--theme.secondaryBackgroundColor=#EDF2F5",
            "--client.toolbarMode=minimal"]
    if headless:
        args.append("--server.headless=true")
    return subprocess.call(args, env=env)


def main(argv=None):
    p = argparse.ArgumentParser(prog="mdph-recon", description="MDPH-PnP 本地重建工具")
    sub = p.add_subparsers(dest="command", required=True)
    gui = sub.add_parser("web", help="打开本地可视化应用")
    gui.add_argument("--port", type=int, default=8501)
    gui.add_argument("--headless", action="store_true")
    run = sub.add_parser("run", help="运行三种重建方法并保存结果")
    for parser in (gui, run):
        parser.add_argument("--cache", type=Path, default=Path(os.environ.get(
            "MDPH_CACHE", "~/.cache/mdph-pnp")))
    run.add_argument("--source", choices=("camera", "phantom", "ixi", "lodopab", "reference", "observed"), default="camera")
    run.add_argument("--input", type=Path, help="上传参考图或实测观测时必填")
    run.add_argument("--task", default="blur",
                     choices=("blur", "motion", "mri4", "mri8", "radial4", "radial8", "ct30", "ct60", "sr2", "kspace"))
    run.add_argument("--size", type=int, default=128)
    run.add_argument("--seed", type=int, default=42)
    run.add_argument("--nfe", type=int, default=8)
    run.add_argument("--noise", type=float, default=.01)
    run.add_argument("--sigma", type=float, default=.03)
    run.add_argument("--lam", type=float, default=4.)
    run.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    run.add_argument("--denoiser", choices=("ffdnet", "fdncnn", "dncnn", "dncnn2", "drunet", "spectral", "diffusion", "bilateral"),
                     default="bilateral")
    run.add_argument("--hybrid", action="store_true", help="使用 MDPH 和 Anderson 5 混合版")
    run.add_argument("--adaptive-budget", type=int, help="单独限制自适应方法调用预算")
    run.add_argument("--hqs-lam", type=float, help="单独设置几何退火的乘子")
    run.add_argument("--out", type=Path, default=Path("mdph-run.zip"))
    args = p.parse_args(argv)
    if args.command == "web":
        return web(args.port, args.cache, args.headless)
    from mdph_pnp.app.experiment import Config, archive, compare
    from mdph_pnp.app.inputs import BYTE_LIMIT, acquire

    if args.out.exists():
        p.error("输出文件已存在，请使用 --out 指定新路径。")
    if (args.source in {"reference", "observed"}) != (args.input is not None):
        p.error("仅 reference 和 observed 模式需要 --input。")
    try:
        config = Config(args.denoiser, args.nfe, args.lam, args.sigma, args.noise, args.device,
                        args.hybrid, args.adaptive_budget, args.hqs_lam)
        if args.input and args.input.stat().st_size > BYTE_LIMIT:
            raise ValueError("输入文件需小于 16 MiB。")
        content = args.input.read_bytes() if args.input else None
        observation = acquire(args.source, args.task, args.size, args.noise,
                              args.seed, args.device, content, cache=args.cache)
        result = compare(observation, config, args.cache)
        payload = archive(result)
        with args.out.open("xb") as f:
            f.write(payload)
    except (ValueError, RuntimeError, OSError, ImportError, BadZipFile, EOFError) as exc:
        p.error(str(exc))
    summary = {name: {k:v for k,v in entry.items() if k != "history"}
               for name, entry in result.info["metrics"].items()}
    print(json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False))
    print(args.out.resolve())
    return 1 if any(m.get("status") in ("diverged", "nonfinite") for m in summary.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
