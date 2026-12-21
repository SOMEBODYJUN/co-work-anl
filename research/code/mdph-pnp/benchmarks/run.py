"""Predefined validation grids and paired image experiments. Run as a module."""
import argparse
import json
import os
from pathlib import Path
from random import Random
import statistics
import time

import numpy as np
import torch

from .data import load, prepare
from .metrics import make_lpips, psnr, score
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.operators import make_operator
from mdph_pnp.solvers import MDPHPnPSolver

BUDGETS = (5,8,12,16,25,50)
MAIN = ("drs1.0","drs1.6","drs1.8","drs2.2","drs2.5","aa3","aa5","mdph","hybrid","dpir")
FAMILIES = {"mri4":"mri","mri8":"mri","radial4":"mri","radial8":"mri",
            "ct30":"ct","ct60":"ct","blur":"photo","motion":"photo","sr2":"photo"}


def config(task, noise, prior):
    if prior in ("spectral","dncnn2"):
        return 2/255, [1.,4.,16.]
    if task.startswith("ct"):
        return .035, [8.,32.,96.]
    if task.startswith(("mri","radial")):
        return .025, [1.,4.,16.]
    if prior=="diffusion":
        return .04,[2.,8.,32.]
    return .025,[1.,4.,16.]


def sample(args, family, idx):
    ref = load(args.cache,family,idx,args.size).to(args.device)
    seed = args.seed + idx
    op = make_operator(args.task,args.size,args.device,seed=seed)
    y = op.simulate(ref,args.noise,seed+100)
    return ref,op,y


def line(path, record):
    with path.open("a",encoding="utf8") as f:
        f.write(json.dumps(record,allow_nan=False,separators=(',',':'))+'\n')


