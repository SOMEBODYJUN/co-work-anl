#!/usr/bin/env python3
"""Verify the received PPA snapshot, including the explicit branch overlay."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / ".co-work"


def verify():
    manifest = json.loads((META / "source-manifest.json").read_text())
    receipt = json.loads((META / "snapshot.json").read_text())
    overlays = {item["path"]: item for item in receipt["overlays"]}
    errors = []
    total = 0
    for entry in manifest["files"]:
        path = ROOT / entry["path"]
        if not path.is_file():
            errors.append(f"missing: {entry['path']}")
            continue
        raw = path.read_bytes()
        overlay = overlays.get(entry["path"])
        if overlay:
            if hashlib.sha256(raw).hexdigest() != overlay["sha256"]:
                errors.append(f"overlay changed: {entry['path']}")
            raw = (ROOT / overlay["original_copy"]).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if (len(raw) != entry["bytes"]
                or hashlib.sha256(raw).hexdigest() != entry["sha256"]
                or blob != entry["git_blob"]):
            errors.append(f"source bytes changed: {entry['path']}")
        executable = bool(path.stat().st_mode & 0o111)
        if executable != (entry["mode"] == "100755"):
            errors.append(f"mode changed: {entry['path']}")
        total += len(raw)
    delta = receipt["preserved_branch_delta"]
    for key, hash_key in (("patch", "patch_sha256"), ("readable_copy", "readable_sha256")):
        raw = (ROOT / delta[key]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != delta[hash_key]:
            errors.append(f"preserved delta changed: {delta[key]}")
    raw = (ROOT / delta["readable_copy"]).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if blob != delta["git_blob"]:
        errors.append("preserved branch Git blob differs")
    if len(manifest["files"]) != receipt["source_files"] or total != receipt["source_bytes"]:
        errors.append("source totals differ")
    if errors:
        raise SystemExit("\n".join(errors))
    return {"status": "passed", "source_commit": manifest["source"]["commit"],
            "source_files": len(manifest["files"]), "source_bytes": total,
            "adapted_root_rule_files": len(overlays), "branch_delta_blob": blob}


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
