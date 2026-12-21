"""Read the pinned Maros–Mészáros MAT corpus without executing upstream code.

    python -m benchmarks.maros ../maros.zip --fetch > ../maros.jsonl

No network access unless --fetch is explicit. See docs/05_benchmarks.md.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import shutil
import tempfile
import urllib.request
import zipfile
from collections.abc import Iterable, Iterator
from pathlib import Path, PurePosixPath

import numpy as np
from scipy import io as sio
from scipy import sparse as sp

COMMIT = "afa738d9a66aca7f5ae223034c72f2e9c6866aff"
URL = f"https://codeload.github.com/qpsolvers/maros_meszaros_qpbenchmark/zip/{COMMIT}"
# SHA-256 of sorted "stem sha256(raw MAT)\n" lines, independent of ZIP metadata.
MANIFEST = "f0bd03f25b00c590cbea2d0610976d1622a8d72fcdcc11cfc23de2a0bc4f309a"
COUNT = 138
MAT_BYTES = 31_582_045
Case = tuple[str, sp.csc_matrix, np.ndarray, sp.csc_matrix, np.ndarray, np.ndarray]


def _verify(archive: zipfile.ZipFile) -> dict[str, tuple[zipfile.ZipInfo, str]]:
    files = [i for i in archive.infolist() if i.filename.lower().endswith(".mat")]
    if len(files) != COUNT or sum(i.file_size for i in files) != MAT_BYTES:
        raise ValueError("incomplete or unexpected Maros corpus (need 138 pinned MAT files)")
    entries = {}
    manifest = hashlib.sha256()
    for entry in sorted(files, key=lambda i: PurePosixPath(i.filename).stem):
        p = PurePosixPath(entry.filename)
        if p.parent.name != "data" or p.stem in entries:
            raise ValueError(f"duplicate or misplaced problem: {p}")
        digest = hashlib.sha256(archive.read(entry)).hexdigest()
        manifest.update(f"{p.stem} {digest}\n".encode("ascii"))
        entries[p.stem] = (entry, digest)
    if manifest.hexdigest() != MANIFEST:
        raise ValueError(f"wrong Maros data revision or corrupt content, expected {COMMIT}")
    return entries


def _fetch(target: Path) -> None:
    # Verify first. Exclusive creation prevents overwriting earlier experiments.
    with tempfile.TemporaryFile() as tmp, urllib.request.urlopen(URL, timeout=90) as src:
        while chunk := src.read(1 << 20):
            if tmp.tell() + len(chunk) > 64 << 20:
                raise ValueError("unexpected archive size")
            tmp.write(chunk)
        with zipfile.ZipFile(tmp) as archive:
            _verify(archive)
        tmp.seek(0)
        with target.open("xb") as dst:
            shutil.copyfileobj(tmp, dst)


def _decode(name: str, raw: bytes) -> tuple[Case, float]:
    d = sio.loadmat(io.BytesIO(raw))
    m, n = (int(d[k].item()) for k in ("m", "n"))
    P, A = (sp.csc_matrix(d[k], dtype=np.float64) for k in ("P", "A"))
    q, lower, upper = (np.asarray(d[k], dtype=np.float64).ravel() for k in ("q", "l", "u"))
    offset = float(d["r"].item())
    if (P.shape != (n, n) or A.shape != (m, n) or q.size != n or
            lower.size != m or upper.size != m or m < n):
        raise ValueError(f"{name}: inconsistent sizes")
    for mat in (P, A):
        mat.sum_duplicates()
        mat.sort_indices()
        mat.check_format(full_check=True)
    if (P - P.T).nnz or (A[-n:] - sp.eye(n, format="csc")).nnz:
        raise ValueError(f"{name}: expected symmetric P and A = [C; I]")
    if any(not np.isfinite(v).all() for v in (P.data, A.data, q, offset)):
        raise ValueError(f"{name}: nonfinite coefficients")
    # The upstream SIF converter uses finite sentinels near ±1e20.
    lower[lower < -9e19] = -np.inf
    upper[upper > 9e19] = np.inf
    if not np.all(lower <= upper) or np.any(lower > 9e19) or np.any(upper < -9e19):
        raise ValueError(f"{name}: invalid bounds")
    return (name, P, q, A, lower, upper), offset


def _records(path, names):
    source = path or os.environ.get("MAROS_ZIP")
    if not source:
        raise ValueError("pass a ZIP path or set MAROS_ZIP (see docs/05_benchmarks.md)")
    with zipfile.ZipFile(source) as archive:
        entries = _verify(archive)
        if names is None:
            selected = list(entries)
        else:
            selected = [names] if isinstance(names, str) else list(names)
            unknown = set(selected) - entries.keys()
            if unknown or not selected or len(set(selected)) != len(selected):
                raise ValueError(f"empty, duplicate or unknown selection: {sorted(unknown)}")
        for name in selected:
            entry, digest = entries[name]
            case, offset = _decode(name, archive.read(entry))
            yield case, offset, digest


def iter_maros(path: str | Path | None = None, names: Iterable[str] | None = None) -> Iterator[Case]:
    """Yield name, full symmetric P, q, A, lower, upper. Objective omits r.

    Explicit names are for smoke tests. The entire input is checked even then.
    """
    for case, _, _ in _records(path, names):
        yield case


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify all 138 MAT files and emit a JSONL inventory")
    parser.add_argument("archive", nargs="?", default=os.environ.get("MAROS_ZIP"))
    parser.add_argument("--fetch", action="store_true", help="download the pinned ZIP to a new path")
    args = parser.parse_args()
    if not args.archive:
        parser.error("pass a ZIP path or set MAROS_ZIP")
    if args.fetch:
        _fetch(Path(args.archive))
    for (name, P, q, A, lower, upper), offset, digest in _records(args.archive, None):
        print(json.dumps(dict(
            name=name, mat_sha256=digest, manifest_sha256=MANIFEST, commit=COMMIT,
            n=q.size, m=A.shape[0], nnz_P=P.nnz, nnz_A=A.nnz, r=offset,
            equalities=int(np.count_nonzero(lower == upper)),
            free_rows=int(np.count_nonzero(np.isneginf(lower) & np.isposinf(upper))),
        ), allow_nan=False, sort_keys=True))


if __name__ == "__main__":
    main()
