"""Enumerate the even ruling pairs, their plane markings and integral actions.

Python 3, standard library. The exact norm-ball routine is imported from the
pinned round011_verify.py. An optional UTF-8 JSONL catalog includes a word
of simple reflections carrying the fixed geometric prototype to each pair.
"""
import argparse
import hashlib
import json
from collections import Counter, deque
from pathlib import Path

from round011_verify import add, meet, minus, scale, surface_ball


def reflection(vector, number):
    if number < 7:
        result = list(vector)
        i = number + 1
        result[i], result[i + 1] = result[i + 1], result[i]
        return tuple(result)
    c = vector[0] - sum(vector[1:4])
    return tuple(value + c if i < 4 else value for i, value in enumerate(vector))


def parity(vector):
    return sum((value % 2) << i for i, value in enumerate(vector))


def simple_coefficients(vector):
    # r_i=E_i-E_(i+1), r_8=H-E_1-E_2-E_3, in dH-sum a_iE_i.
    d = vector[0]
    residual = [a - d if j < 3 else a for j, a in enumerate(vector[1:])]
    assert sum(residual) == 0
    return tuple(-sum(residual[:i]) for i in range(1, 8)) + (d,)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def basis_rows():
    return [tuple(int(i == j) for i in range(20)) for j in range(20)]


def simple_pairings(v):
    return tuple(v[i + 1] - v[i] for i in range(1, 8)) + (sum(v[1:4]) - v[0],)


