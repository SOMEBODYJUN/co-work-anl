"""Exact enumeration on the normalized finite set of possible old fibres modulo eight."""
import numpy as np

from congruence_lifts_025 import EYE, SignedWords, conjugate, transverse

def pack_binary(columns):
    return ((1 << np.arange(20, dtype=np.int64)) @ (columns % 2))

def orbit_eight():
    g=SignedWords()
    f=np.eye(20,dtype=np.int64)[:,-1]
    blocks = ((np.arange(1024)[:,None] >> np.arange(10)) & 1).T
    action=[]
    for i in range(1,21):
        a=g.matrices[i]
        sign=-1 if i==1 else 1
        assert np.all((sign*a@f-f) % 4 == 0)
        direction=pack_binary((sign*a@f-f)//4)
        lo=pack_binary(a[:,:10] @ blocks)
        hi=pack_binary(a[:,10:] @ blocks)
        action.append((lo,hi,int(direction) | ((int(sign==-1))<<20)))
    seen=np.zeros(2**21,dtype=bool)
    seen[0]=True
    frontier=np.array([0],dtype=np.int64)
    shells=[]
    while len(frontier):
        shells.append(len(frontier))
        new=[]
        for lo,hi,d in action:
            y=lo[frontier&1023]^hi[(frontier>>10)&1023]^(frontier&(1<<20))^d
            batch=y[~seen[y]]
            if len(batch):
                batch=np.unique(batch)
                seen[batch]=True
                new.append(batch)
        frontier=np.concatenate(new) if new else np.empty(0,dtype=np.int64)
    print("Signed orbit modulo eight by breadth shells:",shells,"total",int(seen.sum()))
    # Write gF = (-1)^s (F+4v). The first three bits of v determine its sign.
    vectors=np.arange(1<<20,dtype=np.int64)
    sign=(vectors ^ (vectors>>1) ^ (vectors>>2)) & 1
    expected=vectors | (sign<<20)
    assert np.all(seen[expected]) and seen.sum()==len(expected)
    for i,(lo,hi,delta) in enumerate(action,1):
        parity=lambda v:(int(v) & 7).bit_count()%2
        assert parity(delta)==(delta>>20)
        assert all(parity(int(lo[1<<j]))==int(j<3) for j in range(10))
        assert all(parity(int(hi[1<<j]))==0 for j in range(10))
    target=np.asarray(transverse(6)[:,19],dtype=np.int64).ravel()
    assert np.array_equal(target%8,5*f%8) and seen[1<<19]
    print("Exactly one sign per v in F2^20; that sign bit is v_A+v_k+v_B. T^6 F reduces to 5F in this orbit.")
    return seen,action

def binary_operator():
    group = SignedWords()
    first, second = (1,2,14)*30, (1,2,10,9)*30
    correction = conjugate(first,(1,)) + conjugate(first,(4,2)) + conjugate(second,(14,1,4))
    word = correction + (14,15,16,18)
    target = np.asarray(transverse(1),dtype=np.int64)
    for seed in (first,second):
        assert np.array_equal(group.evaluate(seed,2)[:19],EYE[:19])
    assert len(word)==316 and np.array_equal(group.evaluate(word,2),target%2)
    bad = np.argwhere((group.evaluate(word,4)-target)%4)
    assert len(bad)
    i,j=map(int,bad[0])
    print("The 316-letter word equals T on all 400 positions modulo two; first difference modulo four",
          (i+1,j+1), (int(group.evaluate(word,4)[i,j]),int(target[i,j]%4)))


if __name__ == "__main__":
    orbit_eight()
    binary_operator()
