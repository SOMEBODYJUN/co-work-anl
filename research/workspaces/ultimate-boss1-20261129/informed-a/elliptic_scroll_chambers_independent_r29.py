"""Independent weighted-section counts, nilpotent fibres and integral character lifts."""
from itertools import product
from math import comb, gcd
import json

import sympy as sp


def base_sections(weights, bound):
    # x occurs at most once, owing to the monic relation, even with mixed w v^(N-1).
    h = [1] + [0] * bound
    for weight in weights[1:]:
        for m in range(weight, bound + 1):
            h[m] += h[m - weight]
    return [v + (h[m - weights[0]] if m >= weights[0] else 0) for m, v in enumerate(h)]


def wall_counts(d):
    h = base_sections([3, 2, 1, 1, 1] if d == 1 else [2, 1, 1, 1, 1], 100)
    assert all(v == m + 1 + d*comb(m + 2, 3) for m, v in enumerate(h))
    def on_scroll(k, l):
        return sum((i + 1) * h[i+l] for i in range(k + 1) if i+l >= 0)
    answers = []
    for x, y in [(2, -1), (2, 3), (3, -2), (3, 2), (1, 0), (0, 1)]:
        values = []
        for n in range(2, 16):
            k, l = n * (x+y), -n * y
            values.append(on_scroll(k, l) - on_scroll(k-2, l-1))
        differences = list(values)
        for _ in range(4):
            differences = [v - u for u, v in zip(differences, differences[1:])]
        volume = d * (11*x**4 + 12*x**3*y + (y**4 if y < 0 else 0))
        assert set(differences) == {volume}
        answers.append({"xi_D": [x, y], "h0_at_n_7": values[5], "fourth_difference": volume})
    return answers


def local_algebra():
    z, v, w, u, s, t = sp.symbols("z v w u s t")
    # A smooth germ over Q; keep the eliminated w in the ideal to test its contribution.
    # Quadratic terms below give the same conormal constraints at a general coefficient jet.
    out = []
    for direction in [None, 0, 2, -3]:
        scheme = [w + u + 2*s + z*u + v*s + u**2 + u*s + s**2]
        scheme += [a*b for a in [u,s] for b in [z,v,w,u,s]]
        if direction is not None:
            scheme.append(s-direction*u)
        basis = sp.groebner(scheme, w, s, u, v, z, order="lex")
        generators = [basis.reduce(a)[1] for a in (u,s)]
        coefficients = sp.Matrix([[g.coeff(c) for c in (u,s)] for g in generators])
        assert all(basis.reduce(gen*a)[1] == 0 for gen in generators for a in (u,s,z,v,w))
        rank = coefficients.rank()
        assert rank == (2 if direction is None else 1)
        assert all(basis.reduce(z**j*v**(6-j))[1] == z**j*v**(6-j) for j in range(7))
        out.append({"finite_chart_direction": direction, "embedded_dimension":rank,
                    "images_of_b_c": [str(g) for g in generators]})
    return out


def lift(row):
    a, b = row
    # A Bezout completion with fixed mod-two second row for each top-row residue.
    g, h, _ = sp.gcdex(sp.Integer(a), sp.Integer(b))
    c, d = -int(h), int(g)
    desired = (1, 0) if a % 2 == 0 else (0, 1)
    if (c % 2, d % 2) != desired:
        c, d = c+a, d+b
    out = sp.Matrix([[a,b],[c,d]])
    assert out.det() == 1 and (c%2, d%2) == desired
    return out


def elliptic_characters():
    target = {(0,1):(0,1), (1,0):(1,0), (1,1):(1,1)}
    forms = [sp.Matrix([[3,1],[1,2]]),sp.Matrix([[1,2],[2,4]])]
    count = 0
    examples = []
    for a, b in product(range(-12, 13), repeat=2):
        if gcd(a,b) != 1:
            continue
        base = target[a%2, b%2]
        p = lift(base).inv() * lift((a,b))
        assert p.det() == 1 and list(sp.Matrix([base])*p) == [a,b]
        assert [int(n)%2 for n in p] == [1,0,0,1]
        if (a,b) in [(2,5),(3,2),(-5,7)]:
            k = sp.Matrix([b,-a])
            examples.append({"row":[a,b], "level_two_matrix":[int(n) for n in p],
                             "restriction_degrees":[int((k.T*f*k)[0]) for f in forms]})
        count += 1
    shear = sp.Matrix([[1,1],[0,1]])
    assert list(sp.Matrix([[1,0]])*shear) == [1,1] and list(shear*sp.Matrix([1,0])) == [1,0]
    return {"integral_rows_verified": count, "sample_lifts": examples, "mod_two_shear":[1,1,0,1]}


if __name__ == "__main__":
    print(json.dumps({"weighted_section_algebra": {d: wall_counts(d) for d in (1,2)},
                      "fibre_after_elimination": local_algebra(), "character_actions": elliptic_characters()}, indent=2))
