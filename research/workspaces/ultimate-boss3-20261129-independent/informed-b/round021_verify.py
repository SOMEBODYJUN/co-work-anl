"""Exact lattice and Cartier arithmetic for the B21 elliptic fibre-degree test."""
from collections import Counter, deque
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(c, vector):
    return tuple(c * x for x in vector)


def surface_pair(u, v):
    return u[0] * v[0] - dot(u[1:], v[1:])


def height(u, v):
    return -surface_pair(u, v)


UNIT = tuple(tuple(int(i == j) for j in range(10)) for i in range(10))
H, O = UNIT[0], UNIT[9]
F = (3,) + (-1,) * 9
A = add(*UNIT[1:4])
N = add(H, scale(-1, UNIT[4]))
C1 = add(scale(2, A), scale(2, F), scale(-1, N))
C2 = scale(2, N)


def mu(x):
    n = surface_pair(F, x)
    return add(x, scale(-n, O), scale(-n - surface_pair(x, O), F))


S = (scale(Q(1, 4), mu(C1)), scale(Q(1, 4), mu(C2)))
R = [add(H, scale(-1, A))]
R += [add(UNIT[i], scale(-1, UNIT[i + 1])) for i in range(1, 8)]
CARTAN = [[height(x, y) for y in R] for x in R]


def gram(P, x, y):
    p, b, q = P
    return p * height(x[0], y[0]) + b * (height(x[0], y[1]) + height(x[1], y[0])) + q * height(x[1], y[1])


def binary(G, P=(2, 1, 3)):
    a, b, c, d = G
    p, t, q = P
    return (p*a*a + 2*t*a*c + q*c*c,
            p*a*b + t*(a*d+b*c) + q*c*d,
            p*b*b + 2*t*b*d + q*d*d)


def column_action(a, b, c, d, x):
    return (add(scale(a, x[0]), scale(b, x[1])),
            add(scale(c, x[0]), scale(d, x[1])))


def schur(P):
    p, b, q = P
    return Q(5*p - 4*b + 4*q, 8)


def geometric_height(P, m, k):
    p, b, q = P
    left = add(scale(p+b, O), m[0], scale(k+p+q+b, F))
    right = add(scale(q+b, O), m[1])
    return surface_pair(C1, left) + surface_pair(C2, right) - 4*b


def check_geometry():
    assert [surface_pair(C, x) for C in (C1, C2) for x in (F, O)] == [4, 2, 4, 0]
    assert (height(S[0], S[0]), height(S[0], S[1]), height(S[1], S[1])) == (Q(7,4), 1, 1)
    assert add(scale(2, S[0]), S[1]) == mu(A)
    g = (2, 1, -1, 0)
    w = (add(R[0], R[2]), scale(-1, R[4]))
    theta = (add(scale(Q(3,8), R[3]), R[4]), scale(Q(-7,9), R[6]))
    for P in ((2, 1, 3), (Q(33,16), Q(15,16), Q(47,16)), (3, -1, 4)):
        p, b, q = P
        m = column_action(p, b, b, q, theta)
        k = Q(-3,7)
        I = k - gram(P, theta, theta) / 2
        gs = column_action(*g, S)
        residual = tuple(add(t, scale(-1,v), scale(-1,s)) for t,v,s in zip(theta,w,gs))
        Pprime = binary(g, P)
        pw = column_action(p, b, b, q, w)
        mprime = column_action(g[0], g[2], g[1], g[3],
                               tuple(add(t,scale(-1,v)) for t,v in zip(m,pw)))
        kprime = k - sum(height(x,y) for x,y in zip(m,w)) + Q(gram(P,w,w),2)
        lhs = geometric_height(Pprime,mprime,kprime)
        assert lhs == 4 * (I + schur(Pprime) + gram(P,residual,residual)/2)


def inverse(M):
    rows = [[Q(t) for t in row] + [Q(i==j) for j in range(len(M))] for i,row in enumerate(M)]
    for i in range(len(M)):
        k = next(j for j in range(i,len(M)) if rows[j][i])
        rows[k], rows[i] = rows[i], rows[k]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(len(M)):
            if i != j:
                z = rows[j][i]
                rows[j] = [a-z*b for a,b in zip(rows[j],rows[i])]
    return [r[len(M):] for r in rows]


