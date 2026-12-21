"""Sensitivity of the original-unit gate to the accuracy requested of each native API."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS']:
    os.environ[key]='1'
from pathlib import Path
from .external import make
from mdph_qp.checks import check
from mdph_qp import Solver
from .portfolio import build
from time import perf_counter
import json

if __name__=='__main__':
    p=build(500,10,42)
    rows=[]
    for name in ('clarabel','scs','osqp','mdph-cert'):
        for t in [1e-4,1e-6,1e-8]:
            passed=0
            time=0
            for day in range(250):
                q,l,u=p.day(day)
                t0=perf_counter()
                if not day:
                    s=(make(name,p.P,q,p.A,l,u,t,4000) if name!='mdph-cert'
                       else Solver().setup(p.P,q,p.A,l,u,eps_abs=t,eps_rel=t,assume_psd=True))
                elif name=='mdph-cert':
                    s.update(q=q,l=l,u=u)
                else:
                    s.update(q,l,u)
                z=s.solve()
                time+=perf_counter()-t0
                if name=='mdph-cert':
                    if z.info.status!='solved':
                        continue
                    x,y=z.x,z.y
                else:
                    x,y=z['x'],z['y']
                if x is not None and y is not None:
                    passed+=int(check(p.P@x,q,p.A,l,u,x,y,1e-4,1e-4)['passed'])
            rows.append(dict(name=name,native_tol=t,external_tol=1e-4,passed=passed,total=250,wall=time))
            print(rows[-1],flush=True)
    Path('results/tolerance.json').write_text(json.dumps(rows,indent=2)+'\n')
