"""Independent exact checks for Root's bearing review of independent round026.

This file imports none of the author's checkers. It reconstructs the plane
linear systems, symbolic bounds valid for every flag length, residue-product
costs, and the two projective central-curve equations. It does not certify
geometric hypotheses merely by passing these arithmetic checks.
"""

import itertools
import json
import math

import sympy as s


def falling(n, k):
    return math.factorial(n) // math.factorial(n-k) if n >= k else 0


def plane_sections(m, extra_at_fourth):
    # Four frames are the three vertices and (1:1:1); E is the last exceptional.
    degree = 3*m
    basis = [(a, b, degree-a-b) for a in range(degree+1)
             for b in range(degree-a+1)
             if min(a+b, degree-a, degree-b) >= m]
    jets = [(i, j) for i in range(m+extra_at_fourth)
            for j in range(m+extra_at_fourth-i)]
    matrix = s.Matrix([[falling(a, i)*falling(b, j) for a, b, _ in basis]
                       for i, j in jets])
    return len(basis)-matrix.rank()


def row_systems():
    k = s.symbols('k', integer=True, positive=True)
    q, d = 2*k+1, 3*k+2
    rows = {}
    for m, layers in [(1, ((2, 3, 1), (1,))),
                      (2, ((3, 4, 5, 3, 1), (2, 3, 1)))]:
        rows[m] = [(a, b, o) for o, counts in enumerate(layers)
                   for b, count in enumerate(counts) for a in range(count)]
    weight = lambda row: k*row[0]+q*row[1]+d*row[2]
    totals = [s.expand(sum(map(weight, rows[m]))) for m in (1, 2)]
    assert totals == [17*k+7, 108*k+44]
    assert [len(rows[m]) for m in (1, 2)] == [7, 22]
    # All omitted negative rows in degree one must be pure even powers x^a, a>=2.
    assert s.expand(q+3*k-2*q) == k-1
    assert s.expand(d+k-2*q) == 0
    assert s.expand((2*k-2*q)+(d-k)) == 0
    assert all((a, 0, 0) not in rows[2] for a in range(3, 10))
    possibilities = [(n, 7*(n-1), 44*n-25) for n in range(1, 20)
                     if 16 <= 7*(n-1) <= 24 and 44*n-25 <= 152]
    assert possibilities == [(4, 21, 151)]
    assert 152-(24-21) == 149 < 151
    assert not [a for a in range(15, 19) if a % 7 == 0]
    return {'ranks': [7, 22], 'selected_lengths': list(map(str, totals)),
            'small_smooth_forced_pair': possibilities[0],
            'quadratic_max_when_linear_is_21': 149,
            'small_nodal_linear_interval': [15, 18]}


def nonnegative_polynomial(expr, variables):
    poly = s.Poly(s.expand(expr), *variables)
    assert all(coef >= 0 for coef in poly.coeffs()), str(expr)


def all_length_competitors():
    k, ell, h, j = s.symbols('k ell h j', integer=True, nonnegative=True)
    # Smooth branch, any k>=2: tau<=8 and i+b>=2 imply w<=6k+2.
    assert s.expand(8*k-2*(k-1)) == 6*k+2
    # Regular nodal branch, any 1<=ell<=k: tau<=6 implies w<=4k+2ell.
    assert s.expand(6*k-2*(k-ell)) == 4*k+2*ell
    rows = []
    for i, b, m, parity in itertools.product(range(7), range(4), range(4), range(2)):
        tau = i+2*b+2*m+parity
        if i+b < 2 or tau > 6:
            continue
        w = i+(k+ell-1)*b+(2*k+1)*m+k*parity
        upper = [4*k+4, 4*k+ell+1, 4*k+2*ell-1, 3*(k+ell-1)][b]
        # Substitution k=ell+h, ell=2+j proves both inequalities for all k>=ell>=2.
        subst = {k: h+j+2, ell: j+2}
        nonnegative_polynomial((upper-w).subs(subst), (h, j))
        nonnegative_polynomial((4*k+2*ell-upper).subs(subst), (h, j))
        rows.append((i, b, m, parity, tau))
    return {'mixed_low_tau_standard_monomials': len(rows),
            'symbolic_domain': 'k=2+j+h, ell=2+j, h>=0, j>=0',
            'smooth_tau_at_least': 9, 'smooth_allowed_max': 8,
            'nodal_tau_at_least': 7, 'nodal_allowed_max': 6,
            'proof_is_unbounded_in_k': True}


