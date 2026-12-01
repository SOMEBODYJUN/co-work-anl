"""Solve finite Leibniz constraints for the first quartic lift on marked P1."""
from collections import defaultdict
from math import comb
import json

from sympy import QQ, ZZ
from sympy.polys.matrices import DomainMatrix


def derivation_system(orders, cap):
    """R_k basis x^i(dx)^k / x^a(x-1)^b; the third valuation is infinity."""
    def pole(k, point):
        m = orders[point]
        return k * (m-1) // m

    def size(k):
        return max(0, 1-2*k + sum(pole(k, pt) for pt in range(3)))

    def product(k, i, ell, j):
        zero = pole(k+ell, 0)-pole(k, 0)-pole(ell, 0)
        one = pole(k+ell, 1)-pole(k, 1)-pole(ell, 1)
        return [(i+j+zero+n, comb(one, n) * (-1)**(one-n)) for n in range(one+1)]

    keys = [(k, i, j) for k in range(2, cap+1, 2)
            for i in range(size(k)) for j in range(size(k-1))]
    column = {key: index for index, key in enumerate(keys)}
    rows = {}
    for total in range(4, cap+1, 2):
        for k in range(2, total//2+1, 2):
            ell = total-k
            for i in range(size(k)):
                for j in range(size(ell)):
                    if k == ell and j < i:
                        continue
                    block = [defaultdict(int) for _ in range(size(total-1))]
                    for monomial, coefficient in product(k, i, ell, j):
                        for t, row in enumerate(block):
                            row[column[total, monomial, t]] += coefficient
                    for h in range(size(k-1)):
                        for t, c in product(k-1, h, ell, j):
                            block[t][column[k, i, h]] -= c
                    for h in range(size(ell-1)):
                        for t, c in product(k, i, ell-1, h):
                            block[t][column[ell, j, h]] -= c
                    for row in block:
                        sparse = {index:c for index, c in row.items() if c}
                        if sparse:
                            rows[len(rows)] = sparse
    matrix = DomainMatrix(rows, (len(rows), len(column)), ZZ).convert_to(QQ)
    kernel = matrix.nullspace().to_Matrix()
    assert size(4) == size(3) == 1
    quartic_forced_zero = not any(kernel[:,column[4, 0, 0]])
    return {"maximum_canonical_degree":cap, "equations":len(rows), "unknowns":len(column),
            "nullity":kernel.rows, "quartic_derivation_forced_zero":quartic_forced_zero}


def first_certificate(orders):
    checks = []
    for cap in range(12, 51, 2):
        result = derivation_system(orders, cap)
        checks.append(result)
        if result["quartic_derivation_forced_zero"]:
            break
    assert checks[-1]["quartic_derivation_forced_zero"]
    return {"orders":orders, "previous_cap":checks[-2] if len(checks)>1 else None,
            "verified_finite_system":checks[-1]}


if __name__ == "__main__":
    print(json.dumps([first_certificate(orders)
                      for orders in [(3,4,12), (3,6,6), (3,5,15)]], indent=2))
