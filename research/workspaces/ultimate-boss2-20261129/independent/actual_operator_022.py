"""Exact marked numerical pushforward and pullback on the R016 diagonal threefold."""
from contextlib import redirect_stdout
from functools import cache
from io import StringIO
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from hashlib import sha256

import numpy as np
import sympy as sp


def plus(*vectors):
    return tuple(map(sum, zip(*vectors)))


def times(k, p):
    return tuple(k*v for v in p)


def minus(p, q):
    return plus(p, times(-1, q))


ZERO = (0,)*8
basis = [tuple(int(i == j) for i in range(8)) for j in range(8)]
a = basis[0]
e = [*basis[1:5], ZERO, *basis[5:]]
e.append(minus(times(3, a), plus(*e)))
triples = [tuple(range(3*j, 3*j+3)) for j in range(3)]
h = [minus(times(2, a), plus(*(e[i] for i in group))) for group in triples]
m, b, T = e[3], minus(a, e[5]), minus(a, e[3])
delta = minus(a, h[2])
source_names = []
target_names = []

# Orthogonalize any lift K by K-(K.F)O-((K.O)+(K.F))F, with O=E4.
degrees = np.array([3, 1, 1, 1, 1, 1, 1, 1], dtype=int)
height_form = np.outer(degrees, degrees) - np.diag([1,-1,-1,-1,-1,-1,-1,-1])
assert sp.Matrix(height_form).det() == 1


@cache
def halfnorm(p):
    v = np.array(p, dtype=int)
    n = int(v @ height_form @ v)
    assert n % 2 == 0
    return n//2


def roots():
    ids = [i for i in range(9) if i != 4]
    positive = [minus(e[i], e[j]) for i, j in combinations(ids, 2)]
    for d, size in ((1, 3), (2, 6)):
        positive.extend(minus(times(d, a), plus(*(e[i] for i in sub))) for sub in combinations(ids, size))
    positive.extend(minus(e[4], e[i]) for i in ids)  # 3A-sum_{j!=4} E_j-E_i
    all_roots = sorted({times(sign, p) for p in positive for sign in (-1, 1)})
    assert len(all_roots) == 240 and all(halfnorm(p) == 1 for p in all_roots)
    return all_roots


def levels():
    old = []
    for j, group in enumerate(triples):
        entries = [(f"E{i}", e[i]) for i in range(9) if i not in group]
        entries += [(f"J{i}", plus(h[j], times(-1,a), e[i])) for i in group]
        source_names.extend(f"{j+1}{name}" for name, _ in entries)
        old.append([p if j != 2 else minus(a, p) for _, p in entries])
    A = [b, *e[6:], *(plus(p, delta) for p in e[:3]), T, minus(T, e[5])]
    B = [minus(T, p) for p in e]
    A, B = [[minus(p, b) for p in row] for row in (A, B)]
    Y2 = plus(a, h[2], times(-1,h[1]), times(-3,m))  # three times the rows' centroid difference
    W = [ZERO] + [r for r in roots() if halfnorm(minus(times(3,r),Y2)) == 4]
    new = [A, W, B]
    target_names.extend(["A0", "A6", "A7", "A8", "AP0", "AP1", "AP2", "AZ4", "AZ5"]+
                        [f"W{i}" for i in range(9)] + [f"B{i}" for i in range(9)])
    for family in (old, new):
        for block in family:
            assert len(block) == 9 and all(halfnorm(minus(p,q)) == 1 for p,q in combinations(block,2))
        assert plus(*family[0], *family[1]) == plus(*family[2])
    return old, new


def missing(i, p, j, q):
    entries = {i:p, j:q}
    if 2 not in entries:
        return 2, plus(p,q)
    k = 3-i-j
    return k, minus(entries[2],entries[1-k])


def plane_degree(block, t):
    n = sum(halfnorm(minus(t,p)) for p in block) - 8
    assert n % 3 == 0
    return n//3


