"""Build the optional C++20 certificate step in the project root on Linux/macOS."""

import os
from pathlib import Path
import shlex
import subprocess
import sys
import sysconfig

import pybind11


def main():
    root = Path(__file__).resolve().parents[1]
    output = root / ("_mdph_native" + sysconfig.get_config_var("EXT_SUFFIX"))
    cpp = shlex.split(os.environ.get("CXX") or "c++")
    args = [
        "-std=c++20", "-O3", "-fno-fast-math", "-ffp-contract=off",
        "-fvisibility=hidden", "-fPIC", "-shared",
        "-I" + pybind11.get_include(), "-I" + sysconfig.get_path("include"),
    ]
    if sys.platform == "darwin":
        args += ["-undefined", "dynamic_lookup"]
    subprocess.run(cpp + args + [str(root / "core/profile.cpp"), "-o", str(output)],
                   check=True)
    print(output)


if __name__ == "__main__":
    main()
