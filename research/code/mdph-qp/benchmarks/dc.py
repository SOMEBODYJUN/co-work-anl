"""Local-only experiment on a genuinely indefinite, box-constrained portfolio."""
from pathlib import Path
from time import perf_counter
import json
import numpy as np
from mdph_qp import Solver
from mdph_qp.inertia import EqualityInertia


def run(n=5000, seed=817):
    rng=np.random.default_rng(seed)
    group=np.arange(n)%10
    B=(group==np.arange(10)[:,None]).astype(float)
    B/=np.linalg.norm(B,axis=1)[:,None]
    z=rng.normal(size=(n,13))
    z-=B.T@(B@z)
    frame=np.linalg.qr(z,mode='reduced')[0]
    F=frame[:,1:]
    d=np.ones(n)
    U=frame[:,0]*np.sqrt(1.02)
    q=np.zeros(n)
    check=EqualityInertia(d,F,U[:,None],B)
    assert check.route=='tangent_negative'
    lo=np.r_[-np.ones(n),np.zeros(10)]
    hi=np.r_[np.ones(n),np.zeros(10)]
    # Active weights x represent actual holdings (1+x)/n. Project to each
    # sector's box with zero sum before every acceptance.
    def feasible(x):
        v=x.reshape(-1,10)
        a=v.min(axis=0)-1
        b=v.max(axis=0)+1
        for _ in range(55):
            mid=(a+b)/2
            pos=np.clip(v-mid,-1,1).sum(axis=0)>0
            a,b=np.where(pos,mid,a),np.where(pos,b,mid)
        return np.clip(v-(a+b)/2,-1,1).ravel()
    def val(x):
        return float(.5*x@check.matvec(x)+q@x)
    runs=[]
    for sign in [0,1,-1]:
        start=perf_counter()
        x=sign*.8*U/max(abs(U))
        a=Solver().setup_factor(d,F,np.eye(12),B,q,lo,hi,rho=.8,
                    policy='cert',eps_abs=1e-9,eps_rel=1e-9,max_iter=1500)
        inner=over=0
        obj0=val(x)
        hist=[]
        status='outer_limit'
        for step in range(1,301):
            r=a.update(q=q-U*(U@x)).solve()
            inner+=r.info.iter
            over+=r.info.over2
            if not r.info.passed:
                status='inner_failure'
                break
            y=feasible(r.x)
            h=y-x
            gap=val(x)-val(y)
            if gap<.25*(h@h)-1e-12:
                status='insufficient_decrease'
                break
            x=y
            # A common original-space KKT check after feasibility repair.
            p=r.y[:n]
            stat=float(max(abs(check.matvec(x)+q+p+B.T@r.y[n:])))
            normal=float(max(abs(x-np.clip(x+p,-1,1))))
            eq=float(max(abs(B@x)))
            hist.append([val(x),stat,normal,eq])
            if max(stat,normal,eq)<=1e-7:
                status='stationary_only'
                break
        runs.append(dict(sign=sign,status=status,outer=step,inner=inner,over2=over,
            wall=perf_counter()-start,initial=obj0,final=val(x),
            last_kkt=hist[-1][1:] if hist else None,history=hist))
    return dict(seed=seed,n=n,negative_rayleigh=float(U@check.matvec(U)/(U@U)),
                columns=['objective','stationarity','box_normal','equality'],runs=runs)


if __name__=='__main__':
    data=run()
    print([{k:v for k,v in r.items() if k!='history'} for r in data['runs']])
    Path('results/dc.json').write_text(json.dumps(data,allow_nan=False,indent=2)+'\n')
