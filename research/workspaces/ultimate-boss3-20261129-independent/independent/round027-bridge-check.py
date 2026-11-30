"""Exact finite replays for the cubic recurrence and reduced carrier test.

Only the Python standard library is needed. The all-germ recurrence, global
degree comparison and unbounded nodal-pencil result are proved in round027.md.
"""

from collections import defaultdict
from fractions import Fraction
from math import comb
from random import Random


def clean(coefficients):
    return {key: value for key, value in coefficients.items() if value}


def add(*polynomials):
    result = defaultdict(int)
    for polynomial in polynomials:
        for key, value in polynomial.items():
            result[key] += value
    return clean(result)


def scale(polynomial, coefficient):
    return clean({key: coefficient * value for key, value in polynomial.items()})


def term(t=0, eps=0, coefficient=1):
    return {(t, eps): coefficient}


def multiply(left, right):
    # Laurent powers of t and a single square-zero transverse coordinate.
    result = defaultdict(int)
    for (a, j), u in left.items():
        for (b, k), v in right.items():
            if j + k < 2:
                result[a + b, j + k] += u * v
    return clean(result)


def product(*factors):
    answer = term()
    for factor in factors:
        answer = multiply(answer, factor)
    return answer


def power(polynomial, exponent):
    return product(*[polynomial] * exponent)


def check_cubic_recurrence():
    count = negative_controls = 0
    for a in (2, 5, 11, 23):
        f = term(a)
        g = term(1, 1)
        for s in (0, 1, 3):
            bare_charge_ratio = add(term(-s), term(2, coefficient=-2))
            m = add(term(0, coefficient=2), term(1, 1, -1), term(3))
            v = add(term(), term(1, coefficient=3), term(2, 1))
            common_cubic = add(term(-3), term(1, coefficient=-2), term(1, 1, 3))
            stripped = add(bare_charge_ratio, m)
            actual = add(stripped, product(g, v, term(-a)))
            rows = {}
            for i in range(3, 14):
                # Direct (i-1)L_i, first evaluated with the actual numerator.
                rows[i] = add(scale(product(g, common_cubic, power(actual, i-2)), i-1),
                              scale(product(f, power(actual, i)), 2))
                brackets = add(scale(product(g, common_cubic), i-1),
                               scale(product(f, stripped, stripped), 2),
                               scale(product(g, v, stripped), 2*i))
                assert rows[i] == product(power(stripped, i-2), brackets)
                wrong = add(scale(product(g, common_cubic, power(stripped, i-2)), i-1),
                            scale(product(f, power(stripped, i)), 2))
                assert rows[i] != wrong
                negative_controls += 1
                if i >= 5:
                    predicted = add(scale(product(stripped, rows[i-1]), 2),
                                    scale(product(stripped, stripped, rows[i-2]), -1))
                    assert rows[i] == predicted
                    count += 1
    print(f"Doubled-pencil extrapolation: {count} exact recurrences and "
          f"{negative_controls} rejected omissions of the actual normal shift.")


def column_rank(columns):
    # Sparse Gaussian elimination over Q.
    basis = {}
    for column in columns:
        vector = {key: Fraction(value) for key, value in column.items() if value}
        while vector:
            pivot = min(vector)
            multiplier = vector[pivot]
            if pivot not in basis:
                basis[pivot] = {key: value / multiplier for key, value in vector.items()}
                break
            vector = add(vector, scale(basis[pivot], -multiplier))
    return len(basis)


def split_rank(polynomial):
    pole = max([0] + [-t for t, _ in polynomial])
    columns = []
    for m in range(pole):
        for j in (0, 1):
            value = product(term(m, j), polynomial)
            columns.append({key: u for key, u in value.items() if key[0] < 0})
    return column_rank(columns)


def two_layer_value(body, normal):
    terms = {}
    for j, order in enumerate((body, normal)):
        if order is not None:
            terms[order, j] = 1
            terms[order + 1, j] = 2 - 3*j
            terms[order + 3, j] = -1
    return terms


def check_split_rank():
    count = 0
    for h in [None, *range(-7, 6)]:
        for k in [None, *range(-14, 5)]:
            predicted = max(0, -2*h if h is not None else 0,
                            -k if k is not None else 0)
            assert split_rank(two_layer_value(h, k)) == predicted
            count += 1
    print(f"Split ribbon: direct rational Laurent matrix ranks equal the "
          f"Smith length in all {count} cases, including zero rows.")


def node_rank(first, second):
    # Represent a Laurent pair modulo the doubled node by its negative
    # coefficients and the difference of regular parts in Q[x,y]/(x^2,y^2).
    max_pole = max([0] + [-t for t, _ in first] + [-t for t, _ in second])
    columns = []
    for x in range(max_pole + 2):
        for y in range(max_pole + 2):
            if x >= 2 and y >= 2:
                continue
            vector = defaultdict(int)
            for branch, polynomial, normal, coord in (
                    (0, first, y, x), (1, second, x, y)):
                for (t, j), u in polynomial.items():
                    j += normal
                    t += coord
                    if j >= 2:
                        continue
                    if t < 0:
                        vector[branch, t, j] += u
                    elif t < 2:
                        i0, j0 = (t, j) if branch == 0 else (j, t)
                        vector[2, i0, j0] += (1 if branch == 0 else -1) * u
            columns.append(clean(vector))
    return column_rank(columns)


