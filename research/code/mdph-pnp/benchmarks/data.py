"""Deterministic sample selection; references are available only to the simulator and scorer."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import struct
import tarfile
from tempfile import NamedTemporaryFile
import time
from urllib.request import Request, urlopen
import zlib

import numpy as np
from PIL import Image

MANIFEST = Path(__file__).resolve().parents[1] / "results" / "data_manifest.json"
COUNTS = {"mri": 16, "ct": 16, "photo": 12, "cbsd": 68, "phantom": 1}


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(data)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def _fetch(directory, item):
    name = item["file"]
    if Path(name).name != name or not item["url"].startswith("https://"):
        raise ValueError("Unexpected source path in manifest")
    path = directory / name
    if path.is_file() and _digest(path.read_bytes()) == item["sha256"]:
        return
    start, size = item.get("offset"), item["bytes"]
    headers = {"Accept-Encoding": "identity", "User-Agent": "mdph-pnp-reproduce"}
    if start is not None:
        headers["Range"] = f"bytes={start}-{start+size-1}"
    for attempt in range(4):
        try:
            with urlopen(Request(item["url"], headers=headers), timeout=100) as response:
                if start is not None and response.status != 206:
                    raise OSError("Source must allow byte ranges for this dataset")
                data = response.read(size + 1)
            if len(data) != size or _digest(data) != item["sha256"]:
                raise OSError(f"Size or SHA-256 mismatch for {path.name}")
            _write(path, data)
            return
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def _samples(src, family, files):
    """Yield native float32 images plus upstream identifiers before benchmark resizing."""
    if family == "photo":
        for i in range(1, 13):
            path = src / f"{i:02}.png"
            with Image.open(path) as image:
                x = np.asarray(image.convert("L"), dtype=np.float32) / 255
            yield x, {"source": path.name}
    elif family == "cbsd":
        for item in files:
            with Image.open(src / item["file"]) as image:
                w,h = image.size
                n = min(w,h)
                a,b = (w-n)//2,(h-n)//2
                x = np.asarray(image.crop((a,b,a+n,b+n)).convert("L"), dtype=np.float32) / 255
            yield x, {"source":item["file"]}
    elif family == "mri":
        import nibabel as nib

        raw = b"".join((src / f["file"]).read_bytes() for f in files)
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
            subjects = set()
            for member in archive:
                if not member.isfile() or not member.name.endswith("-T1.nii.gz"):
                    continue
                subject = member.name.split("-")[0]
                if subject in subjects:
                    continue
                subjects.add(subject)
                encoded = archive.extractfile(member).read()
                volume = nib.Nifti1Image.from_bytes(gzip.decompress(encoded))
                index = volume.shape[2] // 2
                image = volume.get_fdata(dtype=np.float32)[:, :, index]
                # Preserve the native square matrix. Display superior at the top.
                if nib.aff2axcodes(volume.affine)[1] == "S":
                    image = image[:, ::-1]
                scale = float(image.max())
                x = np.clip(image.T / scale, 0, 1)
                yield x, {"source": member.name, "file_sha256": _digest(encoded),
                          "slice": index, "axes": "".join(nib.aff2axcodes(volume.affine)),
                          "scale": scale}
                if len(subjects) == COUNTS["mri"]:
                    return
    elif family == "ct":
        import h5py

        ids = np.loadtxt(src / "patient_ids.csv", dtype=int, delimiter=",")
        raw = b"".join((src / f["file"]).read_bytes() for f in files if "offset" in f)
        # Decode the first local ZIP entry. Only this entry is downloaded.
        signature, _, flags, method, _, _, crc, length, size, n, extra = struct.unpack_from(
            "<4s5H3I2H", raw
        )
        name = raw[30:30+n].decode("ascii")
        if (signature != b"PK\x03\x04" or flags or method != 8
                or name != "ground_truth_test_000.hdf5" or size > 100_000_000):
            raise ValueError("Unexpected LoDoPaB archive structure")
        start = 30 + n + extra
        body = zlib.decompress(raw[start:start+length], wbits=-15)
        if len(body) != size or zlib.crc32(body) != crc:
            raise ValueError("Invalid LoDoPaB HDF5 entry")
        with h5py.File(io.BytesIO(body), "r") as f:
            patients = set()
            for index, patient in enumerate(ids[:len(f["data"])]):
                if patient in patients:
                    continue
                patients.add(patient)
                x = np.clip(f["data"][index].astype(np.float32), 0, 1)
                yield x, {"source": name, "slice": index, "patient_random_id": int(patient)}
                if len(patients) == COUNTS["ct"]:
                    return
    elif family == "phantom":
        from skimage.data import shepp_logan_phantom

        yield shepp_logan_phantom().astype(np.float32), {"source": "skimage.data.shepp_logan_phantom"}
    else:
        raise ValueError(f"Unknown family {family!r}")


def _cache_path(cache, family, index):
    return Path(cache) / "references" / f"{family}-{index:02}.npy"


def _materialize(cache, family, files):
    samples = []
    for index, (image, meta) in enumerate(_samples(Path(cache) / "sources", family, files)):
        if image.ndim != 2 or not np.isfinite(image).all():
            raise ValueError(f"Invalid reference {family} {index}")
        image = np.ascontiguousarray(image, dtype="<f4")
        data = io.BytesIO()
        np.save(data, image, allow_pickle=False)
        _write(_cache_path(cache, family, index), data.getvalue())
        samples.append(dict(index=index, native_shape=list(image.shape),
                            sha256_f32le=_digest(image.tobytes()), **meta))
    if len(samples) != COUNTS[family]:
        raise ValueError(f"Incomplete {family} references")
    return samples


def prepare(cache, families=None):
    """Download and verify only selected datasets. Cache is reusable across runs."""
    from concurrent.futures import ThreadPoolExecutor
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if isinstance(families, str):
        families = [families]
    for family in COUNTS if families is None else families:
        if family not in COUNTS:
            raise ValueError(f"Unknown family {family!r}")
        records = manifest["datasets"][family]
        try:
            for sample in records["samples"]:
                _read(cache, family, sample)
            continue
        except (OSError, ValueError, EOFError):
            pass
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda item: _fetch(Path(cache) / "sources", item), records["files"]))
        if _materialize(cache, family, records["files"]) != records["samples"]:
            raise ValueError(f"Reference hashes changed for {family}")


def _read(cache, family, record):
    path = _cache_path(cache, family, record["index"])
    x = np.load(path, allow_pickle=False)
    if (list(x.shape) != record["native_shape"] or x.dtype != "<f4"
            or _digest(x.tobytes()) != record["sha256_f32le"]):
        raise ValueError(f"Reference hash mismatch {path.name}")
    return x


def load(cache, family, index, size):
    """Return a normalized real H×W torch.float32 CPU tensor, no network access."""
    import torch
    import torch.nn.functional as F

    if (family not in COUNTS or not isinstance(index, (int, np.integer))
            or index not in range(COUNTS[family])
            or not isinstance(size, (int, np.integer)) or size < 1):
        raise ValueError("Invalid family, index or size")
    records = json.loads(MANIFEST.read_text(encoding="utf-8"))["datasets"][family]
    x = torch.from_numpy(_read(cache, family, records["samples"][index]))
    if tuple(x.shape) == (size, size):
        return x
    return F.interpolate(x[None, None], size=(int(size), int(size)), mode="bilinear",
                         align_corners=False, antialias=True)[0, 0].clamp_(0, 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path(".cache"))
    parser.add_argument("--families", nargs="+", choices=COUNTS)
    args = parser.parse_args()
    prepare(args.cache, args.families)
