"""Incidence of the three E8 shallow simplices and exact flop invariants."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product


def add(a, b):
    return tuple(i + j for i, j in zip(a, b))


def sub(a, b):
    return tuple(i - j for i, j in zip(a, b))


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def twice_roots():
    values = set()
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            r = [0] * 8
            r[i], r[j] = a, b
            values.add(tuple(r))
    values.update(s for s in product((-1, 1), repeat=8) if sum(s) % 4 == 0)
    return values


h1 = (2, 1, 1, 1, 1, 0, 0, 0)
h2 = (-2, 1, -1, 0, 0, 1, 1, 0)
hh = (h1, h2, add(h1, h2))
rr = twice_roots()
zero = (0,) * 8
tt = []
for h in hh:
    assert dot(h, h) == 8 and sum(h) % 2 == 0
    assert max(dot(t, h) for t in rr) == 6
    nearest = {zero} | {t for t in rr if dot(h, t) == 6}
    assert len(nearest) == 9
    assert all(dot(sub(t, u), sub(t, u)) == 8 for t, u in combinations(nearest, 2))
    assert tuple(sum(t[i] for t in nearest) for i in range(8)) == tuple(6*x for x in h)
    tt.append(nearest)
assert all(any((a * i + b * j) % 3 for i, j in zip(h1, h2))
           for a, b in product(range(3), repeat=2) if (a, b) != (0, 0))
print("Three order-three shallow points of mod-three span two; all three nearest sets are regular eight-simplices of size nine.")


def plane_degree(h, doubled_s):
    return F(3 * dot(doubled_s, doubled_s), 8) - F(dot(h, doubled_s), 2)


negative = {(a, b, add(a, b)) for a in tt[0] for b in tt[1] if add(a, b) in tt[2]}
assert len(negative) == 18
for i in range(3):
    assert set(Counter(v[i] for v in negative).values()) == {2}
print("The 18 negative section triples are incident to exactly two triples at each of the 27 nearest levels.")

null = set()
for i, j in combinations(range(3), 2):
    k = 3 - i - j
    for a, b in product(tt[i], tt[j]):
        slots = [None] * 3
        slots[i], slots[j] = a, b
        slots[k] = add(a, b) if k == 2 else sub(slots[2], slots[1 - k])
        val = plane_degree(hh[k], slots[k])
        if val == 1:
            null.add(tuple(slots))
for i in range(3):
    for t in tt[i]:
        active = [v for v in null if v[i] == t]
        assert len(active) == 6
        for v, u in combinations(active, 2):
            slot = (i + 1) % 3
            diff = sub(v[slot], u[slot])
            assert dot(diff, diff) == 8
assert len(null) == 81
print("The 81 null sections have two nearest slots and third plane degree one. Each support contains six mutually disjoint null sections.")

multiplicities = [tuple(m) for m in combinations_with_replacement(range(6), 7)
                  if sum(m) == 12 and sum(a*a for a in m) == 24 and m[0] > 0]
assert multiplicities == [(1, 1, 1, 2, 2, 2, 3)]
cube = 27 * 9 * 2
fiber_square = 2*(18**2-9**2) - 18*3**2
c2 = 27 * (12-2*2)
assert (cube, fiber_square, c2, cube - 3*fiber_square) == (486, 324, 216, -486)
print("Flopped invariants: P^3=486, P^2 F=324, c2.P=216, P^2(P-3F)=-486.")
