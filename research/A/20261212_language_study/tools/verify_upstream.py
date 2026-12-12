"""Run unchanged recordlinkage examples/tests against its matching wheel."""
import hashlib
import importlib.metadata
import json
import os
import platform
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import recordlinkage

COMMIT = "b93d97641952f8c85106be5794ca93b1f1298fbc"
TAR = "fd54198549d84cb586665ce58c4c548bcd282c97e30fe295ea2761591bb7c70b"
WHEEL = "7ca404ab30435ea4b0ae2eda411f8dcc3c48186e152d3ca91fb525e8f6c0fd63"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    base = Path(sys.argv[1]).resolve()
    src = base / ("recordlinkage-" + COMMIT)
    wheel = Path(recordlinkage.__file__).parent
    report = json.loads((base / "install.json").read_text())
    print(datetime.now(timezone.utc).isoformat(), platform.python_version(), "SQLite", sqlite3.sqlite_version)
    print("J535D165/recordlinkage v0.16", COMMIT, "BSD-3-Clause")
    assert digest(base / "rl.tar.gz") == TAR
    print(TAR, "source .tar.gz")
    for pkg in report["install"]:
        name = pkg["metadata"]["name"]
        sha = pkg["download_info"]["archive_info"]["hashes"]["sha256"]
        if name == "recordlinkage":
            assert sha == WHEEL
        print(sha, name, pkg["metadata"]["version"])
    assert any(p["metadata"]["name"] == "recordlinkage" for p in report["install"])
    for name in ("recordlinkage", "pytest", "jellyfish", "numpy", "pandas", "scipy",
                 "scikit-learn", "joblib", "threadpoolctl", "python-dateutil", "pytz",
                 "tzdata", "packaging", "pygments", "pluggy", "iniconfig"):
        print(f"{name}=={importlib.metadata.version(name)}")
    assert recordlinkage.__version__ == "0.16"
    originals = src / "recordlinkage"
    checked = 0
    for original in sorted(originals.rglob("*")):
        if original.suffix not in (".py", ".csv"):
            continue
        dest = wheel / original.relative_to(originals)
        if original.name.startswith("test_") and not dest.exists():
            print("MANIFEST.in test exclusion", original.relative_to(src))
            continue
        assert digest(original) == digest(dest), original
        checked += 1
    print("Byte-identical published modules and data:", checked)
    scripts = ["examples/linking_deterministic.py", "examples/dedup_deterministic.py"]
    tests = "tests/test_indexing.py"
    for path in ["LICENSE", "pyproject.toml", "recordlinkage/index.py", *scripts, tests]:
        print(digest(src / path), path)
    for command in [[str(src / x)] for x in scripts] + [["-m", "pytest", "-q", str(src / tests)]]:
        print("python -I", " ".join(command).replace(str(src) + "/", ""), flush=True)
        subprocess.run([sys.executable, "-I", *command], check=True, cwd=base,
                       env={**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"})
    print(datetime.now(timezone.utc).isoformat())


if __name__ == "__main__":
    run()
