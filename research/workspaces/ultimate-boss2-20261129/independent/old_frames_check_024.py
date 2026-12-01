"""Different-author I023 replay, polarized moment identities and unreduced mod-three orbit."""
from collections import deque
from hashlib import sha256
import json
import subprocess
import sys

import numpy as np
import sympy as sp

from transverse_group_024 import F, HERE, I, Z, changed_matrices, height, old_generators


def receipt():
    root = HERE.parents[3]
    freeze_id = "MKC-B2-OLD-FRAME-DOUBLE-COSETS-FULL-WORD-OBSTRUCTION-I023-V1"
    pin = "1321a2542fe5a54969d53bc5b4b9b56933723d16783ed9a9bfee4133dfc7d40f"
    p = root / "research/runs/ultimate-boss2-20261129/studio/freezes" / freeze_id / (pin + ".json")
    raw = p.read_bytes()
    record = json.loads(raw)
    assert sha256(raw).hexdigest() == "5412df57362fdb3560153f191b124298fbad7b804154d58c13fe66d5f0d90924"
    canonical = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    assert sha256(canonical).hexdigest() == pin and record["authors"] == ["/root/boss2_independent_r023"]
    refs = record["content_refs"]
    assert len(refs) == 22 and refs[17]["path"].endswith("/packet-full.json")
    for index, ref in enumerate(refs):
        if index != 17:
            assert sha256((root / ref["path"]).read_bytes()).hexdigest() == ref["sha256"]
    note = (HERE / "old_frames_023.md").read_bytes()
    assert note == (root / refs[0]["path"]).read_bytes() and len(note) == 19728
    for name in ("operator_check_023", "old_frames_023"):
        data = subprocess.run([sys.executable, "-B", str(HERE / (name + ".py"))], check=True,
                              stdout=subprocess.PIPE).stdout
        assert data == (HERE / (name + ".out")).read_bytes()
        print(name, len(data), sha256(data).hexdigest())
    print("Exact freeze raw/canonical pins; 21 allowed referenced byte hashes; system full-packet bytes unopened.")


def moments():
    u, v = changed_matrices()
    b = sp.ones(3, 1)
    determinant = sp.Matrix([[0, 0, sp.Rational(1,2)], [0, -1, 0], [sp.Rational(1,2), 0, 0]])
    k_form = 335*b*b.T + 3*determinant
    sym = lambda m: (m + m.T) / 2
    for sign, g in (("U", u), ("V", v)):
        coeffs = sp.Matrix.vstack(g[0,:], 2*g[1,:], g[2,:])
        m = coeffs[:,19]
        first = -height.inv() * coeffs[:,3:11].T
        second = -height.inv() * coeffs[:,11:19].T
        assert m == 24*b
        assert 2*sym(m*coeffs[:,0].T) - first.T*height*first == 2*k_form
        assert sym(m*coeffs[:,1].T) - sym(first.T*height*second) == -k_form
        assert 2*sym(m*coeffs[:,2].T) - second.T*height*second == 2*k_form
        squared_norms = [row*height.inv()*row.T for i in range(3) for j in (3,11)
                         for row in [g[i,j:j+8]]]
        assert all(x[0] < 900 for x in squared_norms)
        print(sign, "three symmetric 3x3 tensor identities; largest squared dual row norm",
              max(x[0] for x in squared_norms))
    six_beta = sp.Matrix([[1,-4,-5,6,7,7,7,0,0,0,0,9,4,4,4,0,0,0,0,0]])
    assert six_beta*(u-I) == 6*(I[0,:]+I[2,:])
    assert sp.Matrix.vstack(six_beta[:,3:5],six_beta[:,11:13]).det() == -39


def geometry_and_residues():
    u, v = changed_matrices()
    group = [u, *old_generators()]
    arrays = [np.array(g, dtype=np.int64) % 3 for g in group]
    first = tuple(map(int, F))
    seen, pending = {first}, deque([first])
    while pending:
        x = np.array(pending.popleft(), dtype=np.int64)
        for g in arrays:
            y = tuple(map(int, g @ x % 3))
            if y not in seen:
                seen.add(y)
                pending.append(y)
    e3 = sp.Matrix.hstack(I[:,4] + I[:,5] + I[:,6], I[:,7] + I[:,8],
                          I[:,12] + I[:,13] + I[:,14], I[:,15] + I[:,16], F)
    small = np.array(e3, dtype=np.int64)
    expected = {tuple(map(int, small @ x % 3)) for x in np.ndindex((3,)*5) if any(x)}
    assert seen == expected and len(seen) == 242
    assert all(z % 4 == 0 for g in (u,v) for z in (g+I)*F)
    print("Orbit in all 20 original coordinates under U and 19 actual old generators:",len(seen))

    assert 4*Z.T*height*Z == sp.Matrix([[4,3],[3,4]])
    n = sp.symbols("n")
    q = sp.Matrix([[32*n*n,8*n],[8*n,32*n*n]])
    lam = Z*q
    constant = 1+6*n
    assert sp.expand(constant - (Z.T*height*lam).trace()/2) == 1-32*n*n
    f_n = sp.Matrix([q[0,0],q[0,1],q[1,1],*lam[:,0],*lam[:,1],constant])
    limit = f_n.applyfunc(lambda x: sp.expand(x).coeff(n,2))
    d1 = sp.Matrix([2,0,0,*(2*Z[:,0]),*sp.zeros(8,1),0])
    d2 = sp.Matrix([0,0,2,*sp.zeros(8,1),*(2*Z[:,1]),0])
    assert limit == 16*(d1+d2)
    lower = 48*(1-32*n*n+sp.Rational(335,576)*(64*n*n-8*n))-64*n*n
    assert sp.expand(3*lower-34-(n-1)*(560*n-110)) == 0
    print("The transverse determinant, centered constant, first-block gap and effective K3 limit agree.")
    assert sp.expand(q.det()) == 1024*n**4 - 64*n*n


if __name__ == "__main__":
    receipt()
    moments()
    geometry_and_residues()
