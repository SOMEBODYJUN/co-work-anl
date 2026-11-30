"""Quartic endpoint identities and the stationary split transverse symbol."""
from collections import defaultdict
from functools import lru_cache
from math import factorial
from pathlib import Path
import runpy
import sympy as sp

old = runpy.run_path(str(Path(__file__).with_name("round021-node-check.py")))
X, Y = old["X"], old["Y"]
reduce_node, tidy = old["reduce_xy"], old["tidy"]
A = sp.symbols("A")


def rational_reduction(expr, F, G, reduce_monomial, fp, gp):
    num = sp.Poly(sp.cancel(expr*F**fp*G**gp), X, Y)
    return tidy(((i, a-fp, b-gp), v*n) for (x,y), v in num.terms()
                for i,a,b,n in reduce_monomial(x,y))


def mixed(terms):
    return {key: v for key,v in terms.items() if key[1] < 0 and key[2] < 0}


def primary_velocities():
    F, G, B = X*Y, X**2-Y**3, Y**3
    for q, expected in ((2, sp.Rational(1,3)), (3,-sp.Rational(3,4))):
        expr = (-sp.Rational(q,2)*B**(q-1)/(F*G**(q-1))*sp.diff(F*Y/G,X)
                +sp.diff(B**(q+1)/(G**q*F),X)/(q+1)/F)
        row = mixed(rational_reduction(expr,F,G,reduce_node,3,q+1))
        assert row == {(3,-1,-1):expected}
        print("gap-four endpoint",q,row)
    D = lambda val: sp.factor(sp.diff(val,Y))
    Q = lambda val: D(val)/F
    h2 = -D(F*Y/G)/2
    psi = D(B*h2/(F*G))+D(Q(B**3/(G**2*F)))/6
    h3 = -psi
    s4 = (D((2*B*h3+h2**2)/(F*G))/2+D(Q(B**2*h2/(G**2*F)))/2
          +D(Q(Q(B**4/(G**3*F))))/24)
    state3 = rational_reduction(psi,F,G,reduce_node,4,4)
    assert all(a >= 0 and b < 0 for i,a,b in state3)
    state4 = mixed(rational_reduction(s4,F,G,reduce_node,6,7))
    assert state4 == {(2,-1,-2):sp.Rational(5,8)}
    print("unsplit y-velocity full third, mixed fourth",state3,state4)


# Rank-four tangent algebra: f=XY, g=X^2+Y^2.
basis = ((0,0),(1,0),(0,1),(2,0))

@lru_cache(None)
def reduce_square(x,y):
    if (x,y) in basis:
        return ((basis.index((x,y)),0,0,1),)
    if x and y:
        h=min(x,y)
        return tuple((i,a+h,b,n) for i,a,b,n in reduce_square(x-h,y-h))
    if x >= 3:
        return (tuple((i,a,b+1,n) for i,a,b,n in reduce_square(x-2,0))
                +tuple((i,a+1,b,-n) for i,a,b,n in reduce_square(x-3,1)))
    return (tuple((i,a,b+1,n) for i,a,b,n in reduce_square(0,y-2))
            +tuple((i,a,b,-n) for i,a,b,n in reduce_square(2,y-2)))


def split_velocity():
    f,g,b=X*Y,X**2+Y**2,-Y**2
    val=(-b/(f*g)*sp.diff(-f/g,Y)+sp.diff(b**3/(g**2*f),Y)/(3*f))
    row=mixed(rational_reduction(val,f,g,reduce_square,3,3))
    assert row=={(1,-1,-1):sp.Rational(1,3)}
    print("split, normalized y-velocity",row)


def mul(left,right):
    return tidy(((i,a+c+k,b+d+l),v*w*n)
                for (h,a,b),v in left.items() for (j,c,d),w in right.items()
                for i,k,l,n in reduce_square(basis[h][0]+basis[j][0],
                                              basis[h][1]+basis[j][1]))


def series(left,right,n):
    return [tidy(z for j in range(i+1) for z in mul(left[j],right[i-j]).items())
            for i in range(n+1)]


def dscale(poly,weight):
    out=[]
    for (i,a,b),v in poly.items():
        x,y=basis[i]
        lam=sp.Rational(3,2)*x+y+sp.Rational(5,2)*a+2*b
        out.append(((i,a,b),(weight-lam)*v))
        if b:
            out.extend(mul({(i,a,b-1):-b*v},{(3,0,0):1}).items())
    return tidy(out)


def stationary(cap):
    one = {(0,0,0):1}
    F = [{(0,1,0):1},{(0,0,0):A}]+[{} for _ in range(cap-1)]
    invF = [{(0,-1-i,0):(-A)**i} for i in range(cap+1)]
    h = [{} for _ in range(cap+1)]
    h[1] = {(3,0,0):1,(0,0,1):-1} # -Y^2=X^2-g
    result = {}
    for j in range(2,cap+1):
        power=h[:j+1]
        total=[]
        for ell in range(2,j+1):
            power=series(power,h,j)
            term=series(power,invF,j)
            term=[{(i,a,b+1-ell):v for (i,a,b),v in p.items()} for p in term]
            d=sp.Rational(7*ell+1,2)
            for _ in range(ell-1):
                term=[dscale(p,d+sp.Rational(k,2)) for k,p in enumerate(term)]
                term=series(term,invF,j)
                d-=sp.Rational(7,2)
            total.extend((key,v/factorial(ell)) for key,v in series(term,F,j)[j].items())
        final=tidy(total)
        result[j]=mixed(final)
        h[j]={key:-v for key,v in final.items() if key[1]>=0 and key[2]<0}
        print("stationary split",j,"mixed",result[j],"reverse",h[j])
    return result


def independent_stationary_four():
    """Differentiate in the original T with X,Y fixed, before setting T=1."""
    t=sp.symbols("t")
    f=X*Y
    g=X**2+t*Y**2
    h1=-t**5*Y**2
    h2=4*t**8*f/g + t**8*f*X**2/(2*g**2)
    h3=(-11*A*t**11/(2*g) -(A+52)*t**11*X**2/(2*g**2)
        +6*t**12*f**2/g**3+t**12*f**2*X**2/(2*g**4))
    D=lambda p: sp.diff(p,t)
    a=A*t**3
    second=D((2*h1*h3+h2**2)/(f*g)-2*h1*h2*a/(f**2*g)+h1**2*a**2/(f**3*g))/2
    third=D(D(3*h1**2*h2/(g**2*f)-h1**3*a/(g**2*f**2))/f
            -a*D(h1**3/(g**2*f))/f**2)/6
    fourth=D(D(D(h1**4/(g**3*f))/f)/f)/24
    raw=(second+third+fourth).subs(t,1)
    return mixed(rational_reduction(raw,f,X**2+Y**2,reduce_square,4,7))


if __name__=="__main__":
    primary_velocities()
    split_velocity()
    rows=stationary(4)
    assert not rows[2] and not rows[3]
    direct=independent_stationary_four()
    assert direct==rows[4]
    assert sp.expand(direct[0,-1,-1]+7*A*(A-1))==0
    assert sp.expand(2*direct[3,-1,-2]+A**2+159*A+340)==0
    print("direct fixed-base T derivatives reproduce both stationary fourth rows")
    print("last row at scalar 0,1:",[direct[3,-1,-2].subs(A,v) for v in (0,1)])
