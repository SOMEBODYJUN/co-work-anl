#!/usr/bin/env python3
"""Build the author-requested Paper #3 review bundle from explicit allowlists."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[3]
MANUSCRIPT = ROOT / "research/manuscripts/multidimensional_mdph"


def main():
    selected = set()
    for directory in [ROOT / "research/topics/multidimensional_mdph",
                      ROOT / "research/code/multidimensional_mdph"]:
        selected.update(p for p in directory.rglob("*")
                        if p.is_file() and p.suffix in {".py", ".json", ".md"}
                        and "__pycache__" not in p.parts)
    for name in ["main_zh.md", "README.md", "GEMINI_HANDOFF.md"]:
        selected.add(MANUSCRIPT / name)
    run = ROOT / "research/runs/RUN-20261227-multidimensional-mdph"
    selected.update(run / name for name in ["SPEC.md", "BOARD.md", "DECISION.md",
                                           "artifacts/checks.json", "artifacts/extension_checks.json"])
    for p in selected:
        if not p.is_file() or not p.is_relative_to(ROOT):
            raise ValueError("Missing or out-of-project input: " + str(p))
    entries = {str(p.relative_to(ROOT)): p.read_bytes() for p in sorted(selected)}
    manifest = {
        "schema": "paper3-review-bundle-v1", "date": "2026-12-27",
        "scope": "Paper #3 manuscript, canonical proofs, and reproducible finite checks only; no credentials or third-party full texts",
        "files": [{"path": name, "bytes": len(raw), "sha256": sha256(raw).hexdigest()}
                  for name, raw in entries.items()]}
    entries["MANIFEST.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    destination = MANUSCRIPT / "Paper3_Gemini_Review.zip"
    with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name, raw in entries.items():
            info = ZipInfo(name, date_time=(2026, 12, 27, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, raw)
    with ZipFile(destination) as archive:
        assert archive.testzip() is None
        loaded = json.loads(archive.read("MANIFEST.json"))
        assert len(archive.namelist()) == len(entries)
        for entry in loaded["files"]:
            raw = archive.read(entry["path"])
            assert len(raw) == entry["bytes"]
            assert sha256(raw).hexdigest() == entry["sha256"]
    print(json.dumps({"path": str(destination.relative_to(ROOT)), "files": len(entries),
                      "bytes": destination.stat().st_size,
                      "sha256": sha256(destination.read_bytes()).hexdigest()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
