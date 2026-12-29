#!/usr/bin/env python3
"""Assemble the complete portable source/PDF package with SHA-256 checksums."""
from pathlib import Path
import hashlib
import zipfile

BASE = Path(__file__).resolve().parent
ARCHIVE = BASE / "MDPH_TeX_Complete.zip"
PREFIX = "MDPH_TeX_Complete/"
roots = ["README.md", "main.tex", "main_original_figures.tex", "build.py",
         "verify_pdf.py", "package.py", "requirements-figures.txt"]
files = [BASE / name for name in roots]
files += [p for p in (BASE / "source").rglob("*")
          if p.is_file() and "__pycache__" not in p.parts
          and p.name != "imaging_check.tex"
          and p.suffix in {".tex", ".py", ".pdf", ".png", ".csv", ".json"}]
files += [BASE / "reference/original.pdf"]
files += [p for p in (BASE / "review").iterdir()
          if p.is_file() and p.suffix in {".md", ".json", ".txt"}]
files += [p for p in (BASE / "output").iterdir()
          if p.is_file() and (p.suffix in {".pdf", ".json", ".log"}
                             or p.name.endswith(".pass3.txt"))]
files = sorted(set(files), key=lambda p: p.relative_to(BASE).as_posix())
for p in files:
    if not p.is_file():
        raise SystemExit("Required file missing: " + str(p))
checks = "".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  "
                 + p.relative_to(BASE).as_posix() + "\n" for p in files)
(BASE / "SHA256SUMS.txt").write_text(checks, encoding="utf-8")
files += [BASE / "SHA256SUMS.txt"]
with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in files:
        name = PREFIX + p.relative_to(BASE).as_posix()
        info = zipfile.ZipInfo(name, date_time=(2026, 12, 29, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        z.writestr(info, p.read_bytes(), compresslevel=9)
print(f"{ARCHIVE.name}: {len(files)} files, {ARCHIVE.stat().st_size:,} bytes")
print("sha256 " + hashlib.sha256(ARCHIVE.read_bytes()).hexdigest())
