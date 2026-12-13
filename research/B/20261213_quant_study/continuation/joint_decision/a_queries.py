"""Replay targeted Work A index queries used to investigate unresolved matches."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CORPUS = ROOT / "research/A/20261212_language_study/tools/corpus.py"
QUERIES = {
    "wuhan_qualifier": ("武大", "免筛"),
    "zju_release": ("浙大AI", "释放"),
    "statistics_author": ("--seed", "XH-A240D3AB0A"),
    "calibration_author": ("--seed", "ZH-1526FB067A"),
}


def invoke(database, *args):
    return json.loads(subprocess.check_output(
        [sys.executable, "-B", str(CORPUS), *args], cwd=ROOT,
        env={**os.environ, "A_SEARCH_DB": str(database)}, text=True,
    ))


def main(database, output):
    info = invoke(database, "build")
    evidence = {}
    for key, args in QUERIES.items():
        results = invoke(database, "search", *args, "--mask", "none", "--limit", "15")
        evidence[key] = dict(terms=args, candidates=results["total_sources"], hits=[
            {field: hit[field] for field in ("source_id", "sha", "channels", "evidence")} for hit in results["hits"]
        ])
    record = dict(input_hashes=info["files"], sqlite=info["sqlite"], counts=info["counts"], queries=evidence)
    output.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("cache", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    main(args.cache.resolve(), args.output)
