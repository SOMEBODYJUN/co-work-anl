"""Post hoc secondary check: tighten only when actual two-sided turnover exceeds 20.01%."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS']:
    os.environ[key]='1'
from time import perf_counter
import json
import numpy as np
import osqp
from .portfolio import build
from mdph_qp import Solver
from mdph_qp.checks import check
from .summary import read

if __name__=='__main__':
    paths=read('path')
    assert len(paths)==3750
    tol=1e-6
    with open('results/refine.jsonl','x') as f:
        for n in (500,2000,5000,10000,20000):
            p=build(n,10,42)
            for row in paths:
                if row['n'] != n or row['turnover']<=.2001 or row['name']=='border-fixed':
                    continue
                name,day=row['name'],row['day']
                q,l,u=p.day(day)
                t=perf_counter()
                cfg=dict(P=p.P,q=q,A=p.A,l=l,u=u,eps_abs=tol,eps_rel=tol,scaling=0,max_iter=4000,rho=.5)
                if name=='osqp':
                    m=osqp.OSQP()
                    m.setup(**cfg,adaptive_rho=False,alpha=1.6,verbose=False,check_termination=10)
                    r=m.solve(raise_error=False)
                else:
                    r=Solver().setup(**cfg,assume_psd=True,policy='cert',backend='bordered').solve()
                dt=perf_counter()-t
                turn=float(np.abs(p.weights(r.x)-p.previous(day)/n).sum())
                x=dict(n=n,name=name,day=day,tol=tol,iterations=r.info.iter,prior=row['turnover'],
                       turnover=turn,status=r.info.status,wall=dt)
                x.update(check(p.P@r.x,q,p.A,l,u,r.x,r.y,tol,tol))
                x['accepted']=x['passed'] and turn<=.2001 and r.info.status=='solved'
                f.write(json.dumps(x,allow_nan=False)+'\n')
    for name in ('osqp','border-cert'):
        rows=[r for r in read('refine') if r['name']==name]
        print(name,len(rows),sum(r['accepted'] for r in rows),
              max(r['turnover'] for r in rows),sum(r['wall'] for r in rows))
