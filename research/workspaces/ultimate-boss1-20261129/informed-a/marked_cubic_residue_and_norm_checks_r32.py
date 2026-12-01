"""Exact checks on the marked double, canonical eigenspaces and obstruction relation."""
from fractions import Fraction
import json


def normalize(fibre_class, coefficients, mult):
    residual = []
    for coefficient, multiplicity in zip(coefficients, mult, strict=True):
        whole, leftover = divmod(coefficient, multiplicity)
        fibre_class += whole
        residual.append(leftover)
    return [fibre_class, *residual]


def vertical(a, twist, blow):
    mult = [a, 2*a, 2*a]
    # Full base fibre then the reduced A, B1, B2. The three blowup counts are on D.
    K = normalize(-2,[a-1,2*a-1,2*a-1],mult)
    required = normalize(-3,[a-1,3*a-1,3*a-1],mult)
    norm = [0,4,2*twist,-2*twist]
    old_gap = normalize(norm[0]-required[0],[x-y for x,y in zip(norm[1:],required[1:])],mult)
    after = normalize(0,[norm[1]-blow[0], norm[2]-2*blow[1], norm[3]-2*blow[2]],mult)
    return {'Z_multiplicities':mult,'canonical':K,'required_norm':required,
            'pre_blowup_gap':old_gap,'remaining_norm':after}


def basis(k, a, graph=False):
    # Hyperelliptic equation v²=1-t^(2a) and eta=dt/v. Degree k is implicit.
    return [(power, sheet) for sheet in (0,1) for power in range((a-2)*k-a*sheet+1)
            if (power+k) % a == 0 and power % 2 == graph and (sheet+k) % 2 == 0]


def multiply(p, q, a=3):
    prod = {}
    for (i,b), u in p.items():
        for (j,c), v in q.items():
            for exponent, sign in ((0,1),(2*a,-1)) if b+c==2 else ((0,1),):
                term = (i+j+exponent, (b+c)%2)
                prod[term] = prod.get(term,0)+sign*u*v
    return {k:v for k,v in prod.items() if v}


def power_sum(p, n):
    value={(0,0):1}
    for _ in range(n):
        value=multiply(value,p)
    return value


def linear_rank(vectors):
    echelon = {}
    for orig in vectors:
        row = {k:Fraction(v) for k,v in orig.items() if v}
        while row:
            col=min(row)
            value=row[col]
            if col not in echelon:
                echelon[col]={key:val/value for key,val in row.items()}
                break
            for key,val in echelon[col].items():
                row[key]=row.get(key,0)-value*val
                if not row[key]:
                    del row[key]
    return len(echelon)


def cubic():
    # U=v eta^3, V=t² eta^4, W=(1+t⁶)eta^6. The graph factor xy=t eta².
    U={(0,1):1}; V={(2,0):1}; W={(0,0):1,(6,0):1}
    gen = [U,V,W]
    degree = [3,4,6]
    got = multiply(W,W)
    for p,n,c in ((U,4,1),(V,3,4)):
        for key,value in power_sum(p,n).items(): got[key]=got.get(key,0)-c*value
    assert not any(got.values())
    graded={}
    for k in range(37):
        normal = [multiply(power_sum(U,i), multiply(power_sum(V,j),power_sum(W,l)))
                  for i in range(k//3+1) for j in range(k//4+1) for l in (0,1) if 3*i+4*j+6*l==k]
        ambient = set(basis(k,3))
        assert all(set(v)<=ambient for v in normal)
        assert linear_rank(normal)==len(ambient)==len(normal)
        graph = {(i+1,s) for i,s in basis(k-2,3)} if k>=2 else set()
        assert graph==set(basis(k,3,True))
        graded[k]=[len(normal),len(graph)]
    derivatives=[(-4,power_sum(U,3)),(-12,power_sum(V,2)),(2,W)]
    diagnostics={}
    for graph in (False,True):
        columns=[]
        for d,(scalar,partial) in zip(degree,derivatives,strict=True):
            for term in basis(d-1,3,graph):
                col=multiply(partial,{term:scalar})
                assert set(col)<=set(basis(11,3,graph))
                columns.append(col)
        assert len(columns)==linear_rank(columns)
        diagnostics['conductor' if graph else 'elliptic']={'unknowns':len(columns),'rank':linear_rank(columns),
                                                         'relation_columns':[{f't^{i}v^{s}':z for (i,s),z in col.items()} for col in columns]}
    return {'signed_and_conductor_dimensions_to_36':list(graded.values()),'degree_12_derivative_matrices':diagnostics}


def quintic_relations():
    # Four differentials on v²=1−t¹⁰. Read both relation Jacobians in the actual t,v basis.
    a = 5
    U, V, A, B = ({(2,1):1},{(6,0):1},{(0,1):1},{(10,1):1})
    def add(*terms):
        ans={}
        for c,term in terms:
            for key,z in term.items():
                ans[key]=ans.get(key,0)+c*z
        return {key:z for key,z in ans.items() if z}
    mul=lambda p,q:multiply(p,q,a)
    U2=mul(U,U)
    assert mul(U2,U)==mul(V,add((1,A),(-1,B)))
    assert mul(A,B)==mul(U2,V)
    derivatives=[(add((3,U2)),add((-2,mul(U,V)))),(add((-1,A),(1,B)),add((-1,U2))),
                 (add((-1,V)),B),(V,A)]
    out={}
    for graph in (False,True):
        columns=[]
        for d,partials in zip((3,4,5,5),derivatives,strict=True):
            for term in basis(d-1,5,graph):
                col={}
                for index,partial in enumerate(partials):
                    for (i,b),z in mul(partial,{term:1}).items():
                        col[index,i,b]=z
                columns.append(col)
        assert len(columns)==linear_rank(columns)
        out['conductor' if graph else 'elliptic']={'unknowns':len(columns),'rank':linear_rank(columns)}
    # Transport to base k-differentials: floor allowances agree, while ranks are checked directly.
    for m in range(5,32,2):
        for k in range(1,6):
            for graph in (False,True):
                assert len(basis(k,m,graph))==len(basis(k,5,graph))
    return out


def main():
    spectral=vertical(3,0,[0,0,0]); fixed=vertical(3,1,[2,0,1]); fifth=vertical(5,2,[0,0,1])
    assert spectral['pre_blowup_gap']==[-1,2,4,4]
    assert fixed['pre_blowup_gap']==[0,2,0,2] and fixed['required_norm']==fixed['remaining_norm']
    assert fifth['pre_blowup_gap']==[0,0,0,2] and fifth['required_norm']==fifth['remaining_norm']
    denominators={m:{'plus':Fraction(m-1,2*m).denominator,'minus':Fraction(2*m-1,2*m).denominator}
                  for m in range(1,17)}
    assert all(d['plus']==(2*m if m%2==0 else m) and d['minus']==2*m for m,d in denominators.items())
    return {'marks_three_spectral':spectral,'marks_three_corrected':fixed,'marks_five_corrected':fifth,
            'whole_fibre_Cartier_denominators':denominators,'cubic':cubic(),
            'order_five_degree_9_and_10_derivative_ranks':quintic_relations(),
            'mixed_three_six_required_norm':normalize(-3,[2,17,17],[3,12,12]),
            'order_five_signed_sections_degrees_zero_through_six':[basis(k,5) for k in range(7)]}


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
