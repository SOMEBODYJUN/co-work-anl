"""Exact finite replays for the directional moment and the three-branch curve.

All rings and inverse-series coefficients use integer arithmetic. The proofs
for unbounded k, arbitrary chart coefficients and projective gluing are in
round026.md. Run from any directory with the Python standard library.
"""

from collections import defaultdict
from functools import lru_cache
from math import comb


def plus(*terms):
    result = defaultdict(int)
    for polynomial in terms:
        for key, value in polynomial.items():
            result[key] += value
    return {key: value for key, value in result.items() if value}


def scale(polynomial, coefficient):
    return {key: coefficient * value for key, value in polynomial.items()
            if coefficient * value}


def check_initial_forms():
    records = 0
    nonzero = 0
    for k in range(3, 41):
        degree = 2 * k

        @lru_cache(None)
        def reduce_y(power):
            # (fiber basis, f exponent, g exponent), with -1 denoting x.
            if power <= degree:
                return {(power, 0, 0): 1}
            tail = power - degree
            first = {(-1, 1, 0): 1} if tail == 1 else {
                (index, a + 2, b): value
                for (index, a, b), value in reduce_y(tail - 2).items()
            }
            second = {(index, a, b + 1): -value
                      for (index, a, b), value in reduce_y(tail).items()}
            return plus(first, second)

        for q in range(5, 17):
            for s in range((degree - 1) // (q - 1) + 1):
                for j in range(2, q + 1):
                    form = reduce_y(j * (degree - s))
                    order = min(a + b for index, a, b in form)
                    assert (order >= j - 1) == (j * s < degree)
                form = reduce_y(q * (degree - s))
                top = {key: coeff for key, coeff in form.items()
                       if key[1] + key[2] == q - 2}
                if q * s >= degree:
                    assert top == {(2 * degree - q * s, 0, q - 2):
                                   (-1) ** (q - 2)}
                    nonzero += 1
                else:
                    assert not top
                records += 1
        reduce_y.cache_clear()
    print(f"Regular-sequence powers: {records} exact records, "
          f"{nonzero} nonzero top forms, k=3..40, q=5..16.")


def term(x=0, eps=0, y=0, coefficient=1):
    return {(x, eps, y): coefficient}


def ribbon_product(left, right, degree):
    # The basis is x^a eps^b y^m, a,b=0,1; x^2=y^D+eps, eps^2=0.
    result = defaultdict(int)
    for (x, eps, y), a in left.items():
        for (u, v, w), b in right.items():
            if eps + v >= 2:
                continue
            if x + u < 2:
                result[x + u, eps + v, y + w] += a * b
            else:
                result[0, eps + v, y + w + degree] += a * b
                if eps + v == 0:
                    result[0, 1, y + w] += a * b
    return {key: value for key, value in result.items() if value}


def ribbon_power(polynomial, power, degree):
    answer = term()
    for _ in range(power):
        answer = ribbon_product(answer, polynomial, degree)
    return answer


def check_ribbon():
    examples = 0
    for k in (3, 4, 5, 8, 12, 19, 26):
        degree = 2 * k
        for q in (5, 8, 10, 14):
            for s in {0, (degree - 1) // (q - 1)}:
                d = 2 * s + 1
                f, g = term(x=1, y=1), term(eps=1)
                inverse_f = plus(term(x=1, y=-degree-1),
                                 term(x=1, eps=1, y=-2*degree-1, coefficient=-1))

                def mul(*factors):
                    result = term()
                    for factor in factors:
                        result = ribbon_product(result, factor, degree)
                    return result

                assert mul(f, inverse_f) == term()
                unit = plus(term(), term(y=1))
                m = plus(term(), term(x=1), term(eps=1))
                v = plus(term(coefficient=2), term(y=1, coefficient=-1))
                common = plus(term(), term(y=2), term(x=1))
                b0 = mul(term(y=degree-s), unit)
                b = plus(b0, mul(f, m), mul(g, v))
                e = plus(scale(mul(term(y=degree-2*s), unit, unit), -1),
                         scale(mul(b0, v), 2), mul(g, v, v))
                cubic = plus(common, scale(mul(e, inverse_f), 2))
                ratio = mul(b, inverse_f)
                simple_full = mul(ribbon_power(ratio, q-2, degree), cubic)
                simple = {key: val for key, val in simple_full.items()
                          if key[1] == 0}
                double = mul(f, ribbon_power(ratio, q, degree))
                for x, eps, exponent in simple:
                    assert exponent >= 0 or x == 1 and exponent >= -d
                for x, eps, exponent in double:
                    assert exponent >= 0 or (eps, x) == (1, 1) and exponent >= -d
                for multiplier in (term(x=1), term(y=d)):
                    assert all(y >= 0 for x, eps, y in mul(multiplier, double))
                    assert all(y >= 0 for x, eps, y in mul(multiplier, simple)
                               if eps == 0)
                examples += 1
    print(f"Doubled pencil: {examples} full Laurent replays with a nonconstant unit, "
          "representative shifts and a regular cubic.")


def check_poles():
    records = 0
    least_gap = None
    for k in range(3, 301):
        degree = 2 * k
        for s in range((degree - 1) // 9 + 1):
            top = max(0, 10 * s - degree + 1)
            d = 2 * s + 1
            assert d <= k and top <= s
            conductor = (2, k + 1, k + 1)
            contact = (2, degree, k + 1)
            assert sum(conductor) == 2 * (k + 2)
            assert 2 * sum(contact) == 3 * (degree + 2)
            diag_cap = 1 + 7 * 2 - conductor[0]
            assert d + 7 * 2 - diag_cap >= conductor[0]
            vertical_cap = d + 7 * degree - conductor[1]
            tangent_cap = top + 8 * (k + 1) - conductor[2]
            total = diag_cap + vertical_cap + tangent_cap
            gap = 11 * (degree + 2) - total
            assert (diag_cap, vertical_cap, tangent_cap) == (
                13, 13 * k + 2 * s, 7 * (k + 1) + top)
            assert gap == degree + 2 - 2 * s - top > 0
            least_gap = gap if least_gap is None else min(least_gap, gap)
            # On the normalization of a one-point putative primitive curve.
            assert 8 * sum(contact) - sum(conductor) - 11 * (degree + 2) == -2
            assert 9 * sum(contact) - sum(conductor) - 11 * (degree + 2) == 3*k+1
            records += 1
    print(f"Normalization: {records} exact degree-twelve budgets through k=300, "
          f"least positive degree gap {least_gap}.")


def check_actual_charts():
    # Recover inverse coefficients from u=t+t^2, independently of the
    # cancellation formula used for the ambient U coordinate.
    inverse = [0, 1]
    square = [0, 0]
    for j in range(2, 12):
        square.append(sum(inverse[i] * inverse[j-i] for i in range(1, j)))
        inverse.append(-square[j])
        assert square[j] == (-1) ** (j-2) * comb(2*j-2, j-1) // j
    assert abs(square[11]) == 16796
    counts = [0, 0]
    for s in range(0, 81):
        cases = [(10*s+8, 0)] + ([(9*s+8, 1)] if s >= 8 and s % 2 == 0 else [])
        for degree, mode in cases:
            for j in range(2, 12):
                terms = {(-(j-2)-2*i, degree-(j-1)*s-(j-2)+degree*i):
                         square[j] * comb(j-2, i)
                         for i in range(j-1)}
                mixed = {key: value for key, value in terms.items()
                         if key[0] < 0 and key[1] < 0}
                if j <= 10:
                    assert all(y >= 0 for x, y in terms)
                    assert not mixed
                else:
                    e = 10*s + 9 - degree
                    assert mixed == {(-9, -e): square[11]}
                    assert (e > 8) == bool(mode)
                    # The x^3 term in c always survives separately.
                    assert -9+3 < 0 and -e < 0
                    assert 9*e < 11*(degree+2)
            counts[mode] += 1
    print(f"Actual local charts: {counts[0]} zero-top and {counts[1]} nonzero-top "
          "eleventh failures, each with all orders two through ten replayed.")


def check_varying_branches():
    cases = 0
    for k in range(3, 91):
        degree = 2 * k
        for length in range(2, k + 1):
            for s in range((degree - 1) // 9 + 1):
                top = max(0, 10*s-degree+1)
                w = max(0, top+1-7*(length-1))
                d = 2*s+1
                assert length+w+7*(length-1)-top >= length+1
                assert d+1-w >= 2 and d+7*(length-1)-top >= length+1
                bounds = (13+w, 14*k-length+2*s, 7*(length+1)+top)
                raw_deficit = 11*(degree+2)-sum(bounds)
                effective = raw_deficit-4*(k-length)
                assert effective == degree+2+2*(k-length)-2*s-top-w > 0
                cases += 1
    print(f"Varying branches: {cases} exact contact, conductor and residual-genus "
          "records, 2 <= branch contact <= k <= 90.")


def check_mixed_sum():
    for nx, ny, nu, genus, m, deficit, dx, ax, bx, sy, eps, strict in (
        (7, 12, 15, 1, 1, 8, 5, 1, 0, 1, 0, 1),
        (73, 11, 9, 0, 2, 41, 28, 0, 2, 1, 0, 2),
        (19, 35, 2, 1, 0, 0, 11, 2, 1, 3, 1, 0),
    ):
        nr = nx + ny + nu
        twice_dy = 2 + nr - 2*m - 2*dx - 2*genus
        nine_upper = (-9*deficit + 74*nx + 56*dx - 56*ax - 38*bx
                      - 18*strict + 72*ny - 9*(20*sy-eps)
                      + 18*twice_dy + 54*nu)
        rhs = (7*nx + 9*ny + 27*nu + 36*(m-1) + 9*deficit
               + 56*ax + 38*bx + 18*strict + 9*(20*sy-eps) + 36*genus)
        assert nine_upper - 99*nr == 20*dx - rhs
    print("Mixed-support condition: exact coefficients, including signed degrees, "
          "genus and the unmatched noncurvilinear contributions.")


if __name__ == "__main__":
    check_initial_forms()
    check_ribbon()
    check_poles()
    check_actual_charts()
    check_varying_branches()
    check_mixed_sum()
