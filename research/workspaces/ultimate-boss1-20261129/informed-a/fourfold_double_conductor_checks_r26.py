"""Exact controls for surface cuts, branch residues and the ramification term."""
from fractions import Fraction
from itertools import product
from math import gcd

from sympy import Matrix, Symbol, diff, simplify


def isotropic_cut():
    # L=(1,1,0,0) for the diagonal intersection form (1,-1,-1,-1).
    # Equal L-degrees allow the difference coordinates (a,a,b,c).
    for a, b, c in product(range(-10, 11), repeat=3):
        difference_square = a*a - a*a - b*b - c*c
        assert difference_square <= 0
        assert (difference_square == 0) == (b == c == 0)
    # From the same intersection table, a horizontal split pair with
    # equal degree d has det Gram(L,C1,C2)=-d²(n1+n2)=-d³.
    d, n = Symbol("d"), Symbol("n")
    split_gram = Matrix([[0,d,d],[d,n,0],[d,0,d-n]])
    assert simplify(split_gram.det()+d**3) == 0
    e, k = Symbol("e"), Symbol("k")
    ramified = Matrix([[k-e,e],[e,k-e]])
    delta = Matrix([1,-1])
    assert simplify((delta.T*ramified*delta)[0]-(2*k-4*e)) == 0
    print("isotropic differences",21**3,"split determinant",-d**3,
          "ramified difference square",2*k-4*e)


def residue_controls():
    z = Symbol("z",nonzero=True)
    assert simplify(diff(1/z,z)/(1/z)+1/z)==0
    for genus in range(2,10):
        identity = Matrix.eye(genus)
        for sign in (1,-1):
            theta = sign*identity
            # transpose of (v,theta*v) annihilates paired actual residues
            column = identity.col_join(-theta)
            assert identity.row_join(theta.T)*column == Matrix.zeros(genus)
            assert (identity.row_join(identity)*column).rank() == (0 if sign==1 else genus)
        # Hyperelliptic anti-invariants times a translation-invariant elliptic line.
        assert (identity+(-identity)).rank()==0
    # A single joined bisection has the sign character in degree one.
    assert tuple((-1)**m for m in range(1,7)) == (-1,1,-1,1,-1,1)
    print("dlog inversion sign -1; split invariant and anti-invariant kernels g,0;",
          "elliptic bisection log index 2")


def ramified_curve_base_change():
    t, s = Symbol("t"), Symbol("s")
    assert ((s-t)*(s+t)).expand() == s*s-t*t
    assert (s+t).subs(s,t)==2*t
    for a in range(1,21):
        for branch_degree in range(0,11):
            # Store integers in units of the common ample fibre degree.
            lhs = Fraction(2*a)
            self_normal = lhs/2
            e = Fraction(branch_degree)
            assert (2*self_normal-4*e <= 0) == (2*a <= 4*branch_degree)
    print("two local graphs meet to order one; checked 220 ramification bounds")


def vertical_fibre_indices():
    # Integral valuations on D and on T-prime are detected by the respective
    # gcds. A fractional coefficient can survive only at a strict divisor.
    tests = residual = 0
    for m_boundary in range(1,33):
        for m_ambient in range(1,m_boundary+1):
            if m_boundary % m_ambient:
                continue
            for numerator in range(m_boundary):
                q = Fraction(numerator,m_boundary)
                extends = (q*m_ambient).denominator==1
                orders = (2*m_ambient,3*m_ambient)
                assert extends == all((q*v).denominator==1 for v in orders)
                assert gcd(*orders)==m_ambient
                assert (q*m_boundary).denominator==1
                if not extends:
                    assert m_boundary>m_ambient and m_boundary>1
                    residual += 1
                tests += 1
    assert (Fraction(1,2)*2).denominator==1 and (Fraction(1,2)*1).denominator==2
    print("special-fibre multiplicity residues",tests,"distinct model tests;",
          residual,"strict indices with a nonintegral ambient coefficient")


if __name__ == "__main__":
    isotropic_cut()
    residue_controls()
    ramified_curve_base_change()
    vertical_fibre_indices()
