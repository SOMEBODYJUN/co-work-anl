"""Portable entry to three recorded probes. Uses fresh outputs only."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import subprocess
import sys
import zipfile

PLAN = Path(__file__).resolve().parents[1]
INPUT_SHA = "26c73fe757130bfc078174fa1ca51706ea669ded69afeaeab51a791aa1d66d46"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["unpack", "workload", "direction", "retrieval"])
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists():
        parser.error("Output already exists; choose a fresh path: " + str(out))
    if args.mode == "unpack":
        archive = PLAN / "inputs/01-College_Analysis_AB_20261214.zip"
        if hashlib.sha256(archive.read_bytes()).hexdigest() != INPUT_SHA:
            parser.error("Original input SHA256 does not match")
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                target = (out / info.filename).resolve()
                if not target.is_relative_to(out):
                    parser.error("Unsafe archive member: " + info.filename)
                if (info.external_attr >> 16) & 0o170000 == 0o120000:
                    parser.error("Symlink archive member is not accepted")
            out.mkdir(parents=True)
            z.extractall(out)
        print(out / "repository")
        return
    if args.repo is None or not args.repo.is_dir():
        parser.error("--repo must point to the actual extracted repository")
    paths = {
        "workload": "evidence/experiments/workload/corpus_load_probe.py",
        "direction": "evidence/experiments/direction/direction_probe.py",
        "retrieval": "evidence/experiments/retrieval/replay.py",
    }
    subprocess.run([sys.executable, "-B", str(PLAN / paths[args.mode]),
                    str(args.repo.resolve()), str(out)], check=True)


if __name__ == "__main__":
    main()
