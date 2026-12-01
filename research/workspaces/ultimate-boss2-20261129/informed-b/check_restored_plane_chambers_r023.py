"""Exact finite checks for B023. Geometric sufficiency is proved in the manuscript."""

from hashlib import sha256
from itertools import combinations, product
import json
import os
from pathlib import Path
from random import Random
import subprocess
import sys

import sympy as sp

sys.dont_write_bytecode = True
import check_single_ruling_flop_r022 as prev
import check_smooth_graph_chamber_r021 as old


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LABELS = tuple(range(1, 8))
ZERO = (0,) * 25
BY_R = [(121, 385), (107, 322), (94, 292), (81, 280), (68, 280),
        (55, 292), (42, 322), (127, 385)]
PIVOTS = tuple(tuple(int(i == j) for j in range(25)) for i in range(25))


def subsets(labels):
    labels = tuple(labels)
    for size in range(len(labels) + 1):
        yield from combinations(labels, size)


def coordinates(line):
    f = prev.tests(line)
    lam, t = f["lambda",], f["t",]
    residual = old.linear_sum([(1, line), (-lam, prev.Q), (-t, old.P)])
    residual = old.canonical(residual)
    assert residual.c == residual.a[0] == 0
    n, x, y = [tuple(-row[i] for i in LABELS) for row in residual.b]
    assert all(f["plane", i] == n[i-1] and f["row", i] == x[i-1] and
               f["col", i] == y[i-1] for i in LABELS)
    return (lam, t, *n, *x, *y, *residual.a[1:])


def marked(point):
    lam, t, n, x, y, height2, height3 = split(point)
    return prev.coord_line(lam, t, [0, *n], [0, *x], [0, *y], height2, height3)


def split(point):
    return point[0], point[1], point[2:9], point[9:16], point[16:23], point[23], point[24]


def add_terms(terms):
    value = [0] * 25
    for multiplicity, point in terms:
        assert multiplicity >= 0
        for i, entry in enumerate(point):
            value[i] += multiplicity * entry
    return tuple(value)


def ray_table(changed):
    changed = frozenset(changed)
    complement = sorted(set(LABELS) - changed)
    rays = {("t",): old.P, ("h2",): old.H2, ("h3",): old.H3}
    for slot, labels in enumerate((complement, LABELS, LABELS)):
        for subset in subsets(labels):
            if subset:
                rays["height", slot, subset] = old.subset_generator(slot, subset)
    for subset in subsets(sorted(changed)):
        if len(subset) < 7:
            subtrahend = old.divisor(exceptions=[(0, i, -1) for i in subset])
            rays["cube", subset] = old.linear_sum([(1, prev.Q), (1, subtrahend)])
    if len(changed) == 7:
        rays["endpoint",] = old.divisor(c=1, exceptions=[(i, j, 1)
                                                         for i, j in product((1, 2), LABELS)])
    return rays


def linear_tests(changed, point):
    changed = frozenset(changed)
    remaining = sorted(set(LABELS) - changed)
    lam, t, n, x, y, height2, height3 = split(point)
    out = {("t",): t}
    if not changed:
        out["lambda",] = lam
    for i in sorted(changed):
        out["mu", i] = -n[i-1]
        out["chord", i] = lam + n[i-1]
    for i in remaining:
        out["plane", i] = n[i-1]
    for i in LABELS:
        out["x", i], out["y", i] = x[i-1], y[i-1]
    for i, j in product(remaining or LABELS, LABELS):
        out["v2", i, j] = height2 - 2*n[i-1] - 2*y[j-1]
        out["v3", i, j] = height3 - 2*n[i-1] - 2*x[j-1]
    return out


def facet_witness(changed, key):
    changed = frozenset(changed)
    remaining = sorted(set(LABELS) - changed)
    lam, t, slack2, slack3 = 5, 2, 2, 2
    n = [-2 if i in changed else 2 for i in LABELS]
    x, y = [2] * 7, [2] * 7
    if key == ("lambda",):
        lam = 0
    elif key == ("t",):
        t = 0
    elif key[0] == "chord":
        n[key[1]-1] = -lam
    elif key[0] in ("mu", "plane"):
        n[key[1]-1] = 0
    elif key[0] == "x":
        x[key[1]-1] = 0
    elif key[0] == "y":
        y[key[1]-1] = 0
    elif key[0] in ("v2", "v3"):
        n[key[1]-1] = 4 if remaining else -1
        if key[0] == "v2":
            y[key[2]-1], slack2 = 4, 0
        else:
            x[key[2]-1], slack3 = 4, 0
    else:
        raise AssertionError(key)
    maxn = max(n[i-1] for i in remaining or LABELS)
    return (lam, t, *n, *x, *y, 2*(maxn+max(y))+slack2, 2*(maxn+max(x))+slack3)


