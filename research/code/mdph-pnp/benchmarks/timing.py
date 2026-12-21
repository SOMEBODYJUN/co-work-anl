"""Paired CPU or CUDA runs with no image snapshots. A single process runs all methods."""
import argparse
from pathlib import Path
import random
import time

import psutil
import torch

from mdph_pnp import MDPHPnPSolver
from mdph_pnp.solvers import sync
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.operators import make_operator
from .data import load, prepare
from .run import line
from .metrics import psnr


@torch.inference_mode()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,default=Path('.cache'))
    p.add_argument('--out',type=Path,default=Path('results/timing.jsonl'))
    p.add_argument('--device',default='cpu')
    p.add_argument('--repeat',type=int,default=5)
    p.add_argument('--size',type=int,default=96)
    args=p.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    torch.set_num_threads(1)
    prepare(args.cache,['photo'])
    x=load(args.cache,'photo',4,args.size).to(args.device)
    op=make_operator('motion',args.size,args.device)
    y=op.simulate(x,.01,145)
    D=load_denoiser('ffdnet',args.cache,args.device)
    methods=['drs1.6','mdph','aa3','aa5','hybrid']
    proc=psutil.Process()
    for rep in range(-1,args.repeat):
        order=list(methods)
        random.Random(rep+301).shuffle(order)
        for method in order:
            solver=MDPHPnPSolver(op,D,method=method,sigma=.025,lam=16)
            if y.is_cuda:
                torch.cuda.reset_peak_memory_stats()
                base=torch.cuda.memory_allocated()
            sync(y.device)
            start=time.perf_counter()
            out=solver.solve(y,max_nfe=15)
            sync(y.device)
            wall=(time.perf_counter()-start)*1000
            if rep>=0:
                line(args.out,dict(rep=rep,method=method,size=args.size,device=args.device,
                    status=out.status,nfe=out.nfe,wall_ms=wall,psnr=psnr(out.x,x),history=out.history,
                    rss_after=proc.memory_info().rss,cuda_peak_extra=torch.cuda.max_memory_allocated()-base if y.is_cuda else None))
            del out


if __name__=='__main__':
    main()
