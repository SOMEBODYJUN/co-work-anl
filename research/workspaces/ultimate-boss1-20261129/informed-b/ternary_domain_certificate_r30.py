"""Prove completeness of the finite ternary Dirichlet description by integer enumeration.

Run with no arguments for the reproducible numerical certificate. With --pieces,
also print the matrices generating every candidate chamber and their six energies.
Column triples represent integral maps on the fixed six edge vectors.
"""

from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt
import argparse
import json

E = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
EDGES = E + ((1, -1, 0), (1, 0, -1), (0, 1, -1))
XI = ((20, 1, 2), (1, 23, 3), (2, 3, 26))
INFINITY = float("inf")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def det(a, b, c):
    return dot(cross(a, b), c)


def combination(columns, v):
    return tuple(dot(row, v) for row in zip(*columns))


def energy(v):
    x, y, z = v
    return 20*x*x+23*y*y+26*z*z+2*x*y+4*x*z+6*y*z


def cost(columns):
    return tuple(energy(combination(columns, u)) for u in EDGES)


def leq(left, right):
    return all(a <= b for a, b in zip(left, right))


def trial_frontiers():
    # Trivial dual stabilizer up to central sign. Store one representative per cost.
    rows = {b: {} for b in product(range(2), repeat=3) if any(b)}
    vectors = [v for v in product((-1, 0, 1), repeat=3) if any(v)]
    for cols in product(vectors, repeat=3):
        if abs(det(*cols)) != 1:
            continue
        parity = tuple(v[0] % 2 for v in cols)
        c = cost(cols)
        canonical = min(cols, tuple(tuple(-x for x in v) for v in cols))
        assert rows[parity].setdefault(c, canonical) == canonical
    out = {}
    for parity, known in rows.items():
        front = {}
        for c in sorted(known, key=lambda v: (sum(v), v)):
            if not any(leq(p, c) for p in front):
                front[c] = known[c]
        out[parity] = front
    return out


def outside_boxes(frontier):
    # The complement of a union of upward orthants is a union of downward boxes.
    boxes = {(INFINITY,)*6}
    for low in sorted(frontier, key=lambda v: (sum(v), v)):
        split = set()
        for cap in boxes:
            if not leq(low, cap):
                split.add(cap)
                continue
            for j, value in enumerate(low):
                split.add(cap[:j]+(value-1,)+cap[j+1:])
        boxes = {x for x in split if not any(x != y and leq(x,y) for y in split)}
    return sorted(boxes)


@lru_cache(None)
def vectors_below(cap, parity):
    # The smallest Gershgorin lower bound is 17 times the squared Euclidean norm.
    n = isqrt(cap//17)
    return tuple(v for v in product(range(-n, n+1), repeat=3)
                 if v[0] % 2 == parity and gcd(*v) == 1 and energy(v) <= cap)


def extendible(vectors):
    if len(vectors) == 1:
        return gcd(*vectors[0]) == 1
    if len(vectors) == 2:
        return gcd(*cross(*vectors)) == 1
    return abs(det(*vectors)) == 1


def witness_in_box(cap, b):
    # Bounds on an independent sublist give a finite vector search, even with infinity
    # elsewhere. A unimodular completion of the graph edges is checked exactly.
    bounded = sorted((i for i, v in enumerate(cap) if v != INFINITY), key=cap.__getitem__)
    independent = []
    for i in bounded:
        candidate = [EDGES[j] for j in independent] + [EDGES[i]]
        if len(candidate) <= 3 and extendible(candidate):
            independent.append(i)
    domain = [EDGES[j] for j in independent]
    for rest in combinations(EDGES, 3-len(domain)):
        basis = domain + list(rest)
        if abs(det(*basis)) == 1:
            break
    else:
        raise AssertionError("failed to complete a graphic edge basis")
    a, u, v = basis
    denominator = det(a, u, v)
    coordinates = {}
    for i in bounded:
        edge = EDGES[i]
        c = tuple(x//denominator for x in (det(edge,u,v), det(a,edge,v), det(a,u,edge)))
        assert all(x == 0 for x in c[len(independent):])
        coordinates[i] = c[:len(independent)]
    options = [vectors_below(cap[i], dot(b, EDGES[i]) % 2) for i in independent]
    for images in product(*options):
        if not extendible(images):
            continue
        if all(energy(combination(images, coordinates[i])) <= cap[i] for i in bounded):
            # A primitive partial basis can be completed with the specified first-row
            # parity. Search increasing finite boxes; all other edge bounds have
            # already been tested because the bounded subspace is spanned by images.
            missing = basis[len(images):]
            radius = 0
            while True:
                radius += 1
                cube = list(product(range(-radius, radius+1), repeat=3))
                lists = [[z for z in cube if gcd(*z) == 1 and
                          z[0] % 2 == dot(b, edge) % 2] for edge in missing]
                for rest in product(*lists):
                    target = images + rest
                    if abs(det(*target)) != 1:
                        continue
                    cols = tuple(combination(target, tuple(s//denominator for s in
                                 (det(e,u,v), det(a,e,v), det(a,u,e)))) for e in E)
                    assert abs(det(*cols)) == 1 and tuple(z[0] % 2 for z in cols) == b
                    assert leq(cost(cols), cap)
                    return cols
    return None


def check(include_pieces=False):
    assert all(abs(det(*triple)) <= 1 for triple in combinations(EDGES, 3))
    assert all(energy(v) == dot(v, tuple(dot(r,v) for r in XI))
               for v in product(range(-2,3), repeat=3))
    assert min(row[i]-sum(abs(x) for j,x in enumerate(row) if i != j)
               for i,row in enumerate(XI)) == 17
    by_parity = []
    for parity, frontier in sorted(trial_frontiers().items()):
        initial = len(frontier)
        while True:
            boxes = outside_boxes(frontier)
            witnesses = [m for box in boxes if (m := witness_in_box(box, parity)) is not None]
            if not witnesses:
                break
            for matrix in witnesses:
                c = cost(matrix)
                if any(leq(p,c) for p in frontier):
                    continue
                frontier = {p:m for p,m in frontier.items() if not leq(c,p)}
                frontier[c] = min(matrix, tuple(tuple(-x for x in v) for v in matrix))
        row = {"first_row_mod_two": parity, "seed_frontier_size": initial,
               "nondominated_costs": len(frontier),
               "infeasible_maximal_complement_boxes": len(boxes)}
        if include_pieces:
            row["candidates"] = [{"columns": v, "six_costs": k}
                                 for k,v in sorted(frontier.items())]
        by_parity.append(row)
    return {"dual_gram": XI, "minimum_eigenvalue_lower_bound": 17,
            "edge_vectors": EDGES, "seven_cosets": by_parity,
            "total_nondominated_costs": sum(r["nondominated_costs"] for r in by_parity),
            "total_infeasible_maximal_complement_boxes": sum(
                r["infeasible_maximal_complement_boxes"] for r in by_parity),
            "boundary_coverage": "Every rational radical by the superbase energy proof in the manuscript."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pieces", action="store_true")
    print(json.dumps(check(parser.parse_args().pieces), indent=2))
