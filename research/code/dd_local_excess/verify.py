#!/usr/bin/env python3
"""Exact finite algebra checks for C520; no infinite-time claim is inferred."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import platform


@dataclass(frozen=True)
class Q2:
    """a + b sqrt(2), with exact ordering."""
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        other = lift(other)
        return Q2(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, other):
        return self + -lift(other)

    def __rsub__(self, other):
        return lift(other) + -self

    def __mul__(self, other):
        other = lift(other)
        return Q2(self.a * other.a + 2 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        d = a * a - 2 * b * b
        assert d != 0  # sqrt(2) is irrational
        return ((d > 0) - (d < 0)) * ((a > 0) - (a < 0))


def lift(x):
    return x if isinstance(x, Q2) else Q2(F(x))


def unit(r):
    return ((1-r*r)/(1+r*r), 2*r/(1+r*r))


def norm2(v):
    return sum((x*x for x in v), Q2())


def norm_increase_at_most(qx, qy, budget):
    # sqrt(qy) <= sqrt(qx) + budget, using exact ordered-field arithmetic.
    delta = qy-qx-budget*budget
    return delta.sign() <= 0 or (delta*delta-4*budget*budget*qx).sign() <= 0


def main():
    cases = 0
    local = 0
    outside = 0
    global_failures = 0
    sqrt2 = Q2(F(0), F(1))
    times = [F(1, 4), F(1, 8), F(1, 31), F(1, 100), F(1, 1000)]
    directions = [(F(1), F(0)), (F(-1), F(0)), (F(0), F(1)), (F(0), F(-1))]
    directions += [unit(F(j, 7)) for j in range(-14, 15)]
    for t in times:
        a = t/(1+t)
        d = a*a+t*a/3
        q_sq = (3*t*t+2*t*a+6*a*a)/11
        assert a*a < q_sq < t*t
        assert 8*a*a <= 3*(t*t+a*a+2*t*a/3)
        assert (11*q_sq/t**2-3)/6 == d/t**2
        assert 3*(1+t)/(1-t)-1 <= 4
        for c, s in directions:
            u = (lift(t*c), lift(t*s))
            v = (-u[0]*F(1, 3)-sqrt2*F(2, 3)*u[1],
                 sqrt2*F(2, 3)*u[0]-u[1]*F(1, 3))
            v = tuple(x*(1/(1+t)) for x in v)
            assert norm2(u) == lift(t*t)
            assert norm2(v) == lift(a*a)
            step = tuple(x-y for x, y in zip(u, v))
            assert norm2(step) == lift(t*t+a*a+2*t*a/3)
            assert sum((x*y for x, y in zip(step, v)), Q2()) == lift(-d)
            candidates = [unit(t*F(j, 16)) for j in range(-32, 33)]
            candidates += [(F(-1), F(0))]
            for zx, zy in candidates:
                h = (1-zx)**2+zy*zy
                qx = lift(t*t)+(1+u[0])*h
                qy = lift(a*a)+(1+v[0])*h
                assert (qx-t*t).sign() >= 0
                assert (qy-a*a).sign() >= 0
                cases += 1
                if (qx-4*t*t).sign() <= 0:
                    local += 1
                    assert h <= 3*t*t/(1-t)
                    assert norm_increase_at_most(qx, qy, 4*(t-a))
                else:
                    outside += 1
                    if not norm_increase_at_most(qx, qy, 4*(t-a)):
                        global_failures += 1
    previous, current = 2, -2
    recurrence = []
    for m in range(1, 81):
        assert current % 3 == 1
        assert current != 2*3**m
        recurrence.append(m)
        previous, current = current, -2*current-9*previous
    assert global_failures > 0
    # An exact harmonic-radius prefix; the analytic comparison proves divergence.
    for k in range(100):
        t = F(1, 4+k)
        assert t/(1+t) == F(1, 5+k)
    result = {
        'status': 'PASS', 'python': platform.python_version(),
        'arithmetic': 'Fraction and exactly ordered Q(sqrt(2)); no tolerances or randomness',
        'input_output_target_cases': cases, 'local_cases': local,
        'outside_local_window': outside, 'global_inequality_rejections': global_failures,
        'nonperiodic_rotation_recurrences': len(recurrence),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Finite algebra and graph-example samples only; convergence, coverage, '
                 'complete fibers and infinite-length conclusions use the canonical proof.'
    }
    destination = Path(__file__).with_name('results.json')
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
