"""Exact real-chamber calculations for the marked trace-five slice."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from collections import deque
import json
import sys
sys.dont_write_bytecode = True
import round018_verify as b18
b = b18.b
ROOTS = [b.ROOT] + [b.sub(b.E[i], b.E[i + 1]) for i in range(1, 8)]
D = 8
ZERO = (0,) * D
UNIT = [tuple(int(i == j) for j in range(D)) for i in range(D)]
HEIGHTS = list(map(F, ["-4","-17/5","-18/5","-16/5","-14/5","-12/5","-14/5","-3","-13/5","-16/5","-12/5","-13/5","-49/20","-14/5","-12/5"]))

def dot(a, z):
    return sum(i*j for i,j in zip(a,z))

def inverse(mat):
    rows = [list(map(F,r)) + list(map(F,u)) for r,u in zip(mat,UNIT)]
    for i in range(D):
        j = next(j for j in range(i,D) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        pivot = rows[i][i]
        rows[i] = [v/pivot for v in rows[i]]
        for j in range(D):
            if j != i and rows[j][i]:
                f = rows[j][i]
                rows[j] = [a-f*c for a,c in zip(rows[j],rows[i])]
    return tuple(tuple(int(x) if x.denominator==1 else x for x in r[D:]) for r in rows)

CARTAN = [[b.height(r,s) for s in ROOTS] for r in ROOTS]
GRAM = inverse(CARTAN)
def qmul(y):
    return tuple(dot(z,y) for z in GRAM)
def norm(y):
    return dot(y,qmul(y))
def raw(y):
    return tuple(sum(c*z[i] for c,z in zip(qmul(y),ROOTS)) for i in range(10))
def labels(y):
    return tuple(b.height(y,r) for r in ROOTS)
MARKS = qmul(next(labels(r) for r in b18.full_short_ball()[2] if min(labels(r)) >= 0))
def lattice_alcove(level):
    def go(index, remaining, prefix):
        if index == D:
            yield tuple(prefix)
            return
        for j in range(remaining//MARKS[index]+1):
            yield from go(index+1,remaining-j*MARKS[index],prefix+[j])
    return list(go(0,level,[]))
def affine_value(form,x):
    return dot(form[:-1],x)+form[-1]
def fsub(f,g):
    return tuple(z-w for z,w in zip(f,g))
def fmul(t,x):
    return tuple(t*z for z in x)

def unit_simplex(level):
    return [tuple(F(0) for _ in UNIT)]+[fmul(F(level,m),u) for m,u in zip(MARKS,UNIT)]
def cuts(level):
    return [u+(0,) for u in UNIT]+[tuple(-m for m in MARKS)+(level,)]
def clipped(inequalities, level=5):
    """Exact vertex clipping. Every edge is the minimal face of its two endpoints."""
    vertices=unit_simplex(level)
    forms=cuts(level)
    # Repeated or redundant inequalities are admissible.
    for inequality in inequalities:
        vals={x:affine_value(inequality,x) for x in vertices}
        if vals and min(vals.values()) < 0:
            inside=[x for x in vertices if vals[x]>0]
            outside=[x for x in vertices if vals[x]<0]
            kept={x for x in vertices if vals[x]>=0}
            if inside:
                active={x:frozenset(j for j,f in enumerate(forms) if not affine_value(f,x)) for x in vertices}
                for x in inside:
                    for y in outside:
                        common=active[x]&active[y]
                        if len(common)<D-1: continue
                        if any(z!=x and z!=y and common<=active[z] for z in vertices): continue
                        vx,vy=vals[x],vals[y]
                        kept.add(tuple((vx*b0-vy*a0)/(vx-vy) for a0,b0 in zip(x,y)))
            vertices=sorted(kept)
        forms.append(inequality)
        if not vertices: break
    return vertices
def subdivision(forms):
    return [clipped([fsub(f,g) for g in forms if g != f]) for f in forms]

LINE = Path(__file__).resolve().parent
REPO = LINE.parents[3]
EDGE = REPO / "map/edges/mkc-ultimate-boss1-20261129/mkc-geometry-elliptic-model-and-k3-endpoints-to-real-base-face.json"
THETA = tuple(sum(n*r[i] for n,r in zip(MARKS,ROOTS)) for i in range(10))
THETA_LABEL = labels(THETA)
CUBE_WORD = [1,2,1,3,2,1,4,3,2,1,5,4,3,2,6,5,4,3,0,7,6,5,4,3,2,1,8,7,6,5,4,3,0,2,3,4,5]

def reflection(v, index, affine=True):
    root = THETA if index == 8 else ROOTS[index]
    displacement = b.height(root,v) - (5 if index == 8 and affine else 0)
    return b.sub(v,b.mul(displacement,root))

def action(v, word, affine=True):
    for index in word:
        v=reflection(v,index,affine)
    return v

def fold(v):
    word=[]
    while True:
        lab=labels(v)
        j=next((i for i,t in enumerate(lab) if t<0),None)
        if j is None:
            if dot(MARKS,lab)<=5:
                return lab,word
            j=8
        v=reflection(v,j)
        word.append(j)

def decode_word(word):
    off=action(b.Z10,word)
    assert all(t%5==0 for t in off)
    return tuple(t//5 for t in off)

def parity_witnesses(centers):
    # Exhaust 256 parity keys, including a concrete shortest v+conic residual for each.
    balls=b18.full_short_ball()
    representatives={b18.parity(v): v for n in (4,2,0) for v in sorted(balls[n])}
    assert len(representatives)==256
    table={}
    conics={b18.parity(c):c for c in sorted(balls[4])}
    for k,v in sorted(representatives.items()):
        for n in (0,2,4):
            triple=next(((d,conics[b18.parity(b.sub(d,v))]) for d in sorted(balls[n])
                         if b18.parity(b.sub(d,v)) in conics),None)
            if triple is None:
                continue
            d,alpha=triple
            u=tuple((x-y-z)//2 for x,y,z in zip(d,v,alpha))
            assert b.add(b.mul(2,u),v,alpha)==d and b.height(alpha,alpha)==4
            assert b.pair(u,b.F)==b.pair(u,b.O)==0
            cost=4 if not any(k) else (2 if b.height(v,v)%4==2 else 0)
            assert n==cost
            table[k]=(cost,v,u,alpha,d)
            break
    assert len(table)==256
    folded=[]
    for lab in centers:
        v=raw(lab)
        cost,rep,u,alpha,d=table[b18.parity(v)]
        u=b.add(u,tuple((i-j)//2 for i,j in zip(rep,v)))
        assert b.add(b.mul(2,u),v,alpha)==d
        folded.append({"v_labels":lab,"v_surface_vector":v,"u_translation":u,
                       "conic_alpha":alpha,"minimum_residual":d,"cost":cost,
                       "conic_divisor":b.add(b.mul(2,b.O),alpha,b.mul(2,b.F))})
    return {"zero_root_conic_parity_counts":[sum(t[0]==q for t in table.values()) for q in (4,2,0)],
            "all_256_geometric_witnesses":[{"v":v,"u":u,"alpha_norm_four":alpha,"residual":d,"cost":c}
                                            for c,v,u,alpha,d in table.values()],
            "alcove_centres":folded}

def geometric_inputs():
    obj=json.loads((LINE/"round018_certificate.json").read_bytes())
    out={}
    for name,p in obj["geometry"]["examples"].items():
        row=p["row"]
        if F(p["I"])!=HEIGHTS[row]:
            continue
        out[row]={"name":name,"A":tuple(p["A"]),"S":tuple(p["S"]),
                  "fibre_shift":F(p["shift_t"]),"multiple":1}
    line=lambda i,j:b.sub(b.H,b.add(b.E[i],b.E[j]))
    for entry in obj["remaining_flag_endpoints_and_rounded_powers"]["six_additional_orbits"]:
        row,p=entry["row"],entry["prototype"]
        n,k=entry["denominator_cleared_n"],entry["denominator_cleared_k"]
        factors=entry["dual_line_factors"]
        assert sum(factors)==n
        s=tuple(p["S"])
        tails={2:b.mul(2,line(7,8)),3:b.add(line(6,8),line(7,8)),7:line(7,8),
               9:b.Z10,10:b.mul(2,s),12:line(7,8)}
        target=b.add(b.mul(n,s),b.mul(-k,b.F),*[b.mul(t,e) for t,e in zip(factors,b.E[1:])])
        exc=b.sub(target,tails[row])
        assert exc[0]==0 and min(exc[1:])>=0
        out[row]={"name":"pointed secant factors","A":tuple(p["A"]),"S":s,
                  "fibre_shift":-F(k,n),"multiple":n,"dual_line_mults":factors,
                  "residual_plane_curves":tails[row],"extra_exceptionals":exc}
    assert set(out)==set(range(15))
    for row,z in out.items():
        a,s,t=z["A"],z["S"],z["fibre_shift"]
        m1,m2=b.mu(a),b.add(b.mu(a),b.mu(s))
        k=2*b.pair(a,b.O)+1+b.pair(s,b.O)+t
        assert b.invariant(m1,m2,k)==HEIGHTS[row]
        z["I"]=HEIGHTS[row]
        z["centered_beta"]=b.sub(m2,b.mul(3,m1))
        z["prototype_20_vector"]=b.absolute(b.add(a,b.mul(t,b.F)),b.add(a,s),-1)
    return out

def effective_generator(lab,row,sources):
    """Re-mark the old surface data; center with actual translations and check the complete class."""
    p=raw(lab)
    src=sources[row]
    dominant,word=fold(src["centered_beta"])
    target,w2=fold(p)
    assert target==dominant
    word=word+list(reversed(w2))
    assert action(src["centered_beta"],word)==p
    shift=decode_word(word)
    a,s=action(src["A"],word,False),action(src["S"],word,False)
    m1,m2=b.mu(a),b.add(b.mu(a),b.mu(s))
    k=2*b.pair(a,b.O)+1+b.pair(s,b.O)+src["fibre_shift"]
    a1,a2,k=b.transformed(m1,m2,k,b.Z10,m1)
    a1,a2,k=b.transformed(a1,a2,k,shift,b.mul(-2,shift))
    assert (a1,a2)==(b.Z10,p) and k==HEIGHTS[row]+F(norm(lab),5)
    v=b18.absolute_data(2,1,3,a1,a2,k)
    assert b.binary(v)==(2,1,3) and all((src["multiple"]*i)%1==0 for i in v)
    return {"labels":lab,"row":row,"k":k,"multiple":src["multiple"],
            "finite_reflection_word_theta_at_8":word,"residual_old_translation_v":shift,
            "centering_actual_second_translation":m1,"absolute_20_vector":v}

def simplex_witness(columns,target):
    """Rational phase-I simplex. Artificial basics initialize nonnegative target coordinates."""
    rows=len(target)
    identity=[tuple(int(i==j) for i in range(rows)) for j in range(rows)]
    allcols=columns+identity
    costs=[0]*len(columns)+[-1]*rows
    basis=list(range(len(columns),len(allcols)))
    inv=[list(map(F,z)) for z in identity]
    for _ in range(10000):
        rhs=[dot(a,target) for a in inv]
        assert min(rhs)>=0
        if all(not rhs[i] or basis[i]<len(columns) for i in range(rows)):
            result=[(basis[i],v) for i,v in enumerate(rhs) if v]
            assert all(sum(w*columns[j][i] for j,w in result)==t for i,t in enumerate(target))
            return result
        dual=[sum(costs[basis[i]]*inv[i][k] for i in range(rows)) for k in range(rows)]
        entering=next(j for j,a in enumerate(allcols) if costs[j]>dot(dual,a))
        col=[dot(a,allcols[entering]) for a in inv]
        _,_,leave=min((rhs[i]/t,basis[i],i) for i,t in enumerate(col) if t>0)
        pivot=[q/col[leave] for q in inv[leave]]
        inv=[pivot if i==leave else [a-col[i]*b0 for a,b0 in zip(r,pivot)] for i,r in enumerate(inv)]
        basis[leave]=entering
    raise AssertionError("phase I iteration bound reached")

def support_witness(x,reps,dual,slopes,primal):
    U=max(affine_value(f,x) for f in primal)
    active=[p for p,f in zip(slopes,primal) if affine_value(f,x)==U]
    d=tuple(sum(row[j] for row in active)/len(active) for j in range(D))
    H=max(affine_value(f,d) for f in dual)
    candidates={p for p,f in zip(reps,dual) if affine_value(f,d)==H}
    queue=deque(sorted(candidates))
    walls=[j for j,z in enumerate(d) if not z]+([8] if dot(MARKS,d)==5 else [])
    while queue:
        p=queue.popleft()
        for j in walls:
            if j==8:
                y=fsub(p,fmul(dot(MARKS,p)-5,THETA_LABEL))
            else:
                y=fsub(p,fmul(p[j],CARTAN[j]))
            if y not in candidates:
                candidates.add(y)
                queue.append(y)
    candidates=sorted(candidates,key=lambda p:(norm(fsub(p,x)),p))
    columns=[(1,)+p for p in candidates]
    combo=simplex_witness(columns,(1,)+x)
    return [(candidates[i],coefficient) for i,coefficient in combo]

def cube_geometry(boundary,upper):
    cvecs=[(0,0,0),(1,0,0),(F(1,2),F(1,2),0),(F(1,2),)*3]
    cube=[]
    for label,c in zip(boundary,cvecs):
        e=F(1+sum(c),2)
        section=b.add(b.mul(e,b.N),*[b.mul(-ci,b.E[i+1]) for i,ci in enumerate(c)])
        original=b.absolute(b.add(b.A,b.F),b.add(b.A,section),-1)
        assert b.binary(original)==(2,1,3)
        k=2+b.pair(section,b.O)
        m1=b.mu(b.A)
        m2=b.add(m1,b.mu(section))
        assert original==b18.absolute_data(2,1,3,m1,m2,k)
        _,beta,centered_k=b.transformed(m1,m2,k,b.Z10,m1)
        assert labels(action(beta,CUBE_WORD))==label
        a=action(b.A,CUBE_WORD,False)
        surf=action(section,CUBE_WORD,False)
        ms=b.mu(a)
        ms2=b.add(ms,b.mu(surf))
        t0=2*b.pair(a,b.O)+2+b.pair(surf,b.O)
        p1,p2,t0=b.transformed(ms,ms2,t0,b.Z10,ms)
        shift=decode_word(CUBE_WORD)
        p1,p2,t0=b.transformed(p1,p2,t0,shift,b.mul(-2,shift))
        assert p1==b.Z10 and labels(p2)==label and t0==upper(label)
        assert b.invariant(m1,m2,k)==b.invariant(p1,p2,t0)
        cube.append({"c":c,"e":e,"D_squared":2*e-dot(c,c),"original_20":original,
                     "folded_labels":label,"k":t0,"centered_20":b18.absolute_data(2,1,3,p1,p2,t0)})
    return {"word":CUBE_WORD,"true_residual_translation_v":decode_word(CUBE_WORD),"vertices":cube}

def jsonable(x):
    if isinstance(x,F):
        return str(x)
    if isinstance(x,dict):
        return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):
        return [jsonable(q) for q in x]
    return x

def digest(data):
    return sha256(data).hexdigest()

def inputs():
    refs=[LINE/"dispatch-round019.md",LINE/"round017.md",LINE/"round017_verify.py",
          LINE/"round017_certificate.json",LINE/"round018.md",LINE/"round018_verify.py",
          LINE/"round018_certificate.json",LINE/"round018_manifest.json",LINE/"round016-supplement-elliptic-publication-v2.md",
          LINE.parent/"spec.json",REPO/"archives/morrison-kawamata-cone/state/mission_original.md",
          REPO/"archives/morrison-kawamata-cone/state/definitions.md",REPO/"archives/morrison-kawamata-cone/state/formulation_precision.md",EDGE]
    hyperedge=json.loads(EDGE.read_bytes())
    assert hyperedge["premises_mode"]=="all" and len(hyperedge["source_ids"])==6
    for item in hyperedge["evidence"]:
        p=REPO/item["path"]
        assert digest(p.read_bytes())==item["sha256"]
        refs.append(p)
    parents=REPO/"research/runs"/LINE.parent.name/"studio/freezes"
    freeze=parents/"BOSS3-BANANA-COMPLETE-REAL-TRACE-FIVE-AND-ALL-POWER-THRESHOLDS-R18"/"412d3357e76c84fd7faf68c82e7b068b816ec76cd519f33c5270e7482ee8818e.json"
    env=json.loads(freeze.read_bytes())
    assert b.canonical_hash(env)==freeze.stem
    for item in env["content_refs"]:
        path=REPO/item["path"]
        data=path.read_bytes()
        if path==LINE/"journal.md": data=data[:70925]
        assert digest(data)==item["sha256"]
    refs.append(freeze)
    journal=(LINE/"journal.md").read_bytes()[:70925]
    assert len(journal)==70925 and digest(journal)=="f7995d34ecadfdd5d2688fd1a2ab12ee442dd91daae9d61195453b3f511b7471"
    return {"hashes":{str(p.relative_to(REPO)):digest(p.read_bytes()) for p in refs},
            "reviewed_edge":hyperedge["edge_id"],"joint_premises":hyperedge["source_ids"],
            "B18_freeze_content_ref_count":len(env["content_refs"]),
            "journal_prefix_bytes":70925,"journal_prefix_sha256":digest(journal)}

def compute():
    owner,_=b18.orbit_partition()
    reps=lattice_alcove(5)
    row_of=lambda p:owner[b18.key(raw(p))]
    assert len(reps)==15 and len({row_of(z) for z in reps})==15
    levels={p:HEIGHTS[row_of(p)]+F(norm(p),5) for p in reps}
    dual=[fmul(F(2,5),qmul(p))+(-levels[p],) for p in reps]
    dcells=subdivision(dual)
    slopes=sorted(set(x for cell in dcells for x in cell))
    assert len(slopes)==31
    primal=[fmul(F(2,5),qmul(d))+(-max(affine_value(f,d) for f in dual),) for d in slopes]
    centers=lattice_alcove(2)
    parity=parity_witnesses(centers)
    conic=[qmul(v)+(-1-F(5,4)*norm(v)-F(w["cost"],4),) for v,w in zip(centers,parity["alcove_centres"])]
    mcells=subdivision(conic)
    mv=sorted(set(x for cell in mcells for x in cell))
    assert len(mv)==34 and [len(v) for v in mcells]==[9,27,24]
    upper=lambda x:max(affine_value(f,x) for f in primal)
    lower=lambda x:max(affine_value(f,x) for f in conic)
    assert max(upper(x)-lower(x) for x in mv)==0
    eq=sorted(x for x in mv if upper(x)==lower(x))
    assert len(eq)==6
    faces=[]
    for j,cell in enumerate(mcells):
        possibilities={tuple(i for i,x in enumerate(eq) if x in cell and affine_value(f,x)==lower(x)) for f in primal}
        maximal=sorted(s for s in possibilities if s and not any(set(s)<set(v) for v in possibilities))
        faces.append(maximal)
    assert faces==[[(4,)],[(0,1,2),(4,),(5,)],[(0,1,2,3),(4,),(5,)]]
    assert [row_of(x) for x in eq[4:]]==[6,11]
    sources=geometric_inputs()
    vertex_table=[]
    supports={}
    for x in mv:
        combo=support_witness(x,reps,dual,slopes,primal)
        for p,_ in combo:
            if p not in supports: supports[p]=effective_generator(p,row_of(p),sources)
        assert sum(w for p,w in combo)==1
        assert tuple(sum(w*p[j] for p,w in combo) for j in range(D))==x
        assert sum(w*supports[p]["k"] for p,w in combo)==upper(x)
        vertex_table.append({"labels":x,"M":lower(x),"U":upper(x),"U_minus_M":upper(x)-lower(x),
                             "actual_effective_convex_combination":[{"labels":p,"weight":w} for p,w in combo]})
    return {"inputs":inputs(),"simple_roots":ROOTS,"Cartan":CARTAN,"weight_Gram":GRAM,
            "highest_root_marks":MARKS,"alcove_level":5,"effective_prototypes":sources,
            "fifteen_dual_input_planes":[{"labels":p,"row":row_of(p),"geometric_k":levels[p],
                                         "dual_form":f,"cell_slope_vertices":[slopes.index(x) for x in cell]}
                                        for p,f,cell in zip(reps,dual,dcells)],
            "dual_vertices_and_primal_forms":[{"d":d,"supporting_form":f} for d,f in zip(slopes,primal)],
            "parity":parity,"three_conic_cells":[{"plane":f,"vertices":[mv.index(x) for x in cell]}
                                                 for f,cell in zip(conic,mcells)],
            "all_34_vertices":vertex_table,"explicit_actual_generator_count":len(supports),
            "explicit_actual_generators":[supports[p] for p in sorted(supports)],
            "equality_vertices":eq,"equality_faces_by_conic":faces,"cube":cube_geometry(eq[:4],upper)}

if __name__=="__main__":
    print(json.dumps(jsonable(compute()),sort_keys=True,indent=2))