def check_node_gluing():
    rng = Random(27019)
    endpoint_rank = 0
    for _ in range(120):
        first = clean({(t, j): rng.randrange(-2, 3) for j in (0, 1)
                       for t in range(-2*j, 4)})
        second = clean({(t, j): rng.randrange(-2, 3) for j in (0, 1)
                        for t in range(2*(1-j), 4)})
        rank = node_rank(first, second)
        assert rank <= 5
        endpoint_rank = max(rank, endpoint_rank)
    print(f"Length-12 endpoint: 120 exact two-branch ranks with full "
          f"intersection-jet gluing, maximum observed {endpoint_rank} <= 5.")


def check_budget():
    records = endpoints = 0
    least_gap = None
    for a in range(2, 121):
        for d in range(a, 121):
            n = a + d
            for sx in range(a // 9 + 1):
                for sy in range(d // 9 + 1):
                    if (9*sx == a) != (9*sy == d):
                        continue
                    total = sx + sy
                    if total == 0:
                        bound = 0
                    elif n == 12:
                        assert (a, d, sx, sy) == (2, 10, 0, 1)
                        bound = 5
                        endpoints += 1
                    else:
                        bound = 2*total + 4
                    gap = n - 2*bound
                    assert gap > 0
                    least_gap = gap if least_gap is None else min(gap, least_gap)
                    records += 1
    assert endpoints == 1
    print(f"Nodal budgets: {records} admissible axis-order records through "
          f"a,d=120, least N-2*rho_bound={least_gap}.")


def check_socle_sequences():
    count = 0
    for r in range(-3, 4):
        for t in range(-3, 4):
            shift = [1]
            for root in (r, r, t, t):
                shift = [(-root * (shift[k] if k < len(shift) else 0)
                          + (shift[k-1] if k > 0 else 0))
                         for k in range(len(shift) + 1)]
            def value(i):
                return (r**(i-2) * (5*(i-1) + 4*i*r)
                        - t**(i-2) * (-3*(i-1) + 4*i*t))
            for start in range(3, 10):
                assert sum(c * value(start + k) for k, c in enumerate(shift)) == 0
                count += 1
    print(f"Socle: {count} four-step trace recurrences, including zero and "
          "coincident branch constants.")


def sheared_moment(m, a, degree, e, mu, amplitude):
    result = defaultdict(int)
    for i in range(m + 1):
        for j in range(m - i + 1):
            node = m-i-j
            x = node + a*i - 9
            y = node + degree*j - e
            if x < 0 and y < 0:
                coeff = comb(m, i) * comb(m-i, j) * mu**(i+j) * (-1)**j
                result[x, y] += amplitude * coeff
    return clean(result)


def check_actual_charts():
    inverse = [0, 1]
    squares = [0, 0]
    for j in range(2, 12):
        squares.append(sum(inverse[i] * inverse[j-i] for i in range(1, j)))
        inverse.append(-squares[j])
        assert squares[j] == (-1)**(j-2)*comb(2*j-2, j-1)//j
    assert abs(squares[11]) == 16796
    counts = [0, 0, 0]
    for a in (3, 4, 8, 17):
        cases = [(0, 8, 0)]
        cases.extend((s, 10*s+1, 1) for s in range(7, 33))
        cases.extend((s, 9*s+8, 2) for s in range(8, 49))
        for s, degree, mode in cases:
            for j in range(2, 12):
                terms = {(-(j-2)-a*i, degree-(j-1)*s-(j-2)+degree*i):
                         squares[j] * comb(j-2, i) for i in range(j-1)}
                if j <= 10:
                    assert min(y for x, y in terms) >= 0
                    continue
                e = 10*s+9-degree
                mixed = {key: u for key, u in terms.items() if max(key) < 0}
                assert mixed == {(-9, -e): squares[j]}
                for mu in (-2, 0, 3):
                    seventh = sheared_moment(7, a, degree, e, mu, squares[j])
                    eighth = sheared_moment(8, a, degree, e, mu, squares[j])
                    assert seventh == ({(-2, 7-e): squares[j]} if e > 7 else {})
                    assert eighth == ({(-1, 8-e): squares[j]} if e > 8 else {})
                    assert sum(x*y for x, y in seventh) == 2*max(e-7, 0)
                    assert (not eighth and bool(seventh)) == (mode == 1)
                counts[mode] += 1
    print(f"Actual charts: {counts[0]} socle, {counts[1]} zero-top/nonzero-seventh "
          f"and {counts[2]} growing-rank examples, all orders two through eleven.")


def check_primitive_comparison():
    for s in range(11, 80, 2):
        degree = 9*s + 8
        length = degree + 3
        contact = (degree + 1)//2
        e = degree + contact + 3
        delta = contact + 2
        trace = length - 1
        assert delta == 1 + length//2 and trace + delta - e == 1
        top = s - 7
        assert 2*trace + 6*e + 2*top == 11*length + 2*s - 22 >= 11*length
        assert 4*(s-6) < length
    print("Primitive comparison: 35 formal curves pass the old measured-top "
          "upper bound with the new strict directional deficit.")


if __name__ == "__main__":
    check_cubic_recurrence()
    check_split_rank()
    check_node_gluing()
    check_budget()
    check_socle_sequences()
    check_actual_charts()
    check_primitive_comparison()
