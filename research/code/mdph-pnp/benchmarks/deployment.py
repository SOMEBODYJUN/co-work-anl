"""Frozen fixed-budget comparisons. No snapshot retention or adaptive stopping."""
import argparse
from pathlib import Path
import random
import time

import torch

from .data import prepare, load
from .metrics import make_lpips, score
from .run import line
from mdph_pnp import MDPHPnPSolver
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.operators import make_operator
from mdph_pnp.solvers import sync


@torch.inference_mode()
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--cache',type=Path,default=Path('.cache'))
    a.add_argument('--out',type=Path,default=Path('results/deployment.jsonl'))
    a.add_argument('--device',default='cpu')
    a.add_argument('--confirm',action='store_true',help='Disjoint CBSD68 confirmation')
    a.add_argument('--final-split',action='store_true',help='CBSD68 42 through 67, 12 calls vs 16')
    args=a.parse_args()
    if args.final_split and args.confirm:
        a.error('Choose one split')
    if args.out.exists():
        raise FileExistsError(args.out)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(1)
    size,family,start_idx,end_idx=(128,'cbsd',22,42) if args.confirm else (256,'photo',2,12)
    if args.final_split:
        size,family,start_idx,end_idx=128,'cbsd',42,68
    prepare(args.cache,[family])
    model=load_denoiser('ffdnet',args.cache,args.device)
    metric=make_lpips(args.device)
    op=make_operator('motion',size,args.device)
    for i in [1,*range(start_idx,end_idx)]:
        x=load(args.cache,family,i,size).to(args.device)
        obs=op.simulate(x,.01,141+i)
        jobs=[('drs1.6',16,16.),('mdph',12,16.),('dpir',16,4.),('aa5',16,16.)]
        if args.confirm:
            jobs=[('drs1.6',16,16.),('drs1.8',16,16.),('mdph',11,16.),('dpir',16,4.),
                  ('aa5',16,16.),('hybrid',11,16.),('hybrid2',11,16.)]
        if args.final_split:
            jobs=[('drs1.6',16,16.),('drs1.8',16,16.),('dpir',16,4.),('aa5',16,16.),
                  ('mdph',12,16.),('hybrid',12,16.),('hybrid2',12,16.),('aa5fixed',12,16.)]
        random.Random(713+i).shuffle(jobs)
        for method,budget,lam in jobs:
            solver=MDPHPnPSolver(op,model,method='hybrid' if method=='hybrid2' else method,
                                 cap=2. if method=='hybrid2' else 2.8,lam=lam,sigma=.025,noise=.01)
            sync(obs.device)
            start=time.perf_counter()
            out=solver.solve(obs,max_nfe=budget if i>1 else 2)
            sync(obs.device)
            elapsed=(time.perf_counter()-start)*1e3
            if i>1:
                record=dict(task='motion',family=family,index=i,seed=141+i,prior='ffdnet',
                    size=size,noise=.01,sigma=.025,lam=lam,device=args.device,method=method,
                    limit=budget,nfe=out.nfe,wall_ms=elapsed,status=out.status,history=out.history)
                if out.status=='budget':
                    record.update(score(out.x,x,metric))
                line(args.out,record)
        print(i,'done',flush=True)


if __name__=='__main__':
    main()
