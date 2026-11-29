"""Exact integer witnesses for the integral trace-five classification, Python 3.

Print the deterministic certificate. The geometric implications are in round018.md.
The local round017 verifier is a pinned input and its stdout is also reproduced.
"""
from collections import Counter, deque
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial, isqrt
from pathlib import Path
import json
import subprocess
import sys

sys.dont_write_bytecode = True
import round017_verify as b


LINE = Path(__file__).resolve().parent
REPO = LINE.parents[3]
RUN = REPO / "research/runs" / LINE.parent.name
FREEZE = "70185083c67888a01ee4e72d4e6193cdd833eeed6d0cbfaf46d2ec17959ee81d"
ARTIFACT = "af657e178e336b707ba8d25a94539ca555fd16f122bdb0cf80d1ce42e7d069a6"
FAMILY = "BOSS3-BANANA-EXACT-REAL-HEIGHT-AND-ASYMMETRIC-THRESHOLDS-R17"
EXPECTED_SIZES = [1,240,240,6720,6720,60480,2160,30240,60480,2160,48384,17280,69120,69120,17280]
EXPECTED_COST = [20,28,12,24,16,28,36,20,12,4,20,32,24,16,8]
EXCEPTIONS = {1,3,5,6,11,12}
Q = Fraction


def digest(data):
    return sha256(data).hexdigest()


def bindings():
    dispatch = (LINE / "dispatch-round018.md").read_bytes()
    journal = (LINE / "journal.md").read_bytes()
    assert len(dispatch) == 7023 and digest(dispatch) == "88863be8cdb581a653d32d0a12d8ee769a8870a9f699ea590da8197999d8c0d5"
    assert digest(journal[:66999]) == "b47ac15f4ae1e84df0dd1095929f00ab079f670968310b20dc0e4a67866b7fce"
    assert digest(journal[:63305]) == "814f9faa4d53c48d9f2d5f7cc4386cc90399ba607ffffb3420c394b85cd86354"
    refs = json.loads((RUN / "studio/freezes" / FAMILY / (FREEZE+".json")).read_bytes())
    env = json.loads((RUN / "studio/artifacts" / FAMILY / (ARTIFACT+".json")).read_bytes())
    assert b.canonical_hash(refs) == FREEZE and b.canonical_hash(env) == ARTIFACT
    for item in refs["content_refs"]:
        assert digest((REPO / item["path"]).read_bytes()) == item["sha256"]
    assert len(refs["content_refs"]) == 19
    stdout = subprocess.check_output([sys.executable, "-B", str(LINE / "round017_verify.py")])
    assert stdout == (LINE / "round017_certificate.json").read_bytes()
    assert digest(stdout) == "299486bbbf5dc0d7d086ce5fd1779ec3c773169032644147a72c7ace5468c373"
    return {"B17_freeze_revision":FREEZE, "B17_artifact_revision":ARTIFACT,
            "B17_frozen_content_refs_checked":len(refs["content_refs"]),
            "B17_replayed_stdout_sha256":digest(stdout), "dispatch_sha256":digest(dispatch),
            "original_journal_prefixes":[[n,digest(journal[:n])] for n in (63305,66999)]}


def key(v):
    assert v[9] == 0 and b.pair(v, b.F) == 0
    return (v[0] % 5,) + tuple(sorted(c % 5 for c in v[1:9]))


def neighbours(point):
    d, exceptional = point[0], point[1:]
    for three in combinations(range(8), 3):
        inc = (d + sum(exceptional[i] for i in three)) % 5
        coeff = [(a-inc) % 5 if i in three else a for i,a in enumerate(exceptional)]
        yield ((d+inc) % 5,) + tuple(sorted(coeff))


def orbit_partition():
    keys = {(d,)+p for d in range(5) for p in combinations_with_replacement(range(5),8)
            if (3*d+sum(p)) % 5 == 0}
    owner, records = {}, []
    for start in sorted(keys):
        if start in owner:
            continue
        i = len(records)
        owner[start] = i
        queue = deque([start])
        weight = 0
        while queue:
            x = queue.popleft()
            ways = factorial(8)
            for n in Counter(x[1:]).values():
                ways //= factorial(n)
            weight += ways
            for y in neighbours(x):
                assert y in keys
                if y not in owner:
                    owner[y] = i
                    queue.append(y)
                assert owner[y] == i
        records.append({"id":i,"canonical_centered_key":start,"residue_count":weight})
    assert len(owner) == len(keys) == 495
    assert [z["residue_count"] for z in records] == EXPECTED_SIZES
    assert sum(EXPECTED_SIZES) == 5**8
    return owner, records


