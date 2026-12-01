"""Different-author I024 check: source pins, signed operator, HNF and packed-lane word algebra."""
from collections import deque
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from congruence_lifts_025 import SignedWords, word12
from transverse_group_024 import transverse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PIN = "30b6101182535984ade5c388e20e7419c11b3012aac313fe6b2d4c0aacd4c118"
ART = "MKC-B2-TRANSVERSE-SIX-DIVISIBILITY-CONGRUENCE-I024"
HASH = "f112dd87c32edf7dd3cff99c057d5f79473985eb2cd38c01e53cb7658f7db8fb"


def digest(data):
    return sha256(data).hexdigest()


def canonical(obj):
    return digest(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def receipt():
    f = ROOT/"research/runs/ultimate-boss2-20261129/studio/freezes"/(ART+"-V1")/(PIN+".json")
    raw = f.read_bytes()
    record = json.loads(raw)
    assert len(raw) == 5244 and digest(raw) == "15bd477f0f1447dc9d980f379d7ab2945470954fc3739cb44cac32982b72b5e4"
    assert canonical(record) == PIN and record["authors"] == ["/root/boss2_independent_r024"]
    refs = record["content_refs"]
    assert len(refs) == 22 and refs[17]["path"].endswith("/packet-full.json")
    for i, ref in enumerate(refs):
        if i == 17:
            continue
        assert digest((ROOT/ref["path"]).read_bytes()) == ref["sha256"]
    data = (HERE/"transverse_intersection_024.md").read_bytes()
    assert len(data) == 16085 and digest(data) == HASH and data == (ROOT/refs[0]["path"]).read_bytes()
    artifact = json.loads((ROOT/refs[15]["path"]).read_bytes())
    assert canonical(artifact) == record["artifact_ref"]["revision_pin"]
    assert record["artifact_ref"]["path"] == refs[15]["path"]
    assert artifact["evidence_refs"] == refs[1:15] and artifact["note_ref"] == refs[0]
    for i, pin in ((16,record["spec_pin"]),(21,record["packet_pins"]["obstacle"])):
        assert canonical(json.loads((ROOT/refs[i]["path"]).read_bytes())) == pin
    print("I024 freeze 5244 bytes; 21/22 ordered raw pins, authorized canonical pins, 16085-byte note; index 17 unopened.")
    for name in ("old_frames_check_024","transverse_group_024","modular_algebra_024","congruence_words_024"):
        data = subprocess.check_output([sys.executable,"-B",str(HERE/(name+".py"))],cwd=HERE)
        assert data == (HERE/(name+".out")).read_bytes()
        print(name,len(data),digest(data),flush=True)


def signed_operator():
    eye, ell = sp.eye(20), sp.eye(8)
    h = sp.Matrix.hstack(ell[:,1]+ell[:,2]-ell[:,3]-ell[:,4],
                         ell[:,1]+ell[:,2]-ell[:,3]-ell[:,5])
    d = sp.Matrix([3]+[1]*7)
    height = d*d.T-sp.diag(1,*([-1]*7))
    assert h.T*height*h == sp.Matrix([[4,3],[3,4]])
    c = sp.zeros(20)
    c[0,:3] = sp.Matrix([[4,3,4]])
    c[0,3:11], c[0,11:19], c[0,19] = -2*h[:,0].T*height, -2*h[:,1].T*height, 4
    c[1,:],c[2,:],c[3,:] = eye[1,:],eye[0,:],eye[2,:]
    c[4:12,3:11] = c[12:20,11:19] = ell
    c[4:12,0],c[4:12,1] = -h[:,0]/2,-h[:,1]/2
    c[12:20,1],c[12:20,2] = -h[:,0]/2,-h[:,1]/2
    log = sp.zeros(20)
    log[1,0],log[2,1],log[3,1] = 2,8,8
    flip = sp.diag(*([1]*12+[-1]*8))
    assert flip**2 == eye and flip*log == log*flip and log**3 == sp.zeros(20)
    first = c.inv()*flip*(eye+log+log**2/2)*c
    assert first == transverse(1) and first.det()==1 and all(x.is_Integer for x in first)
    for n in (-17,-8,-3,-2,0,3,6,12):
        assert c.inv()*flip**(n%2)*(eye+n*log+n*n*log**2/2)*c == first**n
    f = eye[:,-1]
    t3 = first**3
    group = SignedWords()
    gmat = [sp.Matrix(group.matrices[i]) for i in range(1,21)]
    e = [eye[:,4]+eye[:,5]+eye[:,6],eye[:,7]+eye[:,8],eye[:,12]+eye[:,13]+eye[:,14],
         eye[:,15]+eye[:,16],f,eye[:,9]-eye[:,10],eye[:,17]-eye[:,18]]
    positions = [4,7,12,15,19,9,17]
    basis = sp.Matrix.hstack(*e, *(eye[:,i] for i in range(20) if i not in positions))
    assert abs(basis.det())==1
    for i,g in enumerate([*gmat,t3]):
        b = (basis.inv()*g*basis).applyfunc(lambda x:x%3)
        assert b[5:,:5]==sp.zeros(15,5) and b[7:,:7]==sp.zeros(13,7)
        test = int((b[5:7,5:7].det()-g.det())%3)
        assert test == (1 if i==20 else 0)
    w60=sp.eye(20)
    for letter in word12():
        w60=(w60*sp.Matrix(group.matrices[letter])).applyfunc(lambda x:x%60)
    target=first**6
    assert all(x%12==0 for x in w60-target)
    assert (int(w60[0,1]%5),int(target[0,1]%5))==(4,2)
    print("Conjugated nilpotent log, eight component signs, 21 flag blocks, 64-conjugate product on 400 entries verified.")
    return gmat, first


def orbit_bases(gmat):
    eye = sp.eye(20)
    def stable(generators, seeds):
        current = seeds
        while True:
            blocks = [current]+[g*current for g in reversed(generators)]
            enlarged = hermite_normal_form(sp.Matrix.hstack(*blocks))
            if enlarged == current:
                return current
            current = enlarged
    for side, gs, seed, expected in (("primal", gmat, eye[:,19], [1]+[4]*4+[12]*15),
                                     ("dual", [g.T for g in gmat], eye[:,:3], [1]*7+[4]*2+[12]*11)):
        basis=stable(gs,seed)
        factors=list(map(abs,smith_normal_form(basis,domain=sp.ZZ).diagonal()))
        assert factors==expected and all(x.is_Integer for x in 12*basis.inv())
        assert all(all(x.is_Integer for x in basis.inv()*g*basis) and abs(g.det())==1 for g in gs)
        print(side,"index",abs(basis.det()),"least scalar",factors[-1])
    # Direct products of the shift generators, with no construction of a general old element.
    for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
        v = gmat[4+8*i+6]*gmat[4+8*i+7].inv()
        e = gmat[4+8*j+6]
        assert v*e-v-e+eye == eye[:,19]*eye[k,:]
    print("Rank-one polarized differences are F tensor each of the three Q rows.")


class LaneModule:
    """A byte lane per entry; ordinary digit subtraction with independent offsets in 400 lanes."""
    ones = int.from_bytes(bytes([1])*400, "little")

    def __init__(self, prime, precision):
        self.p, self.k, self.q = prime, precision, prime**precision
        self.pivots=[{} for _ in range(precision)]
        self.pending=deque()

    def pack(self, matrix):
        a=np.asarray(matrix % self.q,dtype=np.uint8)
        return int.from_bytes(a.tobytes(), "little")

    def unpack(self, x):
        return np.frombuffer(x.to_bytes(400,"little"),dtype=np.uint8).astype(np.int64).reshape(20,20)

    def mod(self, x):
        if self.p==2:
            return x & ((self.q-1)*self.ones)
        # Every lane is at most 26, after adding 18 before a subtraction.
        for _ in range(2):
            high = (x+(128-self.q)*self.ones) & (128*self.ones)
            x -= (high>>7)*self.q
        return x

    def digits(self,x,level):
        if self.p==2:
            return (x>>level)&self.ones,0
        a,b,c,d = ((x>>j)&self.ones for j in range(4))
        if level == 1:
            return a,c   # only 0,3,6 after the first layer is reduced
        return (a & ~b & ~c) | (c & ~a & ~b) | (a & b & c), (b & ~a & ~c) | (a & c & ~b) | d

    def reduce(self,x):
        for j,basis in enumerate(self.pivots):
            while True:
                pos,neg=self.digits(x,j)
                nz=pos|neg
                if not nz:
                    break
                key=nz&-nz
                if key not in basis:
                    return j,key,x,1 if key&pos else 2
                scalar=1 if key&pos else 2
                x=self.mod(x+2*self.q*self.ones-scalar*basis[key])
        assert x==0
        return self.k,0,x,0

    def insert(self,x):
        j,key,row,unit=self.reduce(x)
        if j==self.k:
            return
        row=self.mod(unit*row)
        self.pivots[j][key]=row
        self.pending.append(self.unpack(row))
        if j+1<self.k:
            self.insert(self.mod(self.p*row))

    def span(self,generators):
        self.insert(self.pack(np.eye(20,dtype=np.int64)))
        while self.pending:
            a=self.pending.popleft()
            for g in generators:
                self.insert(self.pack(a @ g))   # right multiplication and the opposite pivot order
        return [len(table) for table in self.pivots]


def additive(gmat,t):
    for p,k,expected in ((2,3,[158,165,400]),(3,2,[247,400])):
        module=LaneModule(p,k)
        q=p**k
        # Truth table for every scalar subtraction used by a single lane.
        for a in range(q):
            for b in range(q):
                for s in range(1,p):
                    assert module.mod((a+2*q-s*b)*module.ones) == ((a-s*b)%q)*module.ones
        arrays=[np.asarray(g,dtype=np.int64)%q for g in reversed(gmat)]
        ranks=module.span(arrays)
        assert ranks==expected
        tester=lambda m:module.reduce(module.pack(np.asarray(m,dtype=np.int64)))[0]
        assert (tester(t),tester(t**(2 if p==2 else 3))) == ((1,3) if p==2 else (0,2))
        print("Right-word scalar lanes",q,"lowest pivots",ranks,flush=True)


if __name__=="__main__":
    receipt()
    matrices,t=signed_operator()
    orbit_bases(matrices)
    additive(matrices,t)
