"""Exact residue and inverse-chart checks for the colength-five family."""
from pathlib import Path
import runpy

import sympy as sp


def negative_monomials(expr, x, y):
    result = {}
    for term in sp.expand(expr).as_ordered_terms():
        powers = term.as_powers_dict()
        i, j = powers.get(x, 0), powers.get(y, 0)
        if i < 0 and j < 0:
            key = (int(i), int(j))
            result[key] = result.get(key, 0) + term / (x**i * y**j)
    return {key: sp.factor(value) for key, value in sorted(result.items())
            if sp.factor(value) != 0}


def axis_rows():
    x, y, t = sp.symbols("X Y T")
    a, b, shear, shift, drift = (sp.Function(n)(t) for n in ("a", "B", "s", "v", "w"))
    f = x*y
    g = x**2-y**3+a*y**2+b*f
    ctr = drift + sp.diff(shear, t)*y
    speed = sp.diff(shift, t)

    def deriv(expr):
        return sp.diff(expr, t)+ctr*sp.diff(expr, x)+speed*sp.diff(expr, y)

    raw = sp.cancel(deriv(g/f)/f)
    first = negative_monomials(raw, x, y)
    assert first == {(-2,-1):a*speed, (-1,-2):drift,
                     (-1,-1):sp.diff(b,t)+sp.diff(shear,t)}
    restricted = sp.cancel(raw.subs({drift:0, a:0, b:-shear}).doit())
    second = negative_monomials(sp.cancel(deriv(restricted).subs(drift,0)/f), x,y)
    assert second == {(-3,-1):-2*sp.diff(shift,t,2), (-1,-5):3*speed**2,
                      (-1,-4):-sp.diff(shift,t,2)}
    print("axis order one:", first)
    print("unsplit axis order two:", second)


def shear_rows():
    x,y,s,a,sd,ad,eta = sp.symbols("x y s a s1 a1 eta")
    X=x+s*y
    F=y*X
    G=x*X-y**3+a*y**2
    DF=sd*y**2
    DG=sd*x*y+ad*y**2
    determinant=sp.expand(DG*F-G*DF)
    assert sp.expand(determinant-y**3*(ad*X-a*sd*y+sd*y**2))==0

    lam, other, z = sp.symbols("lambda other z")
    residue=sp.factor(sp.diff((ad*z-a*sd)/(eta**3*(z-other)**3),z,2).subs(z,lam)/2)
    assert sp.factor(residue-3*(ad*(lam+other)-2*a*sd)
                     /(eta**3*(lam-other)**5))==0
    print("split shear residue:",residue)

    u,v,d,sdd=sp.symbols("U V d s2")
    yy=(v-eta*u)/d
    leading=sdd*yy**5/(u**4*v**4)-3*sd**2*yy**6/(u**5*v**4)
    rows=negative_monomials(leading,u,v)
    assert rows=={(-2,-1):10*eta**2*(d*sdd+6*eta*sd**2)/d**6,
                  (-1,-2):-5*eta**3*(2*d*sdd+9*eta*sd**2)/d**6}
    combo=sp.factor(rows[-2,-1]*eta+rows[-1,-2])
    assert combo==15*eta**4*sd**2/d**6
    print("unsplit remaining shear:",rows,"combination",combo)


def quintic_block():
    # Generic coefficient slots in [eps^7] N^q/(F G^(q-1)).
    # a is the f exponent in the denominator, n is the number of chosen
    # positive numerator coefficients, m that of the positive G coefficients.
    # The only nonregular N_7 has a pure-g pole of order at most two.
    q_min=10
    max_degree=0
    for l in range(8):
        for m in range(8-l):
            for n in range(8-l-m):
                a=1+l
                assert 3*q_min-a-3*n >= 0
                max_degree=max(max_degree,1+m+n+(a-1)//2)
    # This couples the allocation and improves the separate safe bound 11.
    assert max_degree==8
    # A polynomial of degree <=11 on q=10,...,21 has this evaluation at -1.
    q=sp.Symbol("q")
    nodes=range(10,22)
    weights=[sp.prod(sp.Rational(-1-t,v-t) for t in nodes if t!=v) for v in nodes]
    assert all(sum(c*v**j for c,v in zip(weights,nodes))==(-1)**j for j in range(12))
    print("gap seven: q=10..21, uncoupled degree <=11, coupled regular degree",max_degree)
    print("evaluation at -1:",weights)


def direct_terminal(r):
    # The only inherited code is multiplication in the displayed free module.
    # This inverts the two original normal-coordinate equations as series.
    old=runpy.run_path(str(Path(__file__).with_name("round021-node-check.py")))
    cap=5
    alpha=sp.symbols("A")
    one, mul, tidy = old["unit"],old["product"],old["tidy"]
    series=old["tensor_series"]
    V=[one()]+[{} for _ in range(cap)]
    h=[{} for _ in range(cap+1)]
    h[1]={(4,0,0):1,(0,0,1):-1}

    def power(n,k):
        total=[one()]+[{} for _ in range(k)]
        base=V[:k+1]
        while n:
            if n%2:
                total=series(total,base,k)
            n//=2
            if n:
                base=series(base,base,k)
        return total[k]

    rows={}
    for j in range(1,cap+1):
        terms=[]
        for i in range(1,j+1):
            for (e,a,b),c in mul(h[i],power(r*i+1,j-i)).items():
                terms.append(((e,a-1,b-1),c))
        if j>1:
            terms.extend(((e,a-1,b),-alpha*c/(r+1))
                         for (e,a,b),c in power(r+1,j-1).items())
        V[j]=tidy(terms)
        forward=tidy([((e,a+1,b+1),c) for (e,a,b),c in V[j].items()]
                     +([((e,a,b+1),alpha*c) for (e,a,b),c in V[j-1].items()]
                       if j>1 else []))
        rows[j]={key:c for key,c in forward.items() if key[1]<0 and key[2]<0}
        if j>1:
            h[j]={key:-c for key,c in forward.items() if key[1]>=0 and key[2]<0}
            V[j]=tidy(list(V[j].items())+
                      [((e,a-1,b-1),c) for (e,a,b),c in h[j].items()])
    assert not rows[2] and not rows[3]
    assert len(rows[4])==1
    assert sp.factor(rows[4][2,-1,-1]-alpha*(3*alpha-r)*(2*r+1)/3)==0
    row=rows[5][1,-1,-2]
    expected=-(5*r+2)*(12*(r+1)*alpha**2+(76*r**2+104*r+36)*alpha
                         +25*r**3+60*r**2+47*r+12)/24
    assert sp.factor(row-expected)==0
    print("direct terminal r",r,"fourth",rows[4],
          "fifth x at 0,r/3",[row.subs(alpha,c) for c in (0,sp.Rational(r,3))])


if __name__ == "__main__":
    axis_rows()
    shear_rows()
    quintic_block()
    direct_terminal(3)
    direct_terminal(4)
