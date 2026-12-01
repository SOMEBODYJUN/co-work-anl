"""Exact generator checks of the joint Riemann form, loss of kernel characters, and projected target lattices."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy

# Reuse the preceding proof's small general matrix, flag, and lattice-containment routines.
previous=Path(__file__).with_name("two_period_targets_checks_r33.py")
assert sha256(previous.read_bytes()).hexdigest()=="199845aaec87b3e0d4544443d50d5de38fbb5d5b5ba027052a285cbebab95e8c"
lib=runpy.run_path(str(previous))
FLAGS=lib["FLAGS"]; dim=lib["dimension"]; contained=lib["contained"]; identity=lib["identity"]
binary=lib["binary_quotient"]; inverse=lib["inverse"]; sends=lib["sends"]; changes=lib["integer_changes"]
over_base=lib["factors_through"]; classes=lib["equivalence_classes"]; standard_change=lib["standard_change"]
add=lambda x,y: tuple(a^b for a,b in zip(x,y,strict=True))
times=lambda t,x: tuple(t*a for a in x)


class Periods:
    """Each period point has the doubled alpha/beta coefficient vectors in each isogeny block."""
    contains=lib["Mark"].contains

    def __init__(self, flag, sheared_first=False):
        self.flag=flag
        k,l=flag
        self.r=(2-dim(k),2-dim(l))
        self.v=binary(k,1)
        first_u,first_v=self.v,binary(k,2)
        second_u,second_v=binary(l,1),binary(l,2)
        self.translations={}
        self.generators=[]
        self.deck={}
        for a,b in product(range(2),repeat=2):
            aa=add(times(a,first_u),times(b,first_v)) if sheared_first else times(a,first_u)
            first=(aa,times(b,first_u))
            second=(add(times(a,second_u),times(b,second_v)),times(b,second_u))
            period=(first,second)
            self.deck[a+2*b]=period
            self.translations.setdefault(period,set()).add(a)
            if a+b==1:
                self.generators.append((period,a))
        self.lost=any(len(v)>1 for v in self.translations.values())
        for i,rank in enumerate(self.r):
            for j,t in product(range(2),range(rank)):
                old=tuple(tuple(tuple(2*int((b,s,q)==(i,j,t)) for q in range(n)) for s in range(2))
                          for b,n in enumerate(self.r))
                self.generators.append((old,0))


def witnesses(a,b,nonpoint):
    if a.r!=b.r or (nonpoint and a.lost!=b.lost):
        return []
    char=nonpoint and not a.lost
    first=changes(a.r[0])
    if a.r[1]==0:
        first=[standard_change(a,b,p) for p in first]
    return [(p,q) for p,q in product(first,changes(a.r[1]))
            if sends(a,b,(p,q),char) and sends(b,a,(inverse(p),inverse(q)),char)]


def projected():
    marks={f:Periods(f) for f in FLAGS}
    result={}
    relative={}
    expected_absolute={"point":[[1,2,1],[1,5,2],[1,3,1]],"fibre":[[1,3,1],[2,6,2],[1,3,1]]}
    for nonpoint in [False,True]:
        name="fibre" if nonpoint else "point"
        candidates={(a,b):witnesses(marks[a],marks[b],nonpoint) for a,b in product(FLAGS,repeat=2)}
        parts=classes(FLAGS,lambda x,y: bool(candidates[x,y]))
        grid=[[sum(marks[g[0]].r==(i,j) for g in parts) for j in range(3)] for i in range(3)]
        assert grid==expected_absolute[name]
        result[name]={"rank_table":grid,"count":len(parts),"classes":parts}
        for f in FLAGS:
            avail=[x for x in FLAGS if all(contained(k,l) for k,l in zip(x,f))]
            local=classes(avail,lambda a,b:any(over_base(marks[a],marks[b],f,s) for s in candidates[a,b]))
            assert local==classes(avail,lambda a,b:bool(candidates[a,b]))
            relative.setdefault(str(f),{})[name]=len(local)
    assert 3*len(result["fibre"]["classes"])+len(result["point"]["classes"])==77
    # Explicit second-block rank-one fields: kernels 2 and 3 give full periods with distinct characters.
    B,C=marks[4,2],marks[4,3]
    assert B.translations.keys()==C.translations.keys() and B.translations!=C.translations
    assert witnesses(B,C,False) and not witnesses(B,C,True)
    # The new integral order-two target automorphism preserves the sheared periods and changes the double field.
    A=marks[4,0]
    invol=((1,1),(0,-1))
    assert inverse(invol)==invol and sends(A,A,((),invol),False) and not sends(A,A,((),invol),True)
    # A different original abelian quotient has a fractional involution whose derivative has no source lift.
    first=marks[0,4]
    swap=((0,Fraction(1,2)),(2,0))
    assert inverse(swap)==swap and sends(first,first,(swap,()),False) and not sends(first,first,(swap,()),True)
    # In the successor with an extra first shear, two different mixed rank-one flags have the same lattice.
    b,c=Periods((2,2),True),Periods((3,3),True)
    assert b.translations.keys()==c.translations.keys() and b.translations!=c.translations
    assert not b.lost and not c.lost
    return {"absolute":result,"connected_fixed_base_counts":relative,"regular_total":77,
            "distinct_quadratic_fields_on_same_second_elliptic_quotient":True,
            "second_only_integral_involution_changes_character":True,"first_only_fractional_involution_changes_character":True,
            "successor_two_sheared_blocks_same_point_distinct_character":True}


def riemann():
    # Evaluate on actual generators of the quotient lattice. Each listed vector is twice a period coefficient.
    old=[tuple(2*int(j==k) for j in range(8)) for k in range(8)]
    h1=(1,0,0,0,1,0,0,0)
    h2=(0,0,1,0,0,1,1,0)
    def form(x,y,entries):
        val=0
        for offset,(a,b,c) in zip((0,4),(entries[:3],entries[3:])):
            for i,row in enumerate(((a,b),(b,c))):
                for j,n in enumerate(row):
                    val+=n*(x[offset+i]*y[offset+2+j]-x[offset+2+i]*y[offset+j])
        return val
    invariant=descended=cancelled=0
    for e in product(range(4),repeat=6):
        a,b,c,d,g,h=e
        inv=not any(x%2 for x in (a,b,d,g,h))
        assert inv==all(form(v,w,e)%4==0 for v,w in product((h1,h2),old))
        if inv:
            invariant+=1
            integrality=form(h1,h2,e)%4==0
            assert integrality==((a+d)%4==0)
            descended+=integrality
            cancelled+=integrality and a%4==2
    assert (invariant,descended,cancelled)==(128,64,32)
    return {"matrix_residues_mod_4":4096,"invariant_lines":invariant,"jointly_integral":descended,
            "both_individual_commutators_negative":cancelled,"integral_sublattice_index":64}


def tensor_and_twist():
    # A standard projective two-dimensional module: generator X exchanges the basis, Z records its parity.
    # On the tensor of the two modules both total generators commute. Their restrictions to each Z-eigenpair
    # have eigenspaces of each X-sign spanned by one sum/difference.
    states=list(product(range(2),repeat=2))
    tensor={}
    for xsign,zsign in product(range(2),repeat=2):
        vectors=[]
        for p in states:
            mate=tuple(1-u for u in p)
            if p<mate and sum(p)%2==zsign:
                vec={p:1,mate:(-1)**xsign}
                assert all(vec[tuple(1-u for u in q)]==(-1)**xsign*v for q,v in vec.items())
                vectors.append(vec)
        assert len(vectors)==1
        tensor[str((xsign,zsign))]=len(vectors)
    checked=0
    for flag in FLAGS:
        mark=Periods(flag)
        zero=mark.deck[0]
        ker=[x for x in range(4) if mark.deck[x]==zero]
        for d,kappa,e,m in product((1,2,3,4),range(4),range(2),range(1,25)):
            ev=lambda k,x:(k&x).bit_count()%2
            ord_kappa=2 if any(ev(kappa,x) for x in ker) else 1
            ok=m%d==0 and all(((m//d)*ev(kappa,x)+e*(x&1))%2==0 for x in ker)
            if not e:
                assert ok==(m%(d*ord_kappa)==0)
            checked+=1
    return {"odd_joint_projective_tensor_character_multiplicities":tensor,"kernel_twist_tests":checked}


if __name__=="__main__":
    print(json.dumps({"joint_descent":riemann(),"graded_twists":tensor_and_twist(),"targets":projected()},indent=2))
