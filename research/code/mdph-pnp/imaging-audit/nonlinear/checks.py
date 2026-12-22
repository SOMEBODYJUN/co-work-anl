"""Offline deterministic operator checks. Does not call a network or need data downloads."""
import numpy as np
import torch
from sar import LogGamma, SCALE, SIZE, case

def audit():
    rng = np.random.default_rng(407)
    known = rng.random((SIZE,SIZE))<.5
    op = LogGamma(known)
    max_rel = {}
    for kind,tol in [(torch.float64,1e-12), (torch.float32,5e-6)]:
        errs = []
        y = torch.tensor(rng.uniform(-.4,1.5,known.shape),dtype=kind)
        z = torch.tensor(rng.uniform(-.8,1.7,known.shape),dtype=kind)
        for lam in [0.,1e-4,.5,1.5,4.,8.,20.]:
            v = op.prox(z,y,lam)
            assert torch.equal(v[~known], z[~known])
            a,b,c = [t.double().numpy()[known] for t in (z,y,v)]
            jump = lam/SCALE*np.expm1(SCALE*(b-c))
            errs.append(np.max(np.abs(c-a-jump)/(1.+np.abs(c-a)+lam)))
        max_rel[str(kind)] = float(max(errs))
        assert max(errs)<tol
    a = np.exp(rng.normal(4,.5,(SIZE*2,SIZE*2)))
    op, y, target, score, r, c = case(a,1)
    assert int(score.sum())==1024 and int(op.known.sum())==2048
    a[r:r+SIZE,c:c+SIZE][~op.known] *= 100
    changed, y2, target2, *_ = case(a,1)
    assert np.all(target2!=target) and torch.equal(y,y2)
    z,z2 = op.init(y),changed.init(y2)
    assert torch.equal(z,z2) and torch.equal(op.prox(z,y,.5),changed.prox(z2,y2,.5))
    print('max scaled stationarity errors',max_rel)
    print('held-out mutation check passed')

if __name__=='__main__':
    audit()