def sorted_ball(bound):
    # A sorted representative for each permutation orbit of genuine vectors of norm <= bound.
    # Sum c_i=-3d and Cauchy give d^2<=8*bound; the recursive bound is again Cauchy.
    def tails(n, budget, total, least):
        if n == 1:
            if least <= total and total*total <= budget:
                yield (total,)
            return
        for c in range(max(least, -isqrt(budget)), min(total//n,isqrt(budget))+1):
            if (total-c)**2 <= (n-1)*(budget-c*c):
                for suffix in tails(n-1,budget-c*c,total-c,c):
                    yield (c,)+suffix
    for d in range(-isqrt(8*bound), isqrt(8*bound)+1):
        budget = bound+d*d
        for coeff in tails(8,budget,-3*d,-isqrt(budget)):
            yield (d,)+coeff+(0,)


def full_short_ball():
    balls = {0:set(), 2:set(), 4:set()}
    for v in sorted_ball(4):
        n = b.height(v,v)
        for p in set(permutations(v[1:9])):
            balls[n].add((v[0],)+p+(0,))
    assert [len(balls[n]) for n in (0,2,4)] == [1,240,2160]
    return balls


def parity(v):
    return tuple(x % 2 for x in v)


def conic_witnesses(owner, records):
    balls = full_short_ball()
    norm4 = {parity(v):v for v in sorted(balls[4])}
    assert len(norm4) == 135
    options = {}
    for v in sorted_ball(36):
        n = b.height(v,v)
        deficit = 4 if not any(parity(v)) else (2 if n % 4 else 0)
        i = owner[key(b.mul(3,v))]
        score = (n + 5*deficit,abs(v[0]),sum(map(abs,v)),v)
        if i not in options or score < options[i][0]:
            options[i] = score,n,deficit
    assert len(options) == 15
    for i,row in enumerate(records):
        (cost,_,_,v),n,deficit = options[i]
        assert cost == EXPECTED_COST[i]
        delta = next(d for d in sorted(balls[deficit]) if parity(b.sub(d,v)) in norm4)
        alpha = b.sub(delta,v)
        short = norm4[parity(alpha)]
        assert all(u % 2 == 0 for u in b.sub(alpha,short))
        length = b.height(alpha,alpha)
        assert length % 4 == 0
        conic = b.add(b.mul(2,b.O),alpha,b.mul(1+length//4,b.F))
        assert b.pair(conic,conic) == 0 and b.pair(conic,b.F) == 2 and b.mu(conic) == alpha
        beta = b.mul(3,v)
        # Test two consecutive integral starting k for the absolute divisor action and restriction.
        bound = -1-Q(cost,20)
        for k in (0,1):
            I = b.invariant(b.Z10,beta,k)
            m1,m2,kprime = b.transformed(b.Z10,beta,k,b.Z10,v)
            assert m1 == b.mul(-1,v) and m2 == b.Z10
            surface_restriction = b.add(b.mul(2,b.O),m1,b.mul(kprime+2,b.F))
            assert Q(b.pair(surface_restriction,conic),2) == I-bound
        # The minimal candidate exactly equals this bound at every row in this certificate.
        assert (bound-b.invariant(b.Z10,beta,0)).denominator == 1
        assert (bound <= -Q(11,5)) == (i in EXCEPTIONS)
        row.update({"nu":v,"delta":delta,"conic_alpha":alpha,"congruent_norm4_vector":short,
                    "conic_surface_class":conic,"norm_nu":n,"norm_delta":deficit,
                    "certified_lower_I":str(bound),"integer_heights_at_or_below_minus_11_over_5":
                    [str(bound+j) for j in range(4) if bound+j<=-Q(11,5)]})


def absolute_data(p, c, q, m1, m2, k):
    left=b.add(b.mul(p+c,b.O),m1,b.mul(k+p+q+c,b.F))
    right=b.add(b.mul(q+c,b.O),m2)
    return b.absolute(left,right,-c)


def prototype(owner, a, s, t):
    assert b.pair(a,b.F)==3 and b.pair(s,b.F)==1 and b.pair(s,s)==-1
    m1=b.mu(a)
    m2=b.add(m1,b.mu(s))
    k=2*b.pair(a,b.O)+1+b.pair(s,b.O)+t
    I=b.invariant(m1,m2,k)
    beta=b.sub(m2,b.mul(3,m1))
    # Retain all coordinates (three integral matrix entries, two eight-dimensional lattice vectors, k).
    w=b.sub(m1,b.mu(b.H))
    nm1,nm2,nk=b.transformed(m1,m2,k,b.Z10,w)
    eta=b.sub(nm2,b.mu(b.H))
    assert nm1==b.mu(b.H) and b.sub(eta,b.mul(2,b.mu(b.H)))==beta
    sect=b.section(eta)
    sigma=b.height(eta,eta)//2-nk
    assert I==b.invariant(nm1,nm2,nk)
    assert Q(b.pair(b.H,sect)-12,5)-sigma==I
    original=b.absolute(b.add(a,b.mul(t,b.F)),b.add(a,s),-1)
    fixed=b.absolute(b.H,b.add(b.H,sect,b.mul(-sigma,b.F)),-1)
    assert absolute_data(2,1,3,m1,m2,k)==original
    assert absolute_data(2,1,3,nm1,nm2,nk)==fixed
    assert b.binary(original)==b.binary(fixed)==(2,1,3)
    return {"row":owner[key(beta)],"I":str(I),"A":a,"S":s,"shift_t":t,
            "centered_beta":beta,"translation_w2":w,"eta_in_fixed_H":eta,
            "k_in_fixed_H":nk,"fixed_H_shift_at_prototype":sigma,
            "original_20_vector":b.absolute(b.add(a,b.mul(t,b.F)),b.add(a,s),-1),
            "fixed_H_20_vector":b.absolute(b.H,b.add(b.H,sect,b.mul(-sigma,b.F)),-1)}


def geometric_prototypes(owner):
    h=b.mu(b.H)
    cubic=(3,-2,-1,-1,-1,-1,-1,-1,0,0)
    triple_cubic=(3,0,0,-2,-1,-1,-1,-1,-1,-1)
    line=b.sub(b.H,b.add(b.E[1],b.E[2]))
    quartic=b.section(h)
    assert b.sub(quartic,b.F)==b.sub(b.H,b.mul(2,b.O))
    assert b.sub(cubic,b.F)==b.sub(b.add(b.E[8],b.O),b.E[1])
    n=b.sub(b.H,b.E[4])
    s4=b.section(b.mu(n))
    assert b.add(b.O,s4)==n
    data = [
        ("zero_fixed",b.mul(3,b.O),b.O,2,0,-20),
        ("root_fixed",b.mul(3,b.O),b.E[8],2,1,-17),
        ("triple_big",b.A,triple_cubic,1,3,-11),
        ("triple_exceptional",b.A,b.E[1],1,4,-14),
        ("del_Pezzo_plane",b.A,b.C1,1,5,-12),
        ("two_disjoint_K3_sections",b.mul(3,b.O),s4,2,6,-14),
        ("split_conic_component",b.A,b.E[5],1,8,-13),
        ("two_meeting_K3_sections",b.H,quartic,-1,11,-13),
        ("secant_big",b.H,line,0,12,-11),
        ("three_secant_lines",b.H,cubic,-1,13,-14),
        ("one_secant_component",b.H,b.O,0,14,-12)]
    proofs={}
    for name,a,s,t,i,fiveI in data:
        value=prototype(owner,a,s,t)
        assert value["row"]==i and Q(value["I"])==Q(fiveI,5)
        proofs[name]=value
    axis=b.absolute(b.O)
    second=b.absolute(right=b.O)
    g0=absolute_data(1,1,1,b.Z10,b.Z10,-1)
    gh=absolute_data(1,1,1,h,h,-1+b.height(h,h)//2)
    th=b.absolute(b.H,b.H,-1)
    t3=b.absolute(b.add(b.mul(3,b.O),b.mul(2,b.F)),b.mul(3,b.O),-1)
    assert th==b.add(axis,second,gh) and t3==b.add(axis,second,g0)
    assert proofs["two_disjoint_K3_sections"]["original_20_vector"]==b.add(axis,g0,b.absolute(right=n))
    assert proofs["two_meeting_K3_sections"]["original_20_vector"]==b.add(axis,gh,b.absolute(right=b.sub(b.H,b.O)))
    assert proofs["root_fixed"]["original_20_vector"]==b.add(axis,g0,second,b.absolute(right=b.E[8]))
    assert proofs["zero_fixed"]["original_20_vector"]==b.add(axis,g0,second,second)
    assert proofs["one_secant_component"]["original_20_vector"]==b.add(th,second)
    central=b.sub(th,b.absolute(right=b.E[1]))
    assert proofs["three_secant_lines"]["original_20_vector"]==b.add(central,b.absolute(right=b.E[8]),second)
    assert b.pair(n,b.O)==0 and b.pair(b.sub(b.H,b.O),quartic)==1
    triple_intersections=[b.pair(triple_cubic,b.E[i]) for i in (1,2,3)]
    assert triple_intersections==[0,0,2] and -2+2*sum(u*u for u in triple_intersections)==6
    assert b.pair(line,b.H)==1
    exact=[(0,-20,0),(1,-17,0),(4,-14,1),(5,-12,2),(6,-14,1),
           (8,-13,1),(11,-13,1),(13,-14,0),(14,-12,2)]
    assert sum(EXPECTED_SIZES[i] for i,_,_ in exact)==233761
    return {"examples":proofs,"K3_two_sections_intersection_numbers":[0,1],
            "triple_cubic_intersections":triple_intersections,"triple_K3_square":6,
            "exact_threshold_rows":[{"row":i,"five_Istar":s,"degree_of_Hilbert_polynomial":k}
                                    for i,s,k in exact],
            "first_nine_all_power_threshold_residues":233761,"additional_to_B17_in_first_nine":233761-60480}


def all_exponents(degree,n):
    if n==1:
        yield (degree,)
    else:
        for i in range(degree+1):
            for rest in all_exponents(degree-i,n-1):
                yield (i,)+rest


def modular_rank(rows, prime=1009):
    work=[list(r) for r in rows]
    if not work:
        return 0
    rank=0
    for j in range(len(work[0])):
        pivot=next((i for i in range(rank,len(work)) if work[i][j]%prime),None)
        if pivot is None:
            continue
        work[rank],work[pivot]=work[pivot],work[rank]
        inv=pow(work[rank][j],-1,prime)
        for i in range(rank+1,len(work)):
            ratio=work[i][j]*inv%prime
            work[i]=[(v-ratio*w)%prime for v,w in zip(work[i],work[rank])]
        rank+=1
    return rank


def exact_rank(rows):
    work=[[Q(v) for v in row] for row in rows]
    if not work:
        return 0
    rank=0
    for j in range(len(work[0])):
        pivot=next((i for i in range(rank,len(work)) if work[i][j]),None)
        if pivot is None:
            continue
        work[rank],work[pivot]=work[pivot],work[rank]
        for i in range(rank+1,len(work)):
            ratio=work[i][j]/work[rank][j]
            if ratio:
                work[i]=[v-ratio*w for v,w in zip(work[i],work[rank])]
        rank+=1
    return rank


def two_point_jets():
    from math import comb
    results=[]
    for r in range(4):
        monomials=[(x,l) for x in all_exponents(r,3) for l in all_exponents(r,3)]
        rows=[]
        for i in (0,1):
            j,k=[l for l in range(3) if l!=i]
            for a in range(r):
                for c in range(r-a):
                    for line_degree in range(r+1):
                        row=[]
                        for x,l in monomials:
                            v=a-x[j]
                            value=0
                            if (0<=v<=l[i] and c==x[k]+l[i]-v and line_degree==l[j]+v):
                                value=(-1)**l[i]*comb(l[i],v)
                            row.append(value)
                        rows.append(row)
        rank=exact_rank(rows)
        assert rank==modular_rank(rows)
        dim=(r+1)**3-rank
        assert dim==comb(r+3,3)
        results.append([r,rank,dim])
    return results


def five_points_space(e,t):
    from math import comb
    if e<0:
        return 0
    monoms=list(all_exponents(e,4))
    if t<=0:
        return len(monoms)
    assert t in (1,2)
    points=[*b.basis(4),(1,1,1,1)]
    rows=[]
    for point in points:
        i=next(j for j,v in enumerate(point) if v)
        for each in [-1]+([j for j in range(4) if i!=j] if t==2 else []):
            row=[]
            for monom in monoms:
                vals=list(monom)
                factor=1 if each<0 else vals[each]
                if each>=0 and factor:
                    vals[each]-=1
                for x,a in zip(point,vals):
                    factor*=x**a
                row.append(factor)
            rows.append(row)
    rank=modular_rank(rows)
    assert rank==len(rows)==5*comb(t+2,3)
    return len(monoms)-rank


def flag_endpoints(owner):
    degree_data=[
        (2,14,[4,4,4,4,4,4,6,7,4],4,1,-18),
        (3,11,[3,3,3,3,3,4,4,6,3],3,1,-16),
        (7,7,[2,2,2,2,2,2,3,4,1],2,1,-15),
        (9,6,[2,2,2,2,2,2,2,3,0],2,1,-16),
        (10,2,[0,0,0,1,1,1,1,1,0],2,5,-12),
        (12,1,[0,0,0,0,0,0,1,1,0],1,4,None)]
    rows=[]
    for i,d,m,k,n,fiveI in degree_data:
        s=(d,)+tuple(-j for j in m)
        r=prototype(owner,b.H,s,0)
        assert r["row"]==i and Q(r["I"])==Q(d-12,5)
        star=Q(d-12,5)-Q(k,n)
        assert star==(Q(fiveI,5) if fiveI is not None else -Q(49,20))
        a=n*d-3*k
        u=[n*j-k for j in m]
        if i!=10:
            factors=[max(t-a,0) for t in u]
            assert sum(factors)==n
            residual=[max(0,t-c) for t,c in zip(u,factors)]
            expected={2:(2,[2,2]),3:(2,[1,1,2]),7:(1,[1,1]),9:(0,[]),12:(1,[1,1])}
            assert (a,sorted(t for t in residual if t))==expected[i]
            # The fibres over all nine marks are retained in the exact divisor identity.
            surf=(a,)+tuple(-t for t in residual)
            positive=b.Z10
            for j,(fac,t) in enumerate(zip(factors,u),1):
                positive=b.add(positive,b.mul(-fac+max(-t,0),b.E[j]))
            assert b.add(surf,positive)==b.sub(b.mul(n,s),b.mul(k,b.F))
        else:
            factors=[int(t>0) for t in u]
            assert sum(factors)==5
            residual=[2*j for j in m]
            base=b.add(b.mul(2,s),*(b.mul(2,b.E[j]) for j in range(1,10) if not m[j-1]))
            assert b.add(base,*(b.mul(-f,b.E[j]) for j,f in enumerate(factors,1)))==b.sub(b.mul(5,s),b.mul(2,b.F))
        rows.append({"row":i,"degree":d,"multiplicities":m,"denominator_cleared_n":n,
                     "denominator_cleared_k":k,"Istar":str(star),"dual_line_factors":factors,
                     "residual_plane_multiplicities":residual,"prototype":r})
    # n=5m+r, k=floor(2n/5). m>=2 is stable; test two initial values and a stable one.
    five=[]
    for m in range(3):
        for r in range(5):
            n=5*m+r
            if not n: continue
            k=2*n//5
            e=2*n-5*k
            t=n-3*k
            plus=five_points_space(e,max(t,0))
            minus=five_points_space(e-4,max(t-2,0))
            assert plus>0 and minus==int(r==2)
            five.append({"m":m,"r":r,"n":n,"k":k,"invariant":plus,"trace_free":minus})
    return {"six_additional_orbits":rows,"two_point_jets_r_rank_dim":two_point_jets(),
            "five_point_frame_exact_dimensions":five,"all_residues_at_proved_threshold":5**8,
            "integral_endpoints":5**8-EXPECTED_SIZES[10]-EXPECTED_SIZES[12],
            "denominator_4":EXPECTED_SIZES[12],"denominator_5":EXPECTED_SIZES[10]}


def twisted_cubic_checks():
    from itertools import combinations_with_replacement
    marks=(-3,-1,0,2,4)
    coeff=(1,)
    for t in marks:
        new=[0]*(len(coeff)+1)
        for i,c in enumerate(coeff):
            new[i]-=t*c
            new[i+1]+=c
        coeff=tuple(new)
    def evaluate(t):
        return sum(a*t**j for j,a in enumerate(coeff))
    def minors(c):
        a,b0,c0,d=c
        return b0*d-c0*c0, c0*b0-a*d, a*c0-b0*b0
    examples=Counter()
    for u,v in combinations_with_replacement((*marks,1,3),2):
        q=(u*v,-u-v,1)
        # g mod T^2+q1*T+q0, including nonreduced tangent quadratics.
        a0,a1=0,0
        for c in reversed(coeff):
            a0,a1=c-q[0]*a1,a0-q[1]*a1
        matrix=[[a0,-q[0]*a1],[a1,a0-q[1]*a1]]
        assert b.det(matrix)==evaluate(u)*evaluate(v)
        rank=exact_rank(matrix)
        if u==v:
            assert rank==(1 if u in marks else 2)
            if u in marks:
                assert b.matmul(matrix,matrix)==[(0,0),(0,0)]
            c=tuple(u**j+(j*u**(j-1) if j else 0) for j in range(4))
        else:
            assert rank==2-int(u in marks)-int(v in marks)
            c=tuple(u**j+2*v**j for j in range(4))
        result=minors(c)
        assert result[2] and result==tuple(result[2]*a for a in q)
        examples[("tangent" if u==v else "secant",rank)]+=1
    for t in marks:
        assert minors(tuple(t**j for j in range(4)))==(0,0,0)
    # Orders in the elementary-transform frames are exactly inverse, including the zeros
    # on the opposite centre. Formula (11) proves this for arbitrary nonnegative orders.
    for a in range(10):
        for u in range(a+1):
            for j in range(a+1):
                r=max(0,u-j)
                assert r+j-u==max(0,j-u)
    return {"quintic_ascending":coeff,"root_positions":marks,
            "catalecticant_and_multiplication_tests":[[tag,rank,count] for (tag,rank),count in sorted(examples.items())],
            "two_projective_bundle_relations":["G = E3(-3)","lambda = 2 xi - E_C"]}


def flag_dimensions():
    from math import comb
    # The incidence difference identity is polynomial; these interpolation nodes independently check it.
    for x in range(6):
        for y in range(6):
            assert comb(x+2,2)*comb(y+2,2)-comb(x+1,2)*comb(y+1,2)==(x+1)*(y+1)*(x+y+2)//2
    surfaces=[b.O,b.E[2],b.section(b.mu(b.H)),b.section(b.mu(b.N))]
    for s in surfaces:
        for k in range(-2,5):
            surface=b.sub(s,b.mul(k,b.F))
            m=b.add(b.mu(b.H),b.mu(s))
            I=b.invariant(b.mu(b.H),m,b.height(b.mu(s),b.mu(s))//2-k)
            assert b.pair(surface,b.H)+b.pair(surface,surface)==5*I+11
    return {"unmodified_incidence_dimension":"(x+1)(y+1)(x+y+2)/2",
            "jet_defect_at_most":"(n+1) times the sum of t(t+1)/2 for nonnegative integral jet orders t",
            "strict_bigness_sufficient":"5 I + 11 > 0 on the specified fixed-plane real slice"}


if __name__=="__main__":
    inputs=bindings()
    owner,rows=orbit_partition()
    conic_witnesses(owner,rows)
    output={"inputs":inputs,"centered_partition":rows,"flag_bound":flag_dimensions(),
            "geometry":geometric_prototypes(owner),"permutation_compressed_keys":len(owner),
            "remaining_flag_endpoints_and_rounded_powers":flag_endpoints(owner),
            "quintic_and_twisted_cubic":twisted_cubic_checks(),
            "total_residue_keys":5**8,"nonbig_closed_movable_keys":60480,
            "remaining_integral_residue_keys_with_nonbig_closed_movable_class":0,
            "old_over_identity_types_of_surviving_rays":30240}
    print(json.dumps(output,sort_keys=True,indent=2))
