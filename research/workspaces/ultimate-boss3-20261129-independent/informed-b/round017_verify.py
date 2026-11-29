"""Exact checks for the split prime bound, real trace formula and pointed systems.

All arithmetic uses the Python standard library. Run this file, without
arguments, and compare its stdout with round017_certificate.json.
"""
from collections import deque
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


LINE = Path(__file__).resolve().parent
REPO = LINE.parents[3]
RUN = REPO / "research/runs" / LINE.parent.name
FREEZE = "4aa43cbf03a62ee3a51d6520305d2ceac901ee4c2ac3cf6534a66b64e04d237e"
ARTIFACT = "889a79816c3f2bfe3219463ac27f6dd9a71de215867038e0f74f0a72fd87c285"
FAMILY = "BOSS3-BANANA-TRIPLE-K3-AND-ELLIPTIC-BASE-FACES-PUBLICATION-V2"


def digest(data):
    return sha256(data).hexdigest()


def canonical_hash(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                             separators=(",", ":")).encode())


def inputs():
    dispatch = (LINE / "dispatch-round017.md").read_bytes()
    assert len(dispatch) == 9112
    assert digest(dispatch) == "a8d250031d5dbd2604f65521b17ea944d2ddeaa9c14a2b5d463da92e04e3c2de"
    prefix = (LINE / "journal.md").read_bytes()[:63305]
    assert digest(prefix) == "814f9faa4d53c48d9f2d5f7cc4386cc90399ba607ffffb3420c394b85cd86354"
    obj = json.loads((RUN / "studio/freezes" / FAMILY / (FREEZE + ".json")).read_bytes())
    env = json.loads((RUN / "studio/artifacts" / FAMILY / (ARTIFACT + ".json")).read_bytes())
    assert canonical_hash(obj) == FREEZE and canonical_hash(env) == ARTIFACT
    refs = obj["content_refs"]
    assert len(refs) == len({r["path"] for r in refs}) == 34
    for item in refs:
        assert digest((REPO / item["path"]).read_bytes()) == item["sha256"]
    for name, pin in obj["packet_pins"].items():
        assert canonical_hash(json.loads((RUN / ("packet-" + name + ".json")).read_bytes())) == pin
    assert canonical_hash(json.loads((LINE.parent / "spec.json").read_bytes())) == obj["spec_pin"]
    return {"dispatch_bytes": len(dispatch), "dispatch_sha256": digest(dispatch),
            "journal_prefix_bytes": len(prefix), "journal_prefix_sha256": digest(prefix),
            "V2_content_refs": len(refs), "V2_content_refs_digest": canonical_hash(refs),
            "V2_artifact_revision": ARTIFACT, "V2_freeze_revision": FREEZE}


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def mul(k, vector):
    return tuple(k * number for number in vector)


def sub(x, y):
    return add(x, mul(-1, y))


def basis(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]


H, *EX = basis(10)
E = [None] + EX
O = E[9]
Z10 = (0,) * 10
F = (3,) + (-1,) * 9
A = add(E[1], E[2], E[3])
N = sub(H, E[4])
Q = sub(mul(2, H), add(*E[5:10]))
C1 = sub(N, E[1])
C4 = sub(mul(2, N), A)
ROOT = sub(H, A)


def pair(x, y):
    return x[0]*y[0] - sum(a*b for a, b in zip(x[1:], y[1:]))


def mu(d):
    p = pair(d, F)
    v = sub(sub(d, mul(p, O)), mul(p+pair(d, O), F))
    assert pair(v, O) == pair(v, F) == 0
    return v


def height(x, y):
    return -pair(x, y)


