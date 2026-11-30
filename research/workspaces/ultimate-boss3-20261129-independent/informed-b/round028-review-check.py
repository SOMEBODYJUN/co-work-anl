"""Exact formal chart and singular-curve checks for the B28 nonauthor review."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod


def inverse_coefficient(degree, terms):
    """Lagrange coefficient of t(w) for w=t*(1+sum c_j Y^s_j t^(j-1)).

    Y is 1/y. The common x power x^(-(degree-1)r) is stored separately.
    """
    coefficients = Counter()
    choices = [range((degree - 1) // (j - 1) + 1) for j, _, _ in terms]
    for counts in product(*choices):
        weight = sum((j - 1) * k for (j, _, _), k in zip(terms, counts))
        if weight != degree - 1:
            continue
        size = sum(counts)
        multiplier = Fraction(
            (-1) ** size * factorial(degree + size - 1),
            factorial(degree) * prod(factorial(k) for k in counts),
        )
        pole = sum(s * k for (_, s, _), k in zip(terms, counts))
        coefficients[pole] += multiplier * prod(
            c**k for (_, _, c), k in zip(terms, counts)
        )
    assert all(c.denominator == 1 for c in coefficients.values())
    return {p: int(c) for p, c in coefficients.items() if c}


def project(full, power):
    """Retain the strictly polar y terms after multiplying by y^power."""
    return {pole - power: c for pole, c in full.items() if pole > power and c}


def check_composition(coefficients, terms):
    """Independently compose the computed inverse with w at the integer Y=2."""
    u = [sum(c * 2**p for p, c in row.items()) for row in coefficients]
    n = len(u)
    power, composite = u[:], u[:]
    for _, s, c in terms:
        power = [sum(power[j] * u[k - j] for j in range(k + 1)) for k in range(n)]
        composite = [x + c * 2**s * y for x, y in zip(composite, power)]
    assert composite == [0, 1] + [0] * (n - 2)


def check_charts():
    decorated = cubic_controls = higher_controls = zero_top = 0
    sharp = increments = 0
    for q, r, d in product(range(4, 15), (1, 3), (2, 5, 10)):
        for s, cubic_pole in ((d, d), (d - 1, d), (max(1, d // 2), 1)):
            # On D(x), the graph is (x^((q-1)r)t, y^d w(t)).
            # Its jth extra coefficient is regular there since s_j <= d.
            terms = ((2, s, 1), (3, cubic_pole, 2), (4, d, -3), (5, d - 1, 1))
            coefficients = [{}] + [inverse_coefficient(j, terms) for j in range(1, q + 2)]
            check_composition(coefficients, terms)
            for j in range(1, q + 1):
                assert (q - 1) * r - (j - 1) * r >= 0
            # The determinant factor f*g gives y^d and leaves x^(-r).
            inverse = coefficients[-1]
            full = project(inverse, d)
            measured = project(full, (q - 3) * d)
            catalan = comb(2 * q, q) // (q + 1)
            a = factorial(2 * q - 1) // (factorial(q + 1) * factorial(q - 2))
            two_rows = Counter()
            two_rows[q * s] += (-1) ** q * catalan
            two_rows[(q - 2) * s + cubic_pole] += (-1) ** (q - 1) * 2 * a
            assert measured == project(two_rows, (q - 2) * d)
            # At fixed x^(-r), a nonzero Laurent polynomial is its leading
            # monomial times a unit of C[[y]], so its cyclic length is exact.
            rho = r * max(measured, default=0)
            n, tau = (q - 1) * r * d, r * s
            assert (q - 2) * rho <= 2 * (n - tau)
            decorated += 1
            no_cubic = project(inverse_coefficient(q + 1, (terms[0],) + terms[2:]),
                               (q - 2) * d)
            cubic_controls += measured != no_cubic
            only_low = inverse_coefficient(q + 1, terms[:2])
            higher_controls += full != project(only_low, d)
            if s == d:
                assert (q - 2) * rho == 2 * (n - tau)

        # Enumerate both shifted generators in the sharp coordinates L=D.
        # Every x exponent above the cut is in M0, in all 2d y rows.
        inverse = inverse_coefficient(q + 1, ((2, d, 1),))
        assert inverse == {q * d: (-1) ** q * comb(2 * q, q) // (q + 1)}
        right = (q - 1) * r + 1
        layer, slices = set(), []
        for j in range(q):
            old_size = len(layer)
            for x0, y0 in (((q - 2 - j) * r, 0), ((q - 1 - j) * r, d)):
                layer.update(product(range(x0, right), range(y0, 2 * d)))
            if j:
                slices.append(len(layer) - old_size)
        assert slices == [2 * d * r] * (q - 1)
        assert sum(1 for x, _ in layer if x < 0) == slices[-1]
        assert sum(slices[:-1]) == 2 * ((q - 1) * r * d - r * d)
        assert slices[-1] == r * max(project(inverse, (q - 2) * d))
        sharp += 1
        increments += len(slices)
    for r, k in product((1, 2, 5, 11), (1, 2, 7)):
        d, s = 10 * k, 9 * k
        full = project(inverse_coefficient(11, ((2, s, 1),)), d)
        assert full == {8 * d: 16796}
        assert not project(full, 8 * d)
        assert r * max(project(full, 7 * d)) == r * d
        zero_top += 1
    print(f"Chart reversion: {decorated} decorated jets at q=4..14; "
          f"{cubic_controls} projected cubic controls and "
          f"{higher_controls} full higher-coefficient controls.")
    print(f"Sharp quadratic slices: {sharp} examples, {increments} increments; "
          f"{zero_top} additional full zero-eighth/nonzero-seventh examples.")


def span_dimension(columns):
    basis = {}
    for column in columns:
        v = {k: Fraction(c) for k, c in column.items() if c}
        while v:
            pivot = min(v)
            c = v[pivot]
            if pivot not in basis:
                basis[pivot] = {k: val / c for k, val in v.items()}
                break
            for k, val in basis[pivot].items():
                v[k] = v.get(k, 0) - c * val
                if not v[k]:
                    del v[k]
    return len(basis)


def branch_lattice(m, a, b, scalar, upper):
    """Basis columns for (t^a, scalar*t^b) B_m, modulo t^upper on both branches.

    B_m consists of pairs agreeing modulo t^m. Its two C[[t]] generators
    are (1,1) and (0,t^m). The cutoff lies inside both compared lattices.
    """
    columns = []
    for k in range(upper - min(a, b)):
        columns.append({(j, v): c for j, v, c in ((0, k + a, 1),
                                                   (1, k + b, scalar))
                        if v < upper})
        if k + m + b < upper:
            columns.append({(1, k + m + b): scalar})
    return columns


def check_singular_indices():
    examples = gluing_only = regular = mixed = 0
    for m, a, b, scalar in product((1, 2, 4, 7), (-3, -1, 0, 2, 4),
                                   (-2, 0, 1, 3), (1, -2)):
        h = max(0, a, b) + m + 2
        local = branch_lattice(m, 0, 0, 1, h)
        moved = branch_lattice(m, a, b, scalar, h)
        joint = span_dimension(local + moved)
        positive = joint - span_dimension(local)
        negative = joint - span_dimension(moved)
        assert positive - negative == -a - b
        coefficient = Counter({a: 1})
        coefficient[b] -= scalar
        agrees = all(j >= m or c == 0 for j, c in coefficient.items())
        in_ring = min(a, b) >= 0 and agrees
        assert (positive == 0) == in_ring
        if a == b == 0 and scalar != 1:
            assert positive == negative == m
            gluing_only += 1
        mixed += min(a, b) < 0 < max(a, b)
        regular += in_ring
        examples += 1
    print(f"Two-branch conductor indices: {examples} actual lattice pairs "
          f"({gluing_only} pure gluing, {regular} regular, "
          f"{mixed} with both a pole and a zero).")


if __name__ == "__main__":
    check_charts()
    check_singular_indices()
