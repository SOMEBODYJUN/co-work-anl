"""Exact finite checks for B022. The geometric all-curve proof is in the manuscript."""

from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys

import sympy as sp

sys.dont_write_bytecode = True
import check_smooth_graph_chamber_r021 as old


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LABELS = tuple(range(8))
OTHER = tuple(range(1, 8))
H, A, B = 0, 0, 0  # separate octad label sets
H1 = old.divisor(a=(1, 0, 0))
K0 = old.linear_sum([
    (1, old.P), (1, old.subset_generator(1, OTHER)),
    (1, old.subset_generator(2, OTHER)),
])
Q = old.linear_sum([(1, H1), (1, K0)])


def tests(line):
    f = old.facets(line)
    u = f["u", A, B]
    values = {("lambda",): -u, ("t",): f["t",]}
    values.update({("row", j): f["u", j, B] for j in OTHER})
    values.update({("col", k): f["u", A, k] for k in OTHER})
    values.update({("plane", l): f["d", l] + u for l in OTHER})
    for l, j in product(OTHER, repeat=2):
        values["v2", l, j] = f["e2", l, j]
        values["v3", l, j] = f["e3", l, j]
    return values


def coord_line(lam, t, depths, x, y, a2, a3):
    rows = tuple(tuple(-v for v in row) for row in (depths, x, y))
    wall = old.Divisor(0, (0, a2, a3), rows)
    return old.linear_sum([(1, wall), (t, old.P), (lam, Q)])


def class_generators():
    rays = [Q, old.P, old.H2, old.H3]
    for i, size in product(range(3), range(1, 8)):
        rays.extend(old.subset_generator(i, subset) for subset in combinations(OTHER, size))
    return rays


def basis():
    lines = [old.divisor(c=1), H1, old.H2, old.H3]
    lines.extend(old.divisor(exceptions=[(i, j, 1)]) for i, j in product(range(3), OTHER))
    return lines