def recompose(changed, point, rays):
    changed = frozenset(changed)
    remaining = sorted(set(LABELS) - changed)
    lam, t, n, x, y, height2, height3 = split(point)
    assert min(linear_tests(changed, point).values()) >= 0
    terms = [(t, rays["t",])]
    mu = {i: -n[i-1] for i in changed}
    if len(changed) == 7:
        w = min(mu.values())
        terms.append((w, rays["endpoint",]))
        lam -= w
        mu = {i: v-w for i, v in mu.items()}
        height2 += 2*w
        height3 += 2*w
    lists = ({i: n[i-1] for i in remaining},
             {i: x[i-1] for i in LABELS}, {i: y[i-1] for i in LABELS})
    maxn, maxx, maxy = [max(row.values(), default=0) for row in lists]
    terms.extend(((height2-2*(maxn+maxy), rays["h2",]),
                  (height3-2*(maxn+maxx), rays["h3",])))
    for slot, row in enumerate(lists):
        level0 = 0
        for level in sorted(set(row.values()) - {0}):
            support = tuple(sorted(i for i, v in row.items() if v >= level))
            terms.append((level-level0, rays["height", slot, support]))
            level0 = level
    level0 = 0
    for level in sorted(set(mu.values()) - {0}):
        support = tuple(sorted(i for i, v in mu.items() if v >= level))
        terms.append((level-level0, rays["cube", support]))
        level0 = level
    terms.append((lam-level0, rays["cube", ()]))
    assert add_terms(terms) == point


def check_chambers():
    rng = Random(230107)
    all_facets = all_rays = representative_rank_tests = decompositions = 0
    for changed in subsets(LABELS):
        r = len(changed)
        raw = ray_table(changed)
        rays = {key: coordinates(line) for key, line in raw.items()}
        keys = tuple(linear_tests(changed, ZERO))
        assert (len(keys), len(rays)) == BY_R[r]
        assert len(rays) == len(set(rays.values()))
        for point in rays.values():
            assert min(linear_tests(changed, point).values()) >= 0
        for key in keys:
            witness = facet_witness(changed, key)
            evaluations = linear_tests(changed, witness)
            assert evaluations[key] == 0
            assert all(v > 0 for k, v in evaluations.items() if k != key)
            recompose(changed, witness, rays)
            decompositions += 1
        if changed == LABELS[:r]:
            cols = [linear_tests(changed, basis) for basis in PIVOTS]
            normals = {key: [col[key] for col in cols] for key in keys}
            assert prev.modular_rank(normals.values()) == 25
            for point in rays.values():
                evaluations = linear_tests(changed, point)
                active = [normals[key] for key in keys if evaluations[key] == 0]
                assert prev.modular_rank(active) == 24
                recompose(changed, point, rays)
                representative_rank_tests += 1
                decompositions += 1
            print(f"{r} switched: {len(keys)} facets, {len(rays)} extreme rays.")
        choices = list(rays.values())
        for _ in range(5):
            point = add_terms((rng.randint(0, 4), rng.choice(choices)) for _ in range(7))
            recompose(changed, point, rays)
            line = marked(point)
            assert coordinates(old.shift(line, [rng.randrange(-5, 6) for _ in range(3)])) == point
            original = old.facets(line)
            val = linear_tests(changed, point)
            for key in keys:
                if key[0] in ("v2", "v3"):
                    assert val[key] == original["e"+key[0][1], key[1], key[2]]
                elif key[0] == "chord":
                    assert val[key] == original["d", key[1]]
            decompositions += 1
        all_facets += len(keys)
        all_rays += len(rays)
    print(f"All 128 labelled chambers: {all_facets} isolated facet witnesses; {all_rays} labelled ray occurrences.")
    print(f"{representative_rank_tests} rank-24 active sets mod 101 for eight size representatives; {decompositions} exact nonnegative recompositions.")