def products_at_next_flag():
    pool = []
    for a, b, o in itertools.product(range(5), range(2), range(2)):
        cost = 2*a+5*b+8*o+int(b == o == 0 and a >= 2)
        if cost <= 9:
            pool.append((a, b, o, cost))
    outcomes = []
    for seven in itertools.combinations(pool, 7):
        slack = 35-sum(p[3] for p in seven)
        if slack < 0:
            continue
        assert slack in (0, 1)
        fixed = {(0, 0, 0), (1, 0, 0)}
        assert fixed <= {p[:3] for p in seven}
        for delayed in ([None] if slack == 0 else
                        [i for i, p in enumerate(seven) if p[:3] not in fixed]):
            pivots = [(a, 2*b+3*o, e+int(i == delayed))
                      for i, (a, b, o, e) in enumerate(seven)]
            costs = {}
            for p, q in itertools.combinations_with_replacement(pivots, 2):
                key = (p[0]+q[0], p[1]+q[1])
                costs[key] = min(costs.get(key, p[2]+q[2]), p[2]+q[2])
            outcomes.append({'odd': any(p[2] == 1 for p in seven),
                             'count': len(costs), 'sum': sum(costs.values()),
                             'pivots': pivots})
    odd = [p for p in outcomes if p['odd']]
    even = [p for p in outcomes if not p['odd']]
    assert len(outcomes) == 7 and len(odd) == 5 and len(even) == 2
    assert all(p['count'] == 22 for p in odd)
    sums = sorted(p['sum'] for p in odd)
    assert sums == [223, 226, 227, 227, 229]
    assert max(sums) < 239
    # The two remaining sets need the corrected actual normal section, not a cost argument.
    return {'all_seven_pivot_possibilities': len(outcomes), 'odd_product_sums': sums,
            'required_quadratic_length': 239,
            'even_only_sets_requiring_geometric_normal_section': [p['pivots'] for p in even]}


def projective_equations():
    x, y, z, h, u = s.symbols('x y z h u')
    section = z-3*z*z+(1+4*y)*h
    assert list(s.groebner([section, s.diff(section, y), s.diff(section, z),
                           s.diff(section, h)], y, z, h)) == [1]
    infinity = 9*z*z+9*z+8
    assert s.gcd(infinity, s.diff(infinity, z)) == 1
    X = s.symbols('X0:7')
    equations = [X[0]*X[4]-4*X[1]*X[3]+3*X[2]**2,
                 X[0]*X[5]-3*X[1]*X[4]+2*X[2]*X[3],
                 X[0]*X[6]-9*X[2]*X[4]+8*X[3]**2,
                 X[1]*X[6]-3*X[2]*X[5]+2*X[3]*X[4],
                 X[2]*X[6]-4*X[3]*X[5]+3*X[4]**2]
    point = dict(zip(X, [0, 1, 0, 0, 0, y, 0]))
    tangent = s.Matrix([0, 0, 1, 0, 0, 0, 3*y])
    assert s.Matrix(equations).jacobian(X).subs(point)*tangent == s.zeros(5, 1)
    assert sum(tangent[i] for i in (2, 3, 4)) == 1
    A, B, C, J = s.symbols('A B C J')
    quad = -12*A*C+A*J/4+12*B**2+B*J
    residual = B*C+C*C+A*J+J*J
    disc = s.expand(16*s.hessian(quad+u*residual, (A, B, C, J)).det())
    assert disc == 16*u**4-760*u**3+u**2-110544*u+2304
    assert s.gcd(disc, s.diff(disc, u)) == 1
    assert s.hessian(residual, (A, B, C, J)).det() != 0
    node = (1+x*x)*y*y+x*x*y-x*x
    node_disc = s.factor(s.discriminant(node, y))
    assert node_disc == x*x*(5*x*x+4)
    assert s.factor(node.subs(y, x)) == x**3*(x+1)
    assert s.gcd(5*x*x+4, 10*x) == 1
    return {'affine_D_singularity_ideal': 'unit', 'boundary_tangent_ds': 1,
            'smooth_residual_quadric_discriminant': str(disc),
            'nodal_residual_discriminant': str(node_disc),
            'nodal_intersection_with_E': str(s.factor(node.subs(y, x)))}


def main():
    dims = {str(m): [plane_sections(m, j) for j in range(2*m+2)] for m in (1, 2)}
    assert dims == {'1': [6, 4, 1, 0], '2': [16, 13, 9, 4, 1, 0]}
    print(json.dumps({'plane_linear_system_dimensions': dims, 'selected_rows': row_systems(),
                      'unbounded_competitors': all_length_competitors(),
                      'next_flag_products': products_at_next_flag(),
                      'projective_equations': projective_equations()}, indent=2))


if __name__ == '__main__':
    main()
