"""One isolated process per solver, dataset and tolerance. Use from the repository root."""
import argparse
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS']:
    os.environ[key] = '1'


def worker(config, destination):
    import numpy as np
    from .portfolio import build
    from .external import make
    from mdph_qp import Solver
    from mdph_qp.checks import check
    from .maros import iter_maros
    name,tol,case = config['name'],config['tol'],config['case']
    if case.startswith('p:'):
        p=build(int(case[2:]),config['k'],config['seed'])
        P,A=p.P,p.A
        data=p.day
    else:
        _,P,q,A,l,u=next(iter_maros(names=[case]))
        data=lambda t:(q,l,u)
    policy = name.split('-')[-1]
    local = name.startswith(('mdph-', 'border-'))
    if not local:
        importlib.import_module('highspy' if name=='highs' else name)
    else:
        import qdldl
        if name.startswith('border-'):
            import mdph_qp.bordered
    N=config['max_iter']
    with open(destination,'a',encoding='utf8') as f:
        for day in range(config['days']):
            q,l,u=data(day)
            t0=time.perf_counter()
            if day==0:
                if local:
                    solver=Solver().setup(P,q,A,l,u,policy=policy,assume_psd=True,
                           eps_abs=tol,eps_rel=tol,max_iter=N,
                           backend='bordered' if name.startswith('border-') else 'qdldl')
                else:
                    solver=make(name,P,q,A,l,u,tol,N)
            elif local:
                solver.update(q=q,l=l,u=u)
            else:
                solver.update(q,l,u)
            t1=time.perf_counter()
            r=solver.solve()
            t2=time.perf_counter()
            entry={**config,'day':day,'setup_or_update':t1-t0,'solve':t2-t1,
                   'wall':t2-t0,'nvar':A.shape[1],'nrow':A.shape[0]}
            if local:
                x,y=r.x,r.y
                entry.update(status=r.info.status,iterations=r.info.iter,
                             over2=r.info.over2,bound_over2=r.info.bound_over2,
                             trials=r.info.trials,rollbacks=r.info.rollbacks,
                             reuse='fixed factorization + previous state')
            else:
                x,y=r.pop('x'),r.pop('y')
                entry.update(r,reuse=solver.reuse)
            if x is not None and y is not None and np.isfinite(x).all() and np.isfinite(y).all():
                entry.update(check(P@x,q,A,l,u,x,y,tol,tol))
                if local and r.info.status!='solved':
                    entry['passed']=False
                if case.startswith('p:'):
                    w=p.weights(x)
                    entry.update(budget_error=abs(float(w.sum())-1),
                         leverage=float(np.abs(w).sum()),turnover=float(np.abs(w-p.previous(day)/p.n).sum()))
            else:
                entry['passed']=False
            f.write(json.dumps(entry,allow_nan=False)+'\n')
            f.flush()


def one(config, timeout):
    import psutil
    with tempfile.TemporaryDirectory() as folder:
        target=Path(folder)/'trace'
        with tempfile.TemporaryFile() as stream:
            t0=time.monotonic()
            proc=subprocess.Popen([sys.executable,'-m','benchmarks.run','--worker',
                    json.dumps(config),str(target)],stdout=stream,stderr=stream)
            child=psutil.Process(proc.pid)
            peak=0
            timeout_hit=False
            while proc.poll() is None:
                try:
                    peak=max(peak,child.memory_info().rss)
                except psutil.NoSuchProcess:
                    break
                if time.monotonic()-t0>timeout:
                    proc.kill()
                    timeout_hit=True
                    break
                time.sleep(.01)
            proc.wait()
            stream.seek(0)
            tail=stream.read().decode('utf8','replace')[-300:]
        rows=[]
        if target.exists():
            for line in target.read_text(encoding='utf8').splitlines():
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    break
        while len(rows)<config['days']:
            rows.append({**config,'day':len(rows),'passed':False,
                       'status':'timeout' if timeout_hit else 'error','detail':tail})
        for row in rows:
            row.update(peak_process_rss=peak,timeout_process_s=timeout)
        return rows


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--worker',nargs=2)
    parser.add_argument('--out',default='results/new.jsonl')
    parser.add_argument('--names',nargs='+',default=['mdph-fixed','mdph-cert','mdph-trial','osqp','clarabel','scs','highs'])
    parser.add_argument('--cases',nargs='+',default=['p:500'])
    parser.add_argument('--tols',nargs='+',type=float,default=[1e-4,1e-6])
    parser.add_argument('--k',type=int,default=10)
    parser.add_argument('--seed',type=int,default=42)
    parser.add_argument('--max-iter',type=int,default=4000)
    parser.add_argument('--days',type=int,choices=range(1,251),metavar='DAYS',default=1)
    parser.add_argument('--timeout',type=float,default=60.)
    parser.add_argument('--repetitions',type=int,default=1)
    a=parser.parse_args()
    if a.worker:
        return worker(json.loads(a.worker[0]),a.worker[1])
    if a.cases==['all-maros']:
        from .maros import iter_maros
        a.cases=[case[0] for case in iter_maros()]
    if a.days>1 and any(not c.startswith('p:') for c in a.cases):
        parser.error('rolling runs require portfolios')
    with open(a.out,'x',encoding='utf8') as out:
        for case in a.cases:
            for tol in a.tols:
                for rep in range(a.repetitions):
                    pivot=rep%len(a.names)
                    for name in a.names[pivot:]+a.names[:pivot]:
                        cfg=dict(case=case,tol=tol,rep=rep,name=name,k=a.k,seed=a.seed,
                                 days=a.days,max_iter=a.max_iter)
                        rows=one(cfg,a.timeout)
                        print(case,tol,rep,name,sum(r['passed'] for r in rows),len(rows),
                              rows[-1]['status'],round(sum(r.get('wall',0) for r in rows),4),flush=True)
                        for r in rows:
                            out.write(json.dumps(r,allow_nan=False)+'\n')
                        out.flush()


if __name__=='__main__':
    main()
