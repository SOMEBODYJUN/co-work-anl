"""Past-only secant scheduling. No image target, held-out score or future residual."""
from collections import deque
from dataclasses import dataclass
import math

import torch


@dataclass(frozen=True)
class Decision:
    alpha: float
    secant: float | None
    ema: float | None


class MDPHController:
    """State for a single trajectory. Each input is a fixed-point residual and its output Tz."""

    def __init__(self, cap=2.8, growth=1.18, aggressive_steps=10, fallback=1.2):
        if not 1.6 <= cap <= 2.8 or not 1.0 <= growth <= 10 or not 1.2 <= fallback <= 1.8:
            raise ValueError("Invalid relaxation cap, growth threshold or fallback")
        if not isinstance(aggressive_steps, int) or aggressive_steps < 0:
            raise ValueError("aggressive_steps must be nonnegative")
        self.cap = cap
        self.growth = growth
        self.aggressive_steps = aggressive_steps
        self.fallback = fallback
        self.history = deque(maxlen=3)
        self.cooldown = 0
        self.ema = None
        self.previous = None
        self.alpha = 1.6
        self.rejections = 0

    def reject(self, norm, aggressive):
        """Test a trial at the next paid network call, before exposing its image."""
        if not aggressive:
            return False
        bad = not math.isfinite(norm) or (self.history and norm > self.growth * max(self.history))
        if bad:
            self.rejections += 1
            self.cooldown = 4
            self.previous = self.ema = None
            self.alpha = self.fallback
            self.history.clear()
            return True
        return False

    def choose(self, residual, output, norm, nfe):
        eta = None
        if nfe > self.aggressive_steps or self.rejections >= 2:
            self.history.append(norm)
            return Decision(min(self.alpha, 1.6), None, self.ema)
        if self.previous is not None:
            r0, output0 = self.previous
            dr = (residual - r0).flatten()
            den = torch.dot(dr, dr)
            num = torch.dot(dr, (output - output0).flatten())
            raw = float(torch.where(den > 1e-12 * norm**2, num / den, torch.nan))
            if math.isfinite(raw):
                eta = raw
                limited = min(1.5, max(-0.8, raw))
                self.ema = limited if self.ema is None else .6 * limited + .4 * self.ema
        self.previous = (residual, output)
        self.history.append(norm)
        if self.cooldown:
            self.cooldown -= 1
            self.alpha = self.fallback
        elif eta is None:
            self.alpha = 1.6
        else:
            self.alpha = max(self.fallback, min(self.cap, self.alpha + .5, 1.85 * (1 + self.ema)))
        return Decision(self.alpha, eta, self.ema)
