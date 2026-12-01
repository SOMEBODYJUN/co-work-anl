"""Exact finite replays for the nodal-pencil manuscript. Python standard library only."""

from fractions import Fraction
from itertools import product
from math import comb, prod


def nodal_coefficient(degree, coordinates):
    base, *variables = coordinates
    return base ** (degree - 2) * sum(z * z for z in variables) + sum(
        2 ** ((degree - 2) * i) * z**degree
        for i, z in enumerate(variables, 1)
    )


def conic_equation(degree, w, x, y, coordinates):
    # Homogeneous sample coefficients; the global smoothness proof uses a general
    # choice subject to the mixed term being a unit at the prescribed point.
    def form(d, index):
        return sum((j + 1) ** index * z**d for j, z in enumerate(coordinates))

    return (
        w * w * nodal_coefficient(degree, coordinates)
        + w * (x * form(degree + 1, 0) + y * form(degree + 1, 1))
        + x * x * form(degree + 2, 2)
        + x * y * form(degree + 2, 3)
        + y * y * form(degree + 2, 4)
    )


def scroll_tests():
    subsets = charts = 0
    for degree in range(5, 13):
        origin = (1,) + (0,) * degree
        assert nodal_coefficient(degree, origin) == 0
        # The Hessian in the affine chart is diagonal with twos. The leading
        # magnitude 4^{-i} in any stationary support strictly dominates its tail.
        for support in range(1, 1 << degree):
            powers = [
                4 ** (degree - i) for i in range(1, degree + 1)
                if support & (1 << (i - 1))
            ]
            assert powers[0] > sum(powers[1:])
            subsets += 1
        for i in range(1, degree + 1):
            direction = [-1 if j == i else 0 for j in range(1, degree + 1)]
            # Read off the coefficient of u^2 from the actual one-variable
            # specialization by subtracting its degree-p term at a rational u.
            u = Fraction(3, 7)
            linear = tuple(u * z for z in direction)
            tail = 2 ** ((degree - 2) * i) * (-u) ** degree
            assert (nodal_coefficient(degree, (1, *linear)) - tail) / u**2 == 1
        for tau in (Fraction(-3, 2), Fraction(2, 5), Fraction(7, 3)):
            coord = tuple(Fraction((-1) ** j * (j + 1), 3) for j in range(degree + 1))
            w, x, y = Fraction(4, 3), Fraction(-2, 5), Fraction(7, 11)
            transformed = conic_equation(degree, w, x / tau, y / tau,
                                         tuple(tau * z for z in coord))
            assert transformed == tau**degree * conic_equation(degree, w, x, y, coord)
            charts += 1
        assert conic_equation(degree, 1, 1, 0, origin) == 2
        assert conic_equation(degree, 1, -1, 0, origin) == 0
        # Their odd difference gives twice the x-slope at the singular centre.
        assert Fraction(conic_equation(degree, 1, 1, 0, origin)
                        - conic_equation(degree, 1, -1, 0, origin), 2) == 1
    return subsets, charts


def canonical_tests():
    charts = section_tests = 0
    for dimension in range(2, 10):
        for exceptional_chart in range(dimension + 1):
            u = Fraction(3, 8)
            coordinate = [Fraction(i + 1, 5) for i in range(dimension + 1)]
            coordinate[exceptional_chart] = 1
            z = [u * value for value in coordinate]
            assert sum(value**2 for value in z) == u**2 * sum(value**2 for value in coordinate)
            # det of the radial-coordinate blowup change is ±u^dimension.
            diagonal = [u] * dimension
            assert prod(diagonal) / u**2 == u ** (dimension - 2)
            charts += 1
        for eta in (Fraction(1, 2), Fraction(1, 3), Fraction(3, 5)):
            degree = 2 * eta.denominator
            for node_vanishing in range(3):
                required = degree * eta
                available = node_vanishing + degree * (dimension - 2 + eta)
                assert available >= required
                assert (available == required) == (dimension == 2 and node_vanishing == 0)
                section_tests += 1
            assert degree * (2 - 3 + eta) < 0  # ordinary triple surface point, unit
    return charts, section_tests


def bicubic_tests():
    def monomials(d):
        return sum(1 for i, j in product(range(d + 1), repeat=2) if i + j <= d)

    def ambient(k):
        return comb(3 * k + 2, 2)**2 if k >= 0 else 0

    on_prime = {}
    on_centre = {}
    for k in range(1, 17):
        assert monomials(3 * k)**2 == ambient(k)
        on_prime[k] = ambient(k) - ambient(k - 1)
        on_centre[k] = ambient(k) - 2 * ambient(k - 1) + ambient(k - 2)
        if k > 1:
            assert on_prime[k] > on_prime[k - 1]
            assert on_prime[k] - on_prime[k - 1] == on_centre[k]
    assert (on_prime[1], on_prime[2], on_centre[2]) == (99, 684, 585)
    return on_prime[1], on_prime[2], on_centre[2]


if __name__ == "__main__":
    subsets, scroll_charts = scroll_tests()
    local_charts, orders = canonical_tests()
    first, second, surface = bicubic_tests()
    print(f"Explicit scroll p=5..12: {subsets} nonempty stationary supports, "
          f"{scroll_charts} nonzero chart changes, and 8 unit mixed slopes.")
    print(f"Nodal centre dimensions 2..9: {local_charts} blowup charts, "
          f"{orders} section orders, including equality and the triple-point failure.")
    print(f"Bicubic ambient monomial counts through k=16; h0(P,L)={first}, "
          f"h0(P,2L)={second}, h0(Z,2K)={surface}.")
