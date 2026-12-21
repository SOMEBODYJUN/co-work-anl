"""组合数据的可行性、可重放性及两种持仓单位的对照。"""

import numpy as np
import pytest
from scipy import sparse

from benchmarks.portfolio import build


def test_all_days_have_neutral_feasible_witness():
    p = build(n=503)  # 行业大小不相等
    for t in range(250):
        q, l, u = p.day(t)
        assert q.shape == (p.A.shape[1],) and np.isfinite(q).all()
        assert l.shape == u.shape == (p.A.shape[0],)
        x = p.feasible(t)
        ax = p.A @ x
        assert np.all(ax >= l - 1e-11) and np.all(ax <= u + 1e-11)
        weights = p.weights(x)
        np.testing.assert_allclose(weights.sum(), 1)
        np.testing.assert_allclose(np.bincount(p.sector, weights),
                                   np.bincount(p.sector) / p.n)
        np.testing.assert_allclose(p.style.T @ weights, 0, atol=1e-12)
        assert np.abs(weights).sum() <= p.leverage
        assert weights.min() < 0 < weights.max()


def test_replay_is_order_independent_and_mutation_safe():
    p = build()
    other = build()
    for a, b in ((p.P, other.P), (p.A, other.A)):
        assert (a != b).nnz == 0
    for t in (249, 18, 0, 249):
        arrays = p.day(t)
        for a, b in zip(arrays, other.day(t)):
            np.testing.assert_array_equal(a, b)
            a.fill(123)
    for initial, fresh, later in zip((p.q, p.l, p.u), p.day(0), p.day(1)):
        np.testing.assert_array_equal(initial, fresh)
        assert not np.array_equal(initial, later)
    assert not np.array_equal(p.q, build(seed=p.seed + 1).q)


def test_trade_signs_objective_and_weight_units():
    p = build(n=103, k=6, seed=7)
    n, k = p.n, p.k
    previous = p.previous(3)
    w = p.previous(4)
    q, l, u = p.day(4, previous=previous)
    x = np.r_[w, p.F.T @ w, abs(w - previous), abs(w)]
    ax = p.A @ x
    assert np.all(ax >= l - 1e-11) and np.all(ax <= u + 1e-11)
    # 各自少报一笔正交易、负交易、正仓位、负仓位，均应被约束拦截。
    for offset, signed in ((n + k, w - previous), (2 * n + k, w)):
        for i in (signed.argmax(), signed.argmin()):
            invalid = x.copy()
            invalid[offset + i] -= 1e-3
            residual = p.A @ invalid
            assert np.any(residual < l - 1e-6) or np.any(residual > u + 1e-6)

    h = p.weights(x)
    trades = np.abs(h - previous / n).sum()
    gross = np.abs(h).sum()
    np.testing.assert_allclose(ax[-2:] / np.sqrt(n), (trades, gross))
    np.testing.assert_allclose(u[-2:] / np.sqrt(n), (p.turnover, p.leverage))
    np.testing.assert_allclose(q @ x / n, q[:n] @ h + p.cost * trades)
    risk = p.F.T @ h
    variance = p.d @ (h * h) + risk @ p.Sigma @ risk
    np.testing.assert_allclose(x @ (p.P @ x) / n**2, variance)
    assert (p.P != p.P.T).nnz == 0
    assert (p.d > 0).all() and np.linalg.eigvalsh(p.Sigma).min() > 0


def test_large_sparse_storage():
    p = build(n=50_000, k=10)
    n, k = p.n, p.k
    assert sparse.isspmatrix_csc(p.P) and sparse.isspmatrix_csc(p.A)
    assert p.P.shape == (3 * n + k, 3 * n + k)
    assert p.A.shape == (5 * n + k + 15, 3 * n + k)
    assert p.P.nnz <= n + k**2
    assert p.A.nnz <= (k + 15) * n + k
    _, l, u = p.day(249)
    ax = p.A @ p.feasible(249)
    assert np.all(ax >= l - 1e-9) and np.all(ax <= u + 1e-9)


def test_invalid_inputs():
    for options in (dict(n=7), dict(k=0), dict(seed=-1), dict(k=1.5)):
        with pytest.raises(ValueError):
            build(**options)
    p = build()
    for t in (-1, 250, 0.5):
        with pytest.raises(ValueError):
            p.day(t)
    for prev in (np.zeros(p.n + 1), np.full(p.n, np.nan)):
        with pytest.raises(ValueError):
            p.day(0, previous=prev)
