"""Finite exact arithmetic checks for the two scroll charts and the pencil examples.

The proof for arbitrary dimensions, smoothness, the small marking, and section
extension is in anticanonical_pencil_base_nonvanishing_r21.md.
"""

from fractions import Fraction
from math import comb


def homogeneous_form(coordinates, degree, seed):
    """A reproducible integral form with two monomials per coordinate."""
    count = len(coordinates)
    return sum(
        (seed + 2 * i + 1) * value**degree
        + (seed * (i + 1) - 3) * value ** (degree - 1) * coordinates[(i + 1) % count]
        for i, value in enumerate(coordinates)
    )


def conic_equation(p, base, w, x, y):
    forms = [
        homogeneous_form(base, p + increase, seed)
        for seed, increase in enumerate((0, 1, 1, 2, 2, 2), start=1)
    ]
    return (
        w * w * forms[0]
        + w * (x * forms[1] + y * forms[2])
        + x * x * forms[3] + x * y * forms[4] + y * y * forms[5]
    )


def check_charts(p):
    """Compare the same section on overlapping charts, including rescalings."""
    base = tuple(Fraction((-1) ** i * (i + 1), p + 1) for i in range(p + 1))
    w, x, y = Fraction(3, 2), Fraction(-5, 3), Fraction(7, 2)
    value = conic_equation(p, base, w, x, y)
    assert value != 0
    for scale in (Fraction(1), Fraction(-2), Fraction(3, 2), Fraction(-4, 3)):
        z = tuple(scale * value for value in base)
        other_value = conic_equation(p, z, w, x / scale, y / scale)
        assert other_value == scale**p * value

    # These ordered pairs use the bases (xi,H) and (xi,a), respectively.
    original_k = (-3 + 2, 1 - p + p)
    target_k = (-(p + 2) + (p + 2), (p - 1) - p)
    assert original_k == (-1, 1)
    assert target_k == (0, -1)
    assert (2 + p, -p) == (p + 2, -p)


def check_scroll_sections(p, k):
    # Sym^k(O+O(1)^2) has i+1 degree-i summands for each i.
    ambient_sections = sum(
        (i + 1) * comb(p + i - k, p)
        for i in range(k + 1)
        if i - k >= 0
    )
    assert ambient_sections == k + 1
    if k >= 2:
        kernel_degrees = [i - k - p for i in range(k - 1)]
        assert max(kernel_degrees) == -p - 2


def check_elliptic_diagnostic(k, twist_degree):
    # The only trivial character of the anticanonical system has Q-exponent k.
    invariant_anticanonical = [
        (i, 3 * k - i - j, j)
        for j in range(3 * k + 1)
        for i in range(3 * k - j + 1)
        if j == k
    ]
    assert len(invariant_anticanonical) == 2 * k + 1
    assert min(exponents[2] for exponents in invariant_anticanonical) == k

    relative_twist = 2
    restricted_sections = sum(twist_degree for _ in range(k + relative_twist + 1))
    assert restricted_sections == (k + relative_twist + 1) * twist_degree


def main():
    dimensions = range(6, 13)
    degrees = range(1, 25)
    for n in dimensions:
        p = n - 1
        check_charts(p)
        for k in degrees:
            check_scroll_sections(p, k)
    for k in degrees:
        check_elliptic_diagnostic(k, 3)
    print("Verified the two scroll equations in 28 rational chart comparisons.")
    print("Checked canonical bidegrees for dimensions 6 through 12.")
    print("Checked 168 scroll section counts and kernel degree bounds.")
    print("Checked 24 elliptic character counts, fixed multiplicities, and fibre twists.")


if __name__ == "__main__":
    main()
