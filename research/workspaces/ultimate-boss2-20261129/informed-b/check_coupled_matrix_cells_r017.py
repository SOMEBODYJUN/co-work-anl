"""Exact finite checks of the two-dimensional affine comparison reduction in B017."""
from fractions import Fraction as F
from itertools import product
from math import floor


RAYS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
CONES = tuple(zip(RAYS, RAYS[1:] + RAYS[:1]))
C = (F(1, 5), F(2, 7))
OFFSETS = ((F(0), F(0)), (-2 * C[0], -2 * C[1]))
TEST_FORMS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def add(u, v):
    return u[0] + v[0], u[1] + v[1]


def scale(t, v):
    return t * v[0], t * v[1]


def generators(w):
    """Return one of the six closed sign sectors, also for a boundary point."""
    for u, v in CONES:
        assert det(u, v) == 1
        a, b = det(w, v), det(u, w)
        if a >= 0 and b >= 0:
            return u, v, a, b
    raise AssertionError(w)


def bilinear(form, u, v):
    a, b, d = form
    return a * u[0] * v[0] + b * u[1] * v[1] + d * sum(u) * sum(v)


def times(form, u):
    a, b, d = form
    return a * u[0] + d * sum(u), b * u[1] + d * sum(u)


def compare(form, y, s):
    b = add(y, scale(-1, times(form, C)))
    return 2 * (b[0] * s[0] + b[1] * s[1]) <= bilinear(form, s, s)


def sample_vectors():
    for offset in OFFSETS:
        for i, j in product(range(-4, 5), repeat=2):
            yield offset, add(offset, (i, j))


def decompositions():
    finite = set(RAYS)
    vectors = set()
    checked = 0
    for offset, w in sample_vectors():
        u, v, a, b = generators(w)
        m, n = floor(a), floor(b)
        residue = add(scale(a - m, u), scale(b - n, v))
        assert add(residue, add(scale(m, u), scale(n, v))) == w
        assert all(q.denominator == 1 for q in add(residue, scale(-1, offset)))
        assert 0 <= a - m < 1 and 0 <= b - n < 1
        finite.add(residue)
        vectors.add(w)
        for form in TEST_FORMS:
            assert bilinear(form, u, v) >= 0
            assert bilinear(form, u, residue) >= 0
            assert bilinear(form, v, residue) >= 0
            lower = bilinear(form, residue, residue)
            lower += m * bilinear(form, u, u) + n * bilinear(form, v, v)
            assert bilinear(form, w, w) >= lower
            checked += 1
    # Each sector is unimodular, so it contains precisely one parallelotope
    # representative of each translated integer lattice, computable directly.
    exact = set(RAYS)
    for offset in OFFSETS:
        for u, v in CONES:
            a, b = det(offset, v), det(u, offset)
            exact.add(add(scale(a - floor(a), u), scale(b - floor(b), v)))
    assert finite == exact
    return finite, vectors, checked


def check_cells(finite, vectors):
    forms = ((0, 0, 0),) + TEST_FORMS + ((1, 1, 0), (1, 2, 3))
    points = list(product((F(-2), F(-1, 2), F(0), F(1, 3), F(2)), repeat=2))
    tested = 0
    for form in forms:
        for y in points + [times(form, C)]:
            inside = all(compare(form, y, s) for s in finite)
            assert inside == all(compare(form, y, s) for s in vectors)
            if inside and form == (0, 0, 0):
                assert y == (0, 0)
            if inside and form == (0, 0, 1):
                assert y[0] == y[1]
            if inside and form == (0, 1, 0):
                assert y[0] == 0
            if inside and form == (1, 0, 0):
                assert y[1] == 0
            tested += 1
    return tested


if __name__ == "__main__":
    finite_set, sample, quadratic_checks = decompositions()
    cell_checks = check_cells(finite_set, sample)
    print(f"Closed sign sectors: {len(CONES)}; rational affine cosets: {len(OFFSETS)}")
    print(f"Sampled comparison vectors: {len(sample)}; generator-form bounds: {quadratic_checks}")
    print(f"Finite comparisons including zero: {len(finite_set)}; exact real-point tests: {cell_checks}")
    print("Singular tests cover the zero form and three different rational rank-one kernels.")
