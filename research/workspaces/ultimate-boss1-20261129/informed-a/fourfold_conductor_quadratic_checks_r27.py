"""Exact controls for the quadratic index, Mumford pullbacks and projective equality model."""
from fractions import Fraction as F
from math import gcd
from sympy import Matrix, zeros


def chains():
    count = 0
    for k in range(2,33):
        length = k-1
        q = -2*Matrix.eye(length)
        for i in range(length-1):
            q[i,i+1] = q[i+1,i] = 1
        first, last = zeros(length,1), zeros(length,1)
        first[0]=last[-1]=1
        left = Matrix([F(k-i,k) for i in range(1,k)])
        right = Matrix([F(i,k) for i in range(1,k)])
        assert q*left == -first and q*right == -last
        assert left+right == Matrix.ones(length,1)
        assert (first.T*right)[0] == F(1,k)
        assert (last.T*right)[0] == F(k-1,k)
        # Before dividing by k each neighbouring primitive ray has determinant k.
        ray = [(k-i,i) for i in range(k+1)]
        assert all(a[0]*b[1]-a[1]*b[0]==k for a,b in zip(ray,ray[1:]))
        count += 1
    print("A(k-1) chains",count,"end-to-end numerical intersection 1/k; sum of exceptional coefficients 1")


def denominator_test():
    tests=0
    for m_d in range(1,73):
        q = F(m_d-1,m_d)
        for m_v in range(1,m_d+1):
            if m_d % m_v:
                continue
            assert (2*m_v*q).denominator == m_d//gcd(m_d,2*m_v)
            if (2*m_v*q).denominator != 1:
                continue
            mismatch = (m_v*q).denominator > 1
            assert m_d == m_v*(1+int(mismatch))
            for multiple in range(1,13):
                n = 2*q*m_v*multiple
                assert n.denominator==1
                assert (n.numerator%2 == 1) == (mismatch and multiple%2 == 1)
            tests += 1
    print("elliptic integral index pairs",tests,"all mismatches have ratio two")


def geometric_model():
    for g0 in range(3,23):
        g = 2*g0-1
        r = 2*g-2
        for fibre_degree in range(2,34,2):
            points_per_reduced = F(fibre_degree,2)
            smooth = F(r,2)*points_per_reduced
            nodes = F(r,2)*points_per_reduced
            mumford = smooth + nodes/2
            canonical = (2*g-2+F(r,2))*fibre_degree
            normal = canonical / 2
            assert normal == 2*mumford
            assert normal-mumford-nodes/2 == smooth
            assert canonical == 4*mumford
            assert 4*(mumford-F(1,6)*points_per_reduced) < canonical
    print("projective double-cover and half-blowup model: 320 equality tests; replacing a crossing by a cusp is strict")


def sections_and_residual_fibres():
    for g0 in range(2,32):
        r = 4*g0-4
        assert 2*(6*g0-6) == 3*r
        squared_sections = 6*g0-6 -g0+1
        assert squared_sections == 5*(g0-1)
        assert 1+squared_sections-g0-2 == 4*g0-6 >= 2
    multiplicities=(2,2,3,3)
    assert -2+sum(1-F(1,m) for m in multiplicities)==F(1,3)
    degree_two=-4+sum((2*(m-1))//m for m in multiplicities)
    assert degree_two == 0
    monodromy=(3,3,2,4)
    assert sum(monodromy)%6 == 0 and gcd(6,*monodromy) == 1
    assert tuple(6//gcd(6,a) for a in monodromy)==multiplicities
    print("30 canonical section-count tests; (2,2,3,3) orbifold degree 1/3, one quadratic section")


if __name__ == "__main__":
    chains()
    denominator_test()
    geometric_model()
    sections_and_residual_fibres()
