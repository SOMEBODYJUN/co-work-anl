"""Comparisons with the existing mdph_pnp finite-budget algorithm."""
from time import perf_counter
import numpy as np
import torch
from mdph_pnp.solvers import MDPHPnPSolver, sync
from mdph_pnp.controller import MDPHController
from unittest.mock import patch

def run(op,net,y,method,*,lam,sigma,noise,steps,save,start=.15):
    chosen = {
        'adaptive':'mdph', 'cap2':'mdph', 'noguard':'uncapped_guard_off',
        'hybrid2':'hybrid', 'aa5-1.6':'aa5fixed', 'hqs':'dpir',
        'guard2.2':'mdph', 'guard2.5':'mdph',
    }.get(method,method)
    runner = MDPHPnPSolver(op,net,method=chosen,lam=lam,sigma=sigma,noise=noise,
                          cap=2. if method in ('cap2','hybrid2') else 2.8,
                          horizon=steps,sigma_start=start)
    if method.startswith('guard'):
        alpha=float(method.removeprefix('guard'))
        class GuardedFixed(MDPHController):
            def choose(self,residual,output,norm,nfe):
                from mdph_pnp.controller import Decision
                self.history.append(norm)
                if self.cooldown:
                    self.cooldown-=1
                    return Decision(self.fallback,None,None)
                return Decision(alpha,None,None)
        with patch('mdph_pnp.solvers.MDPHController',GuardedFixed):
            answer=runner.solve(y,steps,capture=save)
    else:
        answer=runner.solve(y,steps,capture=save)
    assert list(range(1,answer.nfe+1))==[v['nfe'] for v in answer.history]
    return answer

def count_applied(answer,budget,method):
    if method.startswith('aa') or method.startswith('hybrid'):
        return None,None
    old=answer.history[:budget]
    valid=[a['alpha'] for a,b in zip(old,old[1:]) if a['alpha'] is not None and
           not b['rejected'] and b['residual'] is not None]
    return sum(a>2 for a in valid),len(valid)

def metric(x,ref,slice_=None):
    if slice_:
        x=x[slice_]
        ref=ref[slice_]
    z=np.clip(x,0.,1.)
    from scipy.ndimage import gaussian_filter
    a,b=(gaussian_filter(arr,1.5) for arr in (z,ref))
    v=gaussian_filter(z*z,1.5)-a*a
    w=gaussian_filter(ref*ref,1.5)-b*b
    cov=gaussian_filter(z*ref,1.5)-a*b
    s=((2*a*b+1e-4)*(2*cov+9e-4)/((a*a+b*b+1e-4)*(v+w+9e-4))).mean()
    return dict(psnr=float(-10*np.log10(max(1e-14,np.mean((z-ref)**2)))),
                ssim=float(s),rmse_unclipped=float(np.sqrt(np.mean((x-ref)**2))),
                range_fraction=float(np.mean((x<0)|(x>1))))
