#!/usr/bin/env python3
"""Run all analytic example checks and reanalyze the archived PnP records."""
import argparse
from pathlib import Path
import subprocess
import sys

import numpy
import sympy


def main():
    here = Path(__file__).resolve().parent
    archive = here / "pnp-results"
    checkout = here.parents[1] / "code" / "mdph-pnp" / "results"
    default_results = archive if archive.is_dir() else checkout
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pnp-results", type=Path, default=default_results)
    parser.add_argument("--probe-csv", type=Path)
    args = parser.parse_args()
    if not args.pnp_results.is_dir():
        parser.error("supply the directory containing PnP results via --pnp-results")
    print(f"Python {sys.version.split()[0]} | NumPy {numpy.__version__} | SymPy {sympy.__version__}", flush=True)
    for name in ("verify_m1.py", "verify_m2.py", "verify_m3.py", "verify_m45.py"):
        command = [sys.executable, str(here / name)]
        if name == "verify_m45.py":
            command.extend(["--pnp-results", str(args.pnp_results.resolve())])
            if args.probe_csv:
                command.extend(["--probe-csv", str(args.probe_csv.resolve())])
        print(f"\n=== {name} ===", flush=True)
        subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
