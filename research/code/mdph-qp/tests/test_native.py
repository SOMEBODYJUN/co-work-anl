"""Build with python tools/build_profile.py before running these optional tests."""

from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pytest

from mdph_qp.controller import Schedule

native = pytest.importorskip("_mdph_native", reason="run python tools/build_profile.py")


def inputs(n=5, m=3):
    rng = np.random.default_rng(101 + n + m)
    return [
        rng.normal(size=n + m), rng.normal(size=n + m), rng.uniform(.1, 2., n + m),
        rng.normal(size=m), -rng.uniform(0., 1., m), rng.uniform(0., 1., m),
        rng.uniform(0., 4., m),
    ]


def reference(w, r, sqrt_m, ah, lo, hi, weights, prev, cap):
    mr = sqrt_m * r
    energy = float(mr @ mr)
    diff = ah - np.clip(ah, lo, hi)
    eta = float(diff @ (weights * diff)) / energy if energy else 0.
    alpha, _ = Schedule("cert", cap, 0, prev=prev).propose(mr, eta, None)
    return w - alpha * r, energy, eta, alpha


@pytest.mark.parametrize("n,m", [(1, 0), (5, 3), (900, 1200), (50000, 20000)])
def test_cert_numpy(n, m):
    args = inputs(n, m)
    if m:
        args[4][0], args[5][1] = -np.inf, np.inf
        args[4][2] = args[5][2] = 1.
    for v in args:
        v.flags.writeable = False
    for prev, cap in [(1.6, 3.2), (2.9, 3.2), (2.5, 2.5)]:
        actual = native.cert_step(*args, prev, cap)
        expected = reference(*args, prev, cap)
        for a, e in zip(actual, expected):
            np.testing.assert_allclose(a, e, rtol=1e-13, atol=1e-13)
        assert not np.shares_memory(actual[0], args[0])


def test_zero_and_clipping_limits():
    args = inputs()
    args[3].fill(100.)
    args[6].fill(1.)
    assert native.cert_step(*args)[3] == 1.8
    assert native.cert_step(*args, prev=2.9, cap=3.0)[3] == 3.0
    args[1].fill(0.)
    w, energy, eta, alpha = native.cert_step(*args)
    np.testing.assert_array_equal(w, args[0])
    assert (energy, eta, alpha) == (0., 0., 1.6)


@pytest.mark.parametrize("index,value", [
    (0, np.ones((8, 1))), (1, np.ones(7)), (2, np.zeros(8)), (3, np.ones(8)),
    (4, np.full(3, np.inf)), (5, np.full(3, -np.inf)), (5, np.full(3, np.nan)),
    (6, -np.ones(3)), (0, np.ones(8, dtype=np.float32)), (0, np.ones(16)[::2]),
    (0, [1.] * 8), (2, np.full(8, np.inf)), (3, np.full(3, np.nan)),
    (0, np.ndarray(8, dtype=np.float64, buffer=bytearray(65), offset=1)),
])
def test_rejects_invalid_buffers(index, value):
    args = inputs()
    args[index] = value
    with pytest.raises((ValueError, TypeError)):
        native.cert_step(*args)


def test_scalar_and_overflow_checks():
    args = inputs()
    for key, value in [("prev", np.nan), ("cap", np.inf), ("prev", 1.), ("cap", 4.)]:
        with pytest.raises(ValueError):
            native.cert_step(*args, **{key: value})
    args[1].fill(1e300)
    with pytest.raises(OverflowError):
        native.cert_step(*args)


def test_concurrent_readers():
    args = inputs(2048, 1024)
    with ThreadPoolExecutor(max_workers=4) as pool:
        states = list(pool.map(lambda _: native.cert_step(*args)[0], range(12)))
    for state in states[1:]:
        np.testing.assert_array_equal(state, states[0])
