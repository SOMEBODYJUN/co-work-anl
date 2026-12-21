"""Post hoc ablation. Freeze alpha at 1.6 and vary only OSQP penalty scheduling/scaling."""
import json
from pathlib import Path
import time
import numpy as np
import osqp
from .portfolio import build
from mdph_qp.checks import check

def compare():
    rows=[]
    for n in [5000,20000]:
        p=build(n,10,42)
        for settings in [dict(adaptive_rho=False),dict(adaptive_rho=False,scaling=0),
                         dict(adaptive_rho=False,scaling=0,rho=.5)]:
            tol=1e-4
            t=time.perf_counter()
            s=osqp.OSQP()
            s.setup(P=p.P,q=p.q,A=p.A,l=p.l,u=p.u,verbose=False,alpha=1.6,
                    eps_abs=tol,eps_rel=tol,max_iter=4000,**settings)
            u=time.perf_counter()
            res=s.solve(raise_error=False)
            end=time.perf_counter()
            data=dict(n=n,k=10,seed=42,settings=settings,tol=tol,status=res.info.status,
                      calls=res.info.iter,rho_updates=res.info.rho_updates,
                      setup=u-t,solve=end-u,wall=end-t)
            if res.x is not None and res.y is not None:
                data.update(check(p.P@res.x,p.q,p.A,p.l,p.u,res.x,res.y,tol,tol))
                data['passed']=data['passed'] and data['status'] in ['solved','solved inaccurate']
                data['turnover']=float(np.abs(p.weights(res.x)-p.previous(0)/p.n).sum())
            rows.append(data)
            print(n,settings,data['wall'],data.get('passed'),data['calls'],flush=True)
    return rows

if __name__=='__main__':
    Path('results/penalty.json').write_text(json.dumps(compare(),indent=2,allow_nan=False)+'\n')
