#!/usr/bin/env python3
"""Prepare a local author run and return its current Work action."""
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CODE = ROOT / "tools/author_clone"
sys.path.insert(0, str(CODE))

from native_genagents import run_lock  # noqa: E402

RUNTIME = ROOT / ".runtime"
DEPENDENCIES = RUNTIME / "author-clone"
ENCODER = RUNTIME / "bge-small-zh"
ARCHIVE = ROOT / "articles.zip"
PREFLIGHT = """
from offline_runtime import deny_network
from author_context import reference_encoding
from native_genagents import QueueTransport, load_native
import sys
deny_network()
encoder, queue = sys.argv[1:]
Native = load_native(QueueTransport(queue, "gpt-6-astra"), encoder)
agent = Native()
agent.memory_stream._add_node(1, "observation", "本地编码器启动检查", 1, None)
assert len(next(iter(agent.memory_stream.embeddings.values()))) > 0
assert reference_encoding().encode_ordinary("作者上下文")
"""


def child_env(deps):
    return os.environ | {"PYTHONPATH": os.pathsep.join([str(CODE), str(deps)])}


def preflight(deps):
    with TemporaryDirectory(dir=RUNTIME) as queue:
        subprocess.run([sys.executable, "-c", PREFLIGHT, str(ENCODER), queue],
                       env=child_env(deps), check=True)


def install_runtime():
    with run_lock(RUNTIME):
        if DEPENDENCIES.is_dir():
            preflight(DEPENDENCIES)
            return
        with TemporaryDirectory(dir=RUNTIME) as temp:
            staging = Path(temp) / "deps"
            command = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                       "--target", str(staging), "--only-binary=:all:",
                       "-r", str(CODE / "requirements.txt")]
            wheels = ROOT / "wheels"
            if sys.version_info[:2] == (3, 12) and platform.machine() == "x86_64" and wheels.is_dir():
                command += ["--no-index", "--find-links", str(wheels)]
            subprocess.run(command, stdout=sys.stderr, check=True)
            preflight(staging)
            staging.rename(DEPENDENCIES)


def control(run, *args):
    subprocess.run([sys.executable, str(CODE / "author_work.py"), "--run", str(run), *args],
                   env=child_env(DEPENDENCIES), check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", type=Path, default=ROOT / "run")
    p.add_argument("--restore-plan", type=Path)
    p.add_argument("--preflight-only", action="store_true")
    args = p.parse_args()
    if sys.platform != "linux" or sys.version_info < (3, 11):
        p.error("Use a Linux Work environment with Python 3.11+ and libseccomp")
    try:
        install_runtime()
        if args.preflight_only:
            print(json.dumps({"preflight": "ok", "model_calls": 0}))
            return
        run = args.run.resolve()
        if (run / "run.json").is_file():
            if args.restore_plan:
                p.error("For an existing run, supply only --run. It already has run.json.")
        else:
            if not args.restore_plan and run.exists() and any(run.iterdir()):
                p.error("Directory contains existing work. Find its run.json before continuing.")
            options = ["--restore-plan", str(args.restore_plan.resolve())] if args.restore_plan else []
            control(run, "init", "--archive", str(ARCHIVE), *options)
        control(run, "next")
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        p.exit(1, f"启动停止，未派发工作者。详情：{error}\n")


if __name__ == "__main__":
    main()
