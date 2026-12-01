"""Integral vertical subgroup and deck relations from the actual conic and old operators."""
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

from transverse_group_024 import E, F, I, Z, height, old_element, transverse


def factor(slot):
    h = 2*Z[:,slot]
    # A surface class has old fiber degree a, section vector lambda and section-zero degree d.
    inc = sp.Matrix.hstack(I[:,2*slot], I[:,3+8*slot:11+8*slot], F)
    degree = sp.Matrix([[2,*(-h.T*height),2]])
    unit = next(i for i,b in enumerate(degree) if b==1)
    e = sp.eye(10)
    j = e[:,unit]
    v = sp.Matrix.hstack(*(e[:,i]-degree[i]*j for i in range(10) if i!=unit))
    assert degree*j == sp.ones(1) and degree*v==sp.zeros(1,9)
    assert abs(v.row_join(j).det())==1
    conic = inc * sp.Matrix([2,*h,0])
    sign = sp.eye(2)
    sign[slot,slot] = -1
    shift = sp.zeros(8,2)
    shift[:,slot] = h
    return inc*v, inc*j, conic, old_element(sign,shift)


if __name__=="__main__":
    a,j1,c1,s1=factor(0)
    b,j2,c2,s2=factor(1)
    vertical=a.row_join(b)
    factors=list(map(abs,smith_normal_form(vertical,domain=sp.ZZ).diagonal()))
    assert factors==[1]*17+[2]
    augmented=vertical.row_join(j2-j1)
    assert list(map(abs,smith_normal_form(augmented,domain=sp.ZZ).diagonal()))==[1]*18+[0]
    assert vertical.rank()==augmented.rank()==18
    print("Vertical column rank 18; Smith factors seventeen 1s, one 2.")
    print("Adjoining j2-j1 saturates exactly that torsion without changing the rational span.")
    t=transverse(1)
    eps=s1*s2
    assert eps != I and eps**2==s1**2==s2**2==I and s2*s1==eps
    assert eps*t==t*eps and s1*t*s1==s2*t*s2==t.inv()
    for g in (s1,s2,t):
        assert g*c1==c1 and g*c2==c2
    print("Both old deck involutions, their nonidentity product, conjugation of T, and both pencil fixes hold on the integral lattice.")
