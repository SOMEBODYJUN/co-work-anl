"""Put the mod-five correction inside K_144 and replay one actual word modulo 720."""
import json
from pathlib import Path
import sys

import numpy as np
from sympy import Matrix, factorint

from congruence_lifts_025 import word12
from congruence_review_026 import EYE, expand, flip, matrices, matrix_power, word
from five_words_026 import (IndependentRows, commutator, encode_target, inverse_field,
                            seed, split_transvection, verifier, word_data)
from transverse_group_024 import transverse

HERE = Path(__file__).resolve().parent


def invert(a,m):
    # Newton lifting prime by prime, then scalar CRT entrywise.
    out = 0*EYE
    for p,k in factorint(m).items():
        p,k = int(p),int(k)
        q = p**k
        x = inverse_field(a,p)
        precision = p
        while precision<q:
            precision = min(precision**2,q)
            x = x @ ((2*EYE-a@x)%precision)%precision
        scale = (m//q)*pow(m//q,-1,q)
        out = (out+scale*x)%m
    assert np.array_equal(a@out%m,EYE) and np.array_equal(out@a%m,EYE)
    return out


def old144(gens,m):
    seeds = json.loads((HERE/"principal_seeds_025.json").read_bytes())
    words = json.loads((HERE/"transverse_words_025.json").read_bytes())
    corrections,lengths = [],[]
    for key,entry in zip(("24","36","48"),seeds):
        choices = [expand(z) for z in entry["seeds"]]
        lifts = {s*(i+1):word(w if s==1 else flip(w),gens,m)
                 for i,w in enumerate(choices) for s in (1,-1)}
        block = EYE
        size = 0
        for sid,path in words[key]:
            block = block @ word(path,gens,m)%m @ lifts[sid]%m @ word(flip(path),gens,m)%m
            size += 2*len(path)+len(choices[abs(sid)-1])
        corrections.append(block)
        lengths.append(size)
    c2,c3,c4 = corrections
    w = word12()
    value = matrix_power(c4@c2%m,9,m) @ matrix_power(c3,4,m)%m @ word(w,gens,m)%m
    return value,9*(lengths[2]+lengths[0])+4*lengths[1]+len(w)


def transfer(gens):
    # Conjugates the standard I+F A* to the seed U^15624 modulo five.
    v,f = split_transvection(seed(gens,5))
    j = int(np.flatnonzero(f)[0])
    u = EYE[:,j] * pow(int(f[j]),-1,5)%5
    kernel = IndependentRows()
    assert kernel.add(v)
    copies = []
    for i in range(20):
        x = (EYE[:,i]-f[i]*u)%5
        if kernel.add(x):
            copies.append(x)
    k = np.column_stack([u,*copies,v])
    k[:,1] = k[:,1]*pow(int(Matrix(k).det()),-1,5)%5
    assert int(Matrix(k).det())%5==1
    assert np.array_equal(k[:,19],v) and np.array_equal(f@k%5,EYE[0])
    assert np.array_equal(k @ (EYE+np.outer(EYE[:,19],EYE[0]))%5 @ inverse_field(k)%5,seed(gens,5))
    return k


def make(main,gens):
    roots = word_data(gens,main["axes"],main["frames"])
    w144,_ = old144(gens,5)
    target = np.array(transverse(6),dtype=np.int64)
    error = target @ inverse_field(w144)%5
    return {"old_translation_letter":5,"old_translation_power":576,
            "conjugator":encode_target(transfer(gens),roots),"correction":encode_target(error,roots)}


def verify(primary,extra,gens):
    m = 720*7
    t = np.array(transverse(6),dtype=np.int64)
    old,length144 = old144(gens,m)
    assert np.array_equal(old%144,t%144)
    templates = {**primary,"words":{"h":primary["words"]["F_lam10"],"k":extra["conjugator"]}}
    evaluated = verifier(templates,gens,m)
    h,lh = evaluated["h"]
    k,lk = evaluated["k"]
    ell,n = extra["old_translation_letter"],extra["old_translation_power"]
    shift = matrix_power(gens[ell]%m,n,m)
    assert np.array_equal(shift%144,EYE) and np.array_equal(shift%5,gens[5]%5)
    b = commutator(shift,h,invert(shift,m),invert(h,m),m)
    assert np.array_equal(b%144,EYE) and np.array_equal(b%5,(EYE+np.outer(EYE[:,19],EYE[0]))%5)
    lifted = k @ b %m @ invert(k,m)%m
    length = 2*lk+2*(lh+n)
    assert np.array_equal(lifted%144,EYE) and np.array_equal(lifted%5,seed(gens,5))
    only = {**primary,"words":{"delta":extra["correction"]}}
    correction,lc = verifier(only,gens,m,(lifted,invert(lifted,m),length))["delta"]
    assert np.array_equal(correction%144,EYE)
    result = correction @ old%m
    assert np.array_equal(result%720,t%720)
    i,j = np.argwhere((result-t)%7)[0]
    print("K144 seed [t10^576,h] is I modulo 144 and I+F A* modulo 5.")
    print("Conjugating word",len(extra["conjugator"]),"blocks; corrected K144 seed letter count",length)
    print("K144 correction",len(extra["correction"]),"blocks; previous W144 letter count",length144)
    print("Combined word on all 400 entries modulo 720; uncancelled letters",lc+length144)
    print("First discrepancy modulo 7 (one-based)",int(i+1),int(j+1),int(result[i,j]%7),int(t[i,j]%7))


if __name__ == "__main__":
    primary = json.loads((HERE/"five_words_026.json").read_bytes())
    generators = matrices()
    if sys.argv[1:] == ["--emit"]:
        print(json.dumps(make(primary,generators),separators=(",",":")))
    else:
        assert not sys.argv[1:]
        extra = json.loads((HERE/"coprime_word_026.json").read_bytes())
        assert extra==make(primary,generators)
        verify(primary,extra,generators)
