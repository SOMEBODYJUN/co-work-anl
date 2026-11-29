"""Exact first-flop Riemann–Roch witnesses. No root approximation is used."""

# Each row gives N, p, q, a, b and the predicted Euler characteristic.
# The fractions p/q < a/b enclose the largest real root of 6z^3-12z+N.
CERTIFICATES = [
    (1, 434593, 317095, 45609, 33278, 162680),
    (2, 184643, 139662, 74225, 56143, 119188),
    (3, 845993, 667695, 108443, 85588, 19840),
    (4, 973924, 810057, 212357, 176627, 92220),
    (5, 813746, 725921, 213163, 190157, 56310),
]


def cubic(n, p, q):
    return 6 * p**3 - 12 * p * q**2 + n * q**3


def verify():
    assert [row[0] for row in CERTIFICATES] == list(range(1, 6))
    for n, p, q, a, b, expected_chi in CERTIFICATES:
        # The cubic is strictly increasing on [1, 3/2].
        assert 0 < q < p and 0 < b and 2 * a < 3 * b
        assert a * q - b * p == 1
        low, high = cubic(n, p, q), cubic(n, a, b)
        assert low < 0 < high
        # Specialization of B_N(p/q)>1 and the Farey denominator bound.
        assert 12 * p**2 - 8 * p * q + (n - 9) * q**2 > 0
        assert q + b > 9800
        six_chi = low + 6 * p - n * q
        assert six_chi == 6 * expected_chi and expected_chi > 0
        print(f"N={n}  f(low)={low}  f(high)={high}  q+b={q+b}  chi={expected_chi}")


if __name__ == "__main__":
    verify()
