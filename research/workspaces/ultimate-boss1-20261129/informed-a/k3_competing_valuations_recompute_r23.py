"""Third transverse V5 test in the 28 ambient generators; exact arithmetic.

The two common coefficient helpers come from the reviewer's independent
round022 reproduction. The third-jet relation, repair test, and plane Hasse
interpolation below do not import the source author's computations.
"""
from itertools import combinations_with_replacement, product
from math import comb

from sympy import SparseMatrix

from k3_second_tangent_recompute_r23 import R, y, v, u, t, d, coefficient, shifted_matrix_rank


def model():
    z = t**3*d*v
    w = -t-t**3*v+3*t**6*d*v**2+t**4*u
    x4 = 4*y*w-3*z**2
    x5 = 3*y*x4-2*z*w
    x6 = 9*z*x4-8*w**2
    x = [R.one,y,z,w,x4,x5,x6]
    s = z+w+x4
    assert s+t*d == t**4*d*u
    q = (s+t*d)**2 + t*x6*z+t**2*z**2+t**3*(8*z+x6*z)+t**2*x6*(x6-8*t*w)
    assert all(key[3]>=8 for key in q)
    by_order = [coefficient(q,3,8+j) for j in range(4)]
    lead = coefficient(by_order[0],2,2)
    assert lead == d**2
    residual = by_order[0] - lead*u**2
    assert coefficient(residual,1,0) == 0
    assert coefficient(residual,1,1) == 1152*y**2+256*y+56
    # Invert the scalar coefficient of u² modulo t^4 using a common denominator.
    denominator = lead**4
    scaled = []
    for depth, term in enumerate(by_order):
        rhs = -denominator*(term - coefficient(term,2,2)*u**2)
        for j in range(1,depth+1):
            rhs -= coefficient(by_order[j],2,2)*scaled[depth-j]
        reduced = rhs.exquo(lead)
        assert all(key[2] <= 1 for key in reduced)
        scaled.append(reduced)
    return x, denominator, scaled


def jets(values, denominator, reduced, depth):
    out = []
    for f in values:
        total = R.zero
        for (a,b,c,j), n in f.items():
            if j>=depth:
                continue
            scalar = n*y**a*v**b*t**j
            if c<2:
                total += scalar*u**c*denominator
            else:
                assert c==2 and j>=8
                for offset in range(depth-j):
                    total += scalar*t**offset*reduced[offset]
        out.append({key:n for key,n in total.items() if key[3]<depth})
    return out


def repair(x):
    pairs = list(combinations_with_replacement(range(7),2))
    columns = [(j,r,s) for j in (1,2,3) for r,s in pairs]
    rows, coeffs = {}, {}
    for col,(j,r,s) in enumerate(columns):
        for key,n in (t**j*x[r]*x[s]).items():
            if key[3]<8:
                i=rows.setdefault(key,len(rows))
                coeffs[i,col]=int(n)
    m=SparseMatrix(len(rows),len(columns),coeffs)
    initial=m.to_DM().rank()
    # Adjoin actual three first differentials and value at e5, at each t power.
    extra=[(j,pair) for j in (1,2,3) for pair in ((1,5),(4,5),(5,5),(5,6))]
    entries={(i,columns.index((j,*pair))):1 for i,(j,pair) in enumerate(extra)}
    augmented=m.col_join(SparseMatrix(len(extra),len(columns),entries)).to_DM().rank()
    assert initial==augmented==54
    assert len(columns)-15-initial==15
    return initial,augmented


def plane_dims(degree,k,mark):
    mon=[(i,j) for i in range(degree+1) for j in range(degree-i+1)]
    frame=[(0,0),(1,0),(0,1),(1,1)]
    out=[]
    for mult in range(degree+2):
        rows=[]
        for (x,z),required in zip(frame+[mark],[k]*4+[mult]):
            for a in range(required):
                for b in range(required-a):
                    rows.append([comb(i,a)*comb(j,b)*x**(i-a)*z**(j-b)
                                 if i>=a and j>=b else 0 for i,j in mon])
        out.append(len(mon)-SparseMatrix(rows).to_DM().rank())
    return out


def run():
    x,den,red=model()
    for values,rank,depth,expected in ((x,7,6,15),
            ([v1*v2 for v1,v2 in combinations_with_replacement(x,2)],22,12,98)):
        blocks=jets(values,den,red,depth)
        ranks=[shifted_matrix_rank(blocks,i) for i in range(1,depth+1)]
        dims=[rank-b+a for a,b in zip([0]+ranks[:-1],ranks)]
        assert sum(dims)==expected
        print(len(values),ranks,dims,expected)
    print("84-parameter repair, rank before/after 12 point-jet equations:",repair(x))
    for point,required in (((3,2),171),((3,0),194)):
        both=[plane_dims(3*k,k,point) for k in (1,2)]
        sums=[]
        for row in both:
            graded=[a-b for a,b in zip(row,row[1:])]
            sums.append(sum(3*j*n-comb(n,2) for j,n in enumerate(graded)))
        assert 36+sum(sums)==required
        print(f"point {point}",both,sums,required)
    for discrepancy,threshold,steps,cap in ((5,9,3,6),(6,11,3,8),(7,13,4,10)):
        flags=[m for m in product(range(1,5),repeat=steps)
               if list(m)==sorted(m,reverse=True) and sum(m)==threshold and sum(m[:-1])<=cap]
        assert len(flags)==1
        print(f"discrepancy {discrepancy}, surviving numerical flag:",flags[0])


if __name__=="__main__":
    run()
