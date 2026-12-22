"""Nonlinear log-intensity SAR PnP, deterministic blocked observation holdout."""
import csv
import hashlib
import math
import os
from pathlib import Path
import sys
from urllib.request import urlopen

import numpy as np
import torch
from scipy.ndimage import gaussian_filter
from scipy.special import digamma, wrightomega

from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.solvers import MDPHPnPSolver

ROOT = Path(__file__).resolve().parent
URL = ("https://raw.githubusercontent.com/quantau/SAR2SAR/"
       "5abed5749a9aee00d1b8db5ea47a2cbe49c99513/SAR2SAR-GRD-test/test_data/")
SCENES = {
    'Alpes1_21': '4c0ab51019db104b4ad1b179a7076c24705cdbb0085eecd8aa3f71a592677e89',
    'Damoh_21': 'a84b4c619092fdb1cdc3ec83ea691684f21aae1178feaa2cdf27d69d9a404cc4',
    'DesMoines_21': 'a24084ae9752420b9a71d02aeba7fde92c8fd762ab9bb5707a1616f91c4c8655',
    'Rennes_26': '13a4c211a34cdb178ebce7f3823ed6009f726c1371f7358a56b25e95c358afa1'
}
SCALE, SHIFT, LOOKS = 10., 4., 4.4
SIZE = 64
PILOT = next(iter(SCENES))
TEST = tuple(SCENES)[1:]
CROPS = [(.25,.25), (.5,.5), (.75,.75)]
NETWORK = 'drunet'
BUDGET = 10

def read(scene):
    path = ROOT/'data'/f'{scene}.npy'
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        with urlopen(URL+path.name, timeout=120) as r:
            data = r.read()
        if hashlib.sha256(data).hexdigest() != SCENES[scene]:
            raise ValueError('Unexpected file hash')
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != SCENES[scene]:
        raise ValueError(f'Bad SAR file {path.name}')
    return np.load(path, mmap_mode='r', allow_pickle=False)

class LogGamma:
    """The solver receives only visible entries. No hidden values in the instance."""
    def __init__(self, known):
        self.known = np.array(known, bool, copy=True)
        if not self.known.any():
            raise ValueError('At least one observation is required')

    def init(self, y):
        raw = y.numpy().astype(np.float64)
        power = np.where(self.known, np.exp(SCALE*(raw-.5)), 0.)
        smooth = gaussian_filter(power, 3.)/gaussian_filter(self.known*1., 3.)
        if not np.all(np.isfinite(smooth) & (smooth>0)):
            raise ValueError('Hole exceeds initialization support')
        y0 = np.where(self.known, raw + (math.log(LOOKS)-digamma(LOOKS))/SCALE,
                      .5 + np.log(smooth)/SCALE)
        return torch.as_tensor(y0, dtype=y.dtype)

    def prox(self, z, y, lam, warm=None):
        if not math.isfinite(lam) or lam < 0:
            raise ValueError('Bad step')
        if lam == 0:
            return z.clone()
        a = z.numpy().astype(np.float64)
        arg = np.log(lam) + lam + SCALE*(y.numpy()-a)
        v = a + (wrightomega(arg)-lam)/SCALE
        return torch.as_tensor(np.where(self.known, v, a), dtype=z.dtype)

def case(a, i):
    fr, fc = CROPS[i]
    r, c = int(a.shape[0]*fr)-SIZE//2, int(a.shape[1]*fc)-SIZE//2
    amp = np.array(a[r:r+SIZE, c:c+SIZE], dtype=np.float64)
    if not np.all(np.isfinite(amp) & (amp>0)):
        raise ValueError('Expected finite strictly positive amplitude')
    col = np.indices(amp.shape)[1] % 16
    known = (col < 4) | (col >= 12)
    score = (col >= 6) & (col < 10)
    data = (2*np.log(amp)-SHIFT)/SCALE
    y = torch.tensor(np.where(known, data, 0.), dtype=torch.float32)
    op = LogGamma(known)
    assert not (op.known & score).any()
    return op, y, data[score].copy(), score, r, c

def metrics(x, target, score):
    gap = SCALE*(target - x.numpy()[score].astype(np.float64))
    return dict(gamma=float(np.mean(np.expm1(gap)-gap)),
                mae_db=float(np.mean(np.abs(gap))*10/np.log(10)),
                bias_db=float(-np.mean(gap)*10/np.log(10)))