def calibrate(args, D, family, sigma, grid, file):
    """Select shared DRS lambda on fixed 1.6 and separate HQS parameters."""
    methods = ["drs1.6"] + (["dpir"] if "dpir" in args.methods else [])
    best = {}
    for method in methods:
        candidates = grid if method!="dpir" else ([.4,1.6,6.4] if args.task.startswith("ct") else [.0625,.25,1.])
        scores=[]
        for lam in candidates:
            quality=[]
            for i in (0,1):
                ref,op,y=sample(args,family,i)
                run=MDPHPnPSolver(op,D,lam=lam,sigma=sigma,noise=args.noise,method=method).solve(y,8)
                quality.append(psnr(run.x,ref) if run.status=="budget" else 0.)
            scores.append(statistics.mean(quality))
            line(file,dict(method=method,lam=lam,validation_psnr=quality,validation_nfe=8))
        best[method]=candidates[int(np.argmax(scores))]
    return best


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('tag')
    ap.add_argument('task',choices=FAMILIES)
    ap.add_argument('--cbsd', action='store_true', help="Use held-out CBSD68 images for photography")
    ap.add_argument('--size',type=int,default=64)
    ap.add_argument('--prior',default='ffdnet')
    ap.add_argument('--cache',type=Path,default=Path('.cache'))
    ap.add_argument('--root',type=Path,default=Path('results/runs'))
    ap.add_argument('--device',default='cpu',choices=['cpu','cuda'])
    ap.add_argument('--noise',type=float,default=.01)
    ap.add_argument('--seed',type=int,default=41)
    ap.add_argument('--count',type=int,default=2)
    ap.add_argument('--begin',type=int,default=2)
    ap.add_argument('--nfe',type=int,choices=BUDGETS,default=50)
    ap.add_argument('--methods',nargs='+',default=list(MAIN))
    ap.add_argument('--fixed',nargs=2,type=float,help='Skip calibration, supply DRS and HQS weights')
    ap.add_argument('--sigma',type=float)
    ap.add_argument('--phantom',action='store_true')
    ap.add_argument('--threads',type=int,default=1)
    ap.add_argument('--rerun-hqs',action='store_true',help='Also measure standalone short DPIR horizons')
    args=ap.parse_args()
    if args.begin<2 or args.count<1 or args.noise<=0:
        ap.error('Use held-out indices >=2, positive count and noise')
    torch.set_num_threads(args.threads)
    torch.manual_seed(args.seed)
    family=FAMILIES[args.task]
    if args.cbsd:
        if family != 'photo':
            ap.error('--cbsd only supports photography')
        family='cbsd'
    prepare(args.cache,[family]+(['phantom'] if args.phantom else []))
    D=load_denoiser(args.prior,args.cache,args.device)
    metric=make_lpips(args.device)
    root=args.root/args.tag
    root.mkdir(parents=True,exist_ok=False)
    sigma,grid=config(args.task,args.noise,args.prior)
    sigma=args.sigma or sigma
    budgets=[i for i in BUDGETS if i<=args.nfe]
    plan={k:v for k,v in vars(args).items() if k not in ('cache','root')}
    plan.update(sigma=sigma,torch=torch.__version__,gpu=torch.cuda.get_device_name() if args.device=='cuda' else None)
    print(args.tag,'started',flush=True)
    if args.fixed:
        selected=dict(zip(('drs1.6','dpir'),args.fixed))
    else:
        selected=calibrate(args,D,family,sigma,grid,root/'validation.jsonl')
    plan['selected']=selected
    (root/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
    print(args.tag,selected,flush=True)
    cases=[(family,i) for i in range(args.begin,args.begin+args.count)]
    if args.phantom:
        cases.append(('phantom',0))
    with torch.inference_mode():
        # Unscored model and solver warmup outside inference timings.
        _,op,y=sample(args,*cases[0])
        MDPHPnPSolver(op,D,sigma=sigma).solve(y,2)
        for sample_no,(family,idx) in enumerate(cases):
            ref,op,y=sample(args,family,idx)
            init=op.init(y)
            overview={'reference':ref.cpu().numpy(),'initial':init.cpu().numpy()}
            observed=score(init,ref,metric)
            methods=list(args.methods)
            if args.rerun_hqs and 'dpir' in methods:
                methods += ['dpir@'+str(b) for b in budgets[:-1]]
            Random(args.seed+idx).shuffle(methods)
            for label in methods:
                method,_,limit=label.partition('@')
                limit=int(limit or args.nfe)
                lam=selected['dpir' if method=='dpir' else 'drs1.6']
                kwargs={}
                if method=='cap2':
                    kwargs['cap']=2.
                    method='mdph'
                if method=='guard_off':
                    method='uncapped_guard_off'
                solver=MDPHPnPSolver(op,D,lam=lam,method=method,sigma=sigma,noise=args.noise,**kwargs)
                if args.device=='cuda':
                    torch.cuda.reset_peak_memory_stats()
                    baseline=torch.cuda.memory_allocated()
                t0=time.perf_counter()
                run=solver.solve(y,max_nfe=limit,capture=range(1,limit+1))
                wall=(time.perf_counter()-t0)*1000
                peak=torch.cuda.max_memory_allocated()-baseline if args.device=='cuda' else None
                row=dict(tag=args.tag,task=args.task,family=family,index=idx,method=label,prior=args.prior,
                         size=args.size,noise=args.noise,lam=lam,sigma=sigma,limit=limit,nfe=run.nfe,
                         status=run.status,wall_ms=wall,peak_cuda_bytes=peak,initial=observed,history=run.history)
                for step in run.history:
                    k=step['nfe']
                    if k==run.nfe and run.status!="budget":
                        continue
                    img=run.snapshots[k]
                    step['psnr']=psnr(img,ref)
                    if k in budgets:
                        step.update(score(img,ref,metric))
                        step['measurement_rms']=float((op.forward(img)-y).abs().square().mean().sqrt())
                        if sample_no==0 and k in (8,16,50):
                            overview[label+'_'+str(k)]=img.cpu().numpy()
                line(root/'raw.jsonl',row)
                del run
                img=None
            if sample_no==0:
                # Local figure inputs are excluded from the source distribution.
                (args.cache/'gallery').mkdir(exist_ok=True,parents=True)
                np.savez_compressed(args.cache/'gallery'/(args.tag+'.npz'),**overview)
            print(args.tag,idx,'done',flush=True)
    (root/'complete').write_text('ok\n')


if __name__=='__main__':
    main()
