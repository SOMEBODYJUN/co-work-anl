"""Construct and replay exact compressed words in the twenty actual generators modulo five."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

from congruence_review_026 import EYE, flip, matrices, matrix_power, word
from transverse_group_024 import transverse

HERE = Path(__file__).resolve().parent
P = 5
SIZE = 20
SEED_POWER = 15624


def inverse_field(matrix, p=P):
    n = len(matrix)
    a = np.column_stack((matrix, np.eye(n,dtype=np.int64))) % p
    for j in range(n):
        candidates = np.flatnonzero(a[j:,j])
        if not len(candidates):
            raise ValueError("singular basis")
        i = j + int(candidates[0])
        a[[j,i]] = a[[i,j]]
        a[j] = a[j] * pow(int(a[j,j]),-1,p) % p
        column = a[:,j].copy()
        column[j] = 0
        a = (a - column[:,None] * a[j]) % p
    assert np.array_equal(a[:,:n],np.eye(n,dtype=np.int64))
    return a[:,n:]


class IndependentRows:
    def __init__(self):
        self.pivots = {}

    def add(self, vector):
        v = vector.copy() % P
        for j,r in sorted(self.pivots.items()):
            v = (v - v[j] * r) % P
        places = np.flatnonzero(v)
        if not len(places):
            return False
        j = int(places[0])
        self.pivots[j] = v * pow(int(v[j]),-1,P) % P
        return True


def seed(gens,m):
    return matrix_power(gens[1] % m,SEED_POWER,m)


def split_transvection(g):
    n = (g - EYE) % P
    i,j = np.argwhere(n)[0]
    v = n[:,j] * pow(int(n[i,j]),-1,P) % P
    f = n[i,:]
    assert f @ v % P == 0
    assert np.array_equal(n,np.outer(v,f)%P)
    return v,f


def search_paths(gens):
    v,f = split_transvection(seed(gens,P))
    axes, frames = IndependentRows(),IndependentRows()
    assert axes.add(v) and frames.add(f)
    axis_paths, frame_paths = [],[[]]
    # The path order only selects one finite certificate.
    alphabet = [*range(1,21),*range(-1,-21,-1)]
    for d in range(1,5):
        for path in product(alphabet,repeat=d):
            if any(a == -b for a,b in zip(path,path[1:])):
                continue
            g = word(path,gens,P)
            gi = word(flip(path),gens,P)
            w,p = g@v%P,f@gi%P
            if len(frame_paths)<SIZE and frames.add(p):
                frame_paths.append(list(path))
            if (len(axis_paths)<SIZE-2 and f@w%P==0 and p@v%P
                    and axes.add((-int(p@v%P)*w)%P)):
                axis_paths.append(list(path))
            if len(axis_paths)==SIZE-2 and len(frame_paths)==SIZE:
                return axis_paths,frame_paths
    raise RuntimeError("axis or dual span incomplete")


def commutator(a,b,ai,bi,m):
    return a @ b %m @ ai %m @ bi %m


def word_data(gens, axis_paths, frame_paths):
    s = seed(gens,P)
    v,f = split_transvection(s)
    axes = [v]
    si = inverse_field(s)
    for path in axis_paths:
        c,ci = word(path,gens,P),word(flip(path),gens,P)
        w,q = c@v%P, f@ci%P
        assert f@w%P==0 and q@v%P!=0
        x = (-int(q@v%P)*w)%P
        t = commutator(s,c@s%P@ci%P,si,c@si%P@ci%P,P)
        assert np.array_equal(t,(EYE+np.outer(x,f))%P)
        axes.append(x)
    j = int(np.flatnonzero(f)[0])
    extra = EYE[:,j] * pow(int(f[j]),-1,P)%P
    axes_inverse = inverse_field(np.column_stack([*axes,extra]))
    transport = [word(path,gens,P) for path in frame_paths]
    back = [word(flip(path),gens,P) for path in frame_paths]
    basis = np.stack([f@g%P for g in back])
    basis_inverse = inverse_field(basis)
    return axes_inverse,transport,back,basis,basis_inverse


def reduction(target, basis, basis_inverse):
    """Every recorded left factor is I+y e_i^t in the dual frame."""
    a = basis @ target %P @ basis_inverse %P
    factors = []
    def update(i,y):
        nonlocal a
        y = y%P
        if not np.any(y):
            return
        assert y[i]==0
        a = (a + y[:,None]*a[i])%P
        factors.append((i,y))
    for i in range(SIZE):
        if not a[i,i]:
            j = i + int(np.flatnonzero(a[i:,i])[0])
            update(j,EYE[:,i])
        y = -a[:,i] * pow(int(a[i,i]),-1,P)%P
        y[i] = 0
        update(i,y)
    assert np.array_equal(a,np.diag(np.diag(a)))
    j = SIZE-1
    for i in range(j):
        t = pow(int(a[i,i]),-1,P)
        if t==1:
            continue
        # Left factors for diag(t,t^-1), applied from right to left.
        for source,other,k in ((i,j,-t),(j,i,pow(t,-1,P)-1),(i,j,1),(j,i,t-1)):
            update(source,k*EYE[:,other])
    assert np.array_equal(a,EYE)
    # E_last ... E_1 target = I, hence target = E_1^-1 ... E_last^-1.
    return [(i,(-y)%P) for i,y in factors]


def encode_target(target,data):
    ai,_,back,b,bi = data
    result = []
    for i,y in reduction(target,b,bi):
        coeff = ai @ back[i] %P @ bi %P @ y %P
        assert not coeff[-1]
        result.append([i,"".join(str(int(a)) for a in coeff[:-1])])
    return result


def verifier(certificate,gens,m,seed_override=None):
    """Interpret literal signed paths, conjugates, commutators, powers and ordered products."""
    assert certificate["seed"] == [1,SEED_POWER]
    if seed_override is None:
        s,si,seed_length = seed(gens,m),matrix_power(gens[-1]%m,SEED_POWER,m),SEED_POWER
    else:
        s,si,seed_length = seed_override
    assert np.array_equal(s@si%m,EYE)
    bases = [s]
    lengths = [seed_length]
    for path in certificate["axes"]:
        g,gi = word(path,gens,m),word(flip(path),gens,m)
        b,bi = g@s%m@gi%m,g@si%m@gi%m
        bases.append(commutator(s,b,si,bi,m))
        lengths.append(4*seed_length+4*len(path))
    results = {}
    powers = [[matrix_power(x,e,m) for e in range(5)] for x in bases]
    frames = [(word(path,gens,m),word(flip(path),gens,m)) for path in certificate["frames"]]
    for name,blocks in certificate["words"].items():
        result = EYE
        length = 0
        for i,digits in blocks:
            assert len(digits)==19 and all(k in "01234" for k in digits)
            g,gi = frames[i]
            block = g.copy()
            for j,c in enumerate(digits):
                block = block @ powers[j][int(c)] %m
            result = result @ block %m @ gi %m
            length += 2*len(certificate["frames"][i]) + sum(int(c)*n for c,n in zip(digits,lengths))
        results[name] = result,length
    return results


def make(gens):
    ax,fr = search_paths(gens)
    data = word_data(gens,ax,fr)
    ts = {s:np.array(transverse(int(s)),dtype=np.int64)%P for s in ("1","6")}
    # A third exact word realizes the transvection sending lambda_10 into old F.
    # It is literal evidence for the simultaneous lift at an arbitrary coprime modulus.
    ts["F_lam10"] = (EYE + np.outer(EYE[:,19],EYE[3]))%P
    return {"seed":[1,SEED_POWER],"axes":ax,"frames":fr,
            "words":{s:encode_target(mat,data) for s,mat in ts.items()}}


def checks(certificate,gens):
    data = word_data(gens,certificate["axes"],certificate["frames"])
    v,f = split_transvection(seed(gens,P))
    print("U^15624 = I+v f (mod 5); v", "".join(map(str,v)), "f", "".join(map(str,f)))
    print("Common kernel axes",len(certificate["axes"])+1,"frame covectors",len(certificate["frames"]),
          "max path lengths",*[max(map(len,certificate[k])) for k in ("axes","frames")])
    ai,transport,back,b,bi = data
    elementary = {}
    for i in range(SIZE):
        for j in range(SIZE):
            if i==j:
                continue
            y = EYE[:,j]
            x = bi@y%P
            base = ai @ back[i] %P @ x %P
            assert base[-1]==0 and np.array_equal((b@(EYE+np.outer(x,b[i]))%P@bi)%P,
                                                   (EYE+np.outer(y,EYE[i]))%P)
            elementary[i,j] = [[i,"".join(str(int(k)) for k in base[:-1])]]
    replayed = verifier({**certificate,"words":elementary},gens,P)
    for (i,j),(value,_) in replayed.items():
        assert np.array_equal(b@value%P@bi%P,(EYE+np.outer(EYE[:,j],EYE[i]))%P)
    print("All 380 elementary matrices in the dual frame agree after actual signed-word evaluation.")
    evaluated = verifier(certificate,gens,35)
    for s in ("1","6","F_lam10"):
        t = np.array(transverse(int(s)),dtype=np.int64) if s.isnumeric() else EYE+np.outer(EYE[:,19],EYE[3])
        mat,length = evaluated[s]
        assert np.array_equal(mat%5,t%5)
        i,j = np.argwhere((mat-t)%7)[0]
        print("Word",s,"blocks",len(certificate["words"][s]),"uncancelled letters",length,
              "400 equal mod 5; first difference mod 7",int(i+1),int(j+1),int(mat[i,j]%7),int(t[i,j]%7))
    h = evaluated["F_lam10"][0]%5
    old,old_inv = gens[5]%5,gens[-5]%5
    delta = commutator(old,h,old_inv,inverse_field(h),5)
    assert np.array_equal(delta,(EYE+np.outer(EYE[:,19],EYE[0]))%5)
    print("[t10,I+F lambda10*] = I+F A* modulo five.")
    # A complementary numerical check of the first 5-adic tangent for the actual lift.
    taker = verifier(certificate,gens,25)["F_lam10"][0]
    assert np.array_equal(matrix_power(taker,5,25),(EYE+5*np.outer(EYE[:,19],EYE[3]))%25)
    print("The literal transvection lift to modulus 25 has fifth-power tangent F lambda10*.")


if __name__ == "__main__":
    group = matrices()
    if sys.argv[1:] == ["--emit"]:
        print(json.dumps(make(group),separators=(",",":")))
    else:
        assert not sys.argv[1:]
        cert = json.loads((HERE/"five_words_026.json").read_bytes())
        assert cert == make(group)
        checks(cert,group)
