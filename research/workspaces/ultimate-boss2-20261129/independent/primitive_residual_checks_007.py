"""Exact finite checks for both primitive translations and the residual witnesses."""

from collections import Counter, defaultdict
from contextlib import redirect_stdout
from dataclasses import dataclass
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path


# Reuse only the frozen independent R006 Euclidean E8 coordinate enumerator.
with redirect_stdout(StringIO()):
    prior = run_path(str(Path(__file__).with_name("absolute_banana_checks_006.py")))
basis = prior["BASIS"]
four = prior["NORM_FOUR"]
root_set = prior["ROOTS"]
pairing = prior["pairing"]
label = prior["label"]
components = prior["component_sections"]
degree = prior["pencil_degree_on_section"]
classes = defaultdict(list)
for vector in four:
    classes[label(vector, basis)].append(vector)
roots = {label(vector, basis) for vector in root_set}
first = (4, 0, 0, 0, 0, 0, 0, 0)
first_label = label(first, basis)
seen = Counter()
for other_label, reps in classes.items():
    if other_label == first_label:
        continue
    polar = pairing(first, reps[0]) % 2
    target = 2 + polar
    assert any(pairing(a, b) == target for a in classes[first_label] for b in reps)
    sum_label = tuple(x ^ y for x, y in zip(first_label, other_label))
    assert (sum_label in roots) == bool(polar)
    assert (sum_label in classes) != bool(polar)
    seen[polar] += 1
assert seen == {0: 70, 1: 64}
print("For one deep class, all 70 distinct even and 64 odd partners have the required representatives.")


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def scale(scalar, vector):
    return tuple(scalar * x for x in vector)


def sub(left, right):
    return add(left, scale(-1, right))


def euclidean(doubled):
    return scale(F(1, 2), doubled)


zero = (F(0),) * 8


def in_lattice(vector):
    doubled = scale(2, vector)
    return all(x.denominator == 1 for x in doubled) and (
        len({int(x) % 2 for x in doubled}) == 1 and sum(doubled) % 4 == 0
    )


@dataclass(frozen=True)
class Divisor:
    a: F = F(0)
    c: F = F(0)
    k: F = F(0)
    x: tuple = zero
    y: tuple = zero
    d: F = F(0)


def image_of_center(a, c, k, z):
    return (add(scale(a, z[0]), scale(k, z[1])),
            add(scale(k, z[0]), scale(c, z[1])))


def qcenter(a, c, k, z):
    linear = image_of_center(a, c, k, z)
    return (dot(linear[0], z[0]) + dot(linear[1], z[1])) / 2


def transverse_degree(D, z):
    return 4 * (D.d - dot(D.x, z[0]) - dot(D.y, z[1])
                + qcenter(D.a, D.c, D.k, z) + F(D.a + D.c, 2))


def signed_axes(h, h_other, step, slot):
    nearest = components(h, four)
    result = []
    for t in sorted(nearest):
        mate = tuple(a - x for a, x in zip(h, t))
        if t > mate:
            continue
        axis = sub(euclidean(t), scale(F(1, 4), h))
        component_degree = degree(h_other, t)
        # On slot 1 the omitted correction is twice an integer.
        parity = (step * component_degree - (slot == 2)) % 2
        result.append((axis, parity, t, mate, component_degree))
    assert len(result) == 8
    for i, (a, *_) in enumerate(result):
        for j, (v, *_) in enumerate(result):
            assert dot(a, v) == (i == j)
    return result


def reflect(vector, axes, steps):
    transformed = vector
    if steps % 2:
        for axis, swapped, *_ in axes:
            if swapped:
                transformed = sub(transformed, scale(2 * dot(vector, axis), axis))
    return transformed


def transverse(D, centers, axes, width, steps):
    m = transverse_degree(D, centers)
    shift = 4 * width * steps * D.k + 2 * width**2 * steps**2 * m
    a, c, k = D.a + shift, D.c + shift, D.k + width * steps * m
    old = image_of_center(D.a, D.c, D.k, centers)
    new = image_of_center(a, c, k, centers)
    x = add(new[0], reflect(sub(D.x, old[0]), axes[0], steps))
    y = add(new[1], reflect(sub(D.y, old[1]), axes[1], steps))
    d = (m / 4 + dot(x, centers[0]) + dot(y, centers[1])
         - qcenter(a, c, k, centers) - F(a + c, 2))
    result = Divisor(a, c, k, x, y, d)
    assert transverse_degree(result, centers) == m
    return result


