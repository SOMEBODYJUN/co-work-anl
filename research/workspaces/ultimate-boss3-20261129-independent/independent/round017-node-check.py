"""Quadratic reciprocal obstructions for (xy,x^u-y^v) at (2,3),(2,4),(3,3).

Use the full finite free basis over C[[F,G]] and all regular coefficients in
a proved weight window. Earlier I16 supplies only ordinary series inversion.
"""
from collections import defaultdict
from functools import lru_cache
from math import gcd
from pathlib import Path
import runpy
import sympy as sp

previous = runpy.run_path(str(Path(__file__).with_name('round016-artin-check.py')))
partitions, inverse_scalar = previous['partitions'], previous['inverse_scalar']


def setup(u,v):
    k = gcd(u,v)
    wx,wy = v//k,u//k
    wf,wg = wx+wy,u*wx
    basis = ([(0,0)] + [(i,0) for i in range(1,u)]
             + [(0,j) for j in range(1,v)] + [(u,0)])
    weights = [wx*x+wy*y for x,y in basis]
    socle = len(basis)-1

    def shift(terms,f=0,g=0,sign=1):
        return [(i,a+f,b+g,c*sign) for i,a,b,c in terms]

    @lru_cache(None)
    def reduce_monomial(x,y):
        if (x,y) in basis:
            return [(basis.index((x,y)),0,0,1)]
        if x and y:
            h = min(x,y)
            return shift(reduce_monomial(x-h,y-h),f=h)
        if x>u:
            return shift(reduce_monomial(x-u,0),g=1)+reduce_monomial(x-u,v)
        assert y>=v
        return reduce_monomial(u,y-v)+shift(reduce_monomial(0,y-v),g=1,sign=-1)

    table = {(i,j):reduce_monomial(x+a,y+b) for i,(x,y) in enumerate(basis)
             for j,(a,b) in enumerate(basis)}
    for (i,j),terms in table.items():
        for h,df,dg,c in terms:
            assert weights[i]+weights[j]==weights[h]+wf*df+wg*dg

    def multiply(left,right,cap):
        result = defaultdict(int)
        for (i,f,g),a in left.items():
            for (j,h,k),b in right.items():
                if wf*(f+h)+wg*(g+k)+weights[i]+weights[j] > cap:
                    continue
                for v0,df,dg,sgn in table[i,j]:
                    result[v0,f+h+df,g+k+dg] += sgn*a*b
        return result

    def compute(gap,through,quadratic_weight,**values):
        p_weight = wf+wg
        def floor(j):
            return p_weight-(j-1)*(p_weight-quadratic_weight)

        def common(prefix,lo,hi):
            result = {}
            for i,w in enumerate(weights):
                for f in range((hi-w)//wf+1):
                    for g in range((hi-w-f*wf)//wg+1):
                        if w+wf*f+wg*g<lo:
                            continue
                        name = f'{prefix}{i}{f}{g}'
                        val = values.get(name,sp.Symbol(name))
                        if prefix=='b' and f==g==0:
                            val = int(i==socle)
                        if val:
                            result[i,f,g] = val
            return result

        data = {2:common('b',quadratic_weight,quadratic_weight+gap)}
        forbidden = {}
        for order in range(3,through+1):
            diff = defaultdict(int)
            for parts in partitions(order-1,order-2):
                term = {(0,0,0):inverse_scalar(order,parts)}
                cap = gap
                for h in parts:
                    cap += floor(h+1)
                    term = multiply(term,data[h+1],cap)
                sf = 1-len(parts)
                for (i,f,g),val in term.items():
                    diff[i,f+sf,g+sf] += val
            fchart = common('c' if order==3 else f'k{order}_',0,floor(order)+gap)
            for (i,f,g),val in diff.items():
                if f<0 and g<0:
                    forbidden[order,i,f,g] = sp.expand(val)
                elif f<0:
                    fchart[i,f,g] = -sp.expand(val)
            data[order] = fchart
        return forbidden
    return basis,wf,wg,compute


def equal(a,b):
    assert sp.expand(a-b)==0


def verify(u,v,last,gamma,expected):
    basis,wf,wg,compute = setup(u,v)
    alpha,G,c = sp.symbols('b010 b001 c000')
    prelim = compute(4,5,wf)
    equal(prelim[4,len(basis)-1,-1,-1],5*(2*G*alpha+alpha-c))
    equal(prelim[5,0,-1,-1],-3*(2*G*alpha-c)**2)
    # These force alpha=c=0, and eliminate every coefficient below the new
    # floors for the three types in the theorem. In the (2,3) case there is no
    # weight-six F correction; the sole lower F term was alpha F.
    full = compute(0,last,wg,c000=0)
    polynomials = [value for value in full.values() if value!=0]
    symbols = sorted(set().union(*(p.free_symbols for p in polynomials)),key=str)
    certified = sp.groebner(polynomials,*symbols,domain=sp.QQ,order='grevlex')
    assert [p.as_expr() for p in certified.polys]==[1]
    if (u,v)==(2,4):
        lower = [value for (j,i,f,g),value in full.items() if j<=6 and value!=0]
        sixth = sp.groebner(lower,*symbols,domain=sp.QQ,order='grevlex')
        assert [p.as_expr() for p in sixth.polys]==[G+1,*symbols[1:]]
    choices = {s:gamma if s==G else 0 for s in symbols}
    observed = {(j,i,a,b):val.subs(choices) for (j,i,a,b),val in full.items()
                if val.subs(choices)!=0}
    assert observed==expected
    if (u,v)==(2,3):
        equal(full[5,basis.index((0,1)),-1,-1],-2*(G+1)*(6*G+7))
        equal(full[6,basis.index((1,0)),-1,-2],14*(8*G**2+8*G+3))
    print((u,v),'first universal contradiction',last,'; preceding exact choice',gamma)


if __name__=='__main__':
    verify(2,3,6,-1,{(6,1,-1,-2):42})
    verify(2,4,7,-1,{(7,5,-1,-3):-132})
    verify(3,3,6,0,{(6,0,-1,-1):-42,(6,5,-1,-2):42})
