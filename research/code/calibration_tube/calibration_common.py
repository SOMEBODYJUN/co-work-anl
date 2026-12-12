"""Shared Covertype calibration problem and single-thread NumPy Newton baselines.

Use OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. No fetching, no fitted parameter
or row labels are needed. The path generator is excluded from all solve clocks.
"""
import hashlib
import heapq
from pathlib import Path

import numpy as np


COVTYPE_SHA256 = '614360d0257557dd1792834a85a1cdebfadc3c4f30b011d56afee7ffb5b15771'
OFFSETS = np.array([0.5, 1., 2.])
EPS = np.finfo(np.float64).eps


def load_model(archive):
    """Read the original covtype.data.gz, verifying the sklearn mirror digest."""
    path = Path(archive)
    if hashlib.sha256(path.read_bytes()).hexdigest() != COVTYPE_SHA256:
        raise ValueError("Covertype gzip SHA256 mismatch")
    data = np.loadtxt(path, delimiter=',', usecols=range(13), dtype=np.float64)
    if data.shape != (581012, 13):
        raise ValueError(data.shape)
    return make_model(data)


def make_model(features):
    """Intercept, ten population-standardized continuous columns, three wilderness dummies."""
    X = np.ascontiguousarray(features[:, :13], dtype=np.float64)
    A = np.empty((len(X), 14))
    A[:, 0] = 1.
    A[:, 1:11] = (X[:, :10] - X[:, :10].mean(axis=0)) / X[:, :10].std(axis=0, ddof=0)
    A[:, 11:14] = X[:, 10:13]
    return A


def plain_map(A, y):
    return (A.T @ np.clip(1. + A @ y, 0.5, 2.)) / len(A)


def calibration_path(A, count=64, epsilon=0., ordered=True, seed=20261212):
    """Create feasible moment targets. The model rows are real, the queries constructed."""
    rng = np.random.default_rng(seed)
    anchor = np.zeros(A.shape[1])
    anchor[1:4] = (0.45, -0.30, 0.15)
    v = rng.standard_normal(A.shape[1])
    v /= np.linalg.norm(v)
    t = np.linspace(-0.25, 0.25, count)
    noise = rng.standard_normal((count, A.shape[1]))
    noise -= np.outer(noise @ v, v)
    noise /= np.linalg.norm(noise, axis=1)[:, None]
    if not ordered:
        order = rng.permutation(count)
        t, noise = t[order], noise[order]
    points = anchor + np.outer(t, v) + epsilon * noise
    targets = np.stack([plain_map(A, point) for point in points])
    return anchor, v, t, targets


def classify(scores):
    """0=lower bound, 1=free, 2=upper bound. Choose free at either exact hinge."""
    code = (scores >= -0.5).astype(np.int8)
    code += scores > 1.0
    return code


def gram(X):
    return X.T @ X


def newton(oracle, initial, targets, tol=1.e-10, warm=True, max_iter=35):
    """A single solver for all indexed/full oracles. No oracle sees the planted solutions.

    Cached G,H at the last accepted point carry over across target changes.
    Globalization is a residual-infinity-norm backtrack, capped with explicit failure.
    Singular Hessians are errors in this benchmark, never repaired by changing the QP.
    """
    y = np.copy(initial)
    G, H = oracle.evaluate(y)
    points = []
    for i, target in enumerate(targets):
        if not warm and i:
            y = np.copy(initial)
            G, H = oracle.evaluate(y)
        for _ in range(max_iter):
            r = target - G
            norm = np.max(np.abs(r))
            if norm <= tol:
                break
            step = np.linalg.solve(H, r)
            for power in range(21):
                alpha = 0.5 ** power
                trial = y + alpha * step
                G1, H1 = oracle.evaluate(trial)
                if np.max(np.abs(target - G1)) <= (1. - 1.e-4 * alpha) * norm:
                    y, G, H = trial, G1, H1
                    break
            else:
                raise RuntimeError(f'backtracking failed on target {i}')
        else:
            raise RuntimeError(f'Newton cap reached on target {i}')
        points.append(y.copy())
    return np.stack(points)


class FullScan:
    """Recompute the active Gram matrix from all rows on every evaluation."""

    def __init__(self, A, anchor):
        self.A = A
        self.n = len(A)
        self.calls = self.rows = self.changed = 0

    def evaluate(self, y):
        q = self.A @ y
        free = (q >= -0.5) & (q <= 1.0)
        H = gram(self.A[free]) / self.n
        G = self.A.T @ np.clip(1. + q, 0.5, 2.) / self.n
        self.calls += 1
        self.rows += self.n
        return G, H