def sigma(lam, ratio):
    return math.sqrt(lam/LOOKS)*ratio/SCALE

def prior():
    torch.set_num_threads(int(os.environ.get('SAR_THREADS', 2)))
    model = load_denoiser(NETWORK, os.environ.get('SAR_WEIGHTS', ROOT.parent/'weights'))
    with torch.inference_mode():
        model(torch.full((SIZE,SIZE),.5), .05)
    return model

def run(model, op, y, name, lam, ratio, nfe):
    if name == 'guard2.2':
        from shared.protocol import run as guarded
        return guarded(op,model,y,name,lam=lam,sigma=sigma(lam,ratio),
                       noise=1/(SCALE*math.sqrt(LOOKS)),steps=nfe,save=range(1,nfe+1))
    method = name.split('@')[0]
    cap = float(name.split('@')[1]) if '@' in name else 2.8
    solver = MDPHPnPSolver(op, model, method=method, lam=lam,
                           sigma=sigma(lam,ratio), noise=1/(SCALE*math.sqrt(LOOKS)),
                           cap=cap, horizon=nfe)
    return solver.solve(y, max_nfe=nfe, capture=range(1,nfe+1))

def rows(model, scene, tile, block, name, lam, ratio, nfe, save=None):
    op, y, target, score, r, c = block
    init = op.init(y)
    ref = metrics(init, target, score)
    result = run(model, op, y, name, lam, ratio, nfe)
    if save is not None:
        save[name] = result.x.numpy().copy()
    step = None
    for h in result.history:
        k = h['nfe']
        x = result.snapshots[k]
        yield dict(scene=scene, tile=tile, row=r, col=c, nscore=int(score.sum()),
                   method=name, ratio=ratio, status=result.status,
                   **h, trial_alpha=step, **metrics(x,target,score),
                   init_gamma=ref['gamma'], init_mae_db=ref['mae_db'])
        step = h['alpha'] if not h['rejected'] else 1.2

def write_rows(path, seq):
    with path.open('w',encoding='utf8',newline='') as stream:
        writer = None
        for row in seq:
            if writer is None:
                writer = csv.DictWriter(stream,fieldnames=tuple(row))
                writer.writeheader()
            writer.writerow(row)
            if row['nfe']==1:
                stream.flush()

def pilot(model):
    a = read(PILOT)
    for i in [0,2]:
        block = case(a,i)
        for lam in [.5,1.5,4.]:
            for ratio in [1.,1.5]:
                for name in ['drs1.6','aa5fixed']:
                    print('pilot',i,lam,ratio,name,flush=True)
                    yield from rows(model,PILOT,i,block,name,lam,ratio,6)

def choose():
    with (ROOT/'pilot.csv').open() as stream:
        data = [r for r in csv.DictReader(stream) if int(r['nfe'])==6]
    assert len(data)==24 and all(r['status']=='budget' for r in data)
    means = {}
    for r in data:
        p = float(r['lam']),float(r['ratio'])
        means.setdefault(p,[]).append(float(r['gamma']))
    assert all(len(v)==4 for v in means.values())
    print({k:np.mean(v).item() for k,v in means.items()})
    return min(means,key=lambda k:np.mean(means[k]))

METHODS = ('drs1.6','drs1.95','guard2.2','aa5','aa5fixed',
           'mdph@2','mdph','hybrid@2','hybrid','dpir')

def test(model):
    lam,ratio = choose()
    for sc,scene in enumerate(TEST):
        a = read(scene)
        for i in range(len(CROPS)):
            block = case(a,i)
            op, y, target, score, r, c = block
            k = (sc*len(CROPS)+i) % len(METHODS)
            save = {} if i == 1 else None
            for name in METHODS[k:]+METHODS[:k]:
                print(scene,i,name,flush=True)
                yield from rows(model,scene,i,block,name,lam,ratio,BUDGET,save=save)
            if save is not None:
                d = ROOT/'previews'
                d.mkdir(exist_ok=True)
                np.savez_compressed(d/f'{scene}.npz', y=y.numpy(), pred=save['mdph'],
                                    known=op.known, score=score, scored_observations=target,
                                    init=op.init(y).numpy(), **save)

if __name__=='__main__':
    if sys.argv[1]=='pilot':
        write_rows(ROOT/'pilot.csv', pilot(prior()))
        print('Select',choose())
    elif sys.argv[1]=='test':
        write_rows(ROOT/'test.csv', test(prior()))
