"""Linux bounded parallel *screen*. Parallel wall times are NOT publication timings."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS']:
    os.environ[key] = '1'
import argparse
import itertools
import json
import multiprocessing as mp
import resource
import time
import sys
import numpy as np
from .maros import iter_maros
from mdph_qp import Solver
from mdph_qp.checks import check
from .external import make


def single(case,name,tol,niter,pipe):
    label,P,q,A,l,u=case
    try:
        resource.setrlimit(resource.RLIMIT_AS,(1536*1024**2,1536*1024**2))
        t=time.monotonic()
        if name.startswith('mdph-'):
            a=Solver().setup(P,q,A,l,u,policy=name.split('-')[1],assume_psd=True,
                           eps_abs=tol,eps_rel=tol,max_iter=niter)
            t1=time.monotonic()
            result=a.solve()
            t2=time.monotonic()
            x,y=result.x,result.y
            row=dict(status=result.info.status,iterations=result.info.iter,over2=result.info.over2)
        else:
            a=make(name,P,q,A,l,u,tol,niter)
            t1=time.monotonic()
            row=a.solve()
            t2=time.monotonic()
            x,y=row.pop('x'),row.pop('y')
        row.update(setup=t1-t,solve=t2-t1,wall=t2-t)
        if x is not None and y is not None and np.isfinite(x).all() and np.isfinite(y).all():
            row.update(check(P@x,q,A,l,u,x,y,tol,tol))
            if name.startswith('mdph-') and row['status']!='solved':
                row['passed']=False
        row.update(rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        pipe.send(json.dumps(row,allow_nan=False))
    except BaseException as err:
        pipe.send(json.dumps(dict(status='error',detail=str(err)[:250])))
    finally:
        pipe.close()


def main():
    import osqp, clarabel, highspy, scs, qdldl
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',default='results/maros_screen.jsonl')
    ap.add_argument('--names',nargs='+',default=['mdph-cert','osqp','clarabel','scs','highs'])
    ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--timeout',type=float,default=3.0)
    ap.add_argument('--max-iter',type=int,default=4000)
    args=ap.parse_args()
    if sys.platform!='linux' or args.jobs<1 or args.timeout<=0:
        raise ValueError('Use Linux, positive timeout and >=1 worker')
    ctx=mp.get_context('fork')
    pending=[]
    def tick():
        for item in pending[:]:
            proc,pipe,t,row=item
            if not proc.is_alive() or time.monotonic()-t>args.timeout:
                if proc.is_alive():
                    proc.kill()
                    row['status']='timeout'
                proc.join()
                if pipe.poll():
                    try:
                        row.update(json.loads(pipe.recv()))
                    except EOFError:
                        pass
                pipe.close()
                row.update(code=proc.exitcode)
                pending.remove(item)
                f.write(json.dumps(row)+'\n')
                f.flush()
        if len(pending)>=args.jobs or pending:
            time.sleep(.005)
    with open(args.out,'x') as f:
        for case in iter_maros():
            for name,tol in itertools.product(args.names,(1e-4,1e-6)):
                while len(pending)>=args.jobs:
                    tick()
                pipe,other=ctx.Pipe(False)
                proc=ctx.Process(target=single,args=(case,name,tol,args.max_iter,other))
                t=time.monotonic()
                proc.start()
                other.close()
                pending.append((proc,pipe,t,dict(case=case[0],name=name,tol=tol,passed=False,
                       timeout=args.timeout,limit=args.max_iter,status='crash')))
        while pending:
            tick()


if __name__=='__main__':
    main()
