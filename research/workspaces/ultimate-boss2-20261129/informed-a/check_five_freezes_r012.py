"""Independent integer-coordinate checks for the three R011 banana manuscripts."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def twice_d8_roots():
    roots = list(s for s in product((-1, 1), repeat=8) if sum(s) % 4 == 0)
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            v = [0] * 8
            v[i], v[j] = a, b
            roots.append(tuple(v))
    assert len(set(roots)) == 240
    return roots


def incidence():
    a, b = (2, 1, 1, 1, 1, 0, 0, 0), (-2, 1, -1, 0, 0, 1, 1, 0)
    h = (a, b, add(a, b))
    roots = twice_d8_roots()
    levels = [{(0,) * 8} | {t for t in roots if dot(t, c) == 6} for c in h]
    candidates = set()
    for p, q in product(*levels[:2]):
        candidates.add((p, q, add(p, q)))
    for p, w in product(levels[0], levels[2]):
        candidates.add((p, sub(w, p), w))
    for q, w in product(levels[1], levels[2]):
        candidates.add((sub(w, q), q, w))
    triples, pairs = [], []
    for t in candidates:
        held = [t[i] in levels[i] for i in range(3)]
        if all(held):
            triples.append(t)
        else:
            k = held.index(False)
            # Labels in units of a half. This is 8 times the plane degree.
            if 3 * dot(t[k], t[k]) - 4 * dot(t[k], h[k]) == 8:
                pairs.append(t)
    assert [len(v) for v in levels] == [9, 9, 9]
    assert (len(triples), len(pairs)) == (18, 81)
    for i in range(3):
        for t in levels[i]:
            assert sum(v[i] == t for v in triples) == 2
            assert sum(v[i] == t for v in pairs) == 6
    # In any two distinct section triples there is a coordinate that stays disjoint.
    for t, u in combinations(triples + pairs, 2):
        assert any(dot(sub(t[i], u[i]), sub(t[i], u[i])) == 8 for i in range(3))
    print('27 levels of 3 colors, 18 triple and 81 pair sections, 2+6 per level; all 4851 pairs have a disjoint coordinate.')


def nearest(v):
    """Sum-zero A8 extension in units 1/18, all coordinate residues equal."""
    candidates = []
    for residue in (0, 6, 12):
        options = [[a for a in range(c - 18, c + 19) if a % 18 == residue] for c in v]
        for t in product(*options):
            if sum(t) == 0:
                d = dot(sub(t, v), sub(t, v))
                if d <= 324:
                    candidates.append((d, t))
    r = min(d for d, _ in candidates)
    return Fraction(r, 324), [t for d, t in candidates if d == r]


def rank(rows):
    rows = [list(map(Fraction, row)) for row in rows]
    if not rows:
        return 0
    r = 0
    for col in range(len(rows[0])):
        p = next((j for j in range(r, len(rows)) if rows[j][col]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for j in range(r + 1, len(rows)):
            factor = rows[j][col] / rows[r][col]
            rows[j] = [a - factor * b for a, b in zip(rows[j], rows[r])]
        r += 1
    return r


def triple(x, y):
    return (x, y, add(x, y))


def face_ranks(levels):
    raw = [[sub(t, lab[0]) for t in lab[1:]] for lab in levels]
    z = (0,) * 9
    joint = [t + z for t in raw[0]] + [z + t for t in raw[1]] + [t + t for t in raw[2]]
    return tuple(rank(g) for g in raw), rank(joint)


p = (-16,) + (2,) * 8
t0 = (-18,) + (0,) * 7 + (18,)
u0 = (-15,) + (3,) * 7 + (-6,)
v0 = (-6,) * 4 + (3,) * 4 + (12,)
rows = [
    ((-6,-6,-6,-3,3,3,3,6,6),t0,(-6,-6,-6,3,3,3,3,12,-6),(-15,3,3,3,3,3,3,-6,3),(-6,-6,-6,-6,3,3,3,12,3)),
    ((-6,-6,-6,-4,4,4,4,4,6),t0,(-6,-6,-6,0,6,6,6,6,-6),u0,v0),
    ((-8,-5,-5,-5,4,4,4,4,7),t0,(-12,-3,-3,-3,6,6,6,6,-3),u0,v0),
    ((-12,-2,-2,-2,-2,2,6,6,6),(-18,0,0,0,0,18,0,0,0),(-12,0,0,0,0,-6,6,6,6),(-15,3,3,3,3,-6,3,3,3),(-12,-3,-3,-3,-3,6,6,6,6))]


def identities():
    target = []
    for name, (x, t, y, u, v) in zip('ABCD', rows):
        cs = triple(p, x)
        ds, near = zip(*(nearest(c) for c in cs))
        target.append(near)
        assert face_ranks(near)[1] == 16
        r, ly = nearest(y)
        assert rank([sub(k, ly[0]) for k in ly[1:]]) == 8
        for z in triple(u, v):
            rd, ls = nearest(z)
            assert rd == 1 and rank([sub(k, ls[0]) for k in ls[1:]]) == 8
        # Block sums of weighted first moments, including the redundant third slot.
        blocks = {pair: [i for i in range(9) if (p[i] % 18, x[i] % 18) == pair]
                  for pair in zip([k % 18 for k in p], [k % 18 for k in x])}
        first, second = triple(t, y), triple(u, v)
        errors = []
        for j in range(3):
            e, f = sub(first[j], cs[j]), sub(second[j], cs[j])
            assert all(sum(e[i] + 2*f[i] for i in inds) == 0 for inds in blocks.values())
            a = (Fraction(dot(e, e),324) + ds[j] - (2 if j == 0 else r)) / 2
            b = (Fraction(dot(f, f),324) + ds[j] - 1) / 2
            assert a + 2*b == 0
            errors.append(str(a))
        print(name, tuple(map(str, ds)), face_ranks(near), 'free', str(r), 'surface offsets', ','.join(errors), 'blocks', tuple(map(len, blocks.values())))
    assert sorted((v % 18 for v in rows[3][0])) == sorted((6-a-b) % 18 for a,b in zip(p,rows[3][0]))
    return target


def face(target):
    a,b,c = [row[0] for row in rows[:3]]
    directions = sub(b,a), sub(c,a)
    shared = [sorted(set.intersection(*(set(v[i]) for v in target[:3]))) for i in range(3)]
    assert tuple(map(len, shared)) == (9,2,6) and face_ranks(shared) == ((8,1,5),14)
    roots = []
    for i,j in permutations(range(9),2):
        row=[0]*9
        row[i],row[j]=1,-1
        roots.append(tuple(row))
    for inds in combinations(range(9),3):
        for s in (-1,1):
            roots.append(tuple(s if j in inds else 0 for j in range(9)))
    assert len(set(roots)) == 240
    cuts=set()
    corners={(0,0),(1,0),(0,1),(-3,2)}
    for i in (1,2):
        for root in roots:
            h,k=(dot(root,w) for w in directions)
            rhs=18-dot(root,sub(triple(p,a)[i],shared[i][0]))
            assert all(h*r+k*s <= rhs for r,s in corners)
            div=gcd(gcd(abs(h),abs(k)),abs(rhs)) or 1
            cuts.add((h//div,k//div,rhs//div))
    desired={(0,-1,0),(1,1,1),(1,3,3),(-2,-3,0)}
    assert desired <= cuts
    print('Rank-14 face checked against 480 inequalities. Four actual supporting inequalities: -s<=0, r+s<=1, r+3s<=3, -2r-3s<=0.')
    xx=tuple(z-3*h+2*k for z,h,k in zip(a,*directions))
    assert all(nearest(a)[0] == Fraction(8,9) for a in triple(p, xx))
    assert any(v%18 != sub(xx,p)[0]%18 for v in sub(xx,p))


def polynomials():
    from sympy import symbols, simplify, factor, diff, integrate, Rational, sqrt
    z,u,s=symbols('z u s')
    h=(324-(54+81*u)*z)**2/(2*(324-81*u**2))
    opt=6*z/(6-z)
    assert simplify(diff(h,u).subs(u,opt)) == 0
    g=162-54*z-36*z**2
    assert simplify(h.subs(u,opt)-g) == 0
    f=81-integrate(g,(z,0,s))
    assert 30**3*f.subs(s,Rational(17,30))==1446
    assert f.subs(s,Rational(5671,10000))>0>f.subs(s,Rational(5672,10000))
    pol=486-648*s+54*s**2-1944*(15*s-12)**2
    assert simplify(pol+54*(8099*s**2-12948*s+5175)) == 0
    assert simplify(pol.subs(s,(6474+3*sqrt(39))/8099))==0
    print('g(z)=',g,'lower=',f,'upper=',factor(pol))


if __name__ == '__main__':
    incidence()
    face(identities())
    polynomials()
