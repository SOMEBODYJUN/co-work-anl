"""可重放的多空组合 QP。w 的一个单位为净资产的 1/n。"""

from numbers import Integral

import numpy as np
from scipy import sparse


def _integer(name, value, minimum, maximum=None):
    if (not isinstance(value, Integral) or isinstance(value, bool)
            or value < minimum or (maximum is not None and value > maximum)):
        raise ValueError(f"invalid {name}: {value!r}")
    return int(value)


class Portfolio:
    """固定风险和约束矩阵。day(t) 独立于历史调用及求解器的返回值。"""

    days = 250
    turnover = 0.20  # 双边成交额 / 净资产
    leverage = 1.40
    lower, upper = -1.5, 3.5
    cost = 0.03

    def __init__(self, n, k, seed):
        self.n = n = _integer("n", n, 8)
        self.k = k = _integer("k", k, 1, n - 1)
        self.seed = _integer("seed", seed, 0)
        rng = self._rng(0)

        # 每个行业一条等式，合计即净持仓 n，避免添加线性相关的预算行。
        self.sector = rng.permutation(n) % min(10, n // 4)
        counts = np.bincount(self.sector)
        industry = sparse.csc_matrix(
            (1 / np.sqrt(counts[self.sector]), (self.sector, np.arange(n))),
            shape=(len(counts), n),
        )
        # 先消掉各组均值，再用薄 QR 产生三个风格与两条中性持仓方向。
        basis = rng.uniform(-1, 1, (n, 5))
        basis -= industry.T @ (industry @ basis)
        orthogonal, _ = np.linalg.qr(basis, mode="reduced")
        self.style = orthogonal[:, :3]
        neutral = orthogonal[:, 3:]
        radius = np.linalg.norm(neutral, axis=1).max()
        self._tilts = neutral * min(0.8 * np.sqrt(n), 2.4 / radius)

        # 用列范数控制不同规模的因子强度，保留行业内相关。
        factors = rng.standard_normal((n, k))
        factors += 0.4 * rng.standard_normal((len(counts), k))[self.sector]
        self.F = factors / np.linalg.norm(factors, axis=0)
        self.d = rng.uniform(0.6, 1.4, n)
        indices = np.arange(k)
        vol = rng.uniform(1.0, 2.0, k)
        self.Sigma = np.outer(vol, vol) * 0.3 ** np.abs(np.subtract.outer(indices, indices))
        self._signals = rng.standard_normal((3, n))

        # x = [w, z, a, b]。z 是风险因子敞口，a、b 分别界定交易和持仓绝对值。
        self.P = sparse.block_diag(
            (sparse.diags(self.d), sparse.csc_matrix(self.Sigma),
             sparse.csc_matrix((2 * n, 2 * n))), format="csc"
        )
        eye = sparse.eye(n, format="csc")
        total = sparse.csc_matrix(np.full((1, n), 1 / np.sqrt(n)))
        self.A = sparse.bmat([
            [sparse.csc_matrix(self.F.T), -sparse.eye(k), None, None],
            [industry, None, None, None],
            [sparse.csc_matrix(self.style.T), None, None, None],
            [eye, None, None, None],
            [eye, None, -eye, None],
            [eye, None, eye, None],
            [eye, None, None, -eye],
            [eye, None, None, eye],
            [None, None, total, None],
            [None, None, None, total],
        ], format="csc")

        target = np.r_[np.zeros(k), np.sqrt(counts), np.zeros(3)]
        m = target.size
        self._lo = np.full(self.A.shape[0], -np.inf)
        self._hi = np.full(self.A.shape[0], np.inf)
        self._lo[:m] = self._hi[:m] = target
        self._lo[m:m + n], self._hi[m:m + n] = self.lower, self.upper
        self._positive_trade = slice(m + n, m + 2 * n)    # w - a <= w_prev
        self._negative_trade = slice(m + 2 * n, m + 3 * n)  # w + a >= w_prev
        self._hi[m + 3 * n:m + 4 * n] = 0
        self._lo[m + 4 * n:m + 5 * n] = 0
        self._hi[-2:] = np.sqrt(n) * np.array([self.turnover, self.leverage])
        self.q, self.l, self.u = self.day(0)

    def _rng(self, stream):
        return np.random.Generator(np.random.PCG64([self.seed, stream]))

    def previous(self, t):
        """第 t 日开盘的公共参考持仓，可直接用于构造可行点。"""
        t = _integer("t", t, 0, self.days - 1)
        return 1 + self._tilts[:, 0] * np.cos(t / 55) + self._tilts[:, 1] * np.sin(t / 55)

    def feasible(self, t=0):
        """默认参考路径的完整可行点，不代表最优解。"""
        w = self.previous(t)
        return np.concatenate((w, self.F.T @ w, np.zeros(self.n), np.abs(w)))

    def weights(self, x):
        """取解向量前 n 项并换算为净资产比例。"""
        return np.asarray(x)[:self.n] / self.n

    def day(self, t, previous=None):
        """返回独立的 q, l, u。可用等权为 1 的外部持仓替换默认路径。"""
        t = _integer("t", t, 0, self.days - 1)
        n, k = self.n, self.k
        if previous is None:
            previous = self.previous(t)
        else:
            previous = np.asarray(previous, dtype=float)
            if previous.shape != (n,) or not np.isfinite(previous).all():
                raise ValueError("previous must be a finite vector of length n")
        base, fast, slow = self._signals
        shock = self._rng(t + 1).standard_normal(n)
        alpha = 0.8 * base + 0.5 * (np.cos(t / 23) * fast + np.sin(t / 23) * slow)
        q = np.zeros(3 * n + k)
        q[:n] = -alpha - 0.06 * shock
        q[n + k:2 * n + k] = self.cost
        l, u = self._lo.copy(), self._hi.copy()
        u[self._positive_trade] = l[self._negative_trade] = previous
        return q, l, u


def build(n=500, k=10, seed=42):
    """生成 n 个资产、k 个风险因子的稀疏组合实例。"""
    return Portfolio(n, k, seed)