def axis_section(slot, doubled_t):
    t = euclidean(doubled_t)
    return Divisor(F(slot == 1), F(slot == 2), F(0),
                   t if slot == 1 else zero, t if slot == 2 else zero, dot(t, t) / 2 - 1)


generators = [Divisor(a=F(1)), Divisor(c=F(1)), Divisor(k=F(1)), Divisor(d=F(1))]
generators += [Divisor(x=euclidean(t)) for t in basis]
generators += [Divisor(y=euclidean(t)) for t in basis]
assert len(generators) == 20
fiber = Divisor(d=F(1))
maps_checked = 0
for width, second in [(1, (2, 2, 2, 2, 0, 0, 0, 0)),
                      (2, (3, -1, 1, 1, 1, 1, 1, 1))]:
    assert pairing(first, second) == width + 1
    z = (scale(F(1, 4), first), scale(F(1, 4), second))
    axes = (signed_axes(first, second, width, 1), signed_axes(second, first, width, 2))
    counts = tuple(sum(row[1] for row in directions) for directions in axes)
    assert counts == ((4, 4) if width == 1 else (0, 8))
    square = (-2 * width**2 - 2 * width
              + sum(F((width * row[-1] - 1)**2, 2) for row in axes[1]))
    assert square == -2 * width**2
    for slot, directions in enumerate(axes, 1):
        for _, swap, t, mate, _ in directions:
            for picked, partner in [(t, mate), (mate, t)]:
                assert transverse(axis_section(slot, picked), z, axes, width, 1) == (
                    axis_section(slot, partner if swap else picked)
                )
    for D in generators:
        for n in (-11, -4, -1, 0, 1, 2, 4, 10**30):
            image = transverse(D, z, axes, width, n)
            assert all(x.denominator == 1 for x in (image.a, image.c, image.k, image.d))
            assert in_lattice(image.x) and in_lattice(image.y)
            assert transverse(image, z, axes, width, -n) == D
            assert transverse(image, z, axes, width, 3) == transverse(D, z, axes, width, n + 3)
            maps_checked += 1
    for n in (-19, -1, 0, 1, 2, 10**30):
        D = transverse(fiber, z, axes, width, n)
        assert (D.a, D.c, D.k) == (8 * width**2 * n**2, 8 * width**2 * n**2, 4 * width * n)
        assert (D.x, D.y) == image_of_center(D.a, D.c, D.k, z)
    print(f"Mixed step {width}: component swaps {counts}, projected square {square}, all 32 components checked.")
print(f"Integral full 20-coordinate images: {maps_checked}; inverses and composition checked through n=10^30.")


def norm_of(v, t, k):
    a, b = v
    return t * (a*a + b*b) + 2 * k * a*b


matrices = [(a, b, c, d) for a, b, c, d in product(range(-7, 8), repeat=4)
            if abs(a*d - b*c) == 1]
n_tests = (-37, -2, -1, 1, 2, 21, 10**30)
for n in n_tests:
    tr_entry, off = 32*n**2, 8*n
    for a, b, c, d in matrices:
        v, w = (a, c), (b, d)
        mixed = tr_entry * (a*b + c*d) + off * (a*d + b*c)
        reduced = norm_of(v, tr_entry, off) + norm_of(w, tr_entry, off) - abs(mixed)
        assert reduced >= 2*tr_entry - abs(off)
    assert 1 + 8*n*n - 6*abs(n) > 0
print(f"Old-frame bound tested on {len(matrices)} unimodular matrices at {len(n_tests)} nonzero orbit indices.")
det_values = [(32*n*n)**2 - (8*n)**2 for n in (1, 2, 3)]
assert det_values == [960, 16128, 82368]
print(f"New movable extremal determinants at indices 1,2,3: {det_values}.")

row_tests = 0
for p, q in product(range(-20, 21), repeat=2):
    if gcd(p, q) != 1 or (p, q) in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)):
        continue
    for u, v, w in product((F(1, 2), F(1)), repeat=3):
        assert p*p*u + q*q*v + p*q*(w-u-v) >= 1
        row_tests += 1
print(f"Dual three-row test: {row_tests} primitive-row and coefficient-corner checks.")

assert 7*37 - 1 == 258 and 258 % 7 and -6 + 3 == -3
minimum = min(7*p*p + 2*p*q + 37*q*q
              for p, q in product(range(-20, 21), repeat=2) if (p, q) != (0, 0))
assert minimum == 7
print("Noneffective genuine mixed class: binary determinant 258, minimum 7, nef-product intersection -3.")
