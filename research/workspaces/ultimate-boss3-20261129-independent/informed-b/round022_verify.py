"""Exact arithmetic certificates for the B22 old-curve jet and volume bounds."""
from fractions import Fraction as Q
from itertools import product
import json


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def mul(c, x):
    return tuple(c*t for t in x)


def pair(x, y):
    return x[0]*y[0] - dot(x[1:], y[1:])


def e8(x, y):
    return -pair(x, y)


E = tuple(tuple(int(i == j) for j in range(10)) for i in range(10))
H, O = E[0], E[9]
F = (3,) + (-1,)*9
A = add(*E[1:4])
N = add(H, mul(-1, E[4]))
root = add(E[5], mul(-1, E[6]))
old_zero = mul(0, O)


def mu(x):
    n = pair(F, x)
    return add(x, mul(-n, O), mul(-n-pair(x, O), F))


def weights(P):
    p, b, q = P
    return p-b, q-b, b


def gram(P, w):
    p, b, q = P
    u, v = w
    return p*e8(u, u) + 2*b*e8(u, v) + q*e8(v, v)


def curve(x, w):
    P, m, k = x
    return k-sum(e8(u, v) for u, v in zip(m, w))+Q(gram(P, w), 2)


def translate(x, w):
    P, (u, v), k = x
    p, b, q = P
    i, j = w
    return P, (add(u, mul(-p, i), mul(-b, j)), add(v, mul(-b, i), mul(-q, j))), curve(x, w)


def I(x):
    (p, b, q), (u, v), k = x
    return k-Q(q*e8(u, u)-2*b*e8(u, v)+p*e8(v, v), 2*(p*q-b*b))


def K(P):
    p, b, q = P
    a, d, c = weights(P)
    return Q(a+d+c, 2)+Q(a*d*c, 2*(p*q-b*b))


def volume_cubic(x):
    p, b, q = x[0]
    return 6*(p*q-b*b)*(I(x)+K(x[0]))


def intersection_cubic(x):
    (p, b, q), (u, v), k = x
    l = add(mul(p+b, O), u, mul(k+p+q+b, F))
    r = add(mul(q+b, O), v)
    a = pair(F, l)
    d = pair(F, r)
    return (3*(pair(l, l)*d+pair(r, r)*a) - 3*b*pair(add(l, r), add(l, r))
            - 3*b*b*(a+d) + 12*b**3)


def check_cubic():
    # The scaled difference is a multivariate polynomial. The proof in the text
    # supplies the formal identity; these checks also keep surface signs visible.
    r, s = add(E[1], mul(-1, E[2])), add(E[3], mul(-1, E[4]))
    checks = 0
    for p, b, q in product((Q(31,16), Q(2), Q(33,16)),
                           (Q(15,16), Q(1), Q(17,16)),
                           (Q(47,16), Q(3), Q(49,16))):
        P = p, b, q
        for u, v, k in ((r, s, Q(7,5)), (add(r, s), mul(Q(-3,7), r), Q(-2,9))):
            x = P, (u, v), k
            assert volume_cubic(x) == intersection_cubic(x)
            assert I(translate(x, (r, s))) == I(x)
            assert curve(translate(x, (r, s)), (root, r)) == curve(x, (add(root, r), add(r, s)))
            checks += 1
    return checks


def inverse(matrix):
    n = len(matrix)
    rows = [[Q(y) for y in row]+[Q(i==j) for j in range(n)] for i, row in enumerate(matrix)]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                t = rows[j][i]
                rows[j] = [x-t*y for x, y in zip(rows[j], rows[i])]
    return [r[n:] for r in rows]


def e8_alcove():
    simple = (add(H, mul(-1, A)),) + tuple(add(E[i], mul(-1, E[i+1])) for i in range(1,8))
    M = [[e8(a,b) for b in simple] for a in simple]
    marks = (3,2,4,6,5,4,3,2)
    high = add(*(mul(n,r) for n,r in zip(marks, simple)))
    assert e8(high, high) == 2 and all(e8(high, r)>=0 for r in simple)
    dual = inverse(M)
    norms = [dual[i][i]/(n*n) for i,n in enumerate(marks)]
    assert norms.count(1) == 1 and max(x for x in norms if x<1)==Q(8,9)
    # The norm-one alcove vertex is half a norm-four lattice vector.
    assert marks[norms.index(1)]==2 and all(v.denominator==1 for v in dual[norms.index(1)])
    return norms


def deep_cluster():
    def vertex(k):
        return tuple(Q(i<k) for i in range(8))
    def middle(x):
        return sum(x[1:7])
    simplex = [vertex(k) for k in range(9)]
    points = {v for v in simplex if middle(v)<=3}
    for a,b in product(simplex,repeat=2):
        if middle(a)<3<middle(b):
            t = (3-middle(a))/(middle(b)-middle(a))
            points.add(add(mul(1-t,a),mul(t,b)))
    assert len(points)==21
    vals = [sum(y*y for y in x)+1-2*x[0]+2*(1-x[0]) for x in sorted(points)]
    assert max(vals)==3
    return {"sorted_half_simplex_vertices":len(points),"endpoint_twice_offset":2,
            "maximum_after_subtracting_square":max(vals),
            "vertex_values":vals}


