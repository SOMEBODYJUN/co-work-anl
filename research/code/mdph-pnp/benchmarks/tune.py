"""Independent validation per method, with wider grids. Same eight-call budget for each run."""
import argparse
from pathlib import Path
from random import Random
from statistics import mean

import torch

from benchmarks.data import prepare
from benchmarks.metrics import make_lpips, psnr, score
from benchmarks.run import sample, FAMILIES, line, config
from mdph_pnp import MDPHPnPSolver
from mdph_pnp.denoisers import load_denoiser


@torch.inference_mode()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, default=Path('.cache'))
    p.add_argument('--out', type=Path, default=Path('results/tuned.jsonl'))
    p.add_argument('--device',default='cpu')
    p.add_argument('--tasks',nargs='+',default=['mri4','mri8','blur','motion','ct30','sr2'])
    p.add_argument('--size',type=int,default=64)
    p.add_argument('--seed',type=int,default=41)
    p.add_argument('--prior',default='ffdnet')
    p.add_argument('--count',type=int,default=6)
    args=p.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    args.out.parent.mkdir(exist_ok=True,parents=True)
    torch.set_num_threads(1)
    D=load_denoiser(args.prior,args.cache,args.device)
    metric=make_lpips(args.device)
    methods=['drs1.0','drs1.6','drs1.8','aa3','aa5','mdph','hybrid','dpir']
    for task in args.tasks:
        args.task=task
        args.noise=.003 if task.startswith('ct') else .01
        sigma,_=config(task,args.noise,args.prior)
        family=FAMILIES[task]
        prepare(args.cache,[family])
        def evaluate(i,method,lam,part):
            ref,op,y=sample(args,family,i)
            run=MDPHPnPSolver(op,D,lam=lam,sigma=sigma,noise=args.noise,method=method).solve(y,8)
            result=dict(task=task,prior=args.prior,seed=args.seed,size=args.size,noise=args.noise,
                        index=i,method=method,part=part,lam=lam,status=run.status,nfe=run.nfe,
                        elapsed_ms=run.elapsed_ms,history=run.history)
            if run.status=='budget':
                result.update(score(run.x,ref,metric) if part=='test' else {'psnr':psnr(run.x,ref)})
            line(args.out,result)
            return result.get('psnr',0.)
        chosen={}
        for method in methods:
            if method=='dpir':
                grid=[.0625,.25,1.,4.,16.,64.]
            else:
                grid=[1.,4.,16.,64.,256.,1024.]
            values=[mean(evaluate(i,method,a,'validation') for i in (0,1)) for a in grid]
            chosen[method]=grid[values.index(max(values))]
        print(task,chosen,flush=True)
        for i in range(4,4+args.count):
            order=list(methods)
            Random(i).shuffle(order)
            for method in order:
                evaluate(i,method,chosen[method],'test')


if __name__=='__main__':
    main()