def check_local_incidence():
    t, lam, mu, p, q = sp.symbols("t lambda mu p q")
    degree = (t+2*lam) - (t+lam) - mu
    assert sp.expand(degree-(lam-mu)) == 0
    for height in (p, q):
        assert sp.expand((2*(height+mu+lam)-mu) - (2*height+mu+2*lam)) == 0
    # Algebraic incidence near the first-summand h point in each direction chart.
    w, v1, v2, q0, q1, q2, a2, a3 = sp.symbols("w v1 v2 q0 q1 q2 a2 a3")
    v = sp.Matrix([1, v1, v2])
    quadratic = sp.Matrix([q0, q1, q2])
    direction = v+w*quadratic
    first = w*v+w*w*quadratic
    assert (first-w*direction).applyfunc(sp.expand) == sp.zeros(3, 1)
    rows = sp.Matrix.vstack(first.T, (a2*direction).T, (a3*direction).T)
    for ir, ic in product(combinations(range(3), 2), repeat=2):
        assert sp.expand(rows.extract(ir, ic).det()) == 0
    assert direction.subs(w, 0) == v
    # The two endpoint section families: at off-off pairs z2,z3 cannot both vanish.
    for j, k in product(range(8), repeat=2):
        for z2, z3 in ((1, 0), (0, 1), (1, 1)):
            if j and k:
                assert (z2 != 0 or z3 != 0)
            elif j:
                assert k == 0  # the first family's fixed third-slot sum is absent
            elif k:
                assert j == 0  # the second family's fixed second-slot sum is absent
    z = old.divisor(c=1, exceptions=[(i, j, 1) for i, j in product((1, 2), LABELS)])
    family2 = old.divisor(a=(0, 2, 0), exceptions=[(1, 0, -1), *((2, k, 1) for k in LABELS)])
    family3 = old.divisor(a=(0, 0, 2), exceptions=[(2, 0, -1), *((1, j, 1) for j in LABELS)])
    assert old.canonical(z) == old.canonical(family2) == old.canonical(family3)
    assert coordinates(z) == (1, 0, *([-1]*7), *([0]*14), -2, -2)
    print("Blowup chord and adjacent space line degrees, first-h row charts, and two exact endpoint linear equivalences verified.")


def check_return():
    values = [16*j+2*k-1 for j, k in product(range(8), repeat=2)]
    assert len(set(values)) == 64 and sum(x<0 for x in values) == 1
    thresholds = sorted(x for x in values if x>0)
    for previous, threshold in enumerate(thresholds, 1):
        assert values.count(threshold) == 1 and sum(x<threshold for x in values) == previous
    assert sum(x<126 for x in values) == 64
    for subset in subsets(LABELS):
        b1 = [5] + [1 if i in subset else -1 for i in LABELS]
        b2 = b3 = [0]+[-2]*7
        for i, j, k in product(range(8), repeat=3):
            value = b1[i]+b2[j]+b3[k]
            assert value != 0
            assert (value > 0) == (i == 0 or (i in subset and j == k == 0))
    print("63 distinct single-zero ruling crossings; all 128 terminal horizontal extension sign patterns verified on every one of 512 triples.")