def translate(x, w1, w2):
    p, b, q = x[:3]
    m1, m2 = x[3:11], x[11:19]
    t1, t2 = simple_coefficients(w1), simple_coefficients(w2)
    k = x[19] - dot(m1, simple_pairings(w1)) - dot(m2, simple_pairings(w2))
    norm = -p * meet(w1, w1) - 2*b * meet(w1, w2) - q * meet(w2, w2)
    assert norm % 2 == 0
    return (p, b, q) + add(m1, scale(-p, t1), scale(-b, t2)) + add(
        m2, scale(-b, t1), scale(-q, t2)) + (k + norm // 2,)


def apply_power(x, n, data):
    h, linear, quad = data
    degree = dot(h, x)
    return add(x, scale(n * degree, linear), scale(n * x[1] + n*n * degree, quad))


def action_data(alpha, beta):
    # Coordinates are p,b,q; eight coefficients in each E8 simple basis; k.
    aa, bb = simple_coefficients(alpha), simple_coefficients(beta)
    ip = -meet(alpha, beta)
    na, nb = -meet(alpha, alpha), -meet(beta, beta)
    assert not ((na % 4) or (nb % 4) or (ip % 2))
    h = (2 + na // 2, ip, 2 + nb // 2) + scale(-2, simple_pairings(alpha) +
                                                     simple_pairings(beta)) + (4,)
    linear = (0, 2, 0) + bb + aa + (ip // 2,)
    quad = (8, 0, 8) + scale(4, aa + bb) + (na + nb - 8,)
    return h, linear, quad


def check_columns(alpha, beta, matrices):
    h, linear, quad = action_data(alpha, beta)
    assert dot(h, linear) == dot(h, quad) == 0
    assert linear[1] == 2 and quad[1] == 0
    for j, x in enumerate(basis_rows()):
        degree, mixed = h[j], x[1]
        y = add(x, scale(degree, linear), scale(degree + mixed, quad))
        assert dot(h, y) == degree
        assert all((y[i] - x[i]) % 2 == 0 for i in range(3))
        assert y[0] + y[2] == x[0] + x[2] + 16 * (degree + mixed)
        # Check the inverse and second power on every integral column.
        assert add(y, scale(-degree, linear), scale(degree - y[1], quad)) == x
        assert add(y, scale(degree, linear), scale(degree + y[1], quad)) == add(
            x, scale(2 * degree, linear), scale(4 * degree + 2 * mixed, quad))
        matrices.update((",".join(map(str, y)) + "\n").encode())


def geometric_prototype():
    # Independent basis and slice-intersection calculation on the two K3s.
    zero = (0,) * 10
    line = (1,) + (0,) * 9
    e = {i: tuple(-int(j == i) for j in range(10)) for i in range(1, 10)}
    f = (3,) + (1,) * 9
    o = e[9]
    da, db = minus(line, e[1]), minus(scale(2, line), add(*(e[i] for i in range(2, 6))))
    alpha = minus(minus(da, scale(2, o)), scale(2, f))[:9]
    beta = minus(minus(db, scale(2, o)), scale(2, f))[:9]

    def absolute(l=zero, r=zero, diagonal=0):
        t = r[9]
        return add(l, scale(t, f)) + minus(r, scale(t, f)) + (diagonal,)

    def old(x):
        l, r, d = x[:10], x[10:20], x[20]
        def mw(v):
            degree = meet(f, v)
            return simple_coefficients(minus(minus(v, scale(degree, o)),
                                             scale(meet(o, v) + degree, f))[:9])
        return (meet(f, l) + d, -d, meet(f, r) + d) + mw(l) + mw(r) + (meet(o, l) + meet(o, r) - d,)

    def slice(x, y, first):
        l, r, d = x[:10], x[10:20], x[20]
        a, b, t = y[:10], y[10:20], y[20]
        rule = da if first else db
        if not first:
            l, r, a, b = r, l, b, a
        return (meet(rule, l) * (meet(f, b) + t) + meet(rule, a) * (meet(f, r) + d)
                + 2 * meet(r, b) + t * meet(rule, r) + d * meet(rule, b) - 2 * d * t)

    A, B = absolute(da), absolute(r=db)
    delta = absolute(diagonal=1)
    v = add(scale(2, minus(delta, absolute(e[1]))), *(absolute(e[i]) for i in range(2, 6)),
            *(scale(-1, absolute(r=e[i])) for i in range(6, 10)))
    u = [absolute(e[i]) for i in range(2, 10)]
    w = [absolute(r=e[i]) for i in (1, 6, 7, 8, 9)]
    w += [absolute(r=minus(line, add(e[2], e[i]))) for i in (3, 4, 5)]
    for components, first in ((w, True), (u, False)):
        for i, component in enumerate(components):
            assert slice(component, v, first) == 0
            for j, other in enumerate(components):
                assert slice(component, other, first) == -2 * int(i == j)
        assert slice(v, v, first) == -8
    h, linear, quad = action_data(alpha, beta)
    original = ([absolute(line)] + [absolute(e[i]) for i in range(1, 10)] +
                [absolute(r=line)] + [absolute(r=e[i]) for i in range(1, 9)] + [delta])
    for x in original + u + w + [A, B]:
        ox = old(x)
        dh = 2 * (meet(da, x[:10]) + meet(db, x[10:20]) + x[20])
        assert dh == dot(h, ox)
        for n in range(-3, 4):
            actual = add(x, scale(-n * dh, v), scale(n * slice(x, v, True) + 4 * n*n * dh, B),
                         scale(n * slice(x, v, False) + 4 * n*n * dh, A))
            claimed = add(ox, scale(n * dh, linear), scale(n * ox[1] + n*n * dh, quad))
            assert old(actual) == claimed
            if x in u + w + [A, B]:
                assert actual == x
    return alpha, beta


def catalog(output=None):
    alpha0, beta0 = geometric_prototype()
    ball = surface_ball(4)
    vectors = sorted(ball[4])
    size = len(vectors)
    index = {v: i for i, v in enumerate(vectors)}
    residues = [parity(v) for v in vectors]
    maps = [tuple(index[reflection(v, s)] for v in vectors) for s in range(8)]
    start = index[alpha0] * size + index[beta0]
    parent = bytearray([255]) * (size * size)
    parent[start] = 254
    queue = deque([start])
    representatives, lifts, differences = {}, Counter(), Counter()
    visited_first = set()
    count = 0
    while queue:
        pair = queue.popleft()
        i, j = divmod(pair, size)
        key = residues[i], residues[j]
        lifts[key] += 1
        representatives[key] = min(representatives.get(key, pair), pair)
        difference = minus(vectors[i], vectors[j])
        differences[key + (index[difference],)] += 1
        visited_first.add(i)
        count += 1
        for s, images in enumerate(maps):
            neighbour = images[i] * size + images[j]
            if parent[neighbour] == 255:
                parent[neighbour] = s
                queue.append(neighbour)
    assert len(visited_first) == size == 2160
    neighbours = sum(meet(alpha0, v) == -2 for v in vectors)
    assert count == size * neighbours == 604800
    assert set(lifts.values()) == {64}
    assert set(differences.values()) == {4}
    per_pair = Counter((a, b) for a, b, _ in differences)
    assert set(per_pair.values()) == {16}
    per_first = Counter(a for a, b in representatives)
    assert len(per_first) == 135 and set(per_first.values()) == {70}
    # Independent finite quadratic space, now in simple-root coordinates.
    edges = [(i, i+1) for i in range(6)] + [(2, 7)]
    def quadratic(w):
        return (w.bit_count() + sum((w >> i) & (w >> j) & 1 for i, j in edges)) % 2
    singular = [w for w in range(1, 256) if quadratic(w) == 0]
    binary_counts = Counter(sum(a != b and quadratic(a ^ b) == 0 for b in singular)
                            for a in singular)
    assert binary_counts == {70: 135}
    catalog_hash, matrices = hashlib.sha256(), hashlib.sha256()
    length_count = Counter()
    for (ra, rb), pair in sorted(representatives.items()):
        word = []
        i, j = divmod(pair, size)
        a, b = vectors[i], vectors[j]
        while (s := parent[i * size + j]) != 254:
            word.append(s)
            i, j = maps[s][i], maps[s][j]
        word.reverse()
        a1, b1 = alpha0, beta0
        for s in word:
            a1, b1 = reflection(a1, s), reflection(b1, s)
        assert (a1, b1) == (a, b)
        length_count[len(word)] += 1
        record = dict(residues=[ra, rb], alpha=a, beta=b, simple_reflections=[s + 1 for s in word])
        line = (json.dumps(record, separators=(",", ":")) + "\n").encode()
        catalog_hash.update(line)
        if output is not None:
            output.write(line)
        check_columns(a, b, matrices)
    # Displaced graph marking: arbitrary even pair in the prototype's residues.
    for s, t in ((0, 2), (3, 1), (-2, 4)):
        root1, root2 = (0, -1, 1, 0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 0, 0, 0, 0, 0)
        mu, nu = add(alpha0, scale(2*s, root1)), add(beta0, scale(2*t, root2))
        check_columns(mu, nu, hashlib.sha256())
        w1, w2 = scale(-s, root1), scale(-t, root2)
        for x in basis_rows():
            inverse_x = translate(x, scale(-1, w1), scale(-1, w2))
            assert translate(inverse_x, w1, w2) == x
            for n in (-2, -1, 1, 2):
                conjugate = translate(apply_power(inverse_x, n, action_data(alpha0, beta0)), w1, w2)
                assert conjugate == apply_power(x, n, action_data(mu, nu))
    return dict(norm_four_vectors=size, neighbours_at_inner_product_two=neighbours,
                normalized_ordered_pairs=count, order_parametrized_types=len(representatives),
                unordered_types=len(representatives)//2, ordered_diagonal_marked_types=8*len(representatives),
                differences_per_ordered_pair=16, simultaneous_sign_types_per_ordered_pair=8,
                normalized_pairs_per_exact_difference=4, equal_residues=len(singular),
                independent_binary_even_neighbours=70, maximum_planar_word_length=max(length_count),
                integral_columns_per_type=20, inverse_and_group_law_columns=20*len(representatives),
                geometry_prototype_columns=20, selected_component_columns=16,
                geometric_prototype_slice_squares=[-8,-8], displaced_graph_column_checks=60, actual_old_conjugacy_power_checks=240,
                ordered_catalog_sha256=catalog_hash.hexdigest(), integral_columns_sha256=matrices.hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, help="write the canonical JSONL with all plane words")
    args = parser.parse_args()
    if args.catalog:
        with args.catalog.open("wb") as stream:
            result = catalog(stream)
    else:
        result = catalog()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
