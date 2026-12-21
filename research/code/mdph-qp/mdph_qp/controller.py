"""A lower bound for the profile slope and a separately budgeted heuristic."""
from dataclasses import dataclass
import numpy as np


@dataclass
class Schedule:
    policy: str
    cap: float
    budget: int
    prev: float = 1.6
    last_r: object = None
    cool: int = 0
    streak: int = 0

    def propose(self, r, eta, mask):
        # r is the metric-whitened forward residual. No solution or reference score.
        if self.policy == "fixed":
            return 1.6, False
        safe = min(self.cap, 1.6 + eta, self.prev + .20)
        alpha = safe
        if self.policy == "trial":
            if self.last_r is not None:
                if not np.array_equal(mask, self.last_mask):
                    self.cool = max(self.cool, 3)
                dr = self.last_r-r
                dd = dr @ dr
                if dd > 1e-26*(r@r) and self.cool == 0 and self.budget:
                    # r_new ≈ r - alpha * (r_prev-r)/prev
                    ls = self.prev * float(r@dr)/dd
                    if ls > 2.05:
                        alpha = max(safe, min(self.cap, self.prev+.20, .9*ls))
            self.last_r, self.last_mask = r, mask
            self.cool = max(0, self.cool-1)
        self.prev = alpha
        gamble = alpha > safe
        self.budget -= int(gamble)
        return alpha, gamble

    def reject(self, old, new):
        self.streak = self.streak+1 if new>1.02*old else 0
        if not np.isfinite(new) or new>1.20*old or self.streak>=2:
            self.cool, self.prev, self.last_r, self.streak = 12, 1.6, None, 0
            return True
        return False
