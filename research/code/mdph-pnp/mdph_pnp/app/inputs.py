"""Read square single-coil measurements or synthesize observations from a reference."""
from dataclasses import dataclass
from io import BytesIO
import hashlib
from pathlib import Path
from zipfile import ZipFile, is_zipfile

import numpy as np
from PIL import Image, ImageOps
import torch

from mdph_pnp.operators import CartesianMRI, make_operator

LABELS = {
    "blur": "高斯去模糊",
    "motion": "运动去模糊",
    "sr2": "2× 超分辨率",
    "mri4": "4× 笛卡尔 MRI",
    "mri8": "8× 笛卡尔 MRI",
    "radial4": "4× 径向 MRI",
    "radial8": "8× 径向 MRI",
    "ct30": "30 视角 CT",
    "ct60": "60 视角 CT",
    "kspace": "实测 k 空间",
}
# Published preprocessing records for the two development samples, index 0.
CACHED = {
    "ixi": dict(filename="mri-00.npy", source="IXI002-Guys-0828-T1.nii.gz, slice 75",
                attribution="IXI, CC BY-SA 3.0, https://brain-development.org/ixi-dataset/",
                digest="d23bead7f2ee39366128c9d696cd209360d71ae23398a237eac5ee23cbcd847a"),
    "lodopab": dict(filename="ct-00.npy", source="ground_truth_test_000.hdf5, slice 0",
                    attribution="LoDoPaB-CT, CC BY 4.0, https://doi.org/10.5281/zenodo.3384092",
                    digest="8547cee805a7aa3e92169512c053228ccc2fbb6f47f18ca1904b6ce9731abd1d"),
}
SIZE_LIMIT = 512
BYTE_LIMIT = 16 * 1024**2


@dataclass
class Acquisition:
    operator: object
    y: torch.Tensor
    reference: torch.Tensor | None
    info: dict


def check_size(size):
    if not 32 <= size <= SIZE_LIMIT or size % 8:
        raise ValueError("重建边长须在 32 至 512 内，且是 8 的倍数。")


def read_gray(content, size=None):
    """Center crop and resize only a *reference*. Never warp an observation."""
    if len(content) > BYTE_LIMIT:
        raise ValueError("输入文件需小于 16 MiB。")
    with Image.open(BytesIO(content), formats=["PNG", "JPEG", "TIFF"]) as im:
        if im.width * im.height > 4096**2:
            raise ValueError("图像超过 1600 万像素。")
        im = ImageOps.exif_transpose(im)
        if im.mode not in ("L", "RGB", "RGBA", "P", "I;16", "I;16B"):
            raise ValueError("请使用 8 位灰度、RGB 或 16 位灰度图像。")
        if im.mode.startswith("I;16"):
            values = np.asarray(im, dtype=np.float32) / 65535.0
        else:
            values = np.asarray(im.convert("L"), dtype=np.float32) / 255.0
    if size is not None:
        check_size(size)
        values = np.array(ImageOps.fit(Image.fromarray(values), (size, size),
                                      method=Image.Resampling.BILINEAR))
    elif values.shape[0] != values.shape[1]:
        raise ValueError("实测图像须为正方形，不能在反演前强制缩放。")
    return torch.from_numpy(values.copy())


def _read_array(stream, *, reference=False):
    """Check shape and dtype from the NPY header before allocating any array."""
    version = np.lib.format.read_magic(stream)
    if version not in ((1, 0), (2, 0)):
        raise ValueError("仅支持 NPY 1.0 或 2.0 文件。")
    reader = (np.lib.format.read_array_header_1_0 if version == (1, 0)
              else np.lib.format.read_array_header_2_0)
    shape, fortran, dtype = reader(stream)
    if len(shape) != 2 or shape[0] != shape[1] or dtype.kind not in "biufc":
        raise ValueError("数组须为正方形二维数值矩阵。")
    if reference:
        if not 8 <= shape[0] <= 2048:
            raise ValueError("原图 NPY 的边长应在 8 至 2048 之间。")
    else:
        check_size(shape[0])
    byte_count = shape[0] ** 2 * dtype.itemsize
    if byte_count > BYTE_LIMIT:
        raise ValueError("数组过大。")
    payload = stream.read(byte_count)
    if len(payload) != byte_count or stream.read(1):
        raise ValueError("NPY 文件长度异常。")
    return np.frombuffer(payload, dtype=dtype).reshape(shape, order="F" if fortran else "C")


