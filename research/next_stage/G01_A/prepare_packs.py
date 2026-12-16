"""Materialize short raw packs only from the frozen window and original sources."""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path

from coverage import ROOT, read_json, read_jsonl


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    manifest = read_json(args.manifest)
    documents = {}
    for name, sha in manifest["sources"].items():
        source = ROOT / "data/sources" / name
        if hashlib.sha256(source.read_bytes()).hexdigest() != sha:
            raise ValueError(f"source version changed: {source}")
        documents.update((row["source_id"], row) for row in read_jsonl(source))
    packs = defaultdict(list)
    for entry in manifest["window"]:
        parts = [{key: documents[sid][key] for key in ("source_id", "kind", "title", "text", "sha")}
                 for sid in entry["parts"]]
        packs[entry["pack"]].append({"source_id": entry["source_id"], "parts": parts})
    args.destination.mkdir(parents=True, exist_ok=False)
    for pack, rows in packs.items():
        (args.destination / f"pack{pack}.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
