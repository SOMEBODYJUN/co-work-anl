"""Independent replay of the exact I025 freeze and word calculations, on its original lane."""
from hashlib import sha256
import json
from pathlib import Path
import random
import subprocess
import sys

import numpy as np
import sympy as sp

from transverse_group_024 import changed_matrices, old_generators, transverse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EYE = np.eye(20, dtype=np.int64)
ART = "MKC-B2-TRANSVERSE-ALL-TWO-THREE-CONGRUENCES-STABILIZER-I025"
PIN = "0fe3db6b411cc347c36389b82769f1d421c7b59b9d29ebac8ca1d8518be81a0d"
DIGEST = "542499cf9e341e35e8fe0949ee85e2fc5d8885b57b16b4e6c8af9b227b322229"
NOTE = "42322515431e2e63230fc64d5c1fa9586ac9489c9a2f94287b953af5dbc95c38"


def digest(b):
    return sha256(b).hexdigest()


def canonical(o):
    return digest(json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def receipts():
    file = ROOT / "research/runs/ultimate-boss2-20261129/studio/freezes" / (ART + "-V1") / (PIN + ".json")
    raw = file.read_bytes()
    freeze = json.loads(raw)
    assert (digest(raw), canonical(freeze), freeze["authors"]) == (DIGEST, PIN, ["/root/boss2_independent_r025"])
    refs = freeze["content_refs"]
    assert len(refs) == 24 and refs[19]["path"].endswith("/packet-full.json")
    for i, ref in enumerate(refs):
        if i == 19:
            continue
        data = (ROOT / ref["path"]).read_bytes()
        assert digest(data) == ref["sha256"]
    artifact = json.loads((ROOT / refs[17]["path"]).read_bytes())
    assert freeze["artifact_ref"]["path"] == refs[17]["path"]
    assert freeze["artifact_ref"]["sha256"] == refs[17]["sha256"]
    assert canonical(artifact) == freeze["artifact_ref"]["revision_pin"]
    assert artifact["authors"] == freeze["authors"]
    assert artifact["note_ref"] == refs[0] and artifact["evidence_refs"] == refs[1:17]
    for i, pin in ((18, freeze["spec_pin"]), (23, freeze["packet_pins"]["obstacle"])):
        assert canonical(json.loads((ROOT / refs[i]["path"]).read_bytes())) == pin
    raw_note = (HERE / "transverse_congruence_025.md").read_bytes()
    assert (len(raw_note), digest(raw_note)) == (12510, NOTE)
    assert raw_note == (ROOT / refs[0]["path"]).read_bytes()
    print("I025 exact freeze", len(raw), "bytes; 23 permitted ordered refs of 24; full packet index 19 unopened.")
    for name in ("transverse_review_025", "kernel_basis_025", "fibre_residues_025", "conic_stabilizer_025"):
        output = subprocess.check_output([sys.executable, "-B", str(HERE / (name + ".py"))], cwd=HERE)
        assert output == (HERE / (name + ".out")).read_bytes()
        print(name, len(output), digest(output), flush=True)


def matrices():
    u, ui = changed_matrices()
    previous = old_generators()
    positive = [u, *previous]
    negative = [ui, *(g.inv() for g in previous)]
    table = {}
    for i, (g, gi) in enumerate(zip(positive, negative), 1):
        assert g * gi == sp.eye(20)
        table[i] = np.array(g, dtype=np.int64)
        table[-i] = np.array(gi, dtype=np.int64)
    return table


def flip(letters):
    return [-a for a in reversed(letters)]


def word(letters, generators, m):
    result = EYE
    for a in reversed(letters):
        result = (generators[a] % m) @ result % m
    return result


def matrix_power(g, n, m):
    assert n >= 0
    result = EYE
    for b in bin(n)[2:]:
        result = result @ result % m
        if b == "1":
            result = g @ result % m
    return result


def expand(seed):
    if seed[0] == "p":
        return seed[1] * seed[2]
    if seed[0] == "c":
        return seed[1] + expand(seed[2]) + flip(seed[1])
    assert seed[0] == "b"
    a, b = expand(seed[1]), expand(seed[2])
    return a + b + flip(a) + flip(b)


def rank_mod(rows, p):
    matrix = np.array(rows, dtype=np.int16).reshape(len(rows), -1) % p
    used = 0
    for j in reversed(range(matrix.shape[1])):
        pivot = np.flatnonzero(matrix[used:, j])
        if not len(pivot):
            continue
        k = used + int(pivot[-1])
        matrix[[k, used]] = matrix[[used, k]]
        r = matrix[used] * pow(int(matrix[used, j]), -1, p) % p
        matrix[used + 1:] = (matrix[used + 1:] - matrix[used + 1:, j:j+1] * r) % p
        used += 1
        if used == len(rows):
            break
    return used


def independent_layers(gens, entries):
    rng = random.Random(260025)
    for entry, expected in zip(entries, ([158,386], [399], [399])):
        n, p = entry["level"], entry["prime"]
        m = n * p
        family = []
        for index, seed in enumerate(entry["seeds"]):
            actual = word(expand(seed), gens, m)
            assert np.all((actual - EYE) % n == 0)
            # Multiply actual integral words before taking the tangent.
            # Independent reproducible walks; reverse scalar pivot order; no I025 orbit table.
            current, inv = EYE, EYE
            for step in range(780):
                for _ in range(13):
                    a = rng.choice([1, -1, 2, 3, 4, -4, *range(5,21), *range(-20,-4)])
                    current = gens[a] @ current % m
                    inv = inv @ gens[-a] % m
                actual_conjugate = current @ actual % m @ inv % m
                assert np.all((actual_conjugate - EYE) % n == 0)
                direction = ((actual_conjugate - EYE) // n) % p
                assert int(np.trace(direction)) % p == 0
                family.append(direction)
            rank = rank_mod(family, p)
            assert rank == expected[index], (n, p, rank)
            print("Independent actual-conjugate sample", n, p, len(family), "rank", rank)


def signed_words(gens, entries):
    import ast
    names = ("U", "S", "D", "L", *(f"t{a}{b}" for a in (1,2) for b in range(8)))
    ids = dict(zip(names, range(1,21)))
    line = (HERE / "congruence_words_024.out").read_text().splitlines()[2]
    old_parts = ast.literal_eval(line.split(":",1)[1])
    w = []
    for x, c in old_parts:
        path = [ids[y] for y in c]
        w.extend(path + [ids[x]] * 6 + flip(path))
    b = ([8]*3 + [1] + [5]*3 + [-1])*3
    w += [6] + b + [-6] + [9] + b + [-9]
    assert len(w) == 676
    m = 720
    base = word(w, gens, m)
    correction = []
    printed = json.loads((HERE / "transverse_words_025.json").read_bytes())
    for key, entry in zip(("24","36","48"), entries):
        seeds = [expand(z) for z in entry["seeds"]]
        values = {sign*(i+1): word(x if sign==1 else flip(x), gens, m)
                  for i,x in enumerate(seeds) for sign in (1,-1)}
        g = EYE
        for sid, path in reversed(printed[key]):
            g = word(path,gens,m) @ values[sid] %m @ word(flip(path),gens,m) %m @ g %m
        correction.append(g)
    a,b,c = correction
    target = np.array(transverse(6),dtype=np.int64)
    expressions = [a,b,c @ a %m,matrix_power(a,3,m) @ matrix_power(b,4,m)%m,
                   matrix_power(c@a%m,9,m) @ matrix_power(b,4,m)%m]
    for d,g in zip((24,36,48,72,144), expressions):
        g = g @ base %m
        assert np.array_equal(g %d,target %d)
        i,j = np.argwhere((g-target)%5)[0]
        print("Printed word: all 400 mod",d,"; mod-5 discrepancy",int(i+1),int(j+1),int(g[i,j]%5),int(target[i,j]%5))
    a, b = [1,2,14]*30, [1,2,10,9]*30
    w = []
    for c,x in (([1],a),([4,2],a),([14,1,4],b)):
        w += c+x+flip(c)
    w += [14,15,16,18]
    assert len(w)==316 and np.array_equal(word(w,gens,2),np.array(transverse(1),dtype=np.int64)%2)
    print("316 letters in reverse column evaluation reproduce the complete mod-two operator.")


def picard_and_decks():
    from transverse_group_024 import E, F, I, Z, height, old_element
    # Each factor has its own integral unimodular change of basis for its degree.
    columns = []
    ji = []
    flips = []
    conics = []
    for slot in range(2):
        h = 2 * Z[:,slot]
        coeff = [2, *(-h.T * height), 2]
        selected = next(j for j,x in enumerate(coeff) if x == -1 or x == 1)
        ten = sp.eye(10)
        j = ten[:,selected] * coeff[selected]
        basis = sp.Matrix.hstack(*(ten[:,k]-coeff[k]*j for k in range(10) if k!=selected),j)
        assert abs(basis.det()) == 1
        inc = sp.Matrix.hstack(I[:,2*slot],I[:,3+8*slot:11+8*slot],F)
        columns.append(inc*basis[:,:9])
        ji.append(inc*j)
        conics.append(inc*sp.Matrix([2,*h,0]))
        shift = sp.zeros(8,2)
        shift[:,slot] = h
        sign = sp.eye(2)
        sign[slot,slot] = -1
        flips.append(old_element(sign,shift))
    # Kernel is annihilated by old mixed coefficient and by generic degree.
    # Saturation index is checked by maximal minors through Hermite normal form.
    from sympy.matrices.normalforms import hermite_normal_form
    v = columns[0].row_join(columns[1])
    sat = hermite_normal_form(v.row_join(ji[1]-ji[0]))
    a = sat.gauss_jordan_solve(v)[0]
    assert a.shape == (18,18) and all(x.is_Integer for x in a) and abs(a.det())==2
    delta = I[:,0]-I[:,1]+I[:,2]-I[:,19]
    assert abs(sat.row_join(ji[0]).row_join(delta).det())==1
    t = transverse(1)
    s,r = flips
    assert s*s==r*r==(s*r)**2==I and s*r!=I
    assert s*t*s==r*t*r==t.inv()
    assert all(g*x==x for g in (t,s,r) for x in conics)
    print("Separate Hermite basis and a unimodular completion give vertical saturation index 2; integral deck relations pass.")


if __name__ == "__main__":
    receipts()
    gens = matrices()
    entries = json.loads((HERE / "principal_seeds_025.json").read_bytes())
    independent_layers(gens,entries)
    signed_words(gens,entries)
    picard_and_decks()