def read_kspace(content):
    if len(content) > BYTE_LIMIT:
        raise ValueError("输入文件需小于 16 MiB。")
    data = BytesIO(content)
    if is_zipfile(data):
        with ZipFile(data) as bundle:
            if sorted(bundle.namelist()) != ["mask.npy", "y.npy"]:
                raise ValueError("NPZ 仅包含复数数组 y 和二值数组 mask。")
            with bundle.open("y.npy") as f:
                observation = _read_array(f)
            with bundle.open("mask.npy") as f:
                mask = _read_array(f)
        if mask.shape != observation.shape or not np.isin(mask, [0, 1]).all():
            raise ValueError("mask 必须与 y 同形且仅含 0 或 1。")
        mask = mask.astype(bool)
        if np.any(observation[~mask] != 0):
            raise ValueError("未采样区域必须已置零。")
        origin = "explicit"
    else:
        data.seek(0)
        observation = _read_array(data)
        mask = observation != 0
        origin = "inferred_nonzero"
    if not np.iscomplexobj(observation) or not np.isfinite(observation).all() or not mask.any():
        raise ValueError("k 空间须使用有限复数数组，至少保留一个采样位置。")
    y = torch.from_numpy(observation.astype(np.complex64))
    if not torch.isfinite(y).all():
        raise ValueError("输入超出 complex64 的数值范围。")
    return y, torch.from_numpy(mask), origin


def read_reference(content, size, digest=None):
    if not content.startswith(b"\x93NUMPY"):
        if digest:
            raise ValueError("缓存格式无效。")
        return read_gray(content, size)
    x = _read_array(BytesIO(content), reference=True)
    if digest and (x.dtype != "<f4" or hashlib.sha256(x.tobytes()).hexdigest() != digest):
        raise ValueError("缓存校验失败，请重新运行数据准备命令。")
    if np.iscomplexobj(x) or not np.isfinite(x).all() or x.min() < 0 or x.max() > 1:
        raise ValueError("参考图 NPY 需为 [0,1] 内实数。")
    ref = torch.from_numpy(x.astype(np.float32))
    if tuple(ref.shape) == (size, size):
        return ref
    return torch.nn.functional.interpolate(
        ref[None, None], size=(size, size), mode="bilinear",
        antialias=True, align_corners=False,
    )[0, 0].clamp(0, 1)


def acquire(source, task, size, noise, seed, device, content=None, *, cache=None):
    if str(device).startswith("cuda") and not torch.cuda.is_available():
        raise ValueError("CUDA 不可用，请选择 CPU。")
    if source not in ("camera", "phantom", "reference", "observed", *CACHED):
        raise ValueError("未知输入类型。")
    if task not in LABELS or not np.isfinite(noise) or noise < 0:
        raise ValueError("物理模型或噪声参数无效。")
    if source in ("reference", "observed") and not content:
        raise ValueError("请选择输入文件。")
    info = dict(source=source, task=task, seed=seed, noise=noise)
    if source == "observed":
        if task == "kspace":
            y, mask, origin = read_kspace(content)
            size = y.shape[-1]
            op = CartesianMRI(size, mask=mask.to(device), device=device)
            info.update(mask=origin, sampling_fraction=mask.float().mean().item())
        elif task in ("blur", "motion", "sr2"):
            y = read_gray(content)
            size = y.shape[-1] * (2 if task == "sr2" else 1)
            check_size(size)
            op = make_operator(task, size, device=device, seed=seed)
        else:
            raise ValueError("实测模式支持 k 空间、模糊图及低分辨率图。")
        return Acquisition(op, y.to(device), None, dict(info, size=size))
    check_size(size)
    if task == "kspace":
        raise ValueError("模拟 MRI 请选择 mri4 或 mri8。")
    if source in CACHED:
        record = CACHED[source]
        path = Path(cache or "~/.cache/mdph-pnp").expanduser() / "references" / record["filename"]
        if not path.is_file() or path.stat().st_size > BYTE_LIMIT:
            raise ValueError("缺少有效的开发集缓存，请按文档准备数据并指定 --cache。")
        reference = read_reference(path.read_bytes(), size, record["digest"])
        info["record"] = record
    elif source == "reference":
        reference = read_reference(content, size)
    else:
        from skimage import data
        from skimage.transform import resize
        im = data.camera() if source == "camera" else data.shepp_logan_phantom()
        reference = torch.from_numpy(resize(im, (size, size), anti_aliasing=True).astype("float32"))
    reference = reference.to(device)
    op = make_operator(task, size, device=device, seed=seed)
    y = op.simulate(reference, noise, seed)
    return Acquisition(op, y, reference, dict(info, size=size))
