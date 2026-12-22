"""Additional offline calls. Finite differences of the frozen-alpha DRS map, no Jacobian."""
import csv
import numpy as np
import torch
from mdph_pnp.controller import MDPHController
from sar import ROOT, read, TEST, CROPS, case, prior, choose, sigma

@torch.inference_mode()
def generate(model):
    lam,ratio = choose()
    s = sigma(lam,ratio)
    for scene in TEST:
        a = read(scene)
        for i in range(len(CROPS)):
            op,y,_,_,_,_ = case(a,i)
            z0 = op.init(y)
            u0 = op.prox(z0,y,lam)
            w0 = model(2*u0-z0,s)
            r0 = u0-w0
            ctrl = MDPHController()
            alpha1 = ctrl.choose(r0,z0-r0,float(r0.norm()),1).alpha
            assert alpha1==1.6
            z = z0-alpha1*r0
            u = op.prox(z,y,lam)
            q = 2*u-z
            w = model(q,s)
            r = u-w
            decision = ctrl.choose(r,z-r,float(r.norm()),2)
            alpha = decision.alpha
            direction = np.where(op.known,0,(-1)**np.indices(op.known.shape).sum(axis=0))
            for eps in (1e-4,1e-3,1e-2):
                z1 = z+torch.as_tensor(eps*direction, dtype=z.dtype)
                v = z1.double()-z.double()
                u1 = op.prox(z1,y,lam)
                assert torch.equal(u1.double()-u.double(),v)
                w1 = model(2*u1-z1,s)
                d = w1.double()-w.double()
                dr = v-d
                crit = float(2*torch.sum(v*dr)/torch.sum(dr**2))
                def gain(a):
                    return float((v-a*dr).norm()/v.norm())
                direct = (z1-alpha*(u1-w1)).double()-(z-alpha*r).double()
                measured = float(direct.norm()/v.norm())
                assert abs(measured-gain(alpha))<2e-4
                yield dict(scene=scene,tile=i,eps=eps,alpha=alpha,eta=decision.secant,
                           along_limit=2*(1+decision.secant),cross_limit=crit,
                           denoise_gain=float(d.norm()/v.norm()),
                           gain16=gain(1.6),gain2=gain(2.),gain22=gain(2.2),
                           gain_alpha=gain(alpha),observed_gain=measured)

if __name__=='__main__':
    result = list(generate(prior()))
    with (ROOT/'probe.csv').open('w',newline='') as stream:
        out = csv.DictWriter(stream,fieldnames=result[0].keys())
        out.writeheader()
        out.writerows(result)
    for eps in (1e-4,1e-3,1e-2):
        rows = [row for row in result if row['eps']==eps]
        print(eps)
        for key in ('alpha','along_limit','cross_limit','denoise_gain','gain16','gain2','gain22','gain_alpha','observed_gain'):
            vals=np.array([row[key] for row in rows])
            print(key,vals.min(),np.median(vals),vals.max(),sum(vals>1))
