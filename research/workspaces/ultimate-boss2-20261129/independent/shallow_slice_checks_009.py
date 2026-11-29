"""Exact A8 coordinates for E8 order-three holes and their full slices."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, gcd


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def classify_residues():
    least = {}
    representatives = {}
    for c in range(3):
        entries = [t for t in range(-8, 9) if t % 3 == c]
        for v in combinations_with_replacement(entries, 9):
            if sum(v) or dot(v, v) > 72:
                continue
            counts = tuple(sum((t-c)//3 % 3 == j for t in v) for j in range(3))
            n = max(counts, counts[1:]+counts[:1], counts[2:]+counts[:2])
            assert dot(v, v) % 9 == 0
            key = c, n
            length = dot(v, v)//9
            if length < least.get(key, 100):
                least[key] = length
                representatives[key] = v
    total = 0
    for n in sorted({n for c, n in least}):
        row = tuple(least[c, n] for c in range(3))
        orbit_size = factorial(9) // reduce(lambda a, b: a*factorial(b), n, 1)
        if n[0] == n[1] == n[2]:
            orbit_size //= 3
        total += 3*orbit_size
        print('residue', n, row, 'per fractional part', orbit_size)
    assert total == 3**8
    return {key: representatives[key] for key in least if least[key] == 8}


def nearest(z):
    # z and t in units of one ninth. The true radius is at most one.
    ranked = []
    for residue in (0, 3, 6):
        entries = [[n for n in range(zi-9, zi+10) if n % 9 == residue] for zi in z]
        for t in product(*entries):
            if sum(t):
                continue
            square = sum((i-j)**2 for i, j in zip(t, z))
            if square <= 81:
                ranked.append((square, t))
    minimum = min(v for v, _ in ranked)
    return F(minimum, 81), {t for v, t in ranked if v == minimum}


def two_shallow(representatives):
    u = (-8,)+(1,)*8
    for key, v in sorted(representatives.items()):
        lengths, levels = zip(*(nearest(z) for z in (u, v, tuple(a+b for a, b in zip(u, v)))))
        triples = [(a, b, tuple(i+j for i, j in zip(a, b))) for a, b in product(levels[0], levels[1])
                   if tuple(i+j for i, j in zip(a, b)) in levels[2]]
        degrees = []
        for i, group in enumerate(levels):
            multiplicities = Counter(t[i] for t in triples)
            degrees.append(sorted(Counter(multiplicities[t] for t in group).items()))
        print('two shallow', key, 'third', str(lengths[2]), 'sizes', tuple(map(len, levels)),
              'triples', len(triples), 'degrees', degrees)


def original_normals():
    roots = []
    for i, j in permutations(range(9), 2):
        r = [0]*9
        r[i], r[j] = 1, -1
        roots.append(tuple(r))
    for i, j, k in combinations(range(9), 3):
        for sign in (1, -1):
            r = [0]*9
            r[i] = r[j] = r[k] = sign
            roots.append(tuple(r))
    assert len(roots) == 240
    return roots


def exact_rank(vectors):
    basis = {}
    for vector in vectors:
        row = [x-vector[-1] for x in vector[:-1]]
        for pivot, b in sorted(basis.items()):
            if row[pivot]:
                row = [b[pivot]*a - row[pivot]*c for a, c in zip(row, b)]
                g = reduce(gcd, row, 0)
                if g:
                    row = [a//g for a in row]
        if any(row):
            basis[next(i for i, x in enumerate(row) if x)] = row
            if len(basis) == 8:
                return 8
    return len(basis)


def clip(vertices, row, offset, bit):
    # Points are homogeneous (nine coordinates in the sum-zero plane, denominator).
    # masks store all previous active inequalities, including initial simplex facets.
    items = list(vertices.items())
    values = [offset*p[-1]-dot(row, p) for p, _ in items]
    positive = [i for i, v in enumerate(values) if v > 0]
    negative = [i for i, v in enumerate(values) if v < 0]
    kept = {p: (mask | bit if v == 0 else mask)
            for (p, mask), v in zip(items, values) if v >= 0}
    if not positive or not negative:
        return kept
    on_wall = {}
    for index, (p, mask) in enumerate(items):
        while mask:
            wall = mask & -mask
            on_wall[wall] = on_wall.get(wall, 0) | (1 << index)
            mask ^= wall
    for i in positive:
        p, pi = items[i]
        for j in negative:
            q, qi = items[j]
            common = pi & qi
            if common.bit_count() < 7:
                continue
            active = common
            possible = (1 << len(items))-1
            while active and possible.bit_count() > 2:
                wall = active & -active
                possible &= on_wall[wall]
                active ^= wall
            if possible.bit_count() != 2:
                continue
            raw = [values[i]*a - values[j]*b for a, b in zip(q, p)]
            g = reduce(gcd, raw, 0)
            v = tuple(a//g for a in raw)
            kept[v] = common | bit
    return kept


def slice_vertices(d, roots):
    # 9d are the listed integers. The combined root rows in the ambient plane
    # read 9 r.y <= 9 + min(0,r.(9d)).
    blocks = [[i for i, t in enumerate(d) if t == level] for level in sorted(set(d))]
    wedge = []
    for block in blocks:
        for i, j in zip(block, block[1:]):
            r = [0]*9
            r[i], r[j] = 1, -1
            wedge.append((tuple(r), 0))
    all_rows = [(tuple(9*a for a in r), 9+min(0, dot(r, d))) for r in roots]
    symmetric = [(r, b) for r, b in all_rows
                 if all([r[i] for i in block] == sorted(r[i] for i in block) for block in blocks)]
    # Start with the simplex y_i >= -2. Radius one places the desired polytope
    # strictly inside it. Its vertex at position j misses just facet j.
    vertices = {tuple(16 if i == j else -2 for i in range(9)) + (1,):
                ((1 << 9)-1) ^ (1 << j) for j in range(9)}
    for i, (row, bound) in enumerate(wedge+sorted(symmetric, key=lambda x: x[1])):
        vertices = clip(vertices, row, bound, 1 << (9+i))
    genuine = Counter()
    for v in vertices:
        assert sum(v[:-1]) == 0
        active = []
        for row, b in all_rows:
            val = b*v[-1]-dot(row, v)
            assert val >= 0
            if not val:
                active.append(row)
        if exact_rank(active) < 8:
            continue
        distances = (F(dot(v[:-1], v[:-1]), v[-1]**2),
                     sum(F(9*x-di*v[-1], 9*v[-1])**2 for x, di in zip(v, d)))
        face_ranks = (exact_rank([r for r in roots if dot(r, v) == v[-1]]),
                      exact_rank([r for r in roots if 9*dot(r, v) == (9+dot(r, d))*v[-1]]))
        genuine[tuple(sorted(zip(distances, face_ranks)))] += 1
    return len(wedge)+len(symmetric), len(vertices), genuine


def deep_slice_certificate(pair):
    u = [F(5, 9)] + [1-x/2 for x in pair]
    discriminant = 2*sum(a*b for a, b in combinations(u, 2))-sum(a*a for a in u)
    return discriminant-2*min(u)


def main():
    two_shallow(classify_residues())
    roots = original_normals()
    hist = Counter()
    for c in (2, 5, 8):
        for d in combinations_with_replacement([i for i in range(-18, 19) if i % 9 == c], 9):
            if sum(d) or dot(d, d) > 324:
                continue
            rows, count, genuine = slice_vertices(d, roots)
            print('slice', d, 'rows', rows, 'wedge vertices', count, 'genuine', sum(genuine.values()), flush=True)
            for k, n in sorted(genuine.items()):
                print('  ', *(f'{s}/{rank}d' for s, rank in k), n, flush=True)
            hist.update(genuine)
    print('All distance types and Hodge margins')
    for k, n in sorted(hist.items()):
        print(*(f'{s}/{rank}d' for s, rank in k), n,
              'margin', deep_slice_certificate([s for s, _ in k]))


if __name__ == '__main__':
    main()
