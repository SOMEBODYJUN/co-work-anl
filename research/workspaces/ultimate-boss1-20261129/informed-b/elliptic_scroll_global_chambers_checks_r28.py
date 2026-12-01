"""Exact checks of the wall polynomial, embedded socles and elliptic parity."""

from itertools import product
import json

import sympy as sp


def push_scroll(polynomial, xi, h):
    """Integral over T normalized by H^3, using s_j=(j+1)H^j."""
    total = 0
    for (power_xi, power_h), coefficient in sp.Poly(polynomial, xi, h).terms():
        if power_xi + power_h != 5:
            raise ValueError("The scroll integrand must be homogeneous of degree five.")
        if power_xi >= 2:
            total += coefficient * (power_xi - 1)
    return sp.expand(total)


def wall_polynomials():
    xi, h, x, y, f = sp.symbols("xi h x y f")
    u_class = 2 * xi + h
    d_class = xi - h
    original = push_scroll(u_class * (x * xi + y * d_class) ** 4, xi, h)
    # Integrate the incidence divisor D+f in U x P1, where f^2=0.
    incidence = sp.expand((d_class + f) * (x * xi + y * f) ** 4).coeff(f, 1)
    other = push_scroll(u_class * incidence, xi, h)
    assert sp.expand(original - other) == y**4
    assert sp.expand(other - (11 * x**4 + 12 * x**3 * y)) == 0
    assert original.subs({x: 1, y: -1}) == 0
    return {
        "U_divided_by_degree": str(original),
        "U_plus_divided_by_degree": str(other),
        "jump_divided_by_degree": str(sp.expand(original - other)),
    }


def monomials(degree, count):
    if count == 1:
        yield (degree,)
        return
    for first in range(degree + 1):
        for suffix in monomials(degree - first, count - 1):
            yield (first,) + suffix


def local_socle(fibre_coordinates):
    # z,v are regular parameters of Z at the degree-one |H| base point Q.
    # Compute initial monomials from the actual ideal JI+I^2 after w in I.
    parameters = sp.symbols("z v")
    generators = sp.symbols(f"u0:{fibre_coordinates}")
    variables = parameters + generators
    ideal = [left * right for left in generators for right in variables]
    basis = sp.groebner(ideal, *variables, order="grlex")
    dimensions = []
    extra = []
    for degree in range(8):
        standard = []
        for exponent in monomials(degree, len(variables)):
            value = sp.prod(v**n for v, n in zip(variables, exponent))
            if basis.reduce(value)[1] != 0:
                standard.append(value)
        dimensions.append(len(standard))
        extra.extend(value for value in standard if value.free_symbols.intersection(generators))
    assert set(extra) == set(generators)
    assert all(basis.reduce(value * v)[1] == 0 for value in extra for v in variables)
    return {"graded_dimensions_0_to_7": dimensions, "embedded_length": len(extra)}


def parity_orbits():
    # Columns are the action on E[2]-coordinates, rows are the characters.
    matrices = []
    for a, b, c, d in product(range(2), repeat=4):
        if (a * d - b * c) % 2:
            matrices.append((a, b, c, d))
    stabilizer = [matrix for matrix in matrices if (matrix[0], matrix[2]) == (1, 0)]
    rows = {(1, 0), (0, 1), (1, 1)}
    orbits = []
    while rows:
        s, t = min(rows)
        orbit = {((s * a + t * c) % 2, (s * b + t * d) % 2) for a, b, c, d in stabilizer}
        rows -= orbit
        orbits.append(sorted(orbit))
    assert orbits == [[(0, 1)], [(1, 0), (1, 1)]]
    return {"subgroup_index": len(matrices) // len(stabilizer), "nonzero_character_orbits": orbits}


if __name__ == "__main__":
    result = {
        "intersection_forms": wall_polynomials(),
        "degree_one_c_fibre_at_Q": local_socle(2),
        "degree_one_q_fibre_at_Q_fixed_parameter": local_socle(1),
        "elliptic_two_torsion": parity_orbits(),
    }
    print(json.dumps(result, indent=2))
