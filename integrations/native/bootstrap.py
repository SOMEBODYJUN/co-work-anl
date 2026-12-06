"""Install the reproducible Linux CPython 3.12 pilot runtime into an isolated venv."""
import argparse
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import venv

ROOT = Path(__file__).resolve().parents[2]
LOCK = Path(__file__).with_name("requirements.lock")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--venv", type=Path, required=True)
    parser.add_argument("--wheelhouse", type=Path, help="Use only packages from this wheel directory.")
    args = parser.parse_args()
    if sys.version_info[:2] != (3, 12) or sys.platform != "linux" or platform.machine() != "x86_64":
        parser.error("this lock was resolved for Linux x86_64 with CPython 3.12")
    envdir = args.venv.resolve()
    if not (envdir / "pyvenv.cfg").exists():
        if envdir.exists() and any(envdir.iterdir()):
            parser.error("venv target already contains unrelated files")
        venv.EnvBuilder(with_pip=True, system_site_packages=False).create(envdir)
    with TemporaryDirectory(prefix=".pilot-build-", dir=envdir) as temp:
        install_environment(envdir, args.wheelhouse, temp)


def install_environment(envdir, wheelhouse, temp):
    py = envdir / "bin/python"
    env = {**os.environ, "PYTHONNOUSERSITE": "1", "TMPDIR": temp}
    env.pop("PYTHONPATH", None)

    def call(*args):
        subprocess.run([str(py), *args], cwd=ROOT, env=env, check=True)

    call("-c", "import sys; assert sys.version_info[:2] == (3, 12) and sys.prefix != sys.base_prefix")
    cfg = (envdir / "pyvenv.cfg").read_text().lower().replace(" ", "")
    if "include-system-site-packages=false" not in cfg:
        raise ValueError("choose a venv isolated from system-site-packages")
    locked = dict(line.split("==") for line in LOCK.read_text().splitlines() if line and not line.startswith("#"))
    install = ["-m", "pip", "install", "--disable-pip-version-check"]
    if wheelhouse:
        install.extend(["--no-index", "--find-links", str(wheelhouse.resolve())])
    # Legacy sdists in the pinned set need setuptools and wheel before metadata generation.
    call(*install, "-c", str(LOCK), *(f"{k}=={locked[k]}" for k in ("pip", "setuptools", "setuptools-scm", "wheel", "hatchling", "editables")))
    call(*install, "--no-build-isolation", "-r", str(LOCK))
    # This registers DocETL operation entry points against the selected checkout, independent of PyPI's version.
    call(*install, "--no-deps", "--no-build-isolation", "-e", str(ROOT / "integrations/upstream/docetl"))
    call("-m", "pip", "check")
    call("-c", "from integrations.native.common import pinned_commit; "
         "[pinned_commit(n) for n in ('docetl','langextract','LLMCode','content-analysis-plugin','aicoe','socialscikit')]; "
         "from integrations.native.docetl_runtime import runner_class; runner_class()")
    print(f"Isolated pilot interpreter: {py}")


if __name__ == "__main__":
    main()
