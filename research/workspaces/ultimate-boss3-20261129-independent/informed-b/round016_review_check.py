"""Independent certificates for the two frozen banana manuscripts.

Run with Python 3, NumPy and SymPy. The only author data used in the arithmetic
are the definitions of the marked geometric configuration and the named minor.
The new jet example is over F_103. The translations are reconstructed from
mixed cubics on very general base-curve slices after both flops.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
from random import Random
import json

import numpy as np
import sympy as sp


LINE = Path(__file__).resolve().parent
REPO = LINE.parents[3]


def hash_bytes(data):
    return sha256(data).hexdigest()


def canonical(data):
    return hash_bytes(json.dumps(data, ensure_ascii=False, sort_keys=True,
                                 separators=(",", ":")).encode())


def receipt(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hash_bytes(data)}


def frozen_inputs():
    expected = {
        14: ("93debddad650c19a9ec08f77918d7dbd9d891f9e6ecf25a44533a8008428cddb",
             "089378572198b5ddd320cb5e5ef38c2a3f6f28b9b528d32c88bdb5aa3d21e364",
             "500eee0d45ec9c0bc94f8761632e393d0600d79c8829da56e1220070484ae884",
             "733fad7f53b8bdb9031a40f7186c2f1a3ccaf69d04dc73dc4b06e84b448aa0f5"),
        15: ("a02ea17cc4fa1451b3b1a5a921d031c1b6d71ca02db395fccb5f6d0d9b6c04dd",
             "70f15fcd0161abd5e857d4414597110dafdb2c7eec8598a9c2d591bbbc1bae00",
             "1004cd5dd79281d0d81b4a1cd3a1261f549b81a30b1058bd92305c6af8e48791",
             "32c01ed68bbfb72cf945cd9f4a0c5fb2e4d47122496dab854af6b6fa029b01b9")}
    studio = REPO / "research/runs" / LINE.parent.name / "studio"
    journal = (LINE / "journal.md").read_bytes()
    prefixes = {48452: "f70521b22457fcc26777c209faec4c48472e300dcc9d38aad24ea4ab9ca14a7a",
                51559: "3569bb1674565e1ad0b0fe67202d53dfc0cad3301df27c5cd4884f06a69d3192",
                54845: "41d2f0cba722c85cee660e2f10b128274d0fe680d3edd0bb8b7ed50a1df15f55"}
    for size, digest in prefixes.items():
        assert hash_bytes(journal[:size]) == digest
    result = {}
    for number, (ar, ah, fr, fh) in expected.items():
        prefix = f"round{number:03}"
        art_path, = studio.glob("artifacts/*/" + ar + ".json")
        freeze_path, = studio.glob("freezes/*/" + fr + ".json")
        art, freeze = (json.loads(p.read_bytes()) for p in (art_path, freeze_path))
        assert (hash_bytes(art_path.read_bytes()), canonical(art)) == (ah, ar)
        assert (hash_bytes(freeze_path.read_bytes()), canonical(freeze)) == (fh, fr)
        assert freeze["artifact_ref"]["path"] == str(art_path.relative_to(REPO))
        assert freeze["artifact_ref"]["sha256"] == ah
        assert freeze["artifact_ref"]["revision_pin"] == ar
        manifest = json.loads((LINE / (prefix + "_manifest.json")).read_bytes())
        checked = {}
        for ref in [*freeze["content_refs"], *art["evidence_refs"], art["note_ref"],
                    *manifest["inputs"], *manifest["artifacts"]]:
            data = (REPO / ref["path"]).read_bytes()
            if ref["path"].endswith("informed-b/journal.md"):
                data = data[:ref["bytes"]]
            assert hash_bytes(data) == ref["sha256"], ref["path"]
            assert len(data) == ref.get("bytes", len(data))
            checked[ref["path"]] = {"bytes": len(data), "sha256": ref["sha256"]}
        for label, name in (("full", "packet-full.json"), ("obstacle", "packet-obstacle.json")):
            assert canonical(json.loads((studio.parent / name).read_bytes())) == freeze["packet_pins"][label]
        assert canonical(json.loads((LINE.parent / "spec.json").read_bytes())) == freeze["spec_pin"]
        manifest_prefix = manifest["preserved_journal_prefix"]
        assert prefixes[manifest_prefix["bytes"]] == manifest_prefix["sha256"]
        source_names = [prefix + suffix for suffix in
                        (".md", "_verify.py", "_certificate.json", "_manifest.json")]
        files = {name: receipt(LINE / name) for name in source_names}
        result[prefix] = {"manifest_and_artifact_reference_count": len(checked),
                          "freeze_content_refs": len(freeze["content_refs"]),
                          "complete_sorted_checked_reference_digest": canonical(checked),
                          "source_files": files, "freeze": receipt(freeze_path),
                          "artifact": receipt(art_path), "freeze_revision": fr,
                          "artifact_revision": ar}
    return {"rounds": result, "verified_prefixes": prefixes,
            "dispatch": receipt(LINE / "dispatch-round016.md")}


def residue_census():
    # Split the eight signed exceptional coefficients into two four-tuples.
    # Surface convention dH-sum(m_i E_i); a free basis is (d,m_1,...,m_7).
    halves = defaultdict(list)
    for v in product(range(-8, 9), repeat=4):
        n = sum(x*x for x in v)
        if n <= 72:
            halves[sum(v), n].append(v)
    by_coset = defaultdict(Counter)
    shells = defaultdict(set)
    for d in range(-8, 9):
        for norm in range(0, 9, 2):
            total_q = d*d + norm
            for (s, q), half in halves.items():
                for left, right in product(half, halves.get((3*d-s, total_q-q), ())):
                    vector = (d, *left, *right)
                    shells[norm].add(vector)
                    by_coset[tuple(x % 3 for x in vector[:-1])][norm] += 1
    counts = Counter((min(v), v[min(v)]) for v in by_coset.values())
    assert len(by_coset) == 3**8
    assert counts == {(0,1):1,(2,1):240,(4,1):2160,(6,3):2240,(8,9):1920}
    triangles = Counter(tuple(a+b for a,b in zip(u,v)) for u,v in combinations(shells[2],2)
                        if sum(a*b for a,b in zip(u[1:], v[1:]))-u[0]*v[0] == 1)
    assert set(triangles) == shells[6] and set(triangles.values()) == {1}
    return {"strata_min_norm_multiplicity_residues": sorted([*k,v] for k,v in counts.items()),
            "shells": {k:len(v) for k,v in shells.items()},
            "unordered_root_pairs":len(triangles), "triangle_types_mod_sign":counts[6,3]//2,
            "plane_types_mod_sign":counts[8,9]//2}


def modrank(matrix, prime):
    matrix = np.array(matrix, dtype=np.int64) % prime
    row = 0
    for col in range(matrix.shape[1]):
        pivots = np.flatnonzero(matrix[row:,col])
        if not len(pivots):
            continue
        i = row + pivots[0]
        matrix[[row,i]] = matrix[[i,row]]
        pivot = matrix[row,col:] * pow(int(matrix[row,col]),-1,prime) % prime
        below = np.flatnonzero(matrix[row+1:,col]) + row+1
        matrix[below,col:] = (matrix[below,col:] - matrix[below,col,None]*pivot) % prime
        row += 1
        if row == len(matrix):
            break
    return row


def elliptic_points(prime):
    # Eight random distinct points and the negative of their sum give a
    # reduced divisor linearly equivalent to 9[O] on y^2=x^3-x+1.
    points = [(x,y) for x,y in product(range(prime),repeat=2)
              if (y*y-x**3+x-1) % prime == 0]
    def plus(p,q):
        if p is None or q is None:
            return p if q is None else q
        x,y = p
        z,w = q
        if x == z and (y+w)%prime == 0:
            return None
        top, bottom = ((3*x*x-1,2*y) if p==q else (w-y,z-x))
        slope = top*pow(bottom,-1,prime) % prime
        new_x = (slope*slope-x-z) % prime
        return new_x, (slope*(x-new_x)-y) % prime
    rng = Random(160103)
    while True:
        chosen = rng.sample(points,8)
        total = None
        for q in chosen:
            total = plus(total,q)
        if total is None:
            continue
        ninth = (total[0], -total[1] % prime)
        if ninth in chosen:
            continue
        chosen.append(ninth)
        if all(((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))%prime
               for a,b,c in combinations(chosen,3)):
            return chosen


def mons(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]


def jet_system(m, surf, points, prime):
    if m < 0 or surf[0] < 0:
        return {"columns":0,"rank":0,"nullity":0}
    d, *multiplicities = surf
    point_monomials, vectors = mons(d), mons(m)
    width = len(point_monomials)*len(vectors)
    euler_keys = list(product(mons(m-1),mons(d+1))) if m else []
    euler = np.zeros((len(euler_keys),width),dtype=np.int64)
    index = {key:i for i,key in enumerate(euler_keys)}
    for (v_index,v),(x_index,x) in product(enumerate(vectors), enumerate(point_monomials)):
        for j,coefficient in enumerate(v):
            if coefficient:
                vv,xx = list(v),list(x)
                vv[j] -= 1
                xx[j] += 1
                euler[index[tuple(vv),tuple(xx)],v_index*len(point_monomials)+x_index] = coefficient
    scalar = []
    for (x,y), cut in zip(points,multiplicities):
        for i in range(cut):
            for j in range(cut-i):
                scalar.append([(comb(a,i)*comb(b,j)*pow(x,a-i,prime)*pow(y,b-j,prime))%prime
                               if a>=i and b>=j else 0 for a,b,_ in point_monomials])
    jet = np.kron(np.eye(len(vectors),dtype=np.int64),np.array(scalar,dtype=np.int64))
    rank = modrank(np.concatenate([euler,jet]),prime)
    return {"columns":width,"rank":rank,"nullity":width-rank}


def jet_certificate():
    prime=103
    assert (4*(-1)**3+27)%prime
    points=elliptic_points(prime)
    cubics=np.array([[pow(x,a,prime)*pow(y,b,prime)%prime for a,b,_ in mons(3)] for x,y in points])
    assert modrank(cubics,prime)==modrank(cubics[:8],prime)==8
    h=np.array([1]+[0]*9); f=np.array([3]+[1]*9)
    d=np.array([6,4,3,3,2,1,1,1,1,1])
    table={}
    for n,k in product((1,2),(0,1)):
        rows=[jet_system(n,n*(h+d)-k*f,points,prime),
              jet_system(n-2,(n-1)*h+n*d-(k+1)*f,points,prime)]
        expected=(3 if n==1 else 6) if k==0 else 0
        assert [u["nullity"] for u in rows]==[expected,0]
        table[f"{n},{k}"]=rows
    return {"prime":prime,"nine_affine_points":points,"cubic_matrix_rank":8,
            "order,base_subtraction":table}


I10=np.eye(10,dtype=np.int64)
H=I10[0]
E=I10  # slots 1,...,9
F=np.array([3]+[-1]*9)
A=E[1]+E[2]+E[3]
N=H-E[4]
Q=2*H-sum(E[5:10])
ZERO=np.zeros(10,dtype=np.int64)
SIGN=np.array([1]+[-1]*9)
S=[N-x for x in E]


def pair(x,y):
    return int((x*SIGN)@y)


def absolute(left=ZERO,right=ZERO,delta=0):
    # The second factor's E9 is eliminated by the equality of old fibres.
    return np.concatenate([left-right[9]*F,(right+right[9]*F)[:9],[delta]])


def curve(p,t):
    return np.concatenate([SIGN*p,(SIGN*t)[:9],[pair(p,t)]])


def third(p,t):
    s=A-p-t
    assert pair(s,F)==1
    correction, rem=divmod(-1-pair(s,s),2)
    assert not rem
    result=s+correction*F
    assert pair(result,result)==-1
    return result


def mat(data):
    return sp.Matrix(data.tolist() if isinstance(data,np.ndarray) else data)


def ints(m):
    assert all(v.is_Integer for v in m)
    return [[int(x) for x in row] for row in m.tolist()]


def frame_data():
    # The V-K3 basis is H,E1,...,E8,e,d. Its lattice and all known curves
    # are rebuilt from geometric intersections on R, not read from a certificate.
    k=sp.zeros(11)
    for i in range(9):
        k[i,i]=2*pair(E[i],E[i])
        k[i,9]=k[9,i]=pair(E[i],F)
        k[i,10]=k[10,i]=pair(E[i],N)
    k[9,10]=k[10,9]=1
    k[10,10]=-2
    basis=sp.eye(11)
    f=basis[:,1]+basis[:,2]+basis[:,3]+2*basis[:,9]-basis[:,10]
    o=basis[:,4]
    roots=sp.Matrix.hstack(basis[:,1],basis[:,2],basis[:,3],
                           -basis[:,0]+sum((basis[:,i] for i in [1,2,3,4]),sp.zeros(11,1))+2*basis[:,9])
    quotient=basis[:,[5,6,7,8,9]]
    def orthogonal(v,columns):
        return v-columns*(columns.T*k*columns).inv()*columns.T*k*v
    u=sp.Matrix.hstack(f,o)
    assert u.T*k*u==sp.Matrix([[0,1],[1,-2]]) and u.T*k*roots==sp.zeros(2,4)
    assert roots.T*k*roots==-2*sp.eye(4)
    decomposition=sp.Matrix.hstack(u,roots,quotient)
    assert abs(decomposition.det())==1
    quotient_frame=orthogonal(quotient,u)
    half_roots=(roots.T*k*roots).inv()*roots.T*k*quotient_frame
    lifts=orthogonal(quotient_frame,roots)
    heights=-lifts.T*k*lifts
    standard=sp.ones(5,5)
    for i in range(4):
        standard[i,i]-=1
    assert abs(standard.det())==1 and heights==2*standard.T*standard
    shortest=standard.inv()  # columns represent the five coordinate unit vectors
    assert all(shortest[4,i]%2 for i in range(5))
    assert all((half_roots*shortest)[i,j]%1==sp.Rational(1,2)
               for i,j in product(range(4),range(5)))
    assert abs(k.det())==512 and heights.det()==32
    return {"K3_discriminant":int(abs(k.det())), "negative_frame_determinant":512,
            "root_lattice":["A1"]*4, "actual_roots_both_signs":8,
            "MW_height_on_basis_7":ints(heights),"MW_determinant":int(heights.det()),
            "root_coordinates_twice":ints(2*half_roots),
            "five_positive_shortest_quotient_vectors_by_columns":ints(shortest)}


def base_rays():
    # Intersect with min(a,b)=1 on the two half cones. For fixed a=1 the
    # three multiplicities lie in the unit cube and b>=max(1,sum(c)-1).
    seam={(1,1,*c) for c in product((0,1),repeat=3) if sum(c) in (1,2)}
    rays=sorted(seam|{(1,0,0,0,0),(0,1,0,0,0),(2,1,1,1,1),(1,2,1,1,1)})
    return [{"base":r,"square":2*r[0]*r[1]-sum(c*c for c in r[2:]),
             "matrix_p_b_q":[2*r[0],r[0],2*r[0]+2*r[1]-sum(r[2:])]} for r in rays]



def old_deck_and_translation():
    # An actual old map sends each pair of sections to another pair. Recover
    # its divisor action from the evaluations on a spanning collection.
    o=E[9]
    sections=[*E[1:],Q,*[H-E[i]-E[j] for i,j in combinations(range(1,6),2)]]
    pairs=list(product(sections,repeat=2))
    evaluations=mat(np.vstack([curve(s,t) for s,t in pairs]))
    pivot=list(evaluations.T.rref()[1])
    assert len(pivot)==20
    solver=evaluations[pivot,:].inv()
    def recover(operation):
        values=mat(np.vstack([curve(*operation(s,t)) for s,t in pairs]))
        action=solver*values[pivot,:]
        assert evaluations*action==values
        assert all(x.is_Integer for x in action)
        return action
    swap=recover(lambda s,t:(t,s))
    replace=recover(lambda s,t:(s,third(s,t)))
    assert swap**2==replace**2==(swap*replace)**3==sp.eye(20)
    w=A-H
    assert pair(w,F)==pair(w,o)==0
    def translated(s):
        degree=pair(s,F)
        mu=s-degree*o-(degree+pair(s,o))*F
        mu2=mu+w
        assert degree==1 and pair(mu2,mu2)%2==0
        return o+mu2-(pair(mu2,mu2)//2)*F
    shift=recover(lambda s,t:(s,translated(t)))
    u=mat(absolute(A+F,A,-1)); z=mat(absolute(F))
    assert swap*u==replace*u==u and swap*z==replace*z==z
    jets_d=np.array([6,-4,-3,-3,-2,-1,-1,-1,-1,-1])
    net=u+mat(absolute(right=S[1]))
    plane=mat(absolute(H,H,-1))
    assert shift*net==plane+mat(absolute(right=jets_d))
    assert pair(jets_d,F)==1 and pair(jets_d,jets_d)==-7
    assert pair(jets_d+3*F,jets_d+3*F)==-1
    # The six possible shorter binary columns and their pairings exhaust O(M0).
    norm=lambda v: 2*(v[0]**2+v[0]*v[1]+v[1]**2)
    short=[v for v in product(range(-1,2),repeat=2) if norm(v)==2]
    signs=Counter()
    for first,second in permutations(short,2):
        if norm(tuple(a+b for a,b in zip(first,second)))==6:
            d=(first[0]+second[0])%3
            assert d==(first[1]+second[1])%3
            signs[d]+=1
    assert signs=={1:6,2:6}
    return {"tested_pair_sections":len(pairs),"row_rank":len(pivot),
            "deck_swap_matrix_digest":canonical(ints(swap)),
            "deck_replacement_matrix_digest":canonical(ints(replace)),
            "fixed_plane_translation_matrix_digest":canonical(ints(shift)),
            "fixed_plane_surface_class":jets_d.tolist(),"binary_discriminant_sign_counts":signs}


def mixed_forms():
    # Intersection tensor on the marked smooth small model over B.
    factor=[0]*10+[1]*9
    sidx=list(range(10))+list(range(9))
    old=np.zeros((20,20,20),dtype=np.int64)
    for i,j,k in combinations(range(22),3):
        # Shift stars-and-bars indices to enumerate nondecreasing triples.
        ids=[i,j-1,k-2]
        number=ids.count(19)
        if number==3:
            value=-12
        elif number==2:
            value=-pair(E[sidx[ids[0]]],F)
        elif number==1:
            value=pair(E[sidx[ids[0]]],E[sidx[ids[1]]])
        else:
            groups=[[E[sidx[a]] for a in ids if factor[a]==bit] for bit in (0,1)]
            if any(len(g)==3 for g in groups):
                value=0
            else:
                double,single=sorted(groups,key=len,reverse=True)
                value=pair(*double)*pair(single[0],F)
        for ix in set(permutations(ids)):
            old[ix]=value
    first=[curve(E[i],E[j]) for i,j in permutations([1,2,3],2)]
    second=[curve(p,S[i]) for i in [1,2,3] for p in [E[i],Q]]
    for i in (1,2,3):
        assert (third(E[i],S[i])==Q).all()
        assert pair(E[i],Q)==0 and pair(S[i],E[i])==1
        for j in (1,2,3):
            assert pair(S[i],E[j])==int(j==i)
            assert pair(S[i],S[j])==-int(j==i)
    u=absolute(A+F,A,-1); v=absolute(right=N)
    base=mat(np.column_stack([u,v,*[absolute(right=E[i]) for i in (1,2,3)]]))
    assert [int(c@u) for c in first]==[-1]*6
    assert [int(c@v) for c in first]==[0]*6
    assert [int(c@u) for c in second]==[0]*6
    assert [int(c@v) for c in second]==[0]*6
    cubic=old.copy()
    stages=[]
    for family in [[],first,second]:
        for c in family:
            cubic-=np.einsum("i,j,k->ijk",c,c,c)
        stages.append(int(np.einsum("ijk,i,j,k",cubic,u,u,u)))
    assert stages==[-6,0,0]
    forms=[mat(np.einsum("ijk,k->ij",cubic,np.array(col,dtype=np.int64).ravel()))
           for col in base.columnspace()]
    return base, forms, stages


def full_action():
    base, forms, cubes=mixed_forms()
    o=mat(absolute(E[4]))
    raw=sp.Matrix.hstack(*(mat(absolute(E[i]))-2*o for i in (5,6,7,8)),
                         mat(absolute(right=E[4]))-2*o)
    components=sp.Matrix.hstack(*(mat(absolute(p)) for p in (E[1],E[2],E[3],Q)),
                                *(mat(absolute(right=E[i])) for i in range(5,10)))
    base_pair=sp.diag(1,1,-1,-1,-1)
    base_pair[0,0]=base_pair[1,1]=0
    base_pair[0,1]=base_pair[1,0]=1
    h=base[:,1].T*forms[0]
    assert (h*o)[0]==1 and h*raw==sp.zeros(1,5) and h*components==sp.zeros(1,9)
    for i,form in enumerate(forms):
        assert base.T*form==base_pair[:,i]*h
    very_ample=2*forms[0]+2*forms[1]-sum(forms[2:],sp.zeros(20))
    component_gram=components.T*very_ample*components
    adjusted=raw-components*component_gram.inv()*components.T*very_ample*raw
    assert all(components.T*form*adjusted==sp.zeros(9,5) for form in forms)
    section_pairings=sp.Matrix.vstack(*(o.T*form*adjusted for form in forms))
    lifts=adjusted-base*base_pair.inv()*section_pairings
    assert all(o.T*form*lifts==sp.zeros(1,5) for form in forms)
    full_basis=sp.Matrix.hstack(o,raw,components,base)
    assert abs(full_basis.det())==1
    quotient=full_basis.inv()[1:6,:]
    assert quotient*lifts==sp.eye(5) and full_basis.inv()[:1,:]==h
    heights=[-lifts.T*form*lifts for form in forms]
    assert heights[1]==mat(frame_data()["MW_height_on_basis_7"])
    trace=mat([*list(SIGN*F),*list((SIGN*F)[:9]),2]).T
    weights=trace*base*base_pair.inv()
    old_height=sum((weights[i]*height for i,height in enumerate(heights)),sp.zeros(5))
    leading=[int(old_height[:i,:i].det()) for i in range(1,6)]
    assert all(a>0 for a in leading)
    def motion(gamma):
        linear=sp.Matrix.vstack(*(gamma.T*H0 for H0 in heights))
        correction=base*base_pair.inv()*linear
        return sp.eye(20)+lifts*gamma*h+correction*quotient+correction*gamma*h/2
    generators=[motion(2*sp.eye(5)[:,i]) for i in range(5)]
    for i,t in enumerate(generators):
        assert all(x.is_Integer for x in t)
        assert t*components==components and t*base==base
        assert quotient*t==quotient+2*sp.eye(5)[:,i]*h
        assert t*motion(-2*sp.eye(5)[:,i])==sp.eye(20)
        assert all(t.T*form*t==form for form in forms)
        for j,u in enumerate(generators[:i]):
            assert t*u==u*t==motion(2*sp.eye(5)[:,i]+2*sp.eye(5)[:,j])
    # Relative curve tests use 80 old section curves disjoint from all flops.
    rows=[]
    for j in range(5,10):
        for t in [E[j],S[j]]:
            assert all(pair(t,y)==0 for y in [*E[1:4],*S[1:4]])
            for p in [E[1],E[2],E[3],Q]:
                for old_p in [p,third(p,t)]:
                    rows.append(curve(old_p,t))
    actual=mat(np.vstack(rows))
    assert actual*base==sp.zeros(80,5) and actual.rank()==15
    row_indices=[0,1,2,4,6,8,9,16,17,32,33,48,49,64,65]
    col_indices=[0,1,2,3,4,5,6,7,8,9,10,15,16,17,18]
    minor=actual.extract(row_indices,col_indices).det()
    assert minor==-2
    # Record canonical pivots chosen from actual data without the specified minor.
    bottom_right=actual[::-1,::-1]
    pivot_rows=[79-i for i in bottom_right.T.rref()[1]]
    pivot_cols=[19-i for i in bottom_right.rref()[1]]
    second_minor=actual.extract(pivot_rows,pivot_cols).det()
    return {"stagewise_U_cubes":cubes,"relative_curve_rank":15,"given_minor":int(minor),
            "rref_minor":{"rows":pivot_rows,"columns":pivot_cols,"determinant":int(second_minor)},
            "component_gram_on_anticanonical_slice":ints(component_gram),
            "vertical_base_MW_origin_basis_abs_index":int(abs(full_basis.det())),
            "five_base_intersection_heights": [ints(2*h0) for h0 in heights],
            "height_matrices_above_recorded_with_factor":2,
            "old_trace_height": [[str(v) for v in row] for row in old_height.tolist()],
            "old_trace_height_leading_principal_minors":leading,
            "five_integral_20_by_20_generators_rows":[ints(t) for t in generators]}


if __name__=="__main__":
    print(json.dumps({"frozen":frozen_inputs(), "E8_mod_3":residue_census(),
                      "F103_Euler_and_jet_rank":jet_certificate(), "elliptic_K3":frame_data(),
                      "base_nef":base_rays(),"old_deck_and_translation":old_deck_and_translation(),
                      "absolute_computation":full_action()},
                     indent=2,sort_keys=True))
