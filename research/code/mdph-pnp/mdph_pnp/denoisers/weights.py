"""Checked downloads. Only fixed upstream resources are accepted."""
from collections import OrderedDict
import hashlib
import io
from pathlib import Path
import pickle
import shutil
import struct
import sys
import tempfile
from urllib.request import urlopen

import torch

KAIR = "https://github.com/cszn/KAIR/releases/download/v1.0/"
DEEPINV = "https://huggingface.co/deepinv/dncnn/resolve/main/"
RYU = ("https://raw.githubusercontent.com/uclaopt/Provable_Plug_and_Play/"
       "f316b85e64be5e9e29d1431460b5071ea9cad738/Pretrained_models/")
WEIGHTS = {
    "plaincnn": (RYU, "SimpleCNN_noise15.pth", "e6ed844ede107c8d4efa8f9ff87bab36c327436484cb683b60e93640cc71720f"),
    "realsn": (RYU, "RealSN_SimpleCNN_noise15.pth", "1609664862d49d4edd73a5463e9b5dfd95b66c69448ffd971a493766ba7abeeb"),
    "plain17": (RYU, "DnCNN_noise15.pth", "1ab0a864fcbd318bff80cf6ffe0e8db531e2a0f36d527cb726d71d90494b1cc7"),
    "realsn17": (RYU, "RealSN_DnCNN_noise15.pth", "aa72ee7632f58ab9b73c23d4487673ad9679ad19d62b006e0a3d25ae835d4b79"),
    "ffdnet": (KAIR, "ffdnet_gray.pth", "3c592bc022b4ec609e5e3b03776267c6297eba2714fd3c5f5dae62c12f7ac9c3"),
    "dncnn": (KAIR, "dncnn_15.pth", "d1f48a581f42bd932de630a13e0b776ace33f6a24efa5572c112028f632a963f"),
    "fdncnn": (KAIR, "fdncnn_gray.pth", "1fecc8a24334e6e21aa93f2c0c551a5bf826d5bb579f6aab2306f3a5380a203e"),
    "drunet": (KAIR, "drunet_gray.pth", "e27fb29456732c604c8ee3ac3e92ecadd2a7a4e36a8be675e92ebbf93a240de4"),
    "dncnn2": (DEEPINV, "dncnn_sigma2_gray.pth", "50e857d22fce9cc6eba486a6e71a7357704a5607bd22c3317bf5d9d904d27b1b"),
    "spectral": (DEEPINV, "dncnn_sigma2_lipschitz_gray.pth", "7cee5e0ee5a6b268b749568fadb35ba83fe8dc2885db9a10e54009c7ab4c8fcd"),
}


class _Metadata(pickle.Unpickler):
    """Restricted reader for the pinned, pre-ZIP tensor and scalar metadata."""

    def find_class(self, module, name):
        if (module, name) == ("collections", "OrderedDict"):
            return OrderedDict
        if (module, name) == ("torch", "FloatStorage"):
            return torch.float32
        if (module, name) == ("torch", "LongStorage"):
            return torch.int64
        if (module, name) == ("torch._utils", "_rebuild_tensor_v2"):
            return self._tensor
        raise pickle.UnpicklingError(f"Unexpected entry {module}.{name}")

    @staticmethod
    def _tensor(key, offset, sizes, strides, requires_grad, hooks):
        if offset or hooks:
            raise ValueError("Expected a contiguous, unshared weight")
        return key, sizes, strides

    def persistent_load(self, entry):
        kind, data_type, key, location, size, view = entry
        if kind != "storage" or data_type not in (torch.float32, torch.int64) or view is not None:
            raise ValueError("Unsupported storage type in checkpoint")
        self.types[key] = data_type
        return key


def _legacy_state(data):
    # PyTorch 2.16 disallows legacy weights_only loads. Parse only this format,
    # after checking the digest. No arbitrary globals or unrestricted torch.load.
    file = io.BytesIO(data)
    _Metadata(file).load()  # torch magic
    version = _Metadata(file).load()
    properties = _Metadata(file).load()
    if version != 1001 or not properties["little_endian"] or sys.byteorder != "little":
        raise ValueError("Expected legacy little-endian weights")
    reader = _Metadata(file)
    reader.types = {}
    metadata = reader.load()
    keys = _Metadata(file).load()
    values = {}
    for key in keys:
        n = struct.unpack("<Q", file.read(8))[0]
        dtype = reader.types[key]
        values[key] = torch.frombuffer(bytearray(file.read(dtype.itemsize * n)), dtype=dtype)
    weights = {}
    for name, (key, shape, strides) in metadata.items():
        tensor = values[key].view(shape)
        if tensor.stride() != strides:
            raise ValueError(f"Unexpected layout in {name}")
        weights[name] = tensor
    return weights


def _verified(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {path.name}. Inspect or remove this file.")
    return data


def get_state(name, cache):
    base, filename, digest = WEIGHTS[name]
    path = Path(cache).expanduser() / filename
    if path.exists():
        data = _verified(path, digest)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as folder:
            tmp = Path(folder) / "download"
            with urlopen(base + filename, timeout=120) as source, tmp.open("wb") as out:
                shutil.copyfileobj(source, out)
            data = _verified(tmp, digest)
            tmp.replace(path)
    if base in (KAIR, RYU):
        state = _legacy_state(data)
        if base == RYU:
            # RealSN saves the effective weights used in eval() plus training
            # buffers for power iteration. The latter never enter inference.
            state = {k.removeprefix("module."): v for k, v in state.items()
                     if not k.endswith((".weight_orig", ".weight_u"))}
        return state
    return torch.load(io.BytesIO(data), map_location="cpu", weights_only=True)