def pairing(family):
    B = np.zeros((27,27), dtype=int)
    np.fill_diagonal(B, -12)
    for i,j in combinations(range(27),2):
        if i//9 == j//9:
            continue
        k, point = missing(i//9, family[i//9][i%9],j//9,family[j//9][j%9])
        B[i,j] = B[j,i] = 3*max(0,plane_degree(family[k],point)-1)
    return B


def matchings(left, right, fixed):
    partial = dict(fixed)
    vertices = range(27)
    def visit():
        if len(partial) == 27:
            yield dict(partial)
            return
        available = set(vertices)-set(partial.values())
        def candidates(i):
            return [j for j in sorted(available) if all(left[i,k] == right[j,v] for k,v in partial.items())]
        choices = [(len(js),i,js) for i in vertices if i not in partial for js in (candidates(i),)]
        _,i,js = min(choices)
        for j in js:
            partial[i]=j
            yield from visit()
            del partial[i]
    assert all(left[i,j] == right[k,l] for i,k in partial.items() for j,l in partial.items())
    yield from visit()


VECTORS = ((1,0),(0,1),(1,1))
F = sp.eye(20)[:,19]


def review_021():
    here=Path(__file__).resolve().parent
    hashes={
        "marked_divisors_021.md":"8728e2893bc09709fe3f36c48246cce59c64c02e0e17622420941f076e3a114a",
        "marked_divisors_021.py":"e88b6ab4364d505283a004806acdba04bb65d18462768ef3773f5ab7d8c81298",
        "marked_divisors_021.out":"a29ab7621aeab3ea491dabdf1cd5a4aac7e571c7d7c32bf64f4f704e0708fe24",
        "round021.md":"3ba109ba49c30559d37eeff3971d900d5d500ea41b01d59a026402aec00e40a8",
        "pencil_tree_check_021.md":"14cb7bb7408452c278901555c51eea073518bc4f7b96dc9648a162777ad871ed",
    }
    for name,digest in hashes.items():
        assert sha256((here/name).read_bytes()).hexdigest()==digest
    import marked_divisors_021 as previous
    writer=StringIO()
    with redirect_stdout(writer):
        previous.quadric_map()
        previous.quadric_sections()
        previous.sections_and_residues()
    assert writer.getvalue().encode()==(here/"marked_divisors_021.out").read_bytes()
    # Independent homogeneous evaluation at nine product-grid points, enough for bidegree (2,2).
    forms,gamma=previous.old_data()
    u,v=previous.u,previous.v
    matrices=((-776860,340062,45255,783009),(35739,-19494,-930,58280))
    k=3761664304254791641875
    dprod=1
    for aa,bb,cc,dd in matrices:
        dprod*=aa*dd-bb*cc
    assert sp.Rational(-dprod,k)==sp.Rational(520,1519)
    for r in (-2,1,3):
        for s in (-3,0,2):
            transformed=[]
            for z,(aa,bb,cc,dd) in zip((s,r),matrices):
                transformed.append((aa*z+bb,cc*z+dd))
            (ui,uj),(vi,vj)=transformed
            before=[f.subs({u:r,v:s}) for f in forms[0]]
            after=[(uj*vj)**2*f.subs({u:sp.Rational(ui,uj),v:sp.Rational(vi,vj)}) for f in forms[1]]
            g11,g12,g21,g22=gamma
            assert after==[k*(g22*before[0]-g12*before[1]),k*(-g21*before[0]+g11*before[1])]
    print("I021 exact bytes and replay, homogeneous generators and signed differential verified.")


def prime(row, t):
    p,q=VECTORS[row]
    return sp.Matrix([p*p,p*q,q*q,*times(p,t),*times(q,t),halfnorm(t)-1])


def prime_matrix(blocks):
    return sp.Matrix.hstack(*(prime(i,t) for i,block in enumerate(blocks) for t in block))


def operators():
    x,y=levels()
    bx,by=pairing(x),pairing(y)
    fixed = {"1E3":"W0", "3E3":"A0","2J3":"B3"}
    fixed.update({f"2E{i}":f"AP{i}" for i in (0,1,2)})
    fixed.update({f"3J{i}":f"B{i}" for i in (6,7,8)})
    indices = {source_names.index(n):target_names.index(v) for n,v in fixed.items()}
    solutions = list(matchings(bx,by,indices))
    assert len(solutions)==2
    # The actual residual line through index 3 meets 2J4,3E5.
    survivors = [sol for sol in solutions if sol[source_names.index("3E5")] == target_names.index("AZ4")]
    assert len(survivors)==1
    labels=survivors[0]
    S=prime_matrix(x)
    raw=prime_matrix(y)
    Q=raw[:,[labels[i] for i in range(27)]]
    Lx=S*sp.ones(27,1)/3
    Ly=Q*sp.ones(27,1)/3
    Hx,Hy=4*Lx-F,4*Ly-F
    Y1=plus(h[1],delta,times(-3,b))
    Y2=plus(a,h[2],times(-1,h[1]),times(-3,m))
    assert plus(*y[0])==times(3,Y1) and plus(*y[1])==times(3,Y2)
    assert tuple(n%3 for n in plus(Y1,Y2))==tuple(n%3 for n in times(2,a))
    span_x={tuple(n%3 for n in plus(times(i,h[0]),times(j,h[1]))) for i in range(3) for j in range(3)}
    assert len(span_x)==9 and tuple(n%3 for n in times(2,a)) not in span_x
    # Actual pushforward maps x-side source labels to y-side rows.
    targets = [target_names.index(n) for n in (target_names[:9]+target_names[18:]+["W0"])]
    ids = [next(i for i,j in labels.items() if j==k) for k in targets]
    from_basis = S[:,ids].row_join(Hx)
    to_basis = Q[:,ids].row_join(F)
    V=to_basis*from_basis.inv()
    U=from_basis*to_basis.inv()
    assert V*S==Q and V*Lx==Ly and V*F==Hy and V*Hx==F
    assert U*V==sp.eye(20)==V*U and U*F==Hx and U*Hy==F
    assert all(z.is_Integer for z in U) and all(z.is_Integer for z in V)
    print("Geometric anchors",len(indices),"pairing-compatible permutations",len(solutions),"after ruling",len(survivors))
    for j in range(3):
        print("Source row",j+1,[(source_names[i],target_names[labels[i]]) for i in range(9*j,9*j+9)])
    print("Vertical row W (R021 integral height basis):")
    for i,t in enumerate(y[1]):
        print(i,t)
    print("Source and target basis determinants",from_basis.det(), to_basis.det())
    print("det(U)",U.det(),"characteristic polynomial",sp.factor(U.charpoly().as_expr()))
    return x,y,S,Q,labels,ids,Lx,Ly,U,V


def section_centers(family):
    first, second = set(), set()
    for i,j in combinations(range(3),2):
        for p in family[i]:
            for q in family[j]:
                k,t=missing(i,p,j,q)
                degree=plane_degree(family[k],t)
                if degree<=1:
                    slots={i:p,j:q,k:t}
                    (second if degree else first).add((slots[0],slots[1]))
    assert (len(first),len(second))==(18,81) and not first & second
    return sorted(first),sorted(second)


def section_degrees(family, centers):
    rows=[]
    for p,q in centers:
        triple=(p,q,plus(p,q))
        row=[halfnorm(minus(triple[j],t))-1 for j,group in enumerate(family) for t in group]
        rows.append(row+[1])
    return np.array(rows,dtype=int)


def old_cubic(family):
    n=28
    result=np.zeros((n,n,n),dtype=int)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                inds=(i,j,k)
                if 27 in inds:
                    others=[x for x in inds if x!=27]
                    val=int(len(others)==2 and others[0]//9!=others[1]//9)
                else:
                    colors=sorted(set(q//9 for q in inds))
                    if len(colors)==1:
                        val=0
                    elif len(colors)==2:
                        val=-int(len(set(inds))==2)
                    else:
                        t=[family[r//9][r%9] for r in sorted(inds)]
                        val=halfnorm(minus(plus(t[0],t[1]),t[2]))-1
                result[i,j,k]=val
    return result


def cube_sum(rows):
    return np.einsum("ri,rj,rk->ijk",rows,rows,rows)


def audit_flops(x,y,S,Q,labels,ids,U,V):
    # Test 19 matched primes and 3F, on a full-rank rational basis.
    X=np.zeros((28,20),dtype=int)
    Y=np.zeros_like(X)
    for j,i in enumerate(ids):
        X[i,j]=Y[labels[i],j]=1
    X[27,19]=3
    Y[:27,19],Y[27,19]=4,-3  # 3H_y=4P_y-3F
    Sx=S.row_join(F)*sp.Matrix(X)
    Sy=prime_matrix(y).row_join(F)*sp.Matrix(Y)
    assert Sx.rank()==20 and V*Sx==Sy and U*Sy==Sx
    old=[old_cubic(family) for family in (x,y)]
    cubes=[np.einsum("abc,ai,bj,ck->ijk",C,Z,Z,Z,optimize=True) for C,Z in zip(old,(X,Y))]
    x_first, x_second=section_centers(x)
    y_first, _=section_centers(y)
    first=section_degrees(x,x_first)@X
    second=section_degrees(x,x_second)@X
    reverse=section_degrees(y,y_first)@Y
    # Each of the nine units of the off-mark Hilbert length has degree 3*ell_x.
    off=np.zeros((9,20),dtype=int)
    off[:,19]=9
    assert np.array_equal(cubes[1]-cubes[0],-cube_sum(first)-cube_sum(second)-cube_sum(off)+cube_sum(reverse))
    c2=12*(sp.eye(20)[0,:]-sp.eye(20)[1,:]+sp.eye(20)[2,:])
    assert c2*(Sy-Sx)==2*sp.Matrix([first.sum(axis=0)+second.sum(axis=0)+off.sum(axis=0)-reverse.sum(axis=0)])
    print("Cubic coefficients",len(list(combinations_with_replacement(range(20),3))),
          "and c2 degrees",Sx.rank(),"agree after 18 + 81 + 9 weighted off-mark and 18 reverse ordinary terms.")


def cyclic_reduction(U,V,Lx):
    I=sp.eye(20)
    trace=I[0,:]+I[2,:]
    # This representative has integral numerator and small support.
    beta=sp.Matrix([[1,-4,-5,6,7,7,7,0,0,0,0,9,4,4,4,0,0,0,0,0]])/6
    assert beta*(U-I)==trace and beta*(I-V)==trace*V
    Hx=4*Lx-F
    assert beta*F==beta*Hx==sp.zeros(1,1)
    root=minus(e[0],e[1])
    dx=sp.Matrix([0,0,0,*times(-24,root),*times(-12,root),0])
    assert beta*dx==trace*dx==sp.zeros(1,1)
    # The omitted last-coordinate terms in T_(n root,0) H_x pair to zero with both covectors.
    assert (trace*Hx)[0]==48 and halfnorm(root)==1
    print("6 beta",list(6*beta))
    print("6 beta(U-I)=6 trace, beta(F)=beta(UF)=0, root translation preserves beta(UF) and trace(UF)=48.")
    for D,tag in ((F,"F"),(Lx+F,"Lx+F"),(Hx+sp.sqrt(2)*V*F,"Hx+sqrt(2)Hy")):
        for start in (-5,0,6):
            current=U**start*D
            steps=0
            while True:
                lo=sp.expand((beta*current)[0])
                hi=sp.expand(lo+(trace*current)[0])
                if lo<=0<hi:
                    break
                current=(V if lo>0 else U)*current
                steps+=-1 if lo>0 else 1
            print(tag,"start",start,"shift",steps,"normalized exponent",start+steps,
                  "beta",str(sp.expand((beta*current)[0])),"trace",sp.expand((trace*current)[0]))


def run():
    from residual_lines_022 import ruling_test
    review_021()
    ruling_test()
    x,y,S,Q,labels,ids,Lx,Ly,U,V=operators()
    audit_flops(x,y,S,Q,labels,ids,U,V)
    cyclic_reduction(U,V,Lx)
    for title,matrix in (("U = pullback, y to x",U),("V = U^-1 = pushforward, x to y",V)):
        print(title)
        for row in matrix.tolist():
            print(" ".join(map(str,row)))


if __name__ == "__main__":
    run()
