"""Reproduce the two independent-review bindings and finite illustrations of A025.

Run with Python 3 and SymPy. All input paths are relative to this script.
The proofs of the surface, true numerical-space and target statements are in
four_i2_fermat_original_line_r025.md.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUN = ROOT / "research/runs/ultimate-boss2-20261129"
REVIEWER = "/root/boss2_ideas_r025"
BINDINGS = (
    (
        "review_one_i2_relative_r025",
        "/root/boss2_ideas_r024",
        "416abdbf3bdd16744d3209f248023c66a91b2024ffc31d1a11c719357a186fbe",
        "0abb4551a19b53c5c0045ade8215299184a5e291fa19e658a44f6ac349d450ea",
        HERE / "one_i2_fermat_over_original_line_r024.md",
        28632,
    ),
    (
        "review_reducible_signed_algebras_r025",
        "/root",
        "9b128256ac3ecd4839d09942eb30383ca736e1379a28e6077c8857b181b19bf1",
        "a7c999fdb64edf3f8a8e0b2f9feb87fa948fd45ae04b16881abe8a32749f7e02",
        HERE.parent / "main/reducible_elliptic_signed_algebras_r029.md",
        29168,
    ),
)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(record):
    return digest(json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def review_bindings():
    previous = json.loads((HERE / "review_original_line_classification_r024.json").read_bytes())
    for stem, author, pin, raw_hash, manuscript, size in BINDINGS:
        review = json.loads((HERE / f"{stem}.json").read_bytes())
        assert list(review) == list(previous)
        freeze_file = RUN / "studio/freezes" / review["freeze_id"] / f"{pin}.json"
        raw = freeze_file.read_bytes()
        freeze = json.loads(raw)
        assert canonical(freeze) == pin == review["freeze_revision_pin"]
        assert digest(raw) == raw_hash == review["freeze_raw_sha256"]
        assert len(raw) == review["freeze_bytes"]
        assert freeze["authors"] == review["original_authors"] == [author]
        assert review["reviewer_agent_id"] == REVIEWER != author
        assert review["independent"] is True and review["verdict"] == "approve"
        assert review["evidence_level"] == "internal-independent"
        assert review["artifact_ref"] == freeze["artifact_ref"]
        refs = freeze["content_refs"]
        assert review["reviewed_content_refs"] == refs and len(refs) == 13
        for ref in [*refs, review["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        artifact = json.loads((ROOT / freeze["artifact_ref"]["path"]).read_bytes())
        assert canonical(artifact) == freeze["artifact_ref"]["revision_pin"]
        assert refs[:6] == [artifact["note_ref"], *artifact["evidence_refs"]]
        assert refs[6] == {k: freeze["artifact_ref"][k] for k in ("path", "sha256")}
        assert (ROOT / refs[0]["path"]).read_bytes() == manuscript.read_bytes()
        assert len(manuscript.read_bytes()) == size
        for kind, packet_pin in freeze["packet_pins"].items():
            assert canonical(json.loads((RUN / f"packet-{kind}.json").read_bytes())) == packet_pin
        assert canonical(json.loads((HERE.parent / "spec.json").read_bytes())) == freeze["spec_pin"]
        print(f"{stem}: {len(raw)} freeze bytes, {size} body bytes, 13 ordered refs and all pins verified.")


def matrix_lattices():
    basis = [sp.eye(8)[:, j] for j in range(8)]
    frame = sp.Matrix.hstack(basis[0]-basis[1], basis[0]+basis[1],
                             basis[2]-basis[3], basis[2]+basis[3])
    root_basis = [basis[j]-basis[j+1] for j in range(7)] + [basis[6]+basis[7]]
    half = sp.ones(8, 1)/2
    # D8 and the all-half vector generate E8. Both signs of the surface
    # intersection give the same binary specialization.
    e8_generators = sp.Matrix.hstack(*root_basis, half)
    degrees = frame.T * e8_generators
    assert all(v.is_Integer for v in degrees)
    diagonal = smith_normal_form(degrees, domain=sp.ZZ).diagonal()
    assert tuple(abs(v) for v in diagonal) == (1, 1, 1, 2)
    assert frame.T * frame == 2*sp.eye(4)
    centre = -frame * sp.ones(4, 1)/2
    saturated = sp.Matrix.hstack(centre, *[frame[:, j] for j in range(3)])
    assert (saturated.T*saturated).det() == 4
    assert tuple(centre) == (-1, 0, -1, 0, 0, 0, 0, 0)
    # Enumerate the 240 roots in doubled integer coordinates.
    roots = []
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            row = [0]*8
            row[i], row[j] = a, b
            roots.append(tuple(row))
    roots.extend(z for z in product((-1, 1), repeat=8) if z.count(-1) % 2 == 0)
    assert len(set(roots)) == 240
    assert sum(all(v == 0 for v in z[:4]) for z in roots) == 24
    assert sum(all(v == 0 for v in z[4:]) for z in roots) == 24
    seen = set()
    for z in roots:
        v = frame.T*sp.Matrix(z)/2
        assert all(x.is_Integer for x in v)
        seen.add(tuple(int(x)%2 for x in v))
    even = {v for v in product(range(2), repeat=4) if sum(v)%2 == 0}
    assert seen == even
    print("E8 frame: integral Smith factors (1,1,1,2), saturated determinant 4, 24 roots on each D4, all 8 even words among 240 roots.")


def weierstrass():
    t, s, A, X = sp.symbols("t s A X")
    i = sp.I
    d = t**4-1
    cubic = X**3 + X**2 + d*X
    delta = 16*sp.discriminant(cubic, X)
    assert sp.factor(delta - 16*d**2*(5-4*t**4)) == 0
    c4 = 16*(1-3*d)
    assert sp.rem(c4, d, t) == 16 and sp.rem(c4, 5-4*t**4, t) == 4
    assert sp.gcd(d, 5-4*t**4) == 1
    for f in (d, 5-4*t**4):
        assert sp.gcd(f, sp.diff(f, t)) == 1
    assert sp.expand(s**12*delta.subs(t, 1/s)).subs(s, 0) == -64
    alpha = (1, i, -1, -i)
    g = (t-1)*(t-i)
    h = (t+1)*(t+i)
    assert sp.expand(g*h-d) == 0
    Q = sp.Poly(A**2*g+A+h, t)
    L, M, N = Q.all_coeffs()
    quartic = -2*i*(A**4+6*A**2+1)-4*A*(A**2+1)
    assert sp.expand(M**2-4*L*N-quartic) == 0
    assert quartic.subs(A, 0) != 0
    assert sp.gcd(L, quartic, extension=i) == 1
    # After adjoining z squared = A/(4L), this is exactly the section identity.
    difference = A*g**2*(2*L*t+M)**2-4*L*cubic.subs(X, A*g)
    assert sp.expand(difference - A*g**2*quartic) == 0
    bits = tuple(int(sp.expand(g.subs(t, v)) == 0) for v in alpha)
    rotated = tuple(int(sp.expand(g.subs(t, -i*v)) == 0) for v in alpha)
    assert bits == (1, 1, 0, 0) and rotated == (0, 1, 1, 0)
    code = {tuple((a*x+b*y+c)%2 for x,y in zip(bits, rotated))
            for a,b,c in product(range(2), repeat=3)}
    assert len(code) == 8 and all(sum(v)%2 == 0 for v in code)
    print("Equation: 4 I2, 4 I1, infinity discriminant -64. Adjacent-pair quartic identity exact; 1100, 0110 and 1111 span 8 words.")
    return code


def flips(word, g):
    return tuple(value if value is None else (value+bit)%2 for value, bit in zip(word, g))


def target_calculation(code):
    words = list(product((None, 0, 1), repeat=4))
    classes = {frozenset(flips(word, g) for g in code) for word in words}
    n_marked = Counter(sum(c is not None for c in w) for w in words)
    n_types = Counter(sum(c is not None for c in next(iter(orbit))) for orbit in classes)
    assert [n_marked[k] for k in range(5)] == [1, 8, 24, 32, 16]
    assert [n_types[k] for k in range(5)] == [1, 4, 6, 4, 2]
    assert len(classes) == 17 and 2*len(classes)+2 == 36 and 2*len(words)+2 == 164
    burnside = sum(sum(flips(w, g) == w for w in words) for g in code)
    assert burnside == 136 == len(classes)*len(code)
    extension_count = 0
    for word in words:
        chosen = [j for j,v in enumerate(word) if v is not None]
        free = [j for j,v in enumerate(word) if v is None]
        group = [g for g in code if all(g[j] == 0 for j in chosen)]
        assert len(group) == 2**max(len(free)-1, 0)
        extensions = [w for w in words if all(w[j] == word[j] for j in chosen)]
        assert len(extensions) == 3**len(free)
        extension_count += len(extensions)
        # Positive degree four construction of the actual face polarization.
        x = [2 if label is None else 4*(label == 0) for label in word]
        assert sum(x)%2 == 0
        for label, special in zip(word, x):
            assert (4-special == 0) == (label == 0)
            assert (special == 0) == (label == 1)
        defect = {tuple((v[j]+b*int(word[j] == 0))%2 for j in chosen)
                  for v in code for b in range(2)}
        predicted_size = 2**len(chosen)
        if len(chosen) == 4 and word.count(0)%2 == 0:
            predicted_size //= 2
        assert len(defect) == predicted_size
        if len(chosen) == 4:
            colours = tuple(int(w == 0) for w in word)
            assert (colours in code) == (word.count(0)%2 == 0)
    assert extension_count == 625
    print("Weak markings by support size: 1,8,24,32,16. Orbits: 1,4,6,4,2. Connected maps 164, types 36. All 625 extensions and 81 simultaneous Cartier-defect images verified.")


def domains():
    tests = 0
    for n in range(5):
        even = [g for g in product((0, 1), repeat=n) if sum(g)%2 == 0]
        for z in product(range(-2, 3), repeat=n):
            sums = [sum((-1 if bit else 1)*value for value,bit in zip(z,g)) for g in even]
            pair_sums = [z[i]+z[j] for i,j in combinations(range(n), 2)]
            assert (sum(z) == max(sums)) == all(s >= 0 for s in pair_sums)
            assert (sums.count(sum(z)) == 1 and sum(z) == max(sums)) == all(s > 0 for s in pair_sums)
            tests += 1
    print(f"Ordinary domain: {tests} signed-coordinate points in ranks 0 through 4 reproduce the pair inequalities, orbit maxima and strict separation.")


if __name__ == "__main__":
    review_bindings()
    matrix_lattices()
    actual_code = weierstrass()
    target_calculation(actual_code)
    domains()