class ActiveScan(FullScan):
    """Exact score scan. Update H and affine intercept c only at changed rows."""

    def __init__(self, A, anchor):
        super().__init__(A, anchor)
        self.code = None

    def _initialize(self, scores):
        self.code = classify(scores)
        self.H = gram(self.A[self.code == 1])
        self.c = self.A.T @ OFFSETS[self.code]
        self.rows += self.n

    def _update(self, ids, scores, X=None):
        code = classify(scores)
        old = self.code if ids is None else self.code[ids]
        flip = np.flatnonzero(code != old)
        if not len(flip):
            return
        rows = flip if ids is None else ids[flip]
        before, after = old[flip], code[flip]
        B = self.A[rows] if X is None else X[flip]
        self.H += gram(B[after == 1]) - gram(B[before == 1])
        self.c += B.T @ (OFFSETS[after] - OFFSETS[before])
        self.code[rows] = after
        self.changed += len(rows)

    def _result(self, y):
        return (self.H @ y + self.c) / self.n, self.H / self.n

    def evaluate(self, y):
        self.calls += 1
        scores = self.A @ y
        if self.code is None:
            self._initialize(scores)
        else:
            self.rows += self.n
            self._update(None, scores)
        return self._result(y)


class ExpiryScan(ActiveScan):
    """Direction-independent activity certificates using cumulative path length.

    A checked row a with score s stays in its current affine piece until the
    iterate has traveled at least min(|s+0.5|,|s-1|)/||a||. Deadlines are
    rounded down to dyadic groups. Every trial, rejected or accepted, consumes
    path length. Correct in exact arithmetic. The small double-precision pad
    is conservative in practice, but is not interval verification.
    """

    def __init__(self, A, anchor):
        super().__init__(A, anchor)
        self.inverse_norm = 1. / np.sqrt(np.einsum('ij,ij->i', A, A))
        self.queue = []
        self.serial = 0
        self.clock = 0.

    def _schedule(self, ids, scores, y):
        inv = self.inverse_norm if ids is None else self.inverse_norm[ids]
        radius = np.minimum(np.abs(scores + .5), np.abs(scores - 1.)) * inv
        radius -= 64. * EPS * (1. + np.linalg.norm(y) + self.clock)
        # Rounding down uses a conservative power-of-two lower bound. A
        # nonpositive margin must expire at the next evaluation, even if dy=0.
        level = np.frexp(np.maximum(0., radius))[1] - 1
        level[radius <= 0.] = -1075
        order = np.argsort(level, kind='stable')
        levels = level[order]
        groups = np.flatnonzero(np.diff(levels)) + 1
        payload = order if ids is None else ids[order]
        for lo, hi in zip(np.r_[0, groups], np.r_[groups, len(order)]):
            expiry = self.clock + 2. ** int(levels[lo])
            self.serial += 1
            # Copy each slice, so a few late expirations cannot retain a large batch.
            heapq.heappush(self.queue, (expiry, self.serial, payload[lo:hi].copy()))

    def evaluate(self, y):
        self.calls += 1
        if self.code is None:
            scores = self.A @ y
            self._initialize(scores)
            self._schedule(None, scores, y)
        else:
            self.clock += np.linalg.norm(y - self.last)
            pending = []
            while self.queue and self.queue[0][0] <= self.clock:
                pending.append(heapq.heappop(self.queue)[2])
            if pending:
                ids = pending[0] if len(pending) == 1 else np.concatenate(pending)
                X = self.A[ids]
                scores = X @ y
                self.rows += len(ids)
                self._update(ids, scores, X)
                self._schedule(ids, scores, y)
        self.last = y.copy()
        return self._result(y)


class FlatExpiryScan(ExpiryScan):
    """Same path bound with dense deadline metadata and no deadline grouping.

    This makes a sequential scalar pass at each evaluation. Only expired rows of
    A are read. Account for the n extra deadline comparisons in any work claim.
    """

    def _refresh(self, ids, scores, y):
        inv = self.inverse_norm if ids is None else self.inverse_norm[ids]
        radius = np.minimum(np.abs(scores + .5), np.abs(scores - 1.)) * inv
        radius -= 64. * EPS * (1. + np.linalg.norm(y) + self.clock)
        if ids is None:
            self.deadline = self.clock + radius
        else:
            self.deadline[ids] = self.clock + radius

    def evaluate(self, y):
        self.calls += 1
        if self.code is None:
            scores = self.A @ y
            self._initialize(scores)
            self._refresh(None, scores, y)
        else:
            self.clock += np.linalg.norm(y - self.last)
            ids = np.flatnonzero(self.deadline <= self.clock)
            if len(ids):
                X = self.A[ids]
                scores = X @ y
                self.rows += len(ids)
                self._update(ids, scores, X)
                self._refresh(ids, scores, y)
        self.last = y.copy()
        return self._result(y)
