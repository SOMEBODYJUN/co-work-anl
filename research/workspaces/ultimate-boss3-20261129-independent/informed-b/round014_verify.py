"""Exact lattice, action, flop and low-degree checks for the mixed K3 pencil."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from json import dumps
from math import comb, isqrt
from pathlib import Path


def unit(n, i):
    return tuple(int(i == j) for j in range(n))


def add(*terms):
    return tuple(map(sum, zip(*terms)))


def mul(c, v):
    return tuple(c * x for x in v)


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def digest(v):
    return sha256(dumps(v, separators=(",", ":")).encode("ascii")).hexdigest()


def e8_ball():
    """Doubled E8 coordinates. Each recursive branch spends its square budget."""
    vectors = defaultdict(list)

    def visit(prefix, remaining, parity):
        if len(prefix) == 8:
            if sum(prefix) % 4 == 0:
                vectors[(32 - remaining) // 4].append(prefix)
            return
        bound = isqrt(remaining)
        for val in range(-bound, bound + 1):
            if val % 2 == parity:
                visit(prefix + (val,), remaining - val * val, parity)

    for parity in (0, 1):
        visit((), 32, parity)
    return vectors


def census():
    vectors = e8_ball()
    by_residue = defaultdict(list)
    for n in sorted(vectors):
        for v in vectors[n]:
            by_residue[tuple(x % 3 for x in v)].append((n, v))
    rows = Counter()
    triangles = {}
    for a, b in combinations(vectors[2], 2):
        if dot(a, b) == 4:
            key = add(a, b)
            assert key not in triangles
            triangles[key] = (a, b)
    assert set(triangles) == set(vectors[6])
    six = []
    for residue, points in by_residue.items():
        n = min(t[0] for t in points)
        mins = sorted(v for h, v in points if h == n)
        rows[n, len(mins)] += 1
        if n == 6:
            assert len(mins) == 3
            for v in mins:
                others = sorted(tuple((a - b) // 3 for a, b in zip(v, w))
                                for w in mins if w != v)
                assert others == sorted(triangles[v])
            six.append((residue, mins))
    assert sum(rows.values()) == 3**8
    assert rows == {(0, 1): 1, (2, 1): 240, (4, 1): 2160,
                    (6, 3): 2240, (8, 9): 1920}
    return {"cosets": [[*k, v] for k, v in sorted(rows.items())],
            "norm_six_origin_markings": len(triangles),
            "norm_six_residue_manifest_sha256": digest(sorted(six)),
            "numerical_J_types": len(six) // 2}


H, *E = (unit(10, i) for i in range(10))
O = E[8]
F = (3,) + (-1,) * 9
Z10 = (0,) * 10
A = add(*E[:3])
S = add(H, mul(-1, E[0]), mul(-1, E[3]))


def intersection(v, w):
    return 2 * v[0] * w[0] - dot(v, w)


def surf_blocks(v):
    d = intersection(v, F)
    t = d + intersection(v, O)
    return d, add(v, mul(-d, O), mul(-t, F)), t


def formal(first=Z10, second=Z10, delta=0):
    """Eliminate the second E9 by the fibre relation in the B9 basis."""
    e9 = second[9]
    return add(first, mul(-e9, F)) + add(second, mul(e9, F))[:9] + (delta,)


def plane_parts(col):
    return col[:10], col[10:19] + (0,), col[19]


def blocks(col):
    first, second, c = plane_parts(col)
    d, m, _ = surf_blocks(first)
    e, n, _ = surf_blocks(second)
    k = intersection(first, O) + intersection(second, O) - c
    return d + c, -c, e + c, m, n, k


def make_blocks(p, b, q, m, n, k):
    return formal(add(mul(p + b, O), m, mul(k + p + q + b, F)),
                  add(mul(q + b, O), n), -b)


def bilinear(p, b, q, u, v):
    return p*u[0]*v[0] + b*(u[0]*v[1]+u[1]*v[0]) + q*u[1]*v[1]


def old_action(col, mat, shift):
    p, b, q, m, n, k = blocks(col)
    u, v = zip(*mat)
    w, e = shift
    pw = add(mul(p, w), mul(b, e))
    pe = add(mul(b, w), mul(q, e))
    corr = -intersection(w, pw) - intersection(e, pe)
    assert corr % 2 == 0
    kp = k + intersection(m, w) + intersection(n, e) + corr // 2
    mm, nn = add(m, mul(-1, pw)), add(n, mul(-1, pe))
    return make_blocks(bilinear(p,b,q,u,u), bilinear(p,b,q,u,v),
                       bilinear(p,b,q,v,v), add(mul(u[0],mm),mul(u[1],nn)),
                       add(mul(v[0],mm),mul(v[1],nn)), kp)


def old_stabilizer():
    units = [v for v in product(range(-2, 3), repeat=2)
             if bilinear(2,1,2,v,v) == 2]
    signs = Counter()
    for u, v in product(units, repeat=2):
        if bilinear(2,1,2,u,v) != 1:
            continue
        assert abs(u[0]*v[1]-u[1]*v[0]) == 1
        row_sums = (u[0]+v[0], u[1]+v[1])
        assert row_sums[0] % 3 == row_sums[1] % 3
        signs[row_sums[0] % 3] += 1
    assert signs == {1: 6, 2: 6}
    return [signs[1], signs[2]]


def low_degrees():
    u = formal(add(A,F), A, -1)
    z = formal(F)
    d1, d2 = formal(S), formal(second=S)
    ds = [formal(E[i]) for i in range(3)]
    es = [formal(second=E[i]) for i in range(3)]
    thirds = [add(u, mul(-1,x), mul(-1,y)) for x,y in zip(ds,es)]
    _, mu, _ = surf_blocks(A)
    swap = lambda col: old_action(col, ((0,1),(1,0)), (Z10,Z10))
    residual = lambda col: old_action(col, ((1,0),(-1,-1)), (Z10,mu))
    cols = [unit(20,i) for i in range(20)]
    maps = [[f(x) for x in cols] for f in (swap,residual)]
    for x in cols:
        assert make_blocks(*blocks(x)) == x
        assert swap(swap(x)) == residual(residual(x)) == x
        y = x
        for _ in range(3):
            y = swap(residual(y))
        assert y == x
    assert swap(u) == residual(u) == u
    assert swap(z) == residual(z) == z
    assert [residual(c) for c in es] == thirds

    # Degrees on the six old section curves, where the strict diagonal is absent.
    labels = [(i,j) for i in range(3) for j in range(3) if i != j]
    def degrees(x):
        first, second, _ = plane_parts(x)
        return [intersection(first,E[i])+intersection(second,E[j]) for i,j in labels]
    assert degrees(u) == [-1]*6
    assert degrees(z) == [1]*6
    assert sum(x*x for x in degrees(d2)) == 2
    assert dot(degrees(d1),degrees(d2)) == 0
    assert intersection(S,S) == -1 and intersection(A,S) == 1
    restriction = add(A,mul(-1,S),F)
    assert restriction == (2,1,0,0,0,-1,-1,-1,-1,-1)
    assert intersection(add(A, mul(-1,S)), H) == -1
    assert [blocks(x)[:3] for x in (u,add(u,d2), add(u,mul(2,d2)),add(u,d1,d2))] == [
        (2,1,2), (2,1,3), (2,1,4), (3,1,3)]
    return {"deck_columns_sha256": digest(maps), "deck_columns_checked": 40,
            "triple_fibre_component_columns_sha256": digest([ds,es,thirds]),
            "flop_curve_rows_sha256": digest(list(zip(*(degrees(x) for x in cols)))),
            "U_basis":u, "L_basis":add(u,d2),
            "K3_restricted_squares":[-2+sum(x*x for x in degrees(d2)),
                                     4+dot(degrees(d1),degrees(d2))],
            "U_cube_before_after":[-6,-6-sum(x**3 for x in degrees(u))]}


# A finite-field interpolation check. The general geometric proofs do not use it.
PRIME = 101
POINTS = [(98,52),(90,87),(57,2),(90,14),(17,94),
          (50,69),(75,96),(98,49),(3,96)]


def monomials(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]


def echelon(rows, width):
    pivots = {}
    for row in rows:
        v = [x % PRIME for x in row]
        for j in range(width):
            if not v[j]:
                continue
            if j in pivots:
                k = v[j]
                v[j:] = [(x-k*y) % PRIME for x,y in zip(v[j:],pivots[j][j:])]
            else:
                k = pow(v[j], -1, PRIME)
                pivots[j] = [k*x % PRIME for x in v]
                break
    return pivots


def scalar_basis(surface):
    d = surface[0]
    if d < 0:
        return []
    mons = monomials(d)
    rows = []
    for (x,y), e in zip(POINTS,surface[1:]):
        for i in range(-e):
            for j in range(-e-i):
                rows.append([comb(a,i)*comb(b,j)*pow(x,a-i,PRIME)*pow(y,b-j,PRIME)
                             if a>=i and b>=j else 0 for a,b,_ in mons])
    pivots = echelon(rows,len(mons))
    basis = []
    for free in range(len(mons)):
        if free in pivots:
            continue
        v = list(unit(len(mons),free))
        for j in sorted(pivots,reverse=True):
            v[j] = -dot(v[j+1:],pivots[j][j+1:]) % PRIME
        basis.append(v)
    return basis


def jet_dimension(m,surface):
    if m<0 or surface[0]<0:
        return 0
    basis=scalar_basis(surface)
    if m==0:
        return len(basis)
    d=surface[0]
    src=monomials(d)
    target={(w,t): n for n,(w,t) in enumerate(product(monomials(m-1),monomials(d+1)))}
    images=[]
    for v,tensor in product(basis,monomials(m)):
        im=[0]*len(target)
        for j,coef in enumerate(tensor):
            if not coef:
                continue
            w=add(tensor,mul(-1,unit(3,j)))
            for val,t in zip(v,src):
                if val:
                    ix=target[w,add(t,unit(3,j))]
                    im[ix]+=coef*val
        images.append(im)
    return len(images)-len(echelon(images,len(target)))


def jets():
    # Cubic y^2 z=x^3-xz^2+z^3. The nine scalars on (0,1) sum to 0 mod 50.
    assert all((y*y-x*x*x+x-1) % PRIME == 0 for x,y in POINTS)
    cubic=scalar_basis((3,)+(-1,)*9)
    assert len(cubic)==2
    base_locus=[(x,y) for x in range(PRIME) for y in range(PRIME)
                if all(sum(c*pow(x,a,PRIME)*pow(y,b,PRIME) for c,(a,b,_)
                           in zip(form,monomials(3)))%PRIME==0 for form in cubic)]
    assert sorted(POINTS)==sorted(base_locus)
    assert all(len(echelon([(x,y,1) for x,y in triple],3))==3
               for triple in combinations(POINTS,3))

    u=formal(add(A,F),A,-1)
    l=add(u,formal(second=S))
    h=formal(H,H,-1)
    w=add(blocks(l)[3],mul(-1,surf_blocks(H)[1]))
    translated=old_action(l,((1,0),(0,1)),(Z10,w))
    difference=add(translated,mul(-1,h))
    first,second,c=plane_parts(difference)
    assert c==0 and first==F
    surface=add(second,F)
    assert surface==(6,-4,-3,-3,-2,-1,-1,-1,-1,-1)
    assert intersection(surface,F)==1 and intersection(surface,surface)==-7
    assert translated==add(h,formal(second=surface))
    residual=add(surface,mul(3,F))
    assert intersection(residual,residual)==-1
    for v in (surf_blocks(S)[1],surf_blocks(H)[1]):
        before=blocks(translated)
        after=blocks(old_action(translated,((1,0),(0,1)),(v,mul(-2,v))))
        assert after[3]==before[3] and after[4]==add(before[4],mul(5,v))
    result={}
    for r,k in product((1,2),(0,1)):
        first=add(mul(r,add(H,surface)),mul(-k,F))
        second=add(mul(r-1,H),mul(r,surface),mul(-k-1,F))
        result[f"order_{r}_base_subtraction_{k}"]=[
            jet_dimension(r,first),jet_dimension(r-2,second)]
    assert result["order_1_base_subtraction_0"]==[3,0]
    assert result["order_1_base_subtraction_1"]==[0,0]
    assert result["order_2_base_subtraction_0"]==[6,0]
    assert result["order_2_base_subtraction_1"]==[0,0]
    return {"prime":PRIME,"plane_points":POINTS,"surface_D":surface,"direct_summands":result}


def verify_bindings():
    line = Path(__file__).resolve().parent
    repo = line.parents[3]
    refs = {
        line / "round010.md":"c177ba68f492db46ed36bb1455a8f875af0295f09e25ea941684e6aa5ee6a3bb",
        line / "round012.md":"72af7fc83ad357c071da0f64b459ac44999aa20ff73aaa34630d223ecc51adb2",
        line / "round013-review-ruling-actions-and-boundary-covers.md":"1479a1ef4322fc1652c6540b3a86985248bce9bf92c69e637e4a81ad6eabc57d",
        repo / "archives/morrison-kawamata-cone/state/banana_ruling_actions_and_boundary_covers_boss3.md":"55849c75d43f7d2056303ded396447b1886b6efbb2c16e589600d59711fd90e1",
        repo / "research/runs/ultimate-boss3-20261129-independent/packet-full.json":"7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680"}
    for path, expected in refs.items():
        assert sha256(path.read_bytes()).hexdigest() == expected
    prefix=(line/"journal.md").read_bytes()[:48452]
    assert sha256(prefix).hexdigest()=="f70521b22457fcc26777c209faec4c48472e300dcc9d38aad24ea4ab9ca14a7a"


if __name__ == "__main__":
    verify_bindings()
    print(dumps({"lattice":census(), "stabilizer_sign_sizes":old_stabilizer(),
                 "geometry_arithmetic":low_degrees(),"jet_check":jets()}, indent=2, sort_keys=True))
