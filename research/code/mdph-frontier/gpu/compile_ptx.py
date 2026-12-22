"""Compile the exact kernel with NVRTC without requiring a CUDA driver."""
import ctypes as ct
import os
import tempfile
import subprocess
from pathlib import Path

lib = ct.CDLL(os.environ.get("NVRTC", "libnvrtc.so.12"))
src = Path(__file__).with_name("batch.cu").read_bytes()
prog = ct.c_void_p()
options = (ct.c_char_p * 2)(b"--std=c++17", b"--gpu-architecture=compute_80")
lib.nvrtcGetErrorString.restype = ct.c_char_p


def check(code):
    if code:
        raise RuntimeError(lib.nvrtcGetErrorString(code).decode())


check(lib.nvrtcCreateProgram(ct.byref(prog), src, b"batch.cu", 0, None, None))
try:
    result = lib.nvrtcCompileProgram(prog, len(options), options)
    size = ct.c_size_t()
    check(lib.nvrtcGetProgramLogSize(prog, ct.byref(size)))
    log = ct.create_string_buffer(size.value)
    check(lib.nvrtcGetProgramLog(prog, log))
    if log.value:
        print(log.value.decode())
    check(result)
    check(lib.nvrtcGetPTXSize(prog, ct.byref(size)))
    ptx = ct.create_string_buffer(size.value)
    check(lib.nvrtcGetPTX(prog, ptx))
    assert b".entry solve_batch(" in ptx.value
    print("PASS compute_80 entry solve_batch,", len(ptx.value), "PTX bytes")
    if "PTXAS" in os.environ:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "batch.ptx"
            path.write_bytes(ptx.value)
            subprocess.run([os.environ["PTXAS"], "-v", "-arch=sm_80",
                            path, "-o", path.with_suffix(".cubin")], check=True)
finally:
    check(lib.nvrtcDestroyProgram(ct.byref(prog)))
