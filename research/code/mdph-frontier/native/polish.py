"""Run the two anchor choices, including the unmodified ContactBench snapshots."""
import ctypes as ct
import csv
from pathlib import Path
import os
import sys
import numpy as np
from contact_host import hand_cases, synthetic_cases

lib = ct.CDLL(str(Path(__file__).resolve().with_name('libpolish.so')))
arr = np.ctypeslib.ndpointer(dtype=np.float64)
lib.polish.argtypes = [ct.c_int,arr,arr,arr,ct.c_int,ct.c_int,arr,arr]
lib.polish.restype = ct.c_double


def cases():
    for source in (hand_cases,synthetic_cases):
        for label,seed,k,W,b,_ in source():
            yield label,seed,k,W,b,np.ones(len(b)//3)
    for name in ['2cubes_t0','sliding_cube']:
        problem = np.load(Path(os.environ['GRAPH_DATA']) / 'bench/tests/python/data' / (name+'.npz'))
        idx = np.arange(problem['g'].size).reshape(-1,3)[:,[2,0,1]].flatten()
        yield name,0,0,problem['G'][np.ix_(idx,idx)],problem['g'].ravel()[idx],problem['mus']


def audit(W,b,x,mu):
    v = (W @ x + b).reshape(-1,3)
    x = x.reshape(-1,3)
    scales = 1./np.diag(W)[::3]
    u = v.copy()
    u[:,0] += mu*np.linalg.norm(v[:,1:],axis=1)
    z = x - scales[:,None]*u
    t = np.linalg.norm(z[:,1:],axis=1)
    normal = np.maximum(0.,(z[:,0]+mu*t)/(1+mu**2))
    active = t>mu*z[:,0]
    z[active,0] = normal[active]
    z[active,1:] *= (mu[active]*normal[active]/np.maximum(t[active],1e-30))[:,None]
    natural = (np.linalg.norm(z-x,axis=1)/scales).max()
    violation = np.maximum(0,np.linalg.norm(x[:,1:],axis=1)-mu*x[:,0]).max()
    return natural, max(0,-v[:,0].min()),violation


def run(reps):
    writer = csv.writer(sys.stdout)
    writer.writerow('scene seed frame nc budget method natural closing cone calls newton singular accepted rejected us'.split())
    for label,seed,k,W,b,mu in cases():
        W = np.asfortranarray(W)
        b = np.ascontiguousarray(b)
        mu = np.ascontiguousarray(mu)
        assert np.allclose(W,W.T)
        x = np.empty_like(b)
        stats = np.empty(6)
        for budget in [20,40]:
            for mode,name in enumerate(['Origin','Nearest','Sweep']):
                timings = [lib.polish(len(b),W,b,mu,budget,mode,x,stats) for _ in range(reps)]
                metrics = audit(W,b,x,mu)
                assert np.isclose(metrics[0],stats[0],atol=1e-9,rtol=1e-6)
                writer.writerow([label,seed,k,len(mu),budget,name,*metrics,
                                 *stats[1:].astype(int),np.median(timings)])
        sys.stdout.flush()


if __name__ == '__main__':
    run(int(sys.argv[1]))
