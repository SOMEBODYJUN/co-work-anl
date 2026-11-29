"""Fresh checks of the frozen inputs, exact curve budgets and local chart identities.

Run from any directory. No file is modified. Output is a deterministic certificate.
The companion review proves the geometric steps to which these calculations apply.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import comb, gcd
from pathlib import Path
import json
import os
import subprocess
import sys

import sympy as sym


HERE = Path(__file__).resolve().parent
STUDIO = HERE.parent
ROOT = STUDIO.parents[2]
ORIGINAL = STUDIO / "independent"
MANIFEST = STUDIO / "records" / "independent-r13-r19-review-inputs.json"
EXTRA_MANIFEST = STUDIO / "records" / "independent-r20-review-input.json"
PREFIX_LENGTH = 57663
PREFIX_HASH = "a826bd1d1b9642093edda3440fab8b75ff033df2195888def04ebfea521b2722"


def digest(data):
    return sha256(data).hexdigest()


def inputs():
    assert digest((HERE / "journal.md").read_bytes()[:PREFIX_LENGTH]) == PREFIX_HASH
    assert digest((HERE / "dispatch-round022.md").read_bytes()) == "824459d5dcbeb1db145edee9aea56d285f494e47db4ff862d6ab359dfe9786f4"
    assert digest(MANIFEST.read_bytes()) == "e450c83aeaf381ca85f8cd663d3c131c3dc46cfea98c1589f82d3d3cfd4231ac"
    assert digest(EXTRA_MANIFEST.read_bytes()) == "7d3ebedc48f6bdd8274080a97c5e45f00b4ab28e0be6d980100311336fa751ec"
    assert digest((STUDIO / "main" / "task-a22-extension-i20.md").read_bytes()) == "41051f62f97e28131d28843959cc103aa78833794521f777351899e88a4accf2"
    frozen_rows = json.loads(MANIFEST.read_text())["freezes"] + [json.loads(EXTRA_MANIFEST.read_text())]
    seen = set()
    total = 0
    for number, entry in enumerate(frozen_rows, 13):
        wrapper = entry["freeze_ref"]
        frozen = (ROOT / wrapper["path"]).read_bytes()
        assert digest(frozen) == wrapper["sha256"]
        metadata = json.loads(frozen)
        assert metadata["freeze_id"] == entry.get("artifact_id", entry.get("freeze_id"))
        canonical = json.dumps(metadata, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode()
        assert digest(canonical) == entry["freeze_revision_pin"]
        assert metadata["content_refs"] == entry["content_refs"]
        artifact_ref = metadata["artifact_ref"]
        artifact_bytes = (ROOT / artifact_ref["path"]).read_bytes()
        assert digest(artifact_bytes) == artifact_ref["sha256"]
        artifact = json.loads(artifact_bytes)
        artifact_canonical = json.dumps(artifact, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode()
        assert digest(artifact_canonical) == artifact_ref["revision_pin"]
        assert artifact["artifact_id"] == metadata["artifact_id"] == metadata["freeze_id"]
        assert artifact["note_ref"] == entry["content_refs"][0]
        refs = entry["content_refs"]
        for ref in refs:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
            seen.add(ref["path"])
        total += len(refs)
        manuscript = (ORIGINAL / f"round{number:03}.md").read_bytes()
        assert manuscript == (ROOT / refs[0]["path"]).read_bytes()
        print("I", number, len(refs), len(manuscript), digest(manuscript), sep=" ")
        if number == 19:
            assert total == 139 and len(seen) == 45
    assert total == 165 and len(seen) == 51
    print("8 raw/canonical artifacts and freezes, 8 source-equal notes, 139 + 26 reference occurrences, 51 distinct reference paths")


@cache
def colength(weight, cutoff):
    return sum(range(cutoff, 0, -weight))


def records(q, maximum):
    for length in range(1, maximum + 1):
        yield (length, length, length * min(length, q // 2 - 1), 0, False)
        for deficiency in range(1, length // (q - 1) + 1):
            weight = max((length - deficiency + 1) // 2, length - (q-1)*deficiency)
            gain = max(0, length - (2*q-3)*deficiency)
            cutoff = (q-2)*weight + q*deficiency - length - gain
            exceptional = q * min(length//2, weight) < cutoff
            yield (length, weight, cutoff, deficiency if gain else 0, exceptional)


@cache
def cross_rank(q, weight, cutoff, deficiency, cut):
    if not deficiency:
        return 0
    # x^i and x^(q-3-i) are the only paired columns; count admissible w-powers.
    rank = 0
    for i in range(q-2):
        left = max(0, cut - i*weight)
        right = max(0, cutoff - cut - (q-3-i)*weight)
        rank += max(0, deficiency-left-right)
    return rank


@cache
def budgets(q, t, weight, cutoff, deficiency, unequal):
    cap = q+3 if unequal else q//2+1
    baseline = cutoff//2
    cuts = {baseline}
    if unequal:
        cuts.update([0] + [min(baseline, i*weight+off)
                           for i in (1, 2) for off in (0, max(1, deficiency))])
    best = [None] * (cap+1)
    for cut in cuts:
        other = cutoff-cut
        raw = (colength(weight, cut) + colength(weight, other)
               + cross_rank(q, weight, cutoff, deficiency, cut))
        if unequal:
            # All negative marginal column costs on both sides, sorted at once.
            savings = sorted(min(0, (t+i)*weight-h)
                             for h in (cut, other) for i in range(cap))
            costs = [raw]
            for diff in savings[:cap]:
                costs.append(costs[-1]+diff)
        else:
            costs = [raw]
            for count in range(1, cap+1):
                costs.append(min(costs[-1], raw + count*((count-1+2*t)*weight-cutoff)))
        best = [v if old is None else min(old,v) for old,v in zip(best,costs)]
    return tuple(best)


def curve_rows(maximum, unequal, expected):
    rows = checks = half = 0
    for q in range(17, maximum+2):
        configurations = list(records(q,maximum))
        rows += len(configurations)
        bad = [d for d,e,t,s,exceptional in configurations if exceptional]
        if not bad:
            half += 1
            continue
        d = q+2
        raw = max(Fraction(colength(e,t//2)+colength(e,t-t//2)
                           + cross_rank(q,e,t,s,t//2), size)
                  for size,e,t,s,_ in configurations)
        assert raw <= Fraction(d*d,4)
        for curve_degree in range(1,(d+1)//2+1):
            target = curve_degree*(d-curve_degree)
            if target > raw:
                continue
            evidence = [(size,flag,budgets(q,curve_degree,e,T,s,unequal))
                        for size,e,T,s,flag in configurations]
            factor = 1 if unequal else 2
            for cap in range(len(evidence[0][2])):
                # Bound l by B + factor*cap*t*(1+n/2). Double for integrality.
                margin = [((2*target-factor*cap*curve_degree)*size-2*limits[cap],size,flag)
                          for size,flag,limits in evidence]
                if min(x for x,_,_ in margin)<0:
                    continue
                constant = 2*factor*cap*curve_degree
                if (min(x for x,_,flag in margin if flag)>constant
                        or all(x*min(bad)>constant*size for x,size,_ in margin)):
                    break
            else:
                raise ArithmeticError((maximum,q,curve_degree))
            checks += 1
    assert (rows,checks,half) == expected
    print("Independent curve budgets", maximum, "records/checks/half rows", rows,checks,half)


def auxiliary_counts():
    for d in range(3,52,2):
        base = 3*(d-1)
        weight = d*base
        count = sum((i+1)*(weight-d*i+1) for i in range(base+1))
        ceiling = comb(weight+2,2)
        assert count-ceiling == d*(d-1)
        bound = 2*base**2
        contact = bound+2
        variables = 2*(d+1)
        deg = base*(contact+1)
        exponent = deg**variables
        order = (d-1)//2 * weight*(exponent+1)
        quotient = order//((d-1)//2)
        assert (quotient+1)//weight >= exponent+1
        assert contact>bound
        if d in (3,5):
            print("Auxiliary forms",d,"weight/count/ceiling/fiber/contact/degree/variables/order",
                  weight,count,ceiling,base,contact,deg,variables,order)
    assert 18*(450**8+1) == 30267225703125000000018
    assert 120*(3492**12+1) == 394522763409335274022887000979223540473528440


def node_basis(u, v):
    """Use a polynomial Groebner basis in four variables. No parameter is inverted."""
    x,y,F,G = sym.symbols("x y F G")
    def order(monomial):
        a,b,h,k = monomial
        return (v*a+u*b, a, b, h+k, h, k)
    gb = sym.groebner([x*y-F, x**u-y**v-G],x,y,F,G,order=order,domain=sym.QQ)
    basis = [(0,0)]+[(j,0) for j in range(1,u)]+[(0,j) for j in range(1,v)]+[(u,0)]
    assert len(basis)==u+v
    table = {}
    for i,(xi,yi) in enumerate(basis):
        for j,(xj,yj) in enumerate(basis):
            rem = gb.reduce(x**(xi+xj)*y**(yi+yj))[1]
            terms = []
            for (a,b,f,g),coeff in sym.Poly(rem,x,y,F,G).terms():
                if (a,b)==(0,v):
                    terms.extend([(len(basis)-1,f,g,coeff),(0,f,g+1,-coeff)])
                else:
                    terms.append((basis.index((a,b)),f,g,coeff))
            table[i,j]=terms
    den = gcd(u,v)
    wx,wy = v//den,u//den
    return basis,table,[wx*a+wy*b for a,b in basis],wx+wy,u*wx


def node_projections(u,v,end):
    basis,table,bw,wf,wg = node_basis(u,v)
    def calculate(start,window):
        pole = wf+wg-start
        coeff = {}
        failures = {}
        def regular(order):
            low = start if order==2 else 0
            high = wf+wg-(order-1)*pole+window
            ans = {}
            for i,w in enumerate(bw):
                for f in range((high-w)//wf+1):
                    for g in range((high-w-f*wf)//wg+1):
                        if w+f*wf+g*wg < low:
                            continue
                        val = sym.Symbol(f"c{order}_{i}_{f}_{g}")
                        if order==2 and f==g==0:
                            val = sym.Integer(i==len(basis)-1)
                        if order==3 and start==wg and high==1 and w+f*wf+g*wg==0:
                            val=0
                        if val!=0:
                            ans[i,f,g]=val
            return ans
        coeff[2]=regular(2)
        for degree in range(3,end+1 if not window else 6):
            # E=B^(-degree); B E'=-degree B' E. Lagrange gives -FG*[T^(degree-1)]E/degree.
            E=[{(0,0,0):sym.Integer(1)}]
            for m in range(1,degree):
                values=defaultdict(int)
                for i in range(1,min(m,degree-2)+1):
                    factor=-sym.Rational(m+(degree-1)*i,m)
                    for (a,f,g),c in coeff[i+1].items():
                        for (b,h,k),dd in E[m-i].items():
                            sf,sg=f+h-1,g+k-1
                            if bw[a]+bw[b]+sf*wf+sg*wg > -m*pole+window:
                                continue
                            for row,df,dg,cc in table[a,b]:
                                values[row,sf+df,sg+dg] += factor*c*dd*cc
                E.append({idx:expanded for idx,value in values.items()
                          if (expanded:=sym.expand(value))!=0})
            nxt=regular(degree)
            for (i,f,g),value in E[-1].items():
                f,g=f+1,g+1
                val=-value/degree
                if f<0 and g<0:
                    failures[degree,i,f,g]=val
                elif f<0:
                    nxt[i,f,g]=-val
            coeff[degree]=nxt
        return failures
    early=calculate(wf,4)
    alpha,gamma,c0=sym.symbols("c2_0_1_0 c2_0_0_1 c3_0_0_0")
    assert sym.expand(early[4,len(basis)-1,-1,-1]-5*(2*gamma*alpha+alpha-c0))==0
    assert sym.expand(early[5,0,-1,-1]+3*(2*gamma*alpha-c0)**2)==0
    full=calculate(wg,0)
    equations=list(full.values())
    variables=sorted(set().union(*(p.free_symbols for p in equations)),key=str)
    ideal = sym.groebner(equations,*variables,domain=sym.QQ,order="grevlex")
    assert ideal.contains(sym.Integer(1))
    if (u,v)==(2,3):
        a=full[5,basis.index((0,1)),-1,-1]
        b=full[6,basis.index((1,0)),-1,-2]
        assert sym.expand(a+2*(gamma+1)*(6*gamma+7))==0
        assert sym.expand(b-14*(8*gamma**2+8*gamma+3))==0
        assert sym.resultant(a,b,gamma)!=0
    if (u,v)==(2,4):
        partial=[p for (j,*_),p in full.items() if j<=6]
        basis6=sym.groebner(partial,*variables,domain=sym.QQ,order="grevlex")
        assert not basis6.contains(sym.Integer(1))
        for variable in variables:
            assert basis6.contains(variable+1 if variable==gamma else variable)
    choices={v:(-1 if v==gamma and (u!=3) else 0) for v in variables}
    sample={key:sym.expand(value.subs(choices)) for key,value in full.items()}
    sample={key:value for key,value in sample.items() if value}
    expected={(2,3):{(6,1,-1,-2):42},(2,4):{(7,5,-1,-3):-132},
              (3,3):{(6,0,-1,-1):-42,(6,5,-1,-2):42}}
    assert sample==expected[u,v]
    print("Independent two-generator overlap",u,v,"length",len(basis),
          "unit equations through",end,"attained through",end-1,"first projected",sample)



def curved_cubic_examples():
    z,w = sym.symbols("z w")
    f,g=z**2,w**2
    def multiply(x,y,n):
        return [sym.expand(sum(x[i]*y[j-i] for i in range(j+1))) for j in range(n+1)]
    def forbidden(x):
        return sum(term for term in sym.Add.make_args(sym.expand(x))
                   if term.as_powers_dict().get(z,0)<0 and term.as_powers_dict().get(w,0)<0)
    for gamma,first,expected in [(1,7,4/(z**2*w**2)),(0,8,-15/(z**3*w))]:
        # Set a'=z^2+t and c'=w^2+gamma*t. Clear the moving denominator before solving.
        n=first
        t=[0,1]+[0]*(n-1)
        a=[0,f,sym.Rational(1,2)]+[0]*(n-2)
        h={3:z*w,5:-sym.Rational(3,2),6:sym.Rational(7,2)*gamma/g}
        v=t[:]
        def value():
            powers=[[1]+[0]*n]
            for i in range(6):
                powers.append(multiply(powers[-1],v,n))
            left=[f*v[j]+powers[2][j]/2-a[j] for j in range(n+1)]
            prod=multiply(left,[g]+[gamma*c for c in v[1:]],n)
            return [sym.expand(prod[j]-sum(c*powers[i][j] for i,c in h.items()))
                    for j in range(n+1)]
        for j in range(2,n+1):
            v[j]=sym.cancel(-value()[j]/(f*g))
        assert all(c==0 for c in value())
        square=multiply(v,v,n)
        y=[g*(v[j]-t[j])+sym.Rational(gamma,2)*(square[j]-int(j==2)) for j in range(n+1)]
        forward=multiply([f,1]+[0]*(n-1),y,n)
        assert all(not sym.denom(sym.cancel(c)).has(w) for c in forward[:n])
        assert sym.expand(forbidden(forward[n])-expected)==0
        print("Independent curved cubic pair",1,gamma,"first failure",first,"class",expected)


def stationary_even_identity():
    # Direct implicit inversion in U at symbolic r, without the derivative formula of I19.
    z,r,A,B,c = sym.symbols("z r A B c")
    def compute(h,n):
        v=[sym.Integer(1)]
        def power(m,index):
            if index==0:
                return sym.Integer(1)
            result=m*v[index]
            if index>=2:
                result+=m*(m-1)*sum(v[i]*v[index-i] for i in range(1,index))/2
            if index>=3:
                result+=m*(m-1)*(m-2)*v[1]**3/6
            return result
        for j in range(1,n+1):
            exp=sum(sum(h.get(i,0)*(-B)**(k-i) for i in range(1,k+1))
                    *power(1+r*k,j-k) for k in range(1,j+1))
            if j>1:
                exp-=A*power(r+1,j-1)/(r+1)
            v.append(sym.factor(sym.cancel(exp/z**2)))
        def lift(j):
            if j==0:
                return sym.Integer(0)
            return v[j]+(B*power(r+1,j-1)/(r+1) if j>1 else 0)
        return sym.expand(sym.cancel(z**2*lift(n)+A*lift(n-1)-h.get(n,0)))
    h={1:z,2:c}
    V3=compute(h,3)
    assert sym.factor(V3.coeff(z,-1)-(3*r+2)*(r+2*c+1)/2)==0
    h[2]=-(r+1)/2
    h[3]=(3*r+2)*B/2
    V4=compute(h,4)
    tests=[-(2*r+1)*(4*r+3)*A/3,
           (2*r+1)*(12*A*B-5*r*r-8*r-3)/12,
           (2*r+1)*(4*r+3)*B/3]
    assert all(sym.factor(V4.coeff(z,i)-target)==0 for i,target in zip((-3,-2,-1),tests))
    print("Independent even family direct implicit inversion: three mixed polynomials at 4r+1")
    print("Quartic components",*[sym.factor(a.subs(r,3)) for a in tests])


def secondary_faces():
    z,w,f,g,u,v,A,B,E,L,V,U = sym.symbols("z w f g u v A B E L V U")
    # Specify actual numerators. Clear all three varying denominators by cross-multiplication.
    # This independent recurrence works for positive and negative powers alike.
    fp = [1, f*w/z**2, A/z**2, 0]
    gp = [1, g*z/w**2, B/w**2, 0]
    np = [1, u/w+v/z, E/(z*w), 0]
    def multiply(arrays, cap):
        out=[sym.Integer(1)]+[sym.Integer(0)]*cap
        for array in arrays:
            out=[sym.expand(sum(out[j]*array[i-j] for j in range(i+1)))
                 for i in range(cap+1)]
        return out
    def quotient(q,a,cap):
        num=multiply([np]*q,cap)
        den=multiply([fp]*a+[gp]*(q-a),cap)
        row=[]
        for i in range(cap+1):
            row.append(sym.expand(num[i]-sum(den[j]*row[i-j] for j in range(1,i+1))))
        return row
    def extract(poly,i,j):
        return sym.expand(poly).coeff(z,i).coeff(w,j)
    moments={(5,1):f**2,(5,4):g**2,(3,1):-A-3*f*u+3*v*v,
             (5,2):-2*A-10*f*u+10*v*v,(3,2):-B-3*g*v+3*u*u,
             (5,3):-2*B-10*g*v+10*u*u,(2,1):2*E+f*g+2*u*v}
    for (q,a),value in moments.items():
        centered=quotient(q,a,2)[2]
        assert sym.expand(extract(centered,-1-q+2*a,-1+q-2*a)-value)==0
    basis=sym.groebner(list(moments.values()),f,g,u,v,A,B,E,order="grevlex")
    # A power of each coordinate belongs to the ideal, proving that its only geometric zero is 0.
    for variable in (f,g,u,v,A,B,E):
        assert any(basis.contains(variable**n) for n in range(1,12))
    print("Independent secondary faces: all seven moments; their radical is the origin")
    q3=quotient(2,1,3)[3]
    k21=-2*A*u+B*f+2*E*v+2*f*g*v-f*u**2
    k12=A*g-2*B*v+2*E*u+2*f*g*u-g*v**2
    assert sym.expand(extract(q3,-2,-1)-k21)==0
    assert sym.expand(extract(q3,-1,-2)-k12)==0
    def deriv(expr):
        return V*sym.diff(expr,z)+U*sym.diff(expr,w)
    inverse=L**2*deriv(q3)/2+deriv(deriv(L**3*z/w)/z**2)/6
    expect=[-L**2*V*k21-L**3*V**2/3,-L**2*(U*k21+V*k12)/2,
            -L**2*U*k12+L**3*U**2/3]
    for (i,j),value in zip([(-3,-1),(-2,-2),(-1,-3)],expect):
        assert sym.expand(extract(inverse,i,j)-value)==0
    print("Independent sextic recurrence: both raw and all three differentiated signed mixed residues")
    k=6
    assert [5*k+5*j-4 for j in range(1,k-1)]==[31,36,41,46]
    assert [q*k+2+2 for q in (5,3,2)]==[34,22,16]
    assert 3*k+2-2==18
    print("Sextic ordinary tests: 31,36,41,46 at primary crossings; 34,22,16 and 18 at moving slope one")


def replays():
    for script in sorted(ORIGINAL.glob("round0*-*.py")):
        if not 13<=int(script.name[5:8])<=20:
            continue
        done=subprocess.run([sys.executable,"-B",str(script)],check=True,capture_output=True,
                            env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"))
        assert not done.stderr
        print("Frozen script",script.name,"stdout bytes/SHA-256",len(done.stdout),digest(done.stdout))
        if script.name.startswith(("round019", "round020")):
            assert (ORIGINAL / (script.name[:8] + "-certificate.txt")).read_bytes() == done.stdout


if __name__ == "__main__":
    inputs()
    curve_rows(91,False,(11250,108,49))
    curve_rows(95,True,(12482,120,51))
    auxiliary_counts()
    curved_cubic_examples()
    stationary_even_identity()
    secondary_faces()
    for a,b,last in [(2,3,6),(2,4,7),(3,3,6)]:
        node_projections(a,b,last)
    replays()
