"""Supplement only. Multilook reference proxy plus synthetic independent Gamma speckle."""
import math
import numpy as np
import torch
from scipy.ndimage import gaussian_filter
from sar import (ROOT, LOOKS, SCALE, SHIFT, SIZE, TEST, METHODS, read, prior, run, choose,
                 LogGamma, write_rows, BUDGET)

def surrogate(a, i, seed):
    # Distinct off-diagonal source crops, 256x256 -> 64x64 via intensity multilooking.
    fr,fc = [(.25,.75),(.75,.25)][i]
    h = 4*SIZE
    r,c = int(a.shape[0]*fr)-h//2,int(a.shape[1]*fc)-h//2
    amp = np.array(a[r:r+h,c:c+h],dtype=np.float64)
    assert np.all(np.isfinite(amp) & (amp>0))
    mean = (amp**2).reshape(SIZE,4,SIZE,4).mean(axis=(1,3))
    x = (np.log(mean)-SHIFT)/SCALE
    g = np.random.default_rng(seed).gamma(shape=LOOKS,scale=1/LOOKS,size=x.shape)
    y = x + np.log(g)/SCALE
    col = np.indices(y.shape)[1]%16
    known = (col<4) | (col>=12)
    score = (col>=6) & (col<10)
    obs = torch.tensor(np.where(known,y,0.),dtype=torch.float32)
    return LogGamma(known),obs,x,score,r,c

def quality(x,ref,score):
    # Fixed 1.0 data range (10 natural log units), no clipping.
    d = x.numpy().astype(np.float64)
    e = d-ref
    def smooth(z):
        return gaussian_filter(z,1.5)
    a,b = smooth(d),smooth(ref)
    cov = smooth(d*ref)-a*b
    v = smooth(d*d)-a*a+smooth(ref*ref)-b*b
    ssim = np.mean((2*a*b+1e-4)*(2*cov+9e-4)/((a*a+b*b+1e-4)*(v+9e-4)))
    return dict(psnr=-10*np.log10(np.mean(e**2)),ssim=ssim,
                center_psnr=-10*np.log10(np.mean(e[score]**2)),
                rmse_db=np.sqrt(np.mean(e**2))*10*SCALE/math.log(10),
                outside=np.mean((d<0)|(d>1)))

def sequence(model):
    lam, ratio = choose()
    for sc,scene in enumerate(TEST):
        a = read(scene)
        for i in range(2):
            seed = 40816+2*sc+i
            op,y,ref,score,r,c = surrogate(a,i,seed)
            init = op.init(y)
            base = quality(init,ref,score)
            k = (2*sc+i)%len(METHODS)
            save = {}
            for name in METHODS[k:]+METHODS[:k]:
                print(scene,i,name,flush=True)
                out = run(model,op,y,name,lam,ratio,BUDGET)
                save[name] = out.x.numpy().copy()
                step = None
                for h in out.history:
                    t = h['nfe']
                    x = out.snapshots[t]
                    yield dict(scene=scene,tile=i,seed=seed,row=r,col=c,method=name,ratio=ratio,
                               status=out.status,**h,trial_alpha=step,**quality(x,ref,score),
                               init_psnr=base['psnr'],init_ssim=base['ssim'])
                    step = h['alpha'] if not h['rejected'] else 1.2
            if i==0:
                d = ROOT/'previews'
                d.mkdir(exist_ok=True)
                np.savez_compressed(d/f'{scene}_sim.npz',ref=ref,known=op.known,score=score,
                                    y=y.numpy(),pred=save['mdph'],init=init.numpy(),**save)

if __name__=='__main__':
    write_rows(ROOT/'sim.csv',sequence(prior()))
