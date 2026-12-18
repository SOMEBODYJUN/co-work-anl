"""Prepare or run the pinned DocETL map with an explicit provider model ID."""

import argparse
import hashlib
import json
from pathlib import Path
import os

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, help="Actual model ID recognized by the configured provider")
    parser.add_argument("--max-threads", type=int, default=2)
    parser.add_argument("--prepare-only", action="store_true", help="Write the run config without importing DocETL or calling a model")
    args = parser.parse_args()
    if not args.model.strip() or args.model == "SET_AT_RUNTIME" or args.max_threads < 1:
        parser.error("provide a real provider model ID and positive max-threads")
    inputs = Path("bundles.json")
    if not inputs.is_file():
        parser.error("run in an isolated directory containing bundles.json")
    config = yaml.safe_load(Path(__file__).with_name("relations.yaml").read_text())
    config["default_model"] = args.model
    serialized = yaml.safe_dump(config, allow_unicode=True, sort_keys=False)
    identity = {
        "input_sha256": hashlib.sha256(inputs.read_bytes()).hexdigest(),
        "config_sha256": hashlib.sha256(serialized.encode()).hexdigest(),
    }
    receipt = Path("relation_run_identity.json")
    if receipt.exists() and json.loads(receipt.read_text()) != identity:
        parser.error("input or config changed; use a new run directory")
    path = Path("relation_run.yaml")
    if path.exists() and path.read_text() != serialized:
        parser.error("run config differs; use a new run directory for a changed model or prompt")
    path.write_text(serialized)
    receipt.write_text(json.dumps(identity, indent=2) + "\n")
    os.environ["DOCETL_HOME_DIR"] = str(Path.cwd())
    if args.prepare_only:
        print(json.dumps({"status": "prepared_only", "model": args.model, "model_calls": 0}))
        return
    from docetl.runner import DSLRunner
    runner = DSLRunner.from_yaml(str(path.resolve()), max_threads=args.max_threads)
    runner.load_run_save()


if __name__ == "__main__":
    main()
