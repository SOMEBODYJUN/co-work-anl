"""Test kernel arithmetic, padding, early exits, BB rejection and matrix replay."""
import ctypes as ct
import subprocess
import tempfile
from pathlib import Path
import io

import numpy as np
from bench import CONTACT, HERE, physical, prepare, reference


def check(lib):
    ptr = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    run = lib.emulate
    run.restype = None
    run.argtypes = [ptr]*6 + [ct.c_int, ct.c_int, ct.c_double, ct.c_int, ct.c_int]
    for scene, tau, steps in (("grasp", 25, 50), ("stack", 1600, 11), ("slip", 4, 10)):
        A, W, c, b = prepare(scene, 9, 9, tau)
        data = A, W, c[[0, 8]], b[[0, 8]]
        for bb in (0, 1):
            x, stats = reference(data, steps, 1e-5, bb)
            out, counters = np.full_like(x, np.nan), np.full_like(stats, np.nan)
            run(A.T.copy(), W.T.copy(), *data[2:], out, counters, len(A), steps, 1e-5, bb, 2)
            np.testing.assert_allclose(out, x, atol=1e-8, rtol=1e-8)
            np.testing.assert_allclose(counters, stats, atol=1e-8, rtol=1e-8)
            if bb and scene == "slip":
                assert counters[1, 2] > 0
            if not bb and scene == "grasp":
                assert counters[0, 0] < steps
                raw = subprocess.check_output([CONTACT, "--witness", scene, "6", "IDR", "25"])
                np.testing.assert_allclose(x[0], np.loadtxt(io.BytesIO(raw)).ravel(), atol=1e-10)
    # Analytic sliding + opening with nonzero tangential speed.
    W = np.eye(3)
    b = np.array([[-1., 3., 4.], [2., 0., 1.]])
    for bb in (0, 1):
        out, stats = np.zeros_like(b), np.empty((2, 4))
        run(.5*W, W, -.5*b, b, out, stats, 3, 20, 1e-5, bb, 2)
        np.testing.assert_allclose(out, [[1., -.6, -.8], [0., 0., 0.]], atol=1e-12)
        for err in physical(W, b, out).values():
            assert err.max() < 1e-12
    print("PASS CPU barrier simulation, reference, witness, rollback, sliding and opening")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as path:
        so = Path(path) / "batch.so"
        subprocess.run(["g++", "-std=c++20", "-pthread", "-shared", "-fPIC",
                        "-O2", HERE/"emulate.cpp", "-o", so], check=True)
        check(ct.CDLL(str(so)))
    # Check known budget failures independently against the body-space solver.
    for seed in (674, 1424, 1782, 2316, 2496, 3078, 3954):
        mat = np.loadtxt(io.BytesIO(subprocess.check_output(
            [CONTACT, "--export", "grasp", str(seed)])))
        x = np.loadtxt(io.BytesIO(subprocess.check_output(
            [CONTACT, "--witness", "grasp", str(seed), "IDR", "1600"])))
        err = physical(mat[:, :-1], mat[None, :, -1], x.reshape(1, -1))
        assert 1e-5 < err["natural"][0] < .002
    print("PASS reproduced seven IDR failures at the fixed 2000-step budget")