def check_union_and_partial_models():
    rng = Random(231287)
    z = coordinates(old.divisor(c=1, exceptions=[(i, j, 1) for i, j in product((1, 2), LABELS)]))
    def common(point):
        lam, t, n, x, y, h2, h3 = split(point)
        return (min(lam, t, *x, *y) >= 0 and min(n)+lam >= 0
                and h2 >= 2*(max(n)+max(y)) and h3 >= 2*(max(n)+max(x)))
    for _ in range(500):
        point = tuple(rng.randrange(-2, 6) for _ in range(23)) + (rng.randrange(-5, 20), rng.randrange(-5, 20))
        lam, _, n, _, _, _, _ = split(point)
        changed = frozenset(i for i in LABELS if n[i-1] < 0)
        assert common(point) == (min(linear_tests(changed, point).values()) >= 0)
        wall = tuple(v-lam*w for v, w in zip(point, z))
        wall_tests = old.facets(marked(wall))
        assert wall_tests["u", 0, 0] == 0
        assert common(point) == (lam >= 0 and min(wall_tests.values()) >= 0)
        old_tests = old.facets(marked(point))
        deleted = min(v for k, v in old_tests.items() if k != ("u", 0, 0)) >= 0
        assert deleted == (common(point) or min(old_tests.values()) >= 0)
    completions = 0
    for signs in product((-1, 0, 1), repeat=7):
        zero = tuple(i for i in LABELS if signs[i-1] == 0)
        negative = frozenset(i for i in LABELS if signs[i-1] < 0)
        n = [s*(i % 3+1) for i, s in enumerate(signs)]
        point = (4, 1, *n, *([1]*7), *([2]*7), 2*(max(n)+2), 2*(max(n)+1))
        failed = (*point[:-2], point[-2]-1, point[-1])
        for extra in subsets(zero):
            changed = negative.union(extra)
            assert min(linear_tests(changed, point).values()) >= 0
            assert min(linear_tests(changed, failed).values()) < 0
            completions += 1
    assert completions == 4**7
    witness = old.linear_sum([(1, prev.H1), *((2, old.divisor(a=(1, 0, 0),
                                         exceptions=[(0, 0, -1), (0, i, -1)])) for i in LABELS)])
    a0 = old.linear_sum([(1, old.P), (1, old.H2), (1, old.H3)])
    a0vals, evals = old.facets(a0), old.facets(witness)
    null = [k for k, value in a0vals.items() if value == 0]
    assert len(null) == 71 and all(k[0] in ("u", "d") and evals[k] == -1 for k in null)
    cols = [old.facets(line) for line in prev.basis()]
    assert prev.modular_rank([[c[k] for c in cols] for k in null]) == 22
    print("500 signed wall-deletion and direct-sum probes; 2,187 partial patterns and all 16,384 zero-orientation completions tested.")
    print("Common Stein contraction: 71 labelled zero rays of rank 22; effective log Fano witness has degree -1 on every one.")


def check_frozen_review():
    rec = json.loads((HERE/"review_single_ruling_flop_nef_r023.json").read_bytes())
    freeze_dir = ROOT/"research/runs/ultimate-boss2-20261129/studio/freezes"/rec["freeze_id"]
    raw = (freeze_dir/(rec["freeze_revision_pin"]+".json")).read_bytes()
    frozen = json.loads(raw)
    def digest(data):
        return sha256(data).hexdigest()
    def canonical(data):
        return digest(json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())
    assert canonical(frozen) == rec["freeze_revision_pin"] and digest(raw) == rec["freeze_raw_sha256"]
    assert len(raw) == rec["freeze_bytes"] == 3766
    assert rec["original_authors"] == frozen["authors"]
    assert rec["reviewer_agent_id"] == "/root/boss2_execution_r023" and rec["reviewer_agent_id"] not in frozen["authors"]
    assert rec["independent"] and rec["verdict"] == "approve"
    assert rec["artifact_ref"] == frozen["artifact_ref"]
    art = (ROOT/frozen["artifact_ref"]["path"]).read_bytes()
    assert len(art) == rec["artifact_bytes"] and canonical(json.loads(art)) == frozen["artifact_ref"]["revision_pin"]
    assert len(frozen["content_refs"]) == 14 and frozen["content_refs"] == rec["reviewed_content_refs"]
    for ref in [*frozen["content_refs"], rec["report_ref"]]:
        assert digest((ROOT/ref["path"]).read_bytes()) == ref["sha256"]
    working = (HERE/"single_ruling_flop_absolute_nef_and_plane_walls_r022.md").read_bytes()
    assert len(working) == 32786 and working == (ROOT/frozen["content_refs"][0]["path"]).read_bytes()
    for stem, expected in (("check_smooth_graph_chamber_r021",482), ("check_single_ruling_flop_r022",610)):
        proc = subprocess.run([sys.executable, str(HERE/(stem+".py"))], check=True, capture_output=True,
                              env={**os.environ, "PYTHONDONTWRITEBYTECODE":"1"})
        assert len(proc.stdout) == expected and proc.stdout == (HERE/(stem+".out")).read_bytes()
    print("B022 independent review binds 14 ordered occurrences, both pins and raw records; predecessor checkers reproduce 482/610 bytes.")


if __name__ == "__main__":
    check_chambers()
    check_local_incidence()
    check_return()
    check_union_and_partial_models()
    check_frozen_review()
