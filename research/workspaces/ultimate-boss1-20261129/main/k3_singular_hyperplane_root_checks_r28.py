"""Independent exact reconstruction of I28, with no author-code imports.

Derive a quadratic basis from all 28 products, compute the complete jet kernels,
test the translation functional and all moving-singularity conditions, and
recompute the two unchanged-section lattices by constant sparse elimination.
Finite arithmetic checks supplement, rather than prove, the valuation argument.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
import json

import sympy as s


a, x, y, t, T, W, U, beta, drift = s.symbols("a x y t T W U beta drift")


def coordinates(aa, xx, yy):
    ff = 4 * aa * yy - 3 * xx**2
    return [s.Integer(1), aa, xx, yy, ff,
            3 * aa * ff - 2 * xx * yy, 9 * xx * ff - 8 * yy**2]


def coefficient_matrix(expressions, variables):
    polynomials = [s.Poly(s.expand(expression), *variables) for expression in expressions]
    monomials = sorted(set().union(*(set(p.monoms()) for p in polynomials)))
    return s.Matrix([[p.coeff_monomial(m) for p in polynomials] for m in monomials]), monomials


def truncate(expression, cutoff):
    return s.Add(*(coefficient * t**i * T**j * W**k * U**l
                   for (i, j, k, l), coefficient in s.Poly(s.expand(expression), t, T, W, U).terms()
                   if i < cutoff))


def make_systems():
    global hyperplanes, quad_pairs, quadrics
    hyperplanes = coordinates(a, x, y)
    all_pairs = list(combinations_with_replacement(range(7), 2))
    products = [hyperplanes[i] * hyperplanes[j] for i, j in all_pairs]
    matrix, _ = coefficient_matrix(products, (a, x, y))
    pivots = matrix.rref()[1]
    assert len(pivots) == 23
    quad_pairs = [all_pairs[i] for i in pivots]
    quadrics = [s.expand(products[i]) for i in pivots]
    coefficients, monomials = coefficient_matrix(quadrics, (a, x, y))
    systems = []
    dimensions = []
    for time_power in range(1, 4):
        low = coefficients[[i for i, monomial in enumerate(monomials)
                            if sum(monomial) < 5 - time_power], :]
        kernel = low.nullspace()
        dimensions.append(len(kernel))
        systems.extend((time_power, s.expand(sum(c * q for c, q in zip(vector, quadrics))))
                       for vector in kernel)
    assert dimensions == [6, 13, 19]
    return systems, dimensions


def check_all_critical_coefficients(systems):
    chart = {a: -t + t**5 * U, x: t**2 * T, y: t**3 * W}
    columns = [truncate(t**j * q.subs(chart, simultaneous=True), 11) for j, q in systems]
    matrix, _ = coefficient_matrix(columns, (t, T, W, U))
    null = matrix.nullspace()
    assert matrix.rank() == 17 and len(null) == 21
    kernel = s.Matrix.hstack(*null)
    original_columns = [t**j * q for j, q in systems]
    section = {a: -t, x: 0, y: 0}
    derivative_ranks = []
    for variable in (None, a, x, y):
        restricted = [(s.diff(q, variable) if variable is not None else q).subs(section)
                      for q in original_columns]
        derivative_matrix, _ = coefficient_matrix(restricted, (t,))
        assert derivative_matrix * kernel == s.zeros(derivative_matrix.rows, 21)
        derivative_ranks.append(derivative_matrix.rank())
    base = hyperplanes[6]**2 + t * (a + t)**2
    assert truncate(base.subs(chart, simultaneous=True), 11) == 0
    for variable in (None, a, x, y):
        assert s.expand((s.diff(base, variable) if variable is not None else base).subs(section)) == 0
    return {"constraint_rank": 17, "remaining_dimension": 21,
            "moving_section_value_and_gradient_ranks": derivative_ranks,
            "every_kernel_vector_annihilates_all_four": True}


def check_finite_translation(systems):
    # Independently expand the full global columns after the moving substitution.
    rows = {(5, 0, 0): 6 * drift, (8, 0, 0): 3, (8, 1, 0): 12,
            (9, 0, 1): -2 * beta, (9, 1, 1): -6 * beta,
            (9, 3, 0): -8 * beta, (10, 0, 2): beta**2,
            (10, 3, 1): 8 * beta**2}
    chart = {a: -t + drift * t**4, x: t**2 * T, y: beta * t**2 + t**3 * W}

    def evaluate(expression):
        polynomial = s.Poly(s.expand(expression.subs(chart, simultaneous=True)), t, T, W)
        return s.expand(sum(multiplier * polynomial.coeff_monomial(monomial)
                            for monomial, multiplier in rows.items()))

    for j, q in systems:
        assert evaluate(t**j * q) == 0
    value = evaluate(hyperplanes[6]**2 + t * (a + t)**2)
    assert value == 64 * beta**4
    return {"all_columns_annihilated": len(systems), "base_value": str(value)}


def saturated_orders(expressions, cutoff, relation0, relation1):
    # Directly reduce the unchanged sections by the one actual normal equation.
    vectors = []
    for expression in expressions:
        expression = truncate(expression, cutoff)
        reduced = s.Integer(0)
        for (i, j, k, degree), coefficient in s.Poly(expression, t, T, W, U).terms():
            assert degree <= 2
            if degree == 2:
                reduced += coefficient * t**i * T**j * W**k * (relation0 + t * relation1)
            else:
                reduced += coefficient * t**i * T**j * W**k * U**degree
        polynomial = s.Poly(truncate(reduced, cutoff), t, T, W, U)
        assert polynomial.degree(U) <= 1
        vectors.append({monomial: Fraction(int(c.p), int(c.q))
                        for monomial, c in polynomial.terms() if c})

    pivots = {}
    for shift in range(cutoff):
        for vector in vectors:
            column = {(i + shift, j, k, degree): c
                      for (i, j, k, degree), c in vector.items() if i + shift < cutoff}
            while column:
                lead = min(column)
                coefficient = column[lead]
                if lead not in pivots:
                    pivots[lead] = {m: c / coefficient for m, c in column.items()}
                    break
                for monomial, c in pivots[lead].items():
                    value = column.get(monomial, 0) - coefficient * c
                    if value:
                        column[monomial] = value
                    else:
                        column.pop(monomial, None)
    active = Counter(m[0] for m in pivots)
    assert active[cutoff - 1] == len(expressions)
    orders = []
    previous = 0
    for exponent in range(cutoff):
        assert active[exponent] >= previous
        orders.extend([exponent] * (active[exponent] - previous))
        previous = active[exponent]
    assert len(orders) == len(expressions)
    assert sum(orders) == cutoff * len(expressions) - len(pivots)
    return orders


def actual_two_matrices():
    chart = {a: -t + t**5 * U, x: t**2 * T, y: t**3 * W}
    f, h, z = hyperplanes[4:]
    equation = z**2 + t * (a + t + t * f)**2 + t * f * z + t**2 * f * h + t**3 * x * z
    changed = s.Poly(s.expand(equation.subs(chart, simultaneous=True)), t)
    assert min(m[0] for m in changed.monoms()) == 11
    leading, next_layer = changed.nth(11), changed.nth(12)
    normal0, normal1 = s.Poly(leading, U), s.Poly(next_layer, U)
    assert normal0.degree() == 2 and normal0.nth(2) == 1 and normal1.degree() <= 2
    relation0 = s.expand(-normal0.nth(1) * U - normal0.nth(0))
    relation1 = s.expand(-normal1.nth(1) * U - normal1.nth(0) - normal1.nth(2) * relation0)
    assert relation1 != 0
    residual = s.expand(normal0.nth(0) - normal0.nth(1)**2 / 4)
    assert s.Poly(residual, W).degree() == 3
    sections1 = [q.subs(chart, simultaneous=True) for q in hyperplanes]
    assert (6, 6) in quad_pairs
    sections2 = [q.subs(chart, simultaneous=True) for pair, q in zip(quad_pairs, quadrics)
                 if pair != (6, 6)]
    orders1 = saturated_orders(sections1, 7, relation0, relation1)
    orders2 = saturated_orders(sections2, 12, relation0, relation1)
    assert orders1 == [0, 2, 3, 4, 5, 5, 6]
    assert orders2 == [0, 2, 3, 4, 5, 5, 6, 6, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 11, 11, 11]
    return {"linear_orders": orders1, "linear_length": sum(orders1),
            "quadratic_orders": orders2, "quadratic_length": sum(orders2),
            "nonzero_next_normal_reduction": True,
            "residual_degree_in_W": 3,
            "independently_chosen_quadric_pairs": quad_pairs}


def all_parameter_bound_check():
    # The proof supplies all-k inequalities; this checks their finite monomials
    # at endpoints and diverse k, including a very long flag.
    terms = [(i, aa, bb) for i in range(7) for aa in range(7) for bb in range(4)
             if i + aa + 2 * bb <= 6 and i + bb >= 2]
    checked = 0
    for k in (1, 2, 3, 7, 19, 101):
        for ell in range(1, k + 1):
            assert max(i + k * aa + (k + ell) * bb for i, aa, bb in terms) <= 4 * k + 2 * ell
            if ell >= 2:
                assert max(i + k * aa + (k + ell - 1) * bb + aa // 2
                           for i, aa, bb in terms) <= 4 * k + 2 * ell
            checked += 1
    return {"finite_standard_monomials": len(terms), "sampled_flags": checked,
            "all_k_claim_requires_the_written_inequalities": True}


def main():
    systems, dimensions = make_systems()
    result = {"jet_kernel_dimensions": dimensions,
              "critical_locus_and_original_moving_singularity": check_all_critical_coefficients(systems),
              "finite_translation": check_finite_translation(systems),
              "unchanged_section_matrices": actual_two_matrices(),
              "valuation_cost_check": all_parameter_bound_check()}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
