"""Single-image measurement operators for inverse problems."""
from .base import PhysicsOperator
from .cartesian import CartesianMRI
from .ct import CT
from .optical import Deblur, SuperRes
from .radial import RadialMRI


def make_operator(task, size, device="cpu", seed=42):
    """Construct a named task for a real size-by-size input image."""
    if task in ("mri4", "mri8"):
        return CartesianMRI(size, int(task[-1]), device, seed)
    if task in ("ct30", "ct60"):
        return CT(size, int(task[2:]), device)
    if task in ("blur", "motion"):
        return Deblur(size, "gaussian" if task == "blur" else "motion", device)
    if task == "sr2":
        return SuperRes(size, 2, device)
    if task in ("radial4", "radial8"):
        return RadialMRI(size, int(task[-1]), device)
    raise ValueError(f"unknown imaging task {task!r}")
