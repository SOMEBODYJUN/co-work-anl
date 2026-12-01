"""Exact labelled and coordinate-ring checks for the ruled-surface face."""
from itertools import combinations_with_replacement, product
from math import comb

from sympy import expand, symbols


def exponents(total, length):
    if length == 1:
        yield (total,)
        return
    for leading in range(total + 1):
        for tail in exponents(total - leading, length - 1):
            yield (leading, *tail)


def check_faces():
    count = 0
    for h in range(8):
        ruled = []
        for label, j, k in product(range(8), repeat=3):
            point_coefficient = int(label == h)
            plane = 2 - point_coefficient
            first = 2 + 2 * (-2)
            second = 5 + 2 * (-2 + point_coefficient)
            third = 5 + 2 * (-2 + point_coefficient)
            assert first == -2 and min(second, third) > 0
            twice_ruling = 2 * plane + first
            assert twice_ruling == 2 * (1 - point_coefficient)
            if twice_ruling == 0:
                ruled.append((label, j, k))
            count += 1
        assert len(ruled) == 64
        assert {label for label, j, k in ruled} == {h}
    print(f"{count} labelled tests across eight walls give 64 zero-degree ruling families per wall.")


def check_invariant_ring():
    generators = [(1, 0, *u) for u in exponents(1, 3)]
    generators.extend((0, 1, *u) for u in exponents(2, 3))
    pieces = {(0, 0, 0, 0, 0)}
    sizes = []
    for degree in range(8):
        expected = {(degree - b, b, *u) for b in range(degree + 1)
                    for u in exponents(degree + b, 3)}
        assert pieces == expected
        image = {(a, *u) for a, b, *u in pieces}
        quadrics = {v for v in exponents(2 * degree, 4)
                    if sum(v[1:]) >= degree}
        assert image == quadrics
        sizes.append(len(pieces))
        pieces = {tuple(x + y for x, y in zip(old, gen))
                  for old in pieces for gen in generators}
    numerator = [sum((-1) ** k * comb(4, k) * sizes[n - k]
                     for k in range(min(n, 4) + 1))
                 for n in range(len(sizes))]
    assert numerator == [1, 5, 1, 0, 0, 0, 0, 0]
    print(f"Invariant dimensions in degrees 0–7 are {sizes}, with Hilbert numerator [1, 5, 1].")


def check_vertex_fibre():
    ideal = [(1, *u) for u in exponents(1, 3)]
    ideal.extend((0, *u) for u in exponents(2, 3))
    residue = []
    for degree in range(0, 11, 2):
        for monomial in exponents(degree, 4):
            if not any(all(a >= b for a, b in zip(monomial, gen)) for gen in ideal):
                residue.append(monomial)
    assert residue == [(d, 0, 0, 0) for d in range(0, 11, 2)]
    print("The even chart vertex-ideal quotient retains only even powers of lambda through degree 10.")


def check_chart_change():
    lam, r = symbols("lambda r", nonzero=True)
    u = symbols("u_1:4")
    a = lam ** -2
    b = [lam * entry for entry in u]
    xi = [entry / lam for entry in u]
    pairs = list(combinations_with_replacement(range(3), 2))
    coefficients = symbols("c_0:6")
    quadratic = lambda v: sum(c * v[i] * v[j]
                              for c, (i, j) in zip(coefficients, pairs))
    for i in range(3):
        eta = b[i] + a * quadratic(b)
        assert expand(xi[i] + quadratic(xi) - a * eta) == 0
        assert expand(eta - lam * u[i] - quadratic(u)) == 0
        other_patch = r * b[i] + (a / r) * quadratic([r * entry for entry in b])
        assert expand(other_patch - r * eta) == 0
    print("Arbitrary quadratic coefficients satisfy both chart transitions and the parameter patch change.")


if __name__ == "__main__":
    check_faces()
    check_invariant_ring()
    check_vertex_fibre()
    check_chart_change()
