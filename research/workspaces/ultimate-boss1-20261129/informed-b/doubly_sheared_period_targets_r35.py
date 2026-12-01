"""Check actual doubled periods in both directions, marked projections, integral forms, and two distinct finite tails."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import runpy


def pinned_module(name, digest):
    path = Path(__file__).with_name(name)
    assert sha256(path.read_bytes()).hexdigest() == digest
    return runpy.run_path(str(path))


general = pinned_module("two_period_targets_checks_r33.py",
                        "199845aaec87b3e0d4544443d50d5de38fbb5d5b5ba027052a285cbebab95e8c")
previous = pinned_module("joint_theta_period_checks_r34.py",
                         "44b0d4308ce299be857f2254d8afae2fdadf27d37775e6c94f7cd33e977d85f5")
flags = general["FLAGS"]
contains = general["contained"]
identity = general["identity"]
inverse = general["inverse"]
sends = general["sends"]
projection = general["projection"]
matvec = general["matvec"]
classes = general["equivalence_classes"]
integer_changes = general["integer_changes"]
names = {0:"S",1:"C",2:"A",3:"B",4:"O"}
swap = {0:0,1:1,2:3,3:2,4:4}
sigma = ((1,1),(0,-1))
minus_identity = ((-1,0),(0,-1))


def name(flag):
    return "".join(names[k] for k in flag)


def witnesses(a,b,with_fibre):
    if a.r != b.r or (with_fibre and a.lost != b.lost):
        return []
    keep = with_fibre and not a.lost
    choices = [integer_changes(n) + ([sigma,minus_identity] if n==2 else []) for n in a.r]
    return [(p,q) for p,q in product(*choices)
            if sends(a,b,(p,q),keep) and sends(b,a,(inverse(p),inverse(q)),keep)]


def commutes(a,b,base,derivatives,last):
    for i,(k,l,k0) in enumerate(zip(a.flag,b.flag,base)):
        old=projection(k,k0)
        new=projection(l,k0)
        for col in range(a.r[i]):
            x=tuple(int(t==col) for t in range(a.r[i]))
            if matvec(new,matvec(derivatives[i],x)) != matvec(last[i],matvec(old,x)):
                return False
    return True


def relative_rows(marks,cache,nonpoint):
    out={}
    for base in flags:
        available=[x for x in flags if all(contains(i,j) for i,j in zip(x,base))]
        base_id=tuple(identity(n) for n in marks[base].r)
        def equivalent(x,y,lasts):
            return any(commutes(marks[x],marks[y],base,g,target_g)
                       for g in cache[x,y] for target_g in lasts)
        connected=classes(available,lambda x,y:equivalent(x,y,[base_id]))
        last=[base_id]
        if base in [(0,4),(4,0)]:
            last.append(tuple(sigma if n else () for n in marks[base].r))
        special=classes(available,lambda x,y:equivalent(x,y,last))
        if base in [(0,4),(4,0)]:
            negative=tuple(minus_identity if n else () for n in marks[base].r)
            signed=classes(available,lambda x,y:equivalent(x,y,[base_id,negative]))
            assert signed==connected
        if nonpoint:
            assert len(connected)==len(available)==len(special)
        else:
            both_gone=base==(4,4)
            other=base[0] if base[1]==4 else base[1] if base[0]==4 else None
            discount=8 if both_gone else 2 if other==1 else 0
            assert len(connected)==len(available)-discount
            assert len(connected)-len(special)==int(other==0)
        out[name(base)]={"connected":len(connected), "shear_tail_if_available":len(special)}
    return out


def candidate_fractional_scalars(marks):
    # An old lattice image and its inverse have half-integral entries at worst.
    # Dimension-one pure periods suffice to test every possible rational scalar.
    def pure_period_indices(m,i):
        pts=[w[i] for w in m.translations if not any(x for p in w[1-i] for x in p)]
        return len(pts)
    tested=0
    cases={}
    for a,b in product(marks.values(),repeat=2):
        if a.r!=b.r:
            continue
        for i in range(2):
            if a.r[i]!=1:
                continue
            old,new=pure_period_indices(a,i),pure_period_indices(b,i)
            viable=[str(u) for u in (Fraction(1,2),Fraction(1),Fraction(2)) if u*u==Fraction(old,new)]
            # abs(det_R scalar on an elliptic tangent) = u^2; covolume ratio is old_index/new_index.
            assert viable in ([],["1"])
            cases[str((old,new))]=viable
            tested+=1
    # At full retained rank the pure beta period's binary alpha word must vanish.
    for a in marks.values():
        for i,n in enumerate(a.r):
            if n==2:
                assert not any(any(W[i][1]) for W in a.translations if not any(W[i][0]))
    return {"rank_one_pairs":tested,"positive_scalar_by_pure_index_pairs":cases,
            "full_rank_pure_beta_is_old":True}


def projected():
    marks={f:previous["Periods"](f,sheared_first=True) for f in flags}
    out={}
    for nonpoint in (False,True):
        cache={(a,b):witnesses(marks[a],marks[b],nonpoint) for a,b in product(flags,repeat=2)}
        for (a,b),ws in cache.items():
            predicted=(a==b) or (not nonpoint and tuple(swap[i] for i in a)==b)
            assert bool(ws)==predicted
        parts=classes(flags,lambda x,y: bool(cache[x,y]))
        grid=[[sum(marks[part[0]].r==(i,j) for part in parts) for j in range(3)] for i in range(3)]
        out["nonpoint" if nonpoint else "point"]={
            "absolute_classes":[[name(f) for f in group] for group in parts],"rank_counts":grid,
            "per_base":relative_rows(marks,cache,nonpoint)}
    assert len(out["nonpoint"]["absolute_classes"])==25
    assert len(out["point"]["absolute_classes"])==17
    for pair in [((2,2),(3,3)),((2,3),(3,2)),((2,1),(3,1)),((2,4),(3,4))]:
        x,y=(marks[p] for p in pair)
        assert x.translations.keys()==y.translations.keys() and x.translations!=y.translations
        inter=[w for w,chars in x.translations.items() if chars=={0} and y.translations[w]=={0}]
        assert len(inter)*4==len(x.translations)
    # Source & base involutions act on actual old periods, both with inverse equal to themselves.
    full=marks[0,0]
    assert inverse(sigma)==sigma
    assert sends(full,full,(sigma,sigma),False) and not sends(full,full,(sigma,sigma),True)
    assert not sends(full,full,(sigma,identity(2)),False)
    return {"absolute_and_fixed":out,"regular_total":3*25+17,
            "degree_four_composita_of_aligned_opposite_cyclic_and_elliptic_pairs":4,
            "fractional_derivatives":candidate_fractional_scalars(marks)}


def form_numerator(x,y,e):
    value=0
    for k,(a,b,c) in zip((0,4),(e[:3],e[3:])):
        for i,row in enumerate(((a,b),(b,c))):
            for j,n in enumerate(row):
                value+=n*(x[k+i]*y[k+2+j]-x[k+2+i]*y[k+j])
    return value


def riemann(successor):
    old=[tuple(2*int(i==j) for j in range(8)) for i in range(8)]
    h1=(1,0,0,int(successor),1,0,0,0)
    h2=(0,1,1,0,0,1,1,0)
    invariant=descended=negative=0
    for e in product(range(4),repeat=6):
        good=all(form_numerator(h,w,e)%4==0 for h in (h1,h2) for w in old)
        assert good==all(x%2==0 for x in e)
        if good:
            invariant+=1
            left=e[0]-int(successor)*e[2]
            c=form_numerator(h1,h2,e)
            assert c==left+e[3]
            if c%4==0:
                descended+=1
                negative+=left%4==2
    assert (invariant,descended,negative)==(64,32,16)
    return {"residues":4096,"invariant":invariant,"descended":descended,
            "negative_individual_commutators_among_descents":negative,"index":128}


def twists():
    checked=0
    for f in flags:
        m=previous["Periods"](f,sheared_first=True)
        K=[h for h in range(4) if m.deck[h]==m.deck[0]]
        for d,c,e,n in product((1,2,3,4),range(4),range(2),range(1,25)):
            value=lambda ch,h:(ch&h).bit_count()%2
            order=2 if any(value(c,h) for h in K) else 1
            test=n%d==0 and all(((n//d)*value(c,h)+e*value(1,h))%2==0 for h in K)
            if n%d==0:
                required=(c if (n//d)%2 else 0)^(e&1)
                code_characters={u for u in range(4) if all(not value(u,h) for h in K)}
                assert test==(required in code_characters)
            if not e:
                assert test==(n%(d*order)==0)
            checked+=1
    return {"kernel_power_character_sign_tests":checked,
            "odd_projective_tensor":previous["tensor_and_twist"]()["odd_joint_projective_tensor_character_multiplicities"]}


def exact_dvrs():
    # Squareclasses of 1,s,t on C(s,t) detected by their s,t valuations.
    # An image character of their Kummer Galois group flips a consistent pair of roots.
    out={}
    for c1,c2 in ((0,0),(1,0),(1,1),(1,2)):
        orbit={(int((a&c1).bit_count()%2),int((a&c2).bit_count()%2)) for a in range(4)}
        remaining=set(product(range(2),repeat=2))
        primes=[]
        while remaining:
            x,y=min(remaining)
            coset={(x^u,y^v) for u,v in orbit}
            remaining-=coset
            primes.append(sorted(coset))
        assert len(primes)*len(orbit)==4
        out[str((c1,c2))]={"residue_degree":len(orbit),"extending_prime_count":len(primes),"ramification_index":1}
    return out


def uniform_example():
    def times(a,b):
        return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
    def elementary(i,j,k):
        return tuple(tuple(int(a==b)+(k if a==i and b==j else 0) for b in range(3)) for a in range(3))
    H=Fraction(1,2)
    normalization=((2,0,0),(0,2,0),(0,0,1))
    reverse=((H,0,0),(0,H,0),(0,0,1))
    switch=((1,0,0),(0,0,H),(0,2,0))
    matrices={"fractional_kernel_swap":switch,"trivial_offdiagonal_shear":elementary(1,0,2),
              "faithful_contracted_shear":elementary(1,2,2)}
    out={}
    for label,v in matrices.items():
        z=times(times(normalization,v),reverse)
        assert all(t==int(t) for row in z for t in row)
        assert z[0]==v[0]==(1,0,0)
        b=tuple(row[1:] for row in v[1:])
        congruence=times(tuple(zip(*b)),b)
        out[label]={"old_kernel_block":[[str(x) for x in row] for row in b],
                    "true_integral_derivative":[[int(x) for x in row] for row in z],
                    "moves_kernel_identity_quadratic_form":congruence!=identity(2)}
    assert times(switch,switch)==identity(3)
    assert not out["trivial_offdiagonal_shear"]["moves_kernel_identity_quadratic_form"]
    assert out["faithful_contracted_shear"]["moves_kernel_identity_quadratic_form"]
    assert out["fractional_kernel_swap"]["moves_kernel_identity_quadratic_form"]
    return out


def successor():
    # First period pair becomes (A,KA) with K the swap. Second stays (A,JA).
    K=lambda h: ((h&1)<<1)|(h>>1)
    J=lambda h:h>>1
    def on(P,h):
        w=matvec(P,(h&1,h>>1))
        return w[0]%2+2*(w[1]%2)
    central=lambda op:{P for P in integer_changes(2) if all(on(P,op(h))==op(on(P,h)) for h in range(4))}
    assert len(central(K))==len(central(J))==2 and central(K)&central(J)=={identity(2)}
    # First covector (1,1) and second (0,1) have two different nontrivial kernels.
    table={}
    for a,b in product(range(2),repeat=2):
        first=(a^b,a^b)
        second=(b,0)
        table[first,second]=a
        assert a==(first[0]^second[0])
    assert len(table)==4
    assert {v for (x,_),v in table.items() if x==(0,0)}=={0,1}
    assert {v for (_,y),v in table.items() if y==(0,0)}=={0,1}
    return {"integral_descent":riemann(True),"full_common_residues":len(central(K)&central(J)),
            "direct_product_projected_code":[[list(x),list(y),v] for (x,y),v in table.items()],
            "quadratic_character_on_product":"sum of the two cyclic half-period parities"}


if __name__=="__main__":
    print(json.dumps({"joint_theta":riemann(False),"sections":twists(),
                      "projections":projected(),"all_extending_dvr_examples":exact_dvrs(),
                      "arbitrary_rank_source_test":uniform_example(),"next_original_action":successor()},indent=2))
