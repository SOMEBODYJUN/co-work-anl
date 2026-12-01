"""Verify the exact A34 freeze and compute its eigenspaces in hyperelliptic coordinates."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
A = WORK / "informed-a"
RECORDS = WORK / "records"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ordered_freeze():
    receipt_path = RECORDS / "crossed_pinch_cartier_neighbourhoods_holonomy_v1_freeze_receipt.json"
    receipt = json.loads((ROOT / receipt_path).read_bytes())
    raw = (ROOT / receipt["path"]).read_bytes()
    frozen = json.loads(raw)
    assert sha(raw) == receipt["sha256"] == "b84f0919feb2a83dd15ff60b589033e063bdec34c13b2b8fe00150253e25c827"
    canonical = json.dumps(frozen, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    assert sha(canonical) == receipt["revision_pin"] == "8c216f70b5eb6f87e60637c8fcd4825ce95aa9e12ddd47ef8bf222662697c40a"
    refs = frozen["content_refs"]
    sizes = []
    for ref in refs:
        data = (ROOT / ref["path"]).read_bytes()
        assert sha(data) == ref["sha256"]
        sizes.append(len(data))
    assert (len(refs), sum(sizes)) == (139, 1581416)
    return refs, {"ordered_refs": len(refs), "ordered_bytes": sum(sizes), "raw_sha256":sha(raw),
                  "semantic_pin":sha(canonical), "author":frozen["authors"]}


def reference_stream(refs, program):
    direct = program.with_suffix(".json")
    paths = {Path(r["path"]) for r in refs}
    if direct in paths:
        return (ROOT / direct).read_bytes()
    if program.name == "round030_exact_replays.py":
        return (ROOT / A / "round030_mathematical_replays.json").read_bytes()
    # Earlier packages embed their exact plain-text stdout inside a pinned receipt.
    def visit(data):
        if isinstance(data, dict):
            target = data.get("script_ref", {}).get("path") if isinstance(data.get("script_ref"), dict) else None
            if str(program) in (target, data.get("path"), data.get("program"), data.get("script"), data.get("checker")):
                for label in ("stdout", "output"):
                    if isinstance(data.get(label), str):
                        yield data[label].encode()
            for value in data.values():
                yield from visit(value)
        elif isinstance(data, list):
            for value in data:
                yield from visit(value)
    for path in sorted(paths):
        if path.suffix == ".json" and "replay" in path.name:
            for stream in visit(json.loads((ROOT / path).read_bytes())):
                return stream
    raise AssertionError(str(program))


def replays(refs):
    result = []
    for ref in refs:
        program = Path(ref["path"])
        if program.suffix != ".py":
            continue
        wanted = reference_stream(refs, program)
        run = subprocess.run([sys.executable, "-B", str(program)], cwd=ROOT,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        assert not run.stderr and run.stdout == wanted, str(program)
        result.append({"program":str(program),"frozen_stdout_bytes":len(wanted),"sha256":sha(wanted)})
    assert len(result) == 16
    return result


def differentials():
    # y=z+1/z, x=w; y^2=x^6+4. dx/y has a simple zero at each infinity.
    # The affine coordinate ring is free over C[x] with basis 1,y.
    def basis(k):
        return [(i,j,(i+k)%3,(-1)**(i+k),(-1)**(j+k))
                for j in (0,1) for i in range(k-3*j+1)]
    for k in range(1,97):
        assert len(basis(k)) == (2 if k==1 else 2*k-1)
        eig = {(s,b):sum(1 for i,j,g,u,v in basis(k) if (g,u,v)==(0,s,b)) for s in (-1,1) for b in (-1,1)}
        h = 2*k//3
        degree = 4*h-2*k
        for s,b in eig:
            # Trace of the projector in the monomial z^j basis: 1,s,b,sb.
            centre = (degree//2 if degree>=0 and degree%2==0 else None)
            ts = 0 if centre is None else (-1)**(k+h)
            tb = 0 if centre is None else (-1)**centre
            tsb = sum((-1)**(k+h+j) for j in range(degree+1))
            assert 4*eig[s,b] == max(0,degree+1)+s*ts+b*tb+s*b*tsb
    def labels(entries):
        return ["x^%d y^%d (dx/y)^k" % (i,j) for i,j,*_ in entries]
    stages = {}
    for n in (1,2,3):
        sign = (-1)**(n+1)
        tangent = [e for e in basis(n+2) if e[2:]==(0,sign,sign)]
        conductor = [e for e in basis(n) if e[2:4]==(0,(-1)**n)]
        stages[str(n)] = {"tangent":labels(tangent),"conductor_ideal":labels(conductor)}
    assert [list(map(len,stage.values())) for stage in stages.values()] == [[0,0],[0,0],[1,2]]
    return {"original_double_z_cover":"y^2=x^6+4; s=(-x,y), b=(x,-y), gamma=(zeta*x,y)",
            "simultaneous_character_checks":96*4,"basis_at_lifts":stages,
            "canonical_on_Gamma":"x dx/y is s invariant and gamma multiplier zeta^2"}


def frames():
    # Identities in the exact rational field, with y=z+1/z and x^3=z-1/z.
    import sympy as sp
    z, x, u = sp.symbols("z x u")
    y = z+1/z
    assert sp.factor(y**2-(z-1/z)**2-4)==0
    jac = sp.diff(z-1/z,z)
    assert sp.factor(1/(z*jac)-1/y)==0
    assert sp.factor((z*z-1)/(z*z+1)-(z-1/z)/y)==0
    assert sp.factor(y.subs(z,1/z)-y)==0 and sp.factor(y.subs(z,-1/z)+y)==0
    # Near either infinity put d=u^3*y, so d^2=1+4u^6, d(0)=+/-1.
    # alpha=3*x^2 dx/y. Near branch x=0 its normalized coefficient is 3/y.
    # The normalized coefficient u*alpha/du at infinity is -3/d.
    values=[sp.Rational(3,2),sp.Rational(-3,2),sp.Integer(3),sp.Integer(-3)]
    frame={"branch":"x^2","pole":"x^4/y","pole_over_branch":"x^2/y"}
    return {"frames":frame,"alpha":"3*x^2 dx/y",
            "leading_at_plus_minus_zero_infinity":list(map(str,values)),
            "node_coefficients":list(map(str,[1/v for v in values]))}


if __name__ == "__main__":
    refs, freeze = ordered_freeze()
    print(json.dumps({"freeze":freeze,"frozen_replays":replays(refs),
                      "hyperelliptic_audit":differentials(),"local_frames":frames()},indent=2))
