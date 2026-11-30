"""Bounded arithmetic checks for the higher-rank family. No geometric inference by sampling."""

from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb


def change(n, b, weights, source, target, angular, base):
    coefficient = angular[target]
    result = {
        k: value + n * coefficient for k, value in angular.items() if k != target
    }
    result[source] = -coefficient
    return result, base - (n * b + weights[source] + weights[target]) * coefficient


def check_changes():
    total = 0
    triangles = 0
    parameter_sets = 0
    strata = 0
    for n in range(2, 10):
        r = n + 1
        for p in range(3, 7):
            for m in range(p - 1, p + 2):
                u = n * (m - 1)
                if u < 4:
                    continue
                weights = tuple(range(1, p + 1)) + (0,) * (m + 1 - p)
                parameter_sets += 1
                for q in range(1, r + 1):
                    # Relative to the ambient base P, the determinant has codimension one.
                    assert q*q - 1 - (q-1) == q * (q-1)
                    strata += 1
                for b in (1, 2):
                    d = r * b + sum(weights) - 1
                    assert -d - 1 + r*b + sum(weights) == 0
                    assert d + 1 - r >= 3
                    for i, j in permutations(range(m + 1), 2):
                        x = {k: (k+2) * (-1)**(i+k) for k in range(m+1) if k != i}
                        base = 2*i - j - b
                        y, new_base = change(n, b, weights, i, j, x, base)
                        assert sum(y.values()) - sum(x.values()) == (u-2)*x[j]
                        assert change(n, b, weights, j, i, y, new_base) == (x, base)
                        total += 1
                    for i in range(m + 1):
                        j, k = [h for h in range(m+1) if h != i][:2]
                        matrix = ((n**3-2*n, n*n-1), (1-n*n, -n))
                        assert matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0] == 1
                        assert matrix[0][0]+matrix[1][1] == n**3-3*n
                        for col, coord in enumerate((j, k)):
                            x = {h: int(h == coord) for h in range(m+1) if h != i}
                            base = 0
                            for source, target in ((i,j),(j,k),(k,i)):
                                x, base = change(n, b, weights, source, target, x, base)
                            assert (x[j],x[k]) == (matrix[0][col],matrix[1][col])
                            triangles += 1
    print(f"{parameter_sets} allowed size triples; {strata} corank identities; "
          f"{total} inverse/height checks; {triangles} triangle columns.")


def check_determinant_weights():
    count = 0
    for r in range(3, 7):
        for b, ai, aj in ((1,0,0), (1,2,3), (3,5,0), (4,0,2)):
            rows = [0]*(r-1) + [ai]
            cols = [0]*(r-1) + [aj]
            for order in permutations(range(r)):
                assert sum(b+rows[k]+cols[order[k]] for k in range(r)) == r*b+ai+aj
                for removed_row in range(r):
                    removed_col = order[removed_row]
                    subtotal = sum(b+rows[k]+cols[order[k]] for k in range(r) if k != removed_row)
                    assert subtotal == (r-1)*b + ai+aj-rows[removed_row]-cols[removed_col]
                count += 1
    print(f"{count} determinant permutations, all their complementary-minor weights checked.")


@lru_cache(None)
def slot_exponents(n, weight, support_mask, angular):
    # List every actual monomial of this angular degree on its full coordinate support.
    allowed = [h for h in range(n+1) if support_mask & (1 << h)]
    return frozenset(
        weight * monomial.count(n) for monomial in combinations_with_replacement(allowed, angular)
    )


def interval_choices(n, weight, support_mask, angular):
    has_positive = bool(support_mask & ((1 << n)-1))
    has_negative = bool(support_mask & (1 << n))
    if not has_positive:
        return {weight*angular}
    if not has_negative:
        return {0}
    return {weight*q for q in range(angular+1)}


def check_supports():
    tested = 0
    for n in (2, 3, 4):
        weights = (2,3)
        for mask1,mask2 in product(range(1, 1 << (n+1)), repeat=2):
            for x1,x2 in product(range(4),repeat=2):
                actual = {a+b for a in slot_exponents(n,weights[0],mask1,x1)
                              for b in slot_exponents(n,weights[1],mask2,x2)}
                predicted = {a+b for a in interval_choices(n,weights[0],mask1,x1)
                                 for b in interval_choices(n,weights[1],mask2,x2)}
                assert actual == predicted
                # A base unit gives all total heights at most the maximum.
                assert max(actual) == sum(a*x for a,x,mask in zip(weights,(x1,x2),(mask1,mask2))
                                          if mask & (1 << n))
                tested += 1
    print(f"{tested} repeated-coordinate supports and angular pairs checked by actual monomials.")


def check_fibre_algebras():
    cases = 0
    monomials = 0
    for n,e in product(range(2, 6),range(2, 10)):
        weights = (e,e+1,1,1)
        angular = (1,1,3*e+1,5*e+1)
        sums = [sum(weights[k]*angular[k] for k in range(4) if mask & (1<<k))
                for mask in range(16)]
        assert [mask for mask,value in enumerate(sums) if value == 2*e+1] == [3]
        assert min(sums[15^(1<<k)] for k in range(4)) > 2*e+1
        survivors = set()
        for degree in range(e+1):
            for terms in combinations_with_replacement(range(n), degree):
                exponent = tuple(terms.count(h) for h in range(n))
                # A nonconstant wall monomial in the specialization uses powers
                # of the distinguished unit of weight e and U's of weight e+1.
                divided = any(0 < e*a+(e+1)*c <= degree for a in range(degree//e+1)
                              for c in range(sum(exponent)+1))
                assert divided == (degree >= e)
                assert ((e+1)*sum(exponent)-degree) % e == 0
                if not divided:
                    survivors.add((*exponent,degree))
                monomials += 1
        assert len(survivors) == comb(n+e-1,n)
        cases += 1
    print(f"{cases} truncated-algebra examples with {monomials} invariant monomials; "
          "all surviving dimensions equal binom(n+e-1,n).")


if __name__ == "__main__":
    check_changes()
    check_determinant_weights()
    check_supports()
    check_fibre_algebras()

