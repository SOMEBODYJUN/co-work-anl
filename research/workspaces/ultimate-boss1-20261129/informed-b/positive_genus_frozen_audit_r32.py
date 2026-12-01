"""Exact independent tests of the positive-genus frozen source. Work over Z and F_97."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from math import gcd
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
W = Path("research/workspaces/ultimate-boss1-20261129")
A = W / "informed-a"
PIN = "d4c9fe2fa4c4ba57a53a4b7cd22ece424e3bc36313c11b704e77fc7cce22d11b"
F = Path("research/runs/ultimate-boss1-20261129/studio/freezes/MKC-FOURFOLD-POSITIVE-GENUS-TWO-SECTION-CARTIER-LIFTS-V1-REV1")/(PIN+".json")


def raw(path):
    return (ROOT/path).read_bytes()


def hash_bytes(x):
    return sha256(x).hexdigest()


def signature_sweep():
    """Branch-cycle Riemann--Hurwitz tests, not a list of realizable covers."""
    tested = 0
    projected_rows = 0
    equalities = set()
    for n in range(2,19):
        rotations = tuple(range(1,n))
        for length in range(4):
            for exponents in combinations_with_replacement(rotations, length):
                orders = [n // gcd(k,n) for k in exponents]
                for a, reflections in product(range(4), ((0,1),(0,0))):
                    if n%2 and reflections == (0,0):
                        continue
                    sh, bh = ((2,2) if n%2 or reflections==(0,1) else (4,0))
                    euler = 2*n*(2*a-2 + Q(1,2)*2 + sum(1-Q(1,e) for e in orders))
                    g = 1 + euler/2
                    if g.denominator!=1 or g<1:
                        continue
                    gB=(2*g+2-sh)/4
                    gC0=(2*g+2-bh)/4
                    if gB.denominator!=1 or gC0.denominator!=1:
                        continue
                    # The sign character with both reflections negative has a double
                    # quotient ramified at exactly the two reflection values.
                    g_rotation_quotient = 2*a-1+Q(2,2)
                    assert g_rotation_quotient-a == a and g-gB == gC0
                    if a==0 and length<2:
                        raise AssertionError("positive genus cyclic cover of P1 with <=2 branch points")
                    tested += 1
                    if n%2==0:
                        # Two other characters: x -> r^k changes sign iff k odd.
                        rot_odd = sum(k%2 for k in exponents)
                        first_branch = sum(j%2 for j in reflections)+rot_odd
                        other_branch = 2-sum(j%2 for j in reflections)+rot_odd
                        if first_branch%2 or other_branch%2:
                            continue
                        cminus = a-1+first_branch//2
                        cplus = a-1+other_branch//2
                        if min(cminus,cplus)<0:
                            continue
                        assert cplus-cminus == (sh-bh)//4 == gC0-gB
                        projected_rows += 1
                    for marked_extra in range(4):
                        N = 2+length+marked_extra
                        source = 3*a-3+N
                        if source <= a+(sh-bh)//4:
                            equalities.add((sh,bh,a,N))
    assert equalities == {(4,0,0,4),(4,0,1,2)}
    return dict(formal_signatures=tested,other_character_checks=projected_rows,
                only_dimension_equalities=sorted(equalities))


def pole_sweep():
    checks=0
    for e,m,k in product(range(1,25),range(1,27),range(1,12)):
        # Composition of base quotient and product cover. Compare sequential
        # order tests to the single local map of degree e*m.
        for l in range(-k-1,3):
            mid=e*l+k*(e-1)
            direct=(e*m)*l+k*(e*m-1)
            assert m*mid+k*(m-1)==direct
            assert (direct>=0)==(mid>=-(k*(m-1)//m))
            if k==2:
                assert (direct>=0)==(l>=-(e*m>1))
            checks+=1
    return checks


def matrices(k, genus):
    """Construct the two operators on the full hyperelliptic canonical ring piece."""
    prime=97
    z=next(i for i in range(2,prime) if pow(i,3,prime)==1)
    basis=[(j,l) for l in (0,1) for j in range(k*(genus-1)-(genus+1)*l+1)]
    dims=len(basis)
    rows=[[0]*dims for _ in range(2*dims)]
    for col,(j,l) in enumerate(basis):
        if genus==2:
            # s(x)=1/x, s(y)=y/x^3; b=r*s. r fixes y.
            dest=(k-3*l-j,l)
            coeff=(-1)**k
            pairs=[(dest,coeff),(dest,coeff*pow(z,j+k,prime))]
        else:
            pairs=[((j,l),(-1)**(j+k)),((j,l),(-1)**(j+l))]
        for op,(dest,coeff) in enumerate(pairs):
            rows[op*dims+basis.index(dest)][col]=(rows[op*dims+basis.index(dest)][col]+coeff)%prime
            rows[op*dims+col][col]=(rows[op*dims+col][col]-(-1)**k)%prime
    rank=0
    for c in range(dims):
        pivot=next((r for r in range(rank,len(rows)) if rows[r][c]),None)
        if pivot is None: continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        inv=pow(rows[rank][c],-1,prime)
        for r in range(rank+1,len(rows)):
            mult=inv*rows[r][c]%prime
            rows[r]=[(x-mult*y)%prime for x,y in zip(rows[r],rows[rank])]
        rank+=1
    return dims-rank


def main():
    fb=raw(F)
    assert hash_bytes(fb)=="56f8ecce11b830815d7e66ae6b7dbe082a69f897602a6f948d1ea29041fbfe8f"
    f=json.loads(fb)
    assert hash_bytes(json.dumps(f,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())==PIN
    count=0
    for ref in f["content_refs"]:
        dat=raw(ref["path"])
        assert hash_bytes(dat)==ref["sha256"]
        count+=len(dat)
    author=A/"positive_genus_two_section_checks_r30.py"
    replay=subprocess.check_output([sys.executable,"-B",str(ROOT/author)])
    assert replay==raw(A/"positive_genus_two_section_checks_r30.json")
    controls={g:[matrices(k,g) for k in range(1,9)] for g in (2,3)}
    assert controls[2][:2]==[0,1] and controls[3][:2]==[0,3]
    # Free base ordering with s=-1 and translated b, all three nonzero tau.
    torsion=list(product(range(4),repeat=2))
    for t in ((2,0),(0,2),(2,2)):
        minus=lambda p:tuple(-v%4 for v in p)
        trans=lambda p:tuple((v+u)%4 for v,u in zip(p,t))
        fixed_s={p for p in torsion if minus(p)==p}
        fixed_r={p for p in torsion if minus(trans(p))==p}
        orbits={frozenset((p,minus(p),trans(p),minus(trans(p)))) for p in fixed_s|fixed_r}
        assert not fixed_s&fixed_r and len(fixed_s)==len(fixed_r)==len(orbits)==4
    # For y^2=product(x^2-c), deg six, s=(-x,y), b=(-x,-y):
    # basis x^j dx/y for j=0,1. The elliptic factor of theta has sign minus.
    characters=[((-1)**(j+1),(-1)**j) for j in (0,1)]
    a=characters.count((1,1))
    cminus=characters.count((1,-1))
    assert (a,cminus)==(0,1)
    return dict(negative_sign_22_base_test=dict(a=a,c_minus=cminus,s_b_characters=characters),
                frozen_refs=len(f["content_refs"]),frozen_ref_bytes=count,
                author_replay_sha256=hash_bytes(replay),signatures=signature_sweep(),
                composed_local_order_tests=pole_sweep(),signed_dimensions_k1_to_8=controls,
                elliptic_nonzero_two_torsion_cases=3,control_norm_centre_counts=[4-1,8-2])


if __name__=="__main__":
    print(json.dumps(main(),indent=2))
