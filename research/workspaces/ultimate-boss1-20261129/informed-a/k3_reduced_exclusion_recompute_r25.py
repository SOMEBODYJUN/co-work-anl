"""Non-author exact checks for independent25. No author code or data imports."""
from fractions import Fraction
from itertools import product
from math import comb
from sympy import Matrix


def flag_weight(k, l, mixed, x, y):
    if mixed:
        pairs, single = divmod(x, 2)
        return pairs * (2*k+1) + single*k + (k+l-1)*y
    return k*x + (k+l)*y


def surface_bounds(k, l, mixed, m, on_line):
    # Hilbert functions from plane geometry. Build permissible binary orders
    # from their dimensions and the compulsory factor away from the tangent.
    h = {
        (1, False): (6, 5, 3, 0),
        (2, False): (16, 15, 13, 10, 6, 1, 0),
        (1, True): (6, 5, 3, 1, 0),
        (2, True): (16, 15, 13, 10, 7, 3, 1, 0),
    }[m, on_line]
    total = 0
    for degree, (a, b) in enumerate(zip(h, h[1:])):
        size = a-b
        if on_line:
            ceiling = degree-max(0, (degree-m+1)//2)
            if degree == 3*m:
                ceiling = m
        else:
            ceiling = 1 if degree == 5 else degree
        orders = range(ceiling-size+1, ceiling+1)
        assert orders.start >= 0
        total += sum(flag_weight(k, l, mixed, degree-v, v) for v in orders)
    return total


def quadratic_tests():
    cases = [(3, 3, False, True), (3, 3, True, False),
             (4, 1, False, False), (4, 1, False, True), (4, 3, True, False)]
    observed = []
    for k, l, mixed, on_line in cases:
        d = 1 + 2*k + l
        weights = [flag_weight(k, l, mixed, a, b) for a, b in product(range(d), repeat=2)]
        dims = [7 - sum(w < threshold for w in weights) for threshold in range(1, d+1)]
        t1, t2 = (surface_bounds(k, l, mixed, m, on_line) for m in (1, 2))
        min_n = 1 + (sum(dims)+6)//7
        result = (sum(dims), t1, t2, 6*d+t1+t2, 44*min_n-25)
        observed.append(result)
        print("flag", (k, l), "mixed", mixed, "on line", on_line, "levels", dims, "tests", result)
    assert observed == [(43, 36, 207, 303, 327), (43, 33, 186, 279, 327),
                        (46, 36, 201, 297, 327), (46, 39, 216, 315, 327),
                        (53, 41, 231, 344, 371)]


def weighted_product(r, k, q):
    return Fraction((r-1)*(r-k)*(r-q), k*q)


def milnor_sieve():
    # Enumerate discrepancies instead of inputting numerical flags. The
    # symbolic inequality excludes every k>=6, so d<=17 at the entry to this loop.
    survivors = []
    for d in range(10, 18):
        for k in range(1, 6):
            l = d-1-2*k
            if not 1 <= l <= k+1:
                continue
            weight = 2*d-1
            q = k+l
            budget = 205 - (2 if l == k+1 else 3)**2
            ancestor = weighted_product(weight-3, k, q-1)
            assert ancestor >= 9*(4*k-1)
            if ancestor <= budget:
                if weighted_product(weight, k, q) <= budget:
                    survivors.append((d, k, l, "regular"))
                if 2 <= l <= k and 4*(q-1) >= weight:
                    survivors.append((d, k, l, "mixed"))
    assert survivors == [(10, 3, 3, "mixed"), (10, 4, 1, "regular"), (12, 4, 3, "mixed")]
    print("Milnor survivors", survivors)
    # Check that the three-variable key really gives the only degree-four term
    # in both exceptional cases, independently of coordinate coefficients.
    for k in (3, 4):
        l = 3
        r = 4*k+2*l+1
        admitted = [(i, y, n, x) for i, y, n, x in product(range(5),range(5),range(3),range(2))
                    if i+y+2*n+x <= 4 and i+(k+l-1)*y+(2*k+1)*n+k*x >= r]
        assert admitted == [(0, 4, 0, 0)]


def dual_plane_test(m):
    # Impose the central jet by deleting forbidden unknown monomials from the
    # four-frame evaluation matrix. Nullity is the dimension of the remaining
    # entire system, with no prechosen global basis or exceptional-field scalars.
    frame = [(1,0), (2,0), (0,1), (1,2)]
    monomials = [(i, degree-i) for degree in range(3*m+1) for i in range(degree+1)]
    conditions = [(x,y,i,j) for x,y in frame for i in range(m) for j in range(m-i)]
    matrix = Matrix([[comb(a,i)*comb(b,j)*x**(a-i)*y**(b-j) if a >= i and b >= j else 0
                      for a,b in monomials] for x,y,i,j in conditions])
    dims = []
    for threshold in range(9*m+2):
        allowed = [s for s,(a,b) in enumerate(monomials) if a+3*b >= threshold]
        dims.append(len(allowed) - matrix[:, allowed].rank())
    exponents = [i for i in range(len(dims)-1) for _ in range(dims[i]-dims[i+1])]
    print("nonreduced plane degree", 3*m, "central exponents", exponents)
    return sum(dims[1:]), exponents


if __name__ == "__main__":
    quadratic_tests()
    milnor_sieve()
    t1, e1 = dual_plane_test(1)
    t2, e2 = dual_plane_test(2)
    assert e1 == [0, 1, 3, 4, 5, 6]
    assert e2 == [0, 1, 2, 3, 4, 5, 6, 6, 7, 8, 9, 9, 10, 10, 11, 12]
    print("split Taylor lengths", t1+5, t2+t1+30)
    assert (t1+5, t2+t1+30) == (24, 152)