def modular_rank(rows, prime=101):
    """A nonzero minor mod prime also certifies that minor over the rationals."""
    pivots = {}
    for row in rows:
        v = [n % prime for n in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                factor = pow(v[j], -1, prime)
                pivots[j] = [factor*n % prime for n in v[j:]]
                break
            factor = v[j]
            v[j:] = [(n-factor*p) % prime for n, p in zip(v[j:], pivots[j])]
    return len(pivots)


def verify_faces_and_rays():
    rays = class_generators()
    assert len(rays) == len(set(map(old.canonical, rays))) == 385
    keys = tuple(tests(Q))
    assert len(keys) == 121
    basis_degrees = [tests(line) for line in basis()]
    matrix = {k: [column[k] for column in basis_degrees] for k in keys}
    assert modular_rank(matrix.values()) == 25
    assert modular_rank([row for k, row in matrix.items() if k[0] == "plane"]) == 7
    for ray in rays:
        val = tests(ray)
        assert min(val.values()) >= 0
        # 24 independent vanishing forms in 25 dimensions certify extremality.
        assert modular_rank([row for k, row in matrix.items() if not val[k]]) == 24
    assert tests(Q)["lambda",] == 1 and sum(tests(Q).values()) == 1

    for key in keys:
        lam, t, slack2, slack3 = 2, 2, 2, 2
        depths, x, y = ([0]+[2]*7 for _ in range(3))
        if key[0] == "lambda":
            lam = 0
        elif key[0] == "t":
            t = 0
        elif key[0] == "plane":
            depths[key[1]] = 0
        elif key[0] == "row":
            x[key[1]] = 0
        elif key[0] == "col":
            y[key[1]] = 0
        elif key[0] == "v2":
            depths[key[1]], y[key[2]], slack2 = 3, 3, 0
        elif key[0] == "v3":
            depths[key[1]], x[key[2]], slack3 = 3, 3, 0
        point = coord_line(lam, t, depths, x, y, 2*(max(depths)+max(y))+slack2,
                           2*(max(depths)+max(x))+slack3)
        result = tests(point)
        assert result[key] == 0 and all(v > 0 for k, v in result.items() if k != key)
    print("Rank 25; 121 labelled single-facet interior witnesses; seven independent plane degrees.")
    print("385 distinct integral rays, each with active-normal rank 24 modulo 101.")


def check_projection(line):
    f, val = old.facets(line), tests(line)
    lam = val["lambda",]
    wall = old.linear_sum([(1, line), (-lam, Q)])
    wf = old.facets(wall)
    assert wf["u", A, B] == 0
    assert (min(val.values()) >= 0) == (lam >= 0 and min(wf.values()) >= 0)
    assert tests(old.canonical(line)) == val
    for j, k in product(OTHER, repeat=2):
        assert f["u", j, k] == val["row", j]+val["col", k]+lam
    for l in OTHER:
        assert f["d", l] == val["plane", l]+lam
        for j in OTHER:
            assert f["e2", l, B] == val["v2", l, j]+2*(val["col", j]+lam)
            assert f["e3", l, A] == val["v3", l, j]+2*(val["row", j]+lam)
    if min(val.values()) >= 0:
        old.decompose(wall)


def verify_projection():
    rng = Random(220121)
    rays = class_generators()
    examples = list(rays)
    for _ in range(180):
        line = old.linear_sum((rng.randrange(5), rng.choice(rays)) for _ in range(8))
        examples.append(old.shift(line, [rng.randrange(-5, 6) for _ in range(3)]))
        examples.append(old.Divisor(rng.randrange(-6, 7), tuple(rng.randrange(-5, 6) for _ in range(3)),
                                    tuple(tuple(rng.randrange(-4, 5) for _ in LABELS) for _ in range(3))))
    for line in examples:
        check_projection(line)
    signed = set()
    for pattern in product((-1, 0, 1), repeat=7):
        line = old.divisor(exceptions=[(0, l, v) for l, v in zip(OTHER, pattern)])
        signed.add(tuple(tests(line)["plane", l] for l in OTHER))
    assert len(signed) == 2187 and sum(0 not in v for v in signed) == 128
    print(f"{len(examples)} marked inputs passed the wall decomposition, all missing-degree identities and presentation invariance.")
    print("All 2,187 degree-sign vectors at the seven-plane target realized independently; 128 have no zero.")


def verify_geometry_arithmetic():
    t, u, d, H, f, e = sp.symbols("t u d H f e")
    assert sp.expand((d*H+u*f+u*e).subs(e, H-f)-(d+u)*H) == 0
    # Row graph with B' nonzero; recover the actual first-summand equations.
    z, b2, b3, c, v1, v2, h0, h1, h2 = sp.symbols("z b2 b3 c v1 v2 h0 h1 h2")
    v = sp.Matrix([1, v1, v2])
    quad = sp.Matrix([h0, h1, h2])
    q1 = z*v+quad
    rows = sp.Matrix.vstack(q1.T, (b2*q1).T, (b3*q1).T)
    for ir, ic in product(combinations(range(3), 2), repeat=2):
        assert sp.expand(rows.extract(ir, ic).det()) == 0
    chord = rows.subs({h0:c, h1:c*v1, h2:c*v2})
    assert (chord[:, 0]-(z+c)*sp.Matrix([1,b2,b3])).applyfunc(sp.expand) == sp.zeros(3,1)
    a2, a3, zz = sp.symbols("a2 a3 zz", nonzero=True)
    for a in (a2, a3):
        assert sp.cancel((a*zz)*(1/zz+c)-a*(1+c*zz)) == 0
    # Eliminate the interpolation variable to compute (T1) intersect (b2,b3).
    T1, w = sp.symbols("T1 w")
    intersection = sp.groebner([w*T1,(1-w)*b2,(1-w)*b3],w,T1,b2,b3,order="lex")
    eliminated = [p.as_expr() for p in intersection.polys if not p.as_expr().has(w)]
    left = sp.groebner(eliminated,T1,b2,b3,order="lex")
    right = sp.groebner([T1*b2,T1*b3],T1,b2,b3,order="lex")
    assert left == right
    print("Common-blowup surface degree, 3x3 Segre coordinates, both chord-coordinate patches and reduced special-fibre ideal verified.")


def verify_reviews():
    for stem, count in (("review_smooth_graph_chord_walls_r022",16),("review_relative_fermat_faces_units_r022",18)):
        rec = json.loads((HERE/(stem+".json")).read_bytes())
        freeze_path = ROOT/"research/runs/ultimate-boss2-20261129/studio/freezes"/rec["freeze_id"]/(rec["freeze_revision_pin"]+".json")
        raw = freeze_path.read_bytes()
        original = json.loads(raw)
        canonical = json.dumps(original,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
        assert sha256(canonical).hexdigest() == rec["freeze_revision_pin"]
        assert sha256(raw).hexdigest() == rec["freeze_raw_sha256"] and len(raw) == rec["freeze_bytes"]
        assert original["authors"] == rec["original_authors"]
        assert rec["reviewer_agent_id"] == "/root/boss2_execution_r022" and rec["reviewer_agent_id"] not in original["authors"]
        assert original["content_refs"] == rec["reviewed_content_refs"] and len(original["content_refs"]) == count
        assert original["artifact_ref"] == rec["artifact_ref"]
        artifact_bytes = (ROOT/original["artifact_ref"]["path"]).read_bytes()
        canonical_art = json.dumps(json.loads(artifact_bytes),sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
        assert sha256(canonical_art).hexdigest() == original["artifact_ref"]["revision_pin"]
        assert len(artifact_bytes) == rec["artifact_bytes"]
        for ref in [*rec["reviewed_content_refs"],rec["report_ref"]]:
            assert sha256((ROOT/ref["path"]).read_bytes()).hexdigest() == ref["sha256"]
        assert rec["independent"] and rec["evidence_level"] == "internal-independent" and rec["verdict"] == "approve"
    print("Both independent reviews bind their exact freeze/artifact revisions, reports and all 16/18 ordered content references.")


if __name__ == "__main__":
    verify_faces_and_rays()
    verify_projection()
    verify_geometry_arithmetic()
    verify_reviews()
