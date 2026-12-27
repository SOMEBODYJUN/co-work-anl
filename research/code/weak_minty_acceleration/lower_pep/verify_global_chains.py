"""Exact tests of the two global lower-bound instances in adversary.md.

Run from repository root with Python >= 3.9. No optimizer or random seed.
The grid is a regression check. The unrestricted proof is in the report.
"""
from fractions import Fraction
from itertools import product
from math import cos, pi

# Integer units of a/4 for x, La/4 for the clipped field.
A = 4
C = A // 2
GRID = (-8, 0, 1, 2, 3, 4, 8)


def clipped(x):
    b, out = C, []
    for t in x:
        out.append(min(b, max(-b, t - A)))
        b = min(C, max(0, t))
    return tuple(out)


def norm2(x):
    return sum(t * t for t in x)


def signed_shift(x):
    """Input in units of R, output in LR. The root is the last unit vector."""
    sign = (-1) ** (len(x) + 1)
    return (sign * (x[-1] - 1),) + x[:-1]


def check(d):
    zero = (0,) * d
    root = (A,) * d
    assert clipped(root) == zero
    assert signed_shift((0,) * (d - 1) + (1,)) == zero

    # The fields below use different units. Check the values independently.
    best_clip, best_shift = None, None
    count = 0
    for prefix in product(GRID, repeat=d - 1):
        x = prefix + (0,)
        f = clipped(x)
        j = next(i for i, t in enumerate(x) if t <= C)
        assert f[j] == -C
        assert all(v * (t - A) >= v * v for t, v in zip(x, f))
        assert norm2(f) >= C * C
        best_clip = min(norm2(f), best_clip) if count else norm2(f)
        q = signed_shift(x)
        assert norm2(q) == norm2(x) + 1
        best_shift = min(norm2(q), best_shift) if count else norm2(q)
        count += 1

    # Every prefix query through j=d-1 attains the clipped-chain floor.
    x = zero
    for j in range(d):
        assert x == (A,) * j + (0,) * (d - j)
        f = clipped(x)
        assert f == (0,) * j + (-C,) + (0,) * (d - 1 - j)
        x = tuple(t - 2 * v for t, v in zip(x, f))
    assert x == root
    normalized = Fraction(best_clip, d * A * A)
    assert normalized == Fraction(1, 4 * d) and best_shift == 1
    return count, normalized, best_shift


def main():
    print("N output d grid_size min_clip_sq min_shift_sq tau_plateau")
    for n in range(2, 6):
        for mode, d in (("queried", n), ("span", n + 1)):
            count, clip_sq, shift_sq = check(d)
            tau = 0.0 if d == 2 else cos(pi / d)
            print(n, mode, d, count, clip_sq, shift_sq, f"{tau:.9f}")


if __name__ == "__main__":
    main()