def radius_bound(P):
    p, b, q = P
    t = q-b*b/p
    L = b*(1-b/p)
    r = 3*L/(8*t)
    bound = p+t-L/4+9*L*L/(64*t)
    assert p+t*(1-2*r/3+r*r)==p-L+t*(1+r)**2==bound
    assert 2*K(P)==p+t-L*L/t
    assert 2*K(P)-bound==L/4*(1-73*L/(16*t))
    return L/t,bound,K(P)-bound/2


def lattice_constants():
    P = tuple(map(Q,(2,1,3)))
    assert radius_bound(P)==(Q(1,5),Q(2809,640),Q(7,1280))
    maxratio = max(radius_bound(v)[0] for v in product((Q(31,16),Q(33,16)),
                           (Q(15,16),Q(17,16)),(Q(47,16),Q(49,16))))
    assert maxratio==Q(136,631) < Q(16,73)
    Lmin = Q(105,248)
    gap = Lmin/8*(1-Q(73,16)*maxratio)
    c = Q(1,1200)
    eta = c**3/72
    mesh = Q(1,2**48)
    h = 2*mesh
    assert gap==Q(2205,2503808) and gap-c>Q(1,25000)>57*h
    assert (6000+171*c*c)*h<c**3/2
    assert Q(87,16)*6 < 36
    return {"central_squared_cover_upper":radius_bound(P)[1],"central_half_gap":radius_bound(P)[2],
            "box_max_L_over_t":maxratio,"box_half_gap_lower":gap,"common_jet":c,
            "box_lower_height_thickness":eta,"guaranteed_volume_lower":c**3/2,
            "ambient_grid_spacing":mesh,"ambient_cube_lipschitz_bound":6000}


def six_jets():
    P = tuple(map(Q,(2,1,3)))
    u, v = mu(A), mu(N)
    x = P, (u, add(u, mul(Q(1,2),v))), Q(2)
    y = translate(x,(old_zero,root))
    assert I(x)==I(y)==Q(-12,5)
    pairs = [(mu(E[i]),mu(E[j])) for i in (1,2,3) for j in (1,2,3) if i!=j]
    assert all(curve(x,w)==-1 and curve(y,w)==2 for w in pairs)
    # Both parameter axes and their sum have three fibres of two points each.
    from collections import Counter
    coord = ((lambda a,b:a),(lambda a,b:b),add)
    assert all(sorted(Counter(f(*w) for w in pairs).values())==[2,2,2] for f in coord)
    c1, c2 = add(mul(2,A),mul(2,F),mul(-1,N)), mul(2,N)
    def h(z):
        (p,b,q),(m1,m2),k=z
        return 4*k+6*p+4*q+2*b-e8(m1,mu(c1))-e8(m2,mu(c2))
    assert h(x)==0 and h(y)==12
    rows=[]
    for t, jet in ((Q(1,100),Q(19,20)),(Q(1,25),Q(17,20))):
        z = P,tuple(add(mul(1-t,a),mul(t,b)) for a,b in zip(x[1],y[1])),(1-t)*x[2]+t*y[2]
        d = 1-3*t
        cubic = volume_cubic(z)
        assert I(z)==Q(-12,5)+3*t*(1-t) and cubic==intersection_cubic(z)
        assert all(curve(z,w)==-d for w in pairs)
        assert h(z)==12*t<=(1-t)/2
        full=cubic+6*d**3
        buffered=cubic+6*(3*d*jet**2-2*jet**3)
        assert full==36*t+72*t*t-162*t**3
        step=Q(1,10**7)
        # For the endpoint-box certificates weights are A_1/3, A_2/3 per occupied fibre.
        assert 1-4*step/3>jet and 2-4*step>2*jet
        assert d-57*step>jet and buffered>(6000+6*3*57)*step
        if t==Q(1,100):
            assert cubic+5<0 and full==Q(183519,500000)
        rows.append(dict(t=t,old_invariant=I(z),cube=cubic,actual_B21_degree=h(z),
                         six_negative_degrees=-d,joint_volume_lower=full,
                         box_jet=jet,box_center_lower=buffered,box_radius=step))
    return rows


def serial(x):
    if isinstance(x,Q):
        return str(x)
    raise ValueError(type(x))


if __name__=="__main__":
    print(json.dumps({"cubics_and_translations":check_cubic(),"squared_alcove_radii":e8_alcove(),
                      "deep_hole_cluster":deep_cluster(),"uniform_geometry":lattice_constants(),
                      "six_curve_certificates":six_jets()},indent=2,sort_keys=True,default=serial))
