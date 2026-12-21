"""Paired 250-day portfolio screen after the penalty diagnostic."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS']:
    os.environ[key]='1'
import argparse
import json
from pathlib import Path
from time import perf_counter
import osqp
import numpy as np
from .portfolio import build
from mdph_qp import Solver
from mdph_qp.checks import check


def run(n,name,k,tol,seed,f):
    p=build(n,k,seed)
    for day in range(250):
        q,l,u=p.day(day)
        t=perf_counter()
        if day==0:
            settings=dict(P=p.P,q=q,A=p.A,l=l,u=u,eps_abs=tol,eps_rel=tol,
                          scaling=0,max_iter=4000,rho=.5)
            if name=='osqp':
                s=osqp.OSQP()
                s.setup(**settings,adaptive_rho=False,alpha=1.6,verbose=False,check_termination=10)
            else:
                s=Solver().setup(**settings,assume_psd=True,policy=name.split('-')[1],backend='bordered')
        else:
            s.update(q=q,l=l,u=u)
        t1=perf_counter()
        r=s.solve(raise_error=False) if name=='osqp' else s.solve()
        t2=perf_counter()
        row=dict(name=name,n=n,k=k,seed=seed,tol=tol,day=day,setup_or_update=t1-t,solve=t2-t1,
                 wall=t2-t,iterations=r.info.iter,status=r.info.status,over2=getattr(r.info,'over2',0))
        if r.x is not None and r.y is not None and np.isfinite(r.x).all() and np.isfinite(r.y).all():
            row.update(check(p.P@r.x,q,p.A,l,u,r.x,r.y,tol,tol))
            w=p.weights(r.x)
            row.update(turnover=float(np.abs(w-p.previous(day)/n).sum()),
                    leverage=float(np.abs(w).sum()),budget_error=abs(float(w.sum())-1))
        row['passed']=row.get('passed',False) and r.info.status=='solved'
        f.write(json.dumps(row,allow_nan=False)+'\n')
        f.flush()


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--out',default='results/path.jsonl')
    a.add_argument('--tol',type=float,default=1e-4)
    args=a.parse_args()
    names=['border-fixed','border-cert','osqp']
    with Path(args.out).open('x') as f:
        for i,n in enumerate([500,2000,5000,10000,20000]):
            j=i%3
            for name in names[j:]+names[:j]:
                run(n,name,10,args.tol,42,f)
                print(n,name,flush=True)