def orbit():
    seed = tuple(height(mu(C1),r) for r in R)
    start = tuple(x%4 for x in seed)
    seen, queue = {start}, deque([start])
    while queue:
        v = queue.popleft()
        for i, row in enumerate(CARTAN):
            z = tuple((x-v[i]*y)%4 for x,y in zip(v,row))
            if z not in seen:
                seen.add(z)
                queue.append(z)
    dual = inverse(CARTAN)
    assert all(x.denominator == 1 for row in dual for x in row)
    def norm(lab):
        return dot(lab,[dot(r,lab) for r in dual])
    parity = Counter(tuple(x%2 for x in v) for v in seen)
    isotropic = {v for v in product((0,1),repeat=8) if any(v) and norm(v)%4 == 0}
    assert set(parity) == isotropic and Counter(parity.values()) == {112:135}
    assert len(seen)==15120 and all(tuple((-x)%4 for x in v) in seen for v in seen)
    assert all(any(x%2 for x in v) for v in seen)
    marks = (3,2,4,6,5,4,3,2)
    highest = add(*(scale(n,r) for n,r in zip(marks,R)))
    assert height(highest,highest)==2 and all(height(highest,r)>=0 for r in R)
    vertex_norms = [dual[i][i]/n**2 for i,n in enumerate(marks)]
    assert max(vertex_norms) == 1
    return {"seed_labels":seed, "orbit_size":len(seen), "parity_count":len(parity),
            "order_four_lifts_per_parity":112, "unit_alcove_squared_radii":list(map(str,vertex_norms)),
            "sorted_residue_bytes_sha256":sha256(b"".join(bytes(v) for v in sorted(seen))).hexdigest()}


def binary_cert():
    best = {}
    near = []
    for g in product(range(-4,5),repeat=4):
        a,b,c,d = g
        if abs(a*d-b*c)!=1:
            continue
        P = binary(g)
        key = ((a+2*b)%4,(c+2*d)%4)
        v = int(8*schur(P))
        if key not in best or v < best[key][0]:
            best[key] = (v, [g])
        elif v == best[key][0]:
            best[key][1].append(g)
        if P[0] == 2*P[1] and P[0] <= 3:
            near.append(g)
    assert len(best)==12 and max(val for val,_ in best.values())==42
    assert Counter(val for val,_ in best.values()) == {18:2,19:4,31:4,42:2}
    assert all(len(items)==2 for _,items in best.values())
    assert len(near)==4 and all(binary(g)==(2,1,3) for g in near)
    # Contragredient action on 8C (use transposes) fixes all four stabilizer matrices.
    for a,b,c,d in near:
        assert binary((a,c,b,d),(5,-2,4))==(5,-2,4)
    return {"costs":[{"residue":key,"eight_times_cost":entry[0],"attaining_matrices":entry[1]}
                     for key,entry in sorted(best.items())], "surviving_zero_binary_words":sorted(near)}


def base_checks():
    corners=list(product((0,1),repeat=3))
    def data(c):
        e=Q(1+sum(c),2)
        return e,2*e-sum(x*x for x in c)
    assert all(data(v)[1]==1 for v in corners)
    assert data((Q(1,2),)*3)[1]==Q(7,4)
    assert sum(data(v)[0].denominator==1 for v in corners)==4
    assert Q(31,32)*Q(7,8)==Q(217,256)
    assert Q(22,7)+Q(5,6)<4 and Q(87,16)<Q(11,2)
    return {"distinct_cubes_mod_translations":15120, "integral_slots":4*15120,
            "uniform_base_square_lower_bound_in_box":"217/256",
            "sharp_volume_degree_limits_at_P5":["3","21/4"]}


if __name__=="__main__":
    check_geometry()
    print(json.dumps({"binary":binary_cert(),"markings":orbit(),"geometry":base_checks()},indent=2,sort_keys=True))
