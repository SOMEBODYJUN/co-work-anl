"""Evaluate a clipped affine calibration map using a fixed line and row events."""

import numpy as np

from calibration_common import ActiveScan


class TubeScan:
    """Evaluate G and one rowwise Newton matrix, with a full-scan fallback."""

    def __init__(self, a, anchor, direction, block=256, t_limit=0.5, r_limit=None):
        self.a = a
        self.anchor = anchor
        self.direction = direction / np.linalg.norm(direction)
        self.t_limit = t_limit
        self.r_limit = r_limit
        self.active = ActiveScan(a, anchor) if r_limit is not None else None
        self.block = block
        self.rows = self.calls = self.changed = self.fallbacks = 0
        n = len(a)
        raw = 1 + a @ anchor
        slope = a @ self.direction
        perp = np.linalg.norm(a - slope[:, None] * self.direction, axis=1)

        self.row = np.tile(np.arange(n), 2)
        self.sign = np.repeat([1.0, -1.0], n)
        self.bias = np.concatenate((raw - 0.5, raw - 2))
        self.slope = np.tile(slope, 2)
        distance = np.tile(perp, 2)
        moving = self.slope != 0
        self.knot = np.divide(-self.bias, self.slope, out=np.zeros(2 * n), where=moving)
        self.ratio = np.divide(distance, np.abs(self.slope), out=np.zeros(2 * n), where=moving)
        self.delta = self.sign * np.sign(self.slope)

        inside = np.flatnonzero(moving & (self.knot > -t_limit) & (self.knot <= t_limit))
        self.line_ids = inside[np.argsort(self.knot[inside], kind="stable")]
        self.line_knots = self.knot[self.line_ids]
        left_hinge = np.where(moving, (-t_limit >= self.knot) == (self.slope > 0), self.bias >= 0)
        free = left_hinge[:n] & ~left_hinge[n:]
        free_rows = a[free]
        base_h = free_rows.T @ free_rows / n
        left_raw = raw - t_limit * slope
        base_b = a.T @ np.clip(left_raw, 0.5, 2) / n + t_limit * base_h @ self.direction

        self.prefix_h = [base_h]
        self.prefix_b = [base_b]
        for start in range(0, len(self.line_ids) - block + 1, block):
            ids = self.line_ids[start:start + block]
            dh, db = self.moments(ids, self.delta[ids])
            self.prefix_h.append(self.prefix_h[-1] + dh)
            self.prefix_b.append(self.prefix_b[-1] + db)

        can_cross = np.ones(2 * n, dtype=bool)
        if r_limit is not None:
            extent = t_limit * np.abs(self.slope) + r_limit * distance
            extent += 8e-13 * (1 + np.abs(self.slope) + distance)
            can_cross = np.abs(self.bias) <= extent
        transversal = np.flatnonzero(moving & (self.ratio > 0) & can_cross)
        shell = np.zeros(2 * n, dtype=int)
        fraction, exponent = np.frexp(self.ratio[transversal])
        shell[transversal] = exponent - (fraction == 0.5)
        order = np.lexsort((self.knot[transversal], shell[transversal]))
        transversal = transversal[order]
        powers = shell[transversal]
        splits = np.flatnonzero(np.diff(powers)) + 1
        self.shells = []
        for ids in np.split(transversal, splits):
            if ids.size:
                self.shells.append((2.0**int(shell[ids[0]]), self.knot[ids], ids))

        stationary = np.flatnonzero(~moving & (distance > 0) & can_cross)
        margin = np.abs(self.bias[stationary]) / distance[stationary]
        order = np.argsort(margin, kind="stable")
        self.fixed_ids = stationary[order]
        self.fixed_margins = margin[order]

    def moments(self, ids, signed):
        rows = self.a[self.row[ids]]
        weighted = rows * (signed / len(self.a))[:, None]
        return rows.T @ weighted, weighted.T @ self.bias[ids]

    def _nearby(self, t, radius):
        candidates = []
        stop = self.fixed_margins.searchsorted(radius, side="right")
        if stop:
            candidates.append(self.fixed_ids[:stop])
        for upper, knots, ids in self.shells:
            half_width = upper * radius
            begin = knots.searchsorted(t - half_width, side="left")
            end = knots.searchsorted(t + half_width, side="right")
            if end > begin:
                candidates.append(ids[begin:end])
        if not candidates:
            return np.empty(0, dtype=int)
        return np.concatenate(candidates)

    def _full(self, y):
        self.fallbacks += 1
        self.rows += len(self.a)
        if self.active is not None:
            return self.active.evaluate(y)
        raw = 1 + self.a @ y
        free = self.a[(raw >= 0.5) & (raw < 2)]
        return self.a.T @ np.clip(raw, 0.5, 2) / len(self.a), free.T @ free / len(self.a)

    def evaluate(self, y):
        self.calls += 1
        delta = y - self.anchor
        t = float(delta @ self.direction)
        transverse = delta - t * self.direction
        radius = np.linalg.norm(transverse)
        if abs(t) > self.t_limit or (self.r_limit is not None and radius > self.r_limit):
            return self._full(y)

        # Float64 guard for the scales used in the benchmark, not interval arithmetic.
        ids = self._nearby(t, radius + 8e-13 * (1 + abs(t) + radius))
        if ids.size > len(self.a) // 5:
            return self._full(y)

        index = self.line_knots.searchsorted(t, side="right")
        quotient, remainder = divmod(index, self.block)
        h = self.prefix_h[quotient].copy()
        b = self.prefix_b[quotient].copy()
        if remainder:
            tail = self.line_ids[index - remainder:index]
            dh, db = self.moments(tail, self.delta[tail])
            h += dh
            b += db
        self.rows += ids.size + remainder

        if ids.size:
            rows = self.a[self.row[ids]]
            along = np.where(
                self.slope[ids] != 0,
                (t >= self.knot[ids]) == (self.slope[ids] > 0),
                self.bias[ids] >= 0,
            )
            here = self.bias[ids] + rows @ delta >= 0
            flipped = here != along
            changed = ids[flipped]
            self.changed += changed.size
            # Off the reference line only the changes in the signed hinge sum remain.
            signed = self.sign[changed] * (2 * here[flipped] - 1)
            if changed.size:
                dh, db = self.moments(changed, signed)
                h += dh
                b += db
        return b + h @ delta, h
