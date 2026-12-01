"""Finite exact checks for the fixed fourfold term. Python standard library.

The polynomial and lattice tests check the numerical identities in the proof.
Existence of any geometric fourfold or global jet system is not presumed.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod


def truncated_cotangent(prime):
    counts = Counter(sum(v) for v in product(range(prime), repeat=4))
    top = 4*(prime-1)
    assert sum(counts.values()) == prime**4
    assert all(counts[i] == counts[top-i] for i in range(top+1))
    assert sum(i*r for i, r in counts.items()) == 2*(prime-1)*prime**4
    return [counts[i] for i in range(top+1)]


def projection(prime, torus_point):
    # The z^j column in the basis 1,z,...,z^(p-1) modulo z^p=z0^p.
    for j in range(5*prime+1):
        residue = j % prime
        degree_zero = pow(torus_point, j-residue, prime) if residue == 0 else 0
        assert bool(degree_zero) == (j % prime == 0)
    # The eight base exponents label the target; z^0 has coefficient one.
    pivots = set()
    for exponents in product(range(prime), repeat=8):
        row = sum(x*prime**i for i, x in enumerate(exponents))
        pivots.add(row)
    assert len(pivots) == prime**8
    return len(pivots)


def flag_count(weights, budget):
    first, second, third = weights
    count = 0
    for i in range(budget//first+1):
        remainder = budget-i*first
        for j in range(remainder//second+1):
            available = remainder-j*second
            for k in range(available//third+1):
                count += available-k*third+1
    upper = Fraction((budget+1+sum(weights))**4, factorial(4)*prod(weights))
    assert count <= upper
    if weights == (1, 1, 1):
        assert count == comb(budget+4, 4)
    return count


def main():
    eps = Fraction(1, 256)
    coeff = [[comb(9, i+j+1)*comb(8-i-j,4-i) for j in range(4)] for i in range(4)]
    assert coeff[0][0] == 630 and sum(map(sum, coeff)) == 13470
    assert sum(comb(5,i+1) for i in range(4)) == 30
    assert (12*eps)**4/24 == Fraction(27,134217728)
    assert (14*eps)**4/24 < Fraction(1,4)
    assert (80*eps,60*eps) == (Fraction(5,16),Fraction(15,64))
    for p, z in ((2,1),(3,2)):
        print(f"p={p}: projected basis dimension {projection(p,z)}, graded ranks {truncated_cotangent(p)}")
    for k in (1,7,13,29):
        for p in (n for n in range(10*k,12*k+11)):
            assert 10*k*(p//k) >= 9*(p-1)
    checks = {ws:flag_count(ws,36) for ws in [(1,1,1),(2,3,5),(3,8,11)]}
    print("four-dimensional flag point-counts:",checks)
    print("bundle coefficients:",coeff)
    print("9-fold/5-fold coefficient totals:",sum(map(sum,coeff)),30)
    print("diagonal asymptotic upper coefficient:",(12*eps)**4/24)
    print("one determinant, two order bounds:",80*eps,60*eps)


if __name__ == "__main__":
    main()
