"""Exact arithmetic for the rank-two cubic continuation, informed-b round 006."""

from fractions import Fraction
from math import comb


def triple(first, second, third, correction):
    """The trilinear form after the first flop."""
    x, y = first
    u, v = second
    a, b = third
    return 6 * x * u * a - 4 * (x * v * b + u * y * b + a * y * v) - correction * y * v * b


def wall_checks():
    h, b, endpoint = (1, 0), (0, 1), (1, -1)
    assert [triple(h, h, h, 6), triple(h, h, b, 6),
            triple(h, b, b, 6), triple(b, b, b, 6)] == [6, 0, -4, -6]
    assert [triple(endpoint, endpoint, endpoint, 6),
            triple(h, endpoint, endpoint, 6), triple(h, h, endpoint, 6)] == [0, 2, 6]
    assert [triple(endpoint, endpoint, basis, 6) for basis in (h, b)] == [2, 2]
    # In ascending order of degree: 6(r-1)(r^2+r-1).
    factors = ([-1, 1], [-1, 1, 1])
    expanded = [0] * 4
    for i, left in enumerate(factors[0]):
        for j, right in enumerate(factors[1]):
            expanded[i + j] += 6 * left * right
    assert expanded == [6, -12, 0, 6]
    # For all y >= 3, N >= 7, the bound is strict because sqrt(2/3) < 5/6.
    assert Fraction(2, 3) < Fraction(5, 6) ** 2 < 1
    assert 27 * (7 - 8 * Fraction(5, 6)) == 9
    x, y = 1, 2
    assert (6*x**3 - 12*x*y**2, y**3) == (-42, 8)
    assert triple((x, -y), (x, -y), (x, -y), 7) == 14
    print("First-flop bounds: y >= 3 gives a strict lower bound of 9; y = 2 gives at least 14.")
    print("At N = 6: L^3 = 0, H L^2 = 2, H^2 L = 6, L^2(xH+yB) = 2(x+y).")


def moment_checks():
    # A rational witness for oriented corrections, separate from any geometric realization.
    # Starting with N = 3, cross primitive slopes 3/2 and 4/3. At r = 5/4
    # both contributions are positive, with one degree-two curve and two degree-one curves.
    r = Fraction(5, 4)
    walls = [(3, 2, [2]), (4, 3, [1, 1])]
    linear = cubic = Fraction(0)
    entries = []
    for p, q, degrees in walls:
        distance = p - q*r
        assert distance > 0
        curve_intersections = [degree * (q*r - p) for degree in degrees]
        linear -= sum(curve_intersections)
        cubic -= sum(value**3 for value in curve_intersections)
        entries.extend(degree * distance for degree in degrees)
    assert entries == [Fraction(1), Fraction(1, 4), Fraction(1, 4)]
    assert linear == Fraction(3, 2) and cubic == Fraction(33, 32)
    assert cubic == sum(value**3 for value in entries) < sum(entries)**3
    assert (6*r**3 - 12*r + 3 + cubic, 12*r - 6 - 2*linear) == (Fraction(3, 4), 6)
    print("Two-wall oriented arithmetic: cubic correction 33/32, linear moment 3/2.")


def numerator_basis(series):
    return [
        sum((-1)**j * comb(4, j) * series(n - j) for j in range(min(n, 4) + 1))
        for n in range(5)
    ]


def section_ring_checks():
    # The three columns give coefficients multiplying 1, A and b.
    series_basis = (lambda n: int(n == 0), lambda n: n**3, lambda n: n)
    coefficients = list(zip(*(numerator_basis(series) for series in series_basis)))
    assert coefficients == [(1, 0, 0), (-4, 1, 1), (6, 4, -2), (-4, 1, 1), (1, 0, 0)]
    # Above degree four, all coefficients vanish. Verify the whole fourth-difference
    # polynomial for n^k by its coefficients, independently of n.
    for k in (1, 3):
        for i in range(k + 1):
            assert sum((-1)**j * comb(4, j) * comb(k, i) * (-j)**(k-i)
                       for j in range(5)) == 0
    candidates = {}
    # The Vieta bound A+b <= 8 and A >= p already give p <= 4.
    for p in range(1, 5):
        for q in range(p):
            if 2*q*q >= p*p:
                continue
            a = p * (p*p - 2*q*q)
            if a + p > 8:
                continue
            z_linear = a + p - 4
            z_constant = 4*a - 2*p + 4
            candidates[(p, q)] = (a, p, z_linear**2 - 4*z_constant)
    assert candidates == {(1, 0): (1, 1, -20), (2, 1): (4, 2, -60), (3, 2): (3, 3, -36)}
    h = [1] + [m**3 + m for m in range(1, 4)]
    assert h == [1, 2, 10, 30]
    products = [2*h[m - 1] - h[m - 2] for m in (2, 3)]
    assert products == [3, 18] and [h[m] - products[m-2] for m in (2, 3)] == [7, 12]
    chi_curve = 0 - 2*(-2) + (-10)
    assert 1 - chi_curve == 7
    print("All remaining Hilbert numerators have z-discriminants -20, -60, -36.")
    print("The base curve has arithmetic genus 7; the pencil needs 7 and 12 new generators in degrees 2 and 3.")


if __name__ == "__main__":
    wall_checks()
    moment_checks()
    section_ring_checks()