def section(v):
    assert pair(v, O) == pair(v, F) == 0
    q = height(v, v)
    assert q % 2 == 0
    return add(O, v, mul(q//2, F))


def absolute(left=Z10, right=Z10, delta=0):
    e9 = right[9]
    return sub(left, mul(e9, F)) + add(right, mul(e9, F))[:9] + (delta,)


def binary(x):
    left, right, diag = x[:10], x[10:19]+(0,), x[19]
    return pair(left, F)+diag, -diag, pair(right, F)+diag


def trace_form(x, second=False):
    p, b, q = binary(x)
    return p-2*b+2*q if second else p+q


def det(a):
    rows = [list(map(Fraction, row)) for row in a]
    value = Fraction(1)
    for i in range(len(rows)):
        j = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if j is None:
            return 0
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            value = -value
        pivot = rows[i][i]
        value *= pivot
        for j in range(i+1, len(rows)):
            scale = rows[j][i] / pivot
            rows[j] = [b-scale*c for b, c in zip(rows[j], rows[i])]
    assert value.denominator == 1
    return int(value)


def base_geometry():
    u, v = absolute(add(A, F), A, -1), absolute(right=N)
    w = [absolute(right=E[i]) for i in (1, 2, 3)]
    exceptional = [sub(u, wi) for wi in w] + [sub(add(u, v), add(*w))]
    line = sub(add(mul(2, u), v), add(*w))
    triples = [sub(line, x) for x in exceptional]
    other_planes = [add(v, x) for x in exceptional]
    assert triples[-1] == u and other_planes[-1] == sub(add(u, mul(2, v)), add(*w))
    assert set(triples[:-1]) == {sub(add(u, v), add(a,b)) for a,b in combinations(w, 2)}
    assert set(other_planes[:-1]) == {sub(add(u, v), wi) for wi in w}
    assert v == sub(mul(2, line), add(*exceptional))
    primes = [absolute(E[i]) for i in (1,2,3)] + [absolute(Q)]
    split = [[p, sub(x, p)] for x, p in zip(exceptional, primes)]
    assert all(binary(p)[0]*binary(p)[2]-binary(p)[1]**2 == 0
               for sides in split for p in sides)
    assert all(trace_form(p, True) == 1 for sides in split for p in sides)
    rows = []
    for name, vec, expected in ([("V", v, (2,4)), ("L5", line, (7,6))] +
                              [(f"K{i}", x, (4,4)) for i,x in enumerate(triples,1)] +
                              [(f"J{i}", x, (5,6)) for i,x in enumerate(other_planes,1)]):
        first, second = trace_form(vec), trace_form(vec, True)
        assert (first, second) == expected
        rows.append({"name": name, "P": binary(vec), "first": first, "second": second})
    low = min(Fraction(min(r["first"], r["second"]), r["first"]) for r in rows)
    assert low == Fraction(6,7)
    pullbacks = [u,v,*w]
    component_basis = [*primes, *[absolute(right=E[i]) for i in range(5,10)]]
    origin = absolute(E[4])
    mw = [sub(absolute(E[i]), mul(2,origin)) for i in range(5,9)]
    mw.append(sub(absolute(right=E[4]), mul(2, origin)))
    index = abs(det([origin,*mw,*component_basis,*pullbacks]))
    assert index == 1
    assert abs(det([[0,1],[1,-1]])) == 1
    assert trace_form(absolute(F)) == 0
    # On a smooth old elliptic square, the polar pairing of P and P' is
    # p*q'+q*p'-2*b*b'. U and V have vanishing product of centre degrees at both stages.
    p,b,q = binary(u)
    r,c,s = binary(v)
    old_fibre_degree = p*s + q*r - 2*b*c
    assert old_fibre_degree == 4
    return {"ten_rays": rows, "Gauss_columns": [[0,1],[1,-1]],
            "lower_uniform_marked_trace_ratio": str(low),
            "split_prime_pairs_full20": split, "elliptic_degree_of_old_z": old_fibre_degree,
            "origin_MW9components5base_basis_index": index}


def columns(cols):
    return list(zip(*cols))


def apply(matrix, x):
    return tuple(sum(a*b for a,b in zip(r,x)) for r in matrix)


def matmul(left, right):
    return columns([apply(left,v) for v in zip(*right)])


def curve(p,t):
    return tuple(a if i==0 else -a for i,a in enumerate(p)) + tuple(
        a if i==0 else -a for i,a in enumerate(t[:9])) + (pair(p,t),)


def remarking_certificate():
    def simple(x,i):
        if i == 0:
            return reflect(x)
        y = list(x)
        y[i],y[i+1] = y[i+1],y[i]
        return tuple(y)
    def change(x,i):
        return absolute(simple(x[:10],i),simple(x[10:19]+(0,),i),x[-1])
    first = [(E[i],E[j]) for i in (1,2,3) for j in (1,2,3) if j!=i]
    second = [(p,sub(N,E[i])) for i in (1,2,3) for p in (E[i],Q)]
    contracted = []
    for j in range(5,10):
        for t in (E[j],sub(N,E[j])):
            for p in (E[1],E[2],E[3],Q):
                raw = sub(sub(A,p),t)
                assert (-1-pair(raw,raw)) % 2 == 0
                third = add(raw,mul((-1-pair(raw,raw))//2,F))
                contracted.extend(((p,t),(third,t)))
    base = [absolute(add(A,F),A,-1),absolute(right=N),
            *[absolute(right=E[i]) for i in (1,2,3)]]
    components = [*[absolute(E[i]) for i in (1,2,3)],absolute(Q),
                  *[absolute(right=E[j]) for j in range(5,10)]]
    old_rows = [curve(p,t) for p,t in contracted]
    rows = (0,1,2,4,6,8,9,16,17,32,33,48,49,64,65)
    cols = (0,1,2,3,4,5,6,7,8,9,10,15,16,17,18)
    assert det([[old_rows[i][j] for j in cols] for i in rows]) == -2
    data = json.loads((LINE/"round016_review_certificate.json").read_bytes())
    orig = data["absolute_computation"]["five_integral_20_by_20_generators_rows"]
    identity = basis(20)
    records = []
    for i in range(8):
        mark = columns([change(col,i) for col in identity])
        assert matmul(mark,mark) == identity and simple(F,i)==F and simple(O,i)==O
        for p,t in [*first,*second,*contracted]:
            new_row = curve(simple(p,i),simple(t,i))
            assert matmul([new_row],mark)[0] == curve(p,t)
        new_vectors = [apply(mark,v) for v in [*components,*base]]
        new_matrices = [matmul(matmul(mark,t),mark) for t in orig]
        assert all(apply(t,v)==v for v in new_vectors for t in new_matrices)
        assert all(binary(apply(mark,x))==binary(x) for x in identity)
        records.append({"generator":i, "full20_change_sha256":canonical_hash(mark),
                       "five_full20_Doubled_MW_matrices_sha256":canonical_hash(new_matrices)})
    return {"simple_remarks":records,"old_model_three_stages":[6,6,80],
            "old_marked_relative_minor":-2,"degree_zero_fixed_columns":len(base)+len(components)}


def invariant(m1, m2, k):
    norm = 3*height(m1,m1) - 2*height(m1,m2) + 2*height(m2,m2)
    return Fraction(k) - Fraction(norm,10)


def transformed(m1,m2,k,w1,w2):
    pw1, pw2 = add(mul(2,w1),w2), add(w1,mul(3,w2))
    quadratic = height(w1,pw1) + height(w2,pw2)
    assert quadratic % 2 == 0
    return sub(m1,pw1), sub(m2,pw2), k-height(m1,w1)-height(m2,w2)+quadratic//2


def old_data(a, c):
    pars = mu(a), add(mu(a),mu(c)), 2*pair(a,O)+2+pair(c,O)
    assert invariant(*pars) == Fraction(-12,5)
    return pars


def normalize(a, c):
    m1,m2,k = old_data(a,c)
    p1,p2,new_k = transformed(m1,m2,k,Z10,sub(m1,mu(H)))
    assert p1 == mu(H) and invariant(p1,p2,new_k) == invariant(m1,m2,k)
    eta = sub(p2,mu(H))
    beta = sub(m2,mul(3,m1))
    assert eta == add(beta,mul(2,mu(H)))
    top = height(eta,eta)//2 - new_k
    assert 5*top == pair(H,section(eta))
    d = sub(section(eta),mul(top,F))
    return {"beta":beta, "eta":eta, "section":section(eta), "D_at_boundary":d,
            "top":top, "old_height_invariant":str(invariant(m1,m2,k))}


def reflect(x):
    return add(x,mul(pair(x,ROOT),ROOT))


def key(x):
    assert len(x) == 10 and x[9] == 0 and pair(x,F) == 0
    return tuple(a % 5 for a in x[:9])


def neighbors(point):
    t = (point[0] + sum(point[1:4])) % 5
    yield ((point[0]+t) % 5,) + tuple((v-t)%5 for v in point[1:4]) + point[4:]
    for i in range(1,8):
        yield point[:i]+(point[i+1],point[i])+point[i+2:]


def orbit(seed):
    seen = {seed}
    todo = deque([seed])
    while todo:
        point = todo.popleft()
        for result in neighbors(point):
            if result not in seen:
                todo.append(result)
                seen.add(result)
    return seen


def quintic_sections():
    def polys(x):
        X,Y,Z = x
        return [mul(Z*(Y-Z),(-Y,X,0)),
                mul(Z*(X-Y),(0,-Z,Y)),
                mul(Y*(X-Z),(0,-Z,Y))]
    coordinate_points = basis(3)
    for x in [*coordinate_points,(1,1,1)]:
        assert polys(x) == [(0,0,0)]*3
    for d in coordinate_points[1:]:
        # Exact first derivative at zero for any polynomial of degree <=3.
        values = [polys(add(coordinate_points[0],mul(t,d))) for t in range(4)]
        for j in range(3):
            assert add(*(mul(c,v[j]) for c,v in zip((-11,18,-9,2),values))) == (0,0,0)
    evaluations = []
    for x in product(range(3),repeat=3):
        coeff = polys(x)
        assert all(sum(a*b for a,b in zip(x,c))==0 for c in coeff)
        for c in zip(*coeff):
            if any(c):
                evaluations.append(c)
    minor = next(v for triples in combinations(evaluations,3) if (v:=det(triples)))
    return {"frame_points":[*coordinate_points,(1,1,1)],"first_jet_order":2,
            "other_jet_orders":[1,1,1],"evaluation_basis_minor":minor}


def normal_form_orbit():
    first, fourth = normalize(A,C1), normalize(A,C4)
    assert first["top"] == 3 and fourth["top"] == 5
    star = (5,-3,-2,-2,-2,-1,-1,-1,-1,-1)
    assert pair(star,F) == 1 and pair(star,star) == -1
    m1,m2,k = old_data(reflect(A), reflect(C1))
    p1,p2,star_k = transformed(m1,m2,k,ROOT,Z10)
    eta = sub(p2,mu(H))
    assert p1 == mu(H) and section(eta) == star and star_k == 1
    assert sub(eta,normalize(reflect(A),reflect(C1))["eta"]) == mul(5,ROOT)
    assert sub(star,F) == (2,-2,-1,-1,-1,0,0,0,0,0)
    seed = key(first["beta"])
    domain = orbit(seed)
    assert len(domain) == 60480 and key(fourth["beta"]) in domain
    assert key(sub(eta,mul(2,mu(H)))) == next(neighbors(seed))
    assert all(tuple(-a % 5 for a in x) in domain for x in domain)
    # Z^8 coordinates are (d,c1,...,c7). The forced c8 makes the
    # 9-coordinate key injective modulo five. Check integrality and actual
    # section invariants independently on one fixed lift of every coset.
    fixed = key(mu(H))
    for x in domain:
        e = [(v+2*h+2)%5-2 for v,h in zip(x,fixed)]
        e[8] = -3*e[0]-sum(e[1:8])
        lift = tuple(e)+(0,)
        assert key(sub(lift,mul(2,mu(H)))) == x
        s = section(lift)
        degree = pair(H,s)
        assert degree % 5 == 0 and degree >= 0 and pair(s,F) == 1 and pair(s,s) == -1
        assert 2*degree == 3*height(lift,lift)-2*height(mu(H),lift)
    # P=(2,1;1,3). A shortest first column is +/- e1, since
    # P(x,y)=2(x+y/2)^2+5y^2/2. The second has y=+/-1 by unimodularity.
    isoms = []
    for d,e,f,g in product(range(-2,3), repeat=4):
        if abs(d*g-e*f) != 1:
            continue
        if (2*d*d+2*d*f+3*f*f, 2*d*e+d*g+e*f+3*f*g,
                2*e*e+2*e*g+3*g*g) != (2,1,3):
            continue
        signs = [s for s in (1,-1) if (e-3*d+3*s)%5 == (g-3*f-s)%5 == 0]
        assert len(signs) == 1
        isoms.append({"rows":[[d,e],[f,g]],"discriminant_sign":signs[0]})
    assert len(isoms) == 4
    return {"translation_modulus":5,"total_residues":5**8, "attained_centered_residues":len(domain),
            "other_residues":5**8-len(domain), "over_identity_old_J_types":len(domain)//2,
            "sorted_centered_key_sha256":digest(b"".join(bytes(t) for t in sorted(domain))),
            "norm_mod_five":sorted({(sum(v*v for v in x[1:])-x[0]**2)%5 for x in domain}),
            "binary_isometries":isoms,"prototype_first_plane":first,"prototype_fourth_plane":fourth,
            "threshold_one":{"marking_root":ROOT, "new_triple_sum":reflect(A),
                             "new_conic":reflect(N),"translation_first":ROOT,
                             "translation_second":Z10, "eta":eta,"section":star,
                             "D_at_boundary":sub(star,F),"top":1}}


if __name__ == "__main__":
    print(json.dumps({"bindings":inputs(),"geometry":base_geometry(),
                      "remarked_full20":remarking_certificate(),"quintic_sections":quintic_sections(),
                      "pointed_plane_orbit":normal_form_orbit()}, indent=2, sort_keys=True))
