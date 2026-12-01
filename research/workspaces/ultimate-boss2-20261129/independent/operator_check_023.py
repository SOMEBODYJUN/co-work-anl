"""Different-author check of the geometric markings and numerical tests in I022."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

import numpy as np
import sympy as sp

from residual_lines_022 import PlaneSections, cross

HERE = Path(__file__).resolve().parent
Z = sp.zeros(8, 1)
E = [sp.eye(8)[:, j] for j in range(8)]
a = E[0]
e = [*E[1:5], Z, *E[5:]]
e.append(3*a-sum(e, Z))
deg = sp.Matrix([3, 1, 1, 1, 1, 1, 1, 1])
G = deg * deg.T - sp.diag(1, -1, -1, -1, -1, -1, -1, -1)
F = sp.eye(20)[:, 19]


def q(v):
    return (v.T*G*v)[0]/2


def matrices():
    lines = (HERE/"actual_operator_022.out").read_text().splitlines()
    result = []
    for label in ("U = pullback, y to x", "V = U^-1 = pushforward, x to y"):
        start = lines.index(label)+1
        result.append(sp.Matrix([[int(x) for x in row.split()] for row in lines[start:start+20]]))
    return result


def levels():
    triples = [list(range(j, j+3)) for j in (0, 3, 6)]
    h = [2*a-sum((e[i] for i in triple), Z) for triple in triples]
    b, T, delta = a-e[5], a-e[3], a-h[2]
    dst = dict(A0=(0, Z), AZ4=(0, T-b), AZ5=(0, T-e[5]-b))
    for i in range(9):
        dst[f"B{i}"] = 2, T-e[i]-b
        if i < 3:
            dst[f"AP{i}"] = 0, e[i]+delta-b
        if i > 5:
            dst[f"A{i}"] = 0, e[i]-b
    active = [i for i in range(9) if i != 4]
    positive = [e[i]-e[j] for i, j in combinations(active, 2)]
    for k, n in [(1, 3), (2, 6)]:
        positive.extend(k*a-sum((e[i] for i in v), Z) for v in combinations(active, n))
    positive.extend(-e[i] for i in active)
    roots = {tuple(sign*r) for r in positive for sign in (-1, 1)}
    assert len(roots) == 240
    center3 = a+h[2]-h[1]-3*e[3]
    near = [Z]+[sp.Matrix(r) for r in sorted(roots) if q(3*sp.Matrix(r)-center3) == 4]
    assert len(near) == 9 and sum(near, Z) == 3*center3
    for i, v in enumerate(near):
        dst[f"W{i}"] = 1, v
    src = {}
    for j, tr in enumerate(triples):
        for i in range(9):
            code = f"{j+1}{'J' if i in tr else 'E'}{i}"
            v = h[j]-a+e[i] if i in tr else e[i]
            src[code] = j, a-v if j == 2 else v
    for family in (src, dst):
        for j in range(3):
            row = [v for k, v in family.values() if k == j]
            assert len(row) == 9 and all(q(v-w) == 1 for v, w in combinations(row, 2))
    return src, dst


def point_sets(data):
    return [[v for j, v in data.values() if j == k] for k in range(3)]


def intersections(data):
    row = point_sets(data)
    gram = {}
    first, second = set(), set()
    for name, (i, x) in data.items():
        for other, (j, y) in data.items():
            if i == j:
                gram[name, other] = -12 if name == other else 0
                continue
            z = [None]*3
            z[i], z[j] = x, y
            k = 3-i-j
            z[k] = z[0]+z[1] if k == 2 else z[2]-z[1-k]
            plane = (sum(q(z[k]-t) for t in row[k])-8)/3
            assert plane.is_Integer
            gram[name, other] = 3*max(0, int(plane)-1)
            if plane <= 1:
                (second if plane else first).add(tuple(tuple(t) for t in z))
    assert (len(first), len(second)) == (18, 81)
    return gram, (sorted(first), sorted(second))


def labelings(data, grams):
    fixed = {"1E3":"W0", "3E3":"A0", "2J3":"B3"}
    fixed.update({f"2E{i}":f"AP{i}" for i in range(3)})
    fixed.update({f"3J{i}":f"B{i}" for i in (6, 7, 8)})
    colors = [{s:(list(fixed).index(s)+1 if s in fixed else 0) for s in data[0]},
              {t:(list(fixed.values()).index(t)+1 if t in fixed.values() else 0) for t in data[1]}]
    while True:
        profiles = [{s:(c[s], tuple(sorted((c[t], gram[s, t]) for t in d))) for s in d}
                    for c, d, gram in zip(colors, data, grams)]
        all_types = sorted(set(profiles[0].values()) | set(profiles[1].values()))
        new = [{s:all_types.index(value) for s, value in profile.items()} for profile in profiles]
        if len(set(new[0].values())) == len(set(colors[0].values())):
            colors = new
            break
        colors = new
    groups = [[sorted(s for s in d if c[s] == j) for j in sorted(set(colors[0].values()))]
              for d, c in zip(data, colors)]
    assert list(map(len, groups[0])) == list(map(len, groups[1]))
    found = []
    for choice in product(*(permutations(block) for block in groups[1])):
        mapping = {x:y for old, new in zip(groups[0], choice) for x, y in zip(old, new)}
        if all(grams[0][x, y] == grams[1][mapping[x], mapping[y]] for x in data[0] for y in data[0]):
            found.append(mapping)
    print("Stable paired color sizes", sorted(Counter(map(len, groups[0])).items()),
          "compatible permutations", len(found))
    assert len(found) == 2 and sum(found[0][x] == found[1][x] for x in found[0]) == 21
    return found


def independent_spans():
    chart = PlaneSections()
    # New chord samples; all are outside the grids used in I022.
    samples = []
    for r, h in product(range(13, 22), range(-8, -1)):
        pair = chart.lift(chart.points[3], [r, 1, h], (0, 1, 2), directions=True)
        if pair is not None and any(pair[0]):
            samples.append(pair)
        if len(samples) == 13:
            break
    for ids in combinations(range(len(samples)), 4):
        X = sp.Matrix.hstack(*(samples[i][0] for i in ids))
        Y = sp.Matrix.hstack(*(samples[i][1] for i in ids))
        if X.det() and Y.rank() == 4:
            rows = Y.T.rref()[1]
            for x, y in samples:
                c, ds = X.inv()*x, Y[rows, :].inv()*y[rows, :]
                if all(c) and all(ds):
                    emb = Y*sp.diag(*(u/v for u, v in zip(ds, c)))*X.inv()
                    break
            else:
                continue
            break
    assert all(sp.Matrix.hstack(emb*x, y).rank() == 1 for x, y in samples)
    pts = [emb*sp.Matrix([a*b for a in u for b in v])
           for u, v in [((144,41),(-9747,29140)),((-167,12),(-11913,310))]]
    def space(seq):
        cols = sp.zeros(9, 0)
        for x in seq:
            if x is not None and cols.row_join(x).rank() > cols.cols:
                cols = cols.row_join(x)
                if cols.cols == 4:
                    return cols
        raise AssertionError("missing spanning points")
    for j, k, expect in [(4,5,(8,8,9)),(5,4,(8,9,8))]:
        plane = cross(*(chart.points[i] for i in (3,4,5) if i != j))
        join = space(chart.lift(chart.points[i],[r,1,-Fraction(plane[0]*r+plane[1], plane[2])],(0,1,2))
                     for i in (6,8,7,4,3,5) for r in range(14,23))
        exc = space(chart.lift(chart.points[k],[r,1,h],(2,1,0))
                    for r, h in product(range(13,22),range(-8,-1)))
        span = sp.Matrix.hstack(join, exc)
        ranks = span.rank(), *(span.row_join(p).rank() for p in pts)
        print("New projective samples", f"2J{j},3E{k}", ranks)
        assert ranks == expect


def prime(j, v):
    p, r = [(1,0),(0,1),(1,1)][j]
    return sp.Matrix([p*p, p*r, r*r, *(p*v), *(r*v), q(v)-1])


class Cubic:
    def __init__(self, data, centers):
        self.names = [s for j in range(3) for s,(k,v) in data.items() if j == k]
        rows = point_sets(data)
        self.third = np.array([[[int(q(x+y-z)-1) for z in rows[2]] for y in rows[1]]
                               for x in rows[0]], dtype=object)
        self.tests = [np.array([[int(q(sp.Matrix(point[j])-data[s][1])-1)
                                 for s in self.names for j in [data[s][0]]] for point in family],
                               dtype=object) for family in centers]

    def cube(self, w, f):
        A, B, C = w.reshape((3,9))
        sa, sb, sc = sum(A), sum(B), sum(C)
        repeated = A@A*(sb+sc) + B@B*(sa+sc) + C@C*(sa+sb)
        triple = A@((self.third@C)@B)
        return -3*repeated+6*triple+6*f*(sa*sb+sb*sc+sc*sa)


def audit():
    src, dst = levels()
    (gx, ix), (gy, iy) = (intersections(d) for d in (src,dst))
    matches = labelings((src,dst), (gx,gy))
    independent_spans()
    actual, = [match for match in matches if match["3E5"] == "AZ4"]
    U, V = matrices()
    X, Y = [{s:prime(j,v) for s,(j,v) in d.items()} for d in (src,dst)]
    assert all(V*X[s] == Y[actual[s]] for s in X)
    Lx, Ly = (sum(values.values(), sp.zeros(20,1))/3 for values in (X,Y))
    assert U*F == 4*Lx-F and V*F == 4*Ly-F
    cols = sp.Matrix.hstack(*(X[s] for s in X), F)
    idx = cols.rref()[1]
    base = cols[:,idx]
    target = sp.Matrix.hstack(*(Y[actual[s]] for s in X), 4*Ly-F)[:,idx]
    assert V == target*base.inv() and U == base*target.inv() and V*U == sp.eye(20)
    assert all(z.is_Integer for z in U) and all(z.is_Integer for z in V) and base.det() != 0
    assert U.det() == V.det() == 1
    print("Alternate original-column indices", list(idx), "signed determinants", base.det(), target.det())
    P, R = Cubic(src,ix), Cubic(dst,iy)
    names = list(X)
    assert idx[-1] == 27
    n = 20
    x_mat = np.zeros((27,n),dtype=object)
    y_mat = np.zeros((27,n),dtype=object)
    for j, i in enumerate(idx[:-1]):
        x_mat[P.names.index(names[i]),j] = 1
        y_mat[R.names.index(actual[names[i]]),j] = 1
    y_mat[:,19] = 4
    c2 = 12*(sp.eye(20)[0,:]-sp.eye(20)[1,:]+sp.eye(20)[2,:])
    Dc = base.copy()
    Dc[:,19] *= 3
    diff = np.array(c2*(V-sp.eye(20))*Dc, dtype=object).ravel()
    # Direct diagonal evaluations, not tensor-array comparison.
    e20 = np.eye(n,dtype=object)
    inputs = [row for row in e20]
    inputs += [e20[i]+sign*e20[j] for i,j in combinations(range(n),2) for sign in (-1,1)]
    inputs += [e20[i]+e20[j]+e20[k] for i,j,k in combinations(range(n),3)]
    for t in inputs:
        x,y = x_mat@t,y_mat@t
        f = 3*t[19]
        dx = np.concatenate(tuple(c@x+f for c in P.tests))
        dy = R.tests[0]@y-f
        assert R.cube(y,-f)-P.cube(x,f) == -sum(dx**3)-9*(3*f)**3+sum(dy**3)
        assert diff@t == 2*(sum(dx)+27*f-sum(dy))
    beta6 = sp.Matrix([[1,-4,-5,6,7,7,7,0,0,0,0,9,4,4,4,0,0,0,0,0]])
    trace = sp.eye(20)[0,:]+sp.eye(20)[2,:]
    assert beta6*(U-sp.eye(20)) == 6*trace and beta6*(sp.eye(20)-V) == 6*trace*V
    assert (beta6*F)[0] == 0 == (beta6*U*F)[0] and (trace*U*F)[0] == 48
    print("Complete degree-three polarization grid", len(inputs), "linear dimension", n)
    print("27 strict images, integral inverse operators, both fiber images, flop signs, weight and beta checked.")


if __name__ == "__main__":
    audit()
