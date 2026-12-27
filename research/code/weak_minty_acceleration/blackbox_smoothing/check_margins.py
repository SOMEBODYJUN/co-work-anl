"""Exact scalar inequalities for the smooth replicated block. Run with Python 3."""

from fractions import Fraction as Q


def check_margins():
    # Circle estimate for delta <= 1/64. The other branch has no arc nodes.
    sigma = Q(1, 1024)
    exponent = 9 * Q(3, 64) / (1 - Q(18, 64))
    assert exponent == Q(27, 46) < Q(3, 5)
    a = Q(3, 5)
    # Bound the exponential tail at degree two by a geometric series.
    exp_bound = 1 + a + a**2 / (2 * (1 - a / 3))
    assert exp_bound == Q(73, 40) < Q(19, 10)
    radius = Q(99, 1000)
    assert radius + sigma < Q(1, 10)
    mass = Q(19, 10) / (Q(9, 10) ** 2 * radius)
    assert mass < 24

    # Use 24 to simplify the remaining rational bounds.
    ordinary_sq, weighted_sq = 24 * Q(4, 3) ** 2, 2 * 24
    z_sq = 1 + (sigma / 2) ** 2 * ordinary_sq
    c_min = sigma - (sigma / 2) ** 2 * ordinary_sq
    q_sq = 1 / (1 - sigma**2) + 4 * weighted_sq
    az_sq = sigma**2 / (1 - sigma**2) + (sigma / 2) ** 2 * weighted_sq
    inverse_sq = 1 / sigma**2 + 4 * 9 * ordinary_sq
    assert z_sq < Q(101, 100) ** 2 and c_min > Q(1, 1100)
    assert q_sq < 14**2 and az_sq < Q(1, 275) ** 2
    assert az_sq / c_min**2 < 4**2 and inverse_sq < 1100**2

    # The compactly supported kernel expands the transition on both sides.
    width, left, right = Q(1, 32), Q(3, 32), Q(15, 32)
    assert left - width == Q(1, 16) and right + width == Q(1, 2)
    w_bound = 4 + (1 + Q(3, 2)) * 14 / (right - left)
    assert w_bound < 98
    defect = 1 - 2 * Q(98, 275) - Q(98, 275) ** 2
    assert defect > 0

    # Lower bound for t at any block with h=0 and residual below 1/2300.
    numerator = 1 - Q(1100, 2300)
    denominator_sq = 1 + (Q(101, 100) + Q(1024, 2300)) ** 2 / 64
    assert numerator > 0 and 4 * numerator**2 > denominator_sq
    hiding = Q(1, 1792)
    assert 8 * 14 * hiding == Q(1, 16)
    # M = p (N+1) (1 + 16 J / hiding^2).
    fail = (1 / (16 / hiding**2)) / hiding**2
    assert fail == Q(1, 16)
    scaled = 2300 * Q(101, 100)
    ratio = (1 - fail) * (2400 / scaled) ** 2
    assert scaled == 2323 and ratio > 1
    print(f"exponent <= {exponent}, exp <= {exp_bound}, mass <= {mass} < 24")
    print(f"w multiplier <= {w_bound} < 98, weighted defect >= {defect}")
    print(f"activation margin (4*num^2-den^2) = {4*numerator**2-denominator_sq}")
    print(f"failure <= {fail}, expected lower bound / target >= {ratio}")


if __name__ == "__main__":
    check_margins()
