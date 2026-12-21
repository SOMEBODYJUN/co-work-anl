"""Post hoc reciprocal tuning. No choosing a setting by solver name."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS']:
    os.environ[key]='1'
from pathlib import Path
from time import perf_counter
import json
import osqp
import numpy as np
from .portfolio import build
from mdph_qp import Solver
from mdph_qp.checks import check

if __name__=='__main__':
    tol=1e-4
    names=['border-fixed','border-cert','mdph-fixed','mdph-cert','osqp']
    with Path('results/paired.jsonl').open('x') as f:
        for n in (5000,20000):
            p=build(n,10,42)
            for rep in range(3):
                for name in names[rep:]+names[:rep]:
                    t=perf_counter()
                    settings=dict(P=p.P,q=p.q,A=p.A,l=p.l,u=p.u,
                             eps_abs=tol,eps_rel=tol,scaling=0,max_iter=4000,rho=.5)
                    if name=='osqp':
                        s=osqp.OSQP()
                        s.setup(**settings,adaptive_rho=False,alpha=1.6,
                                verbose=False,check_termination=10)
                    else:
                        s=Solver().setup(**settings,assume_psd=True,
                                 policy=name.split('-')[1],
                                 backend='bordered' if name.startswith('border') else 'qdldl')
                    t1=perf_counter()
                    r=s.solve(raise_error=False) if name=='osqp' else s.solve()
                    t2=perf_counter()
                    row=dict(name=name,n=n,rep=rep,setup=t1-t,solve=t2-t1,wall=t2-t,
                           iter=r.info.iter,status=r.info.status,over2=getattr(r.info,'over2',0),
                           turnover=float(np.abs(p.weights(r.x)-p.previous(0)/n).sum()))
                    row.update(check(p.P@r.x,p.q,p.A,p.l,p.u,r.x,r.y,tol,tol))
                    row['passed']=row['passed'] and r.info.status=='solved'
                    print(n,name,r.info.iter,row['over2'],row['wall'],row['passed'],flush=True)
                    f.write(json.dumps(row,allow_nan=False)+'\n')
                    f.flush()
