"""Reproduce CPU studies or generate a full-resolution CUDA benchmark with disjoint outputs."""
import argparse
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys

from .run import FAMILIES, MAIN

BUNDLE = Path(__file__).resolve().parents[1]/'results'


def plans(preset):
    if preset=='quick':
        yield dict(tag='quick',task='motion',size=64,prior='ffdnet',count=1,
                   methods=['dpir','drs1.6','mdph','aa5','drs2.5'],nfe=8,
                   fixed=[16,4],rerun_hqs=True)
    elif preset=='cpu':
        for path in sorted((BUNDLE/'runs').glob('*/plan.json')):
            yield json.loads(path.read_text())
    else:
        for task,family in FAMILIES.items():
            counts={'photo':10,'ct':14,'mri':14}
            noise=.003 if family=='ct' else .01
            for prior in ('ffdnet','drunet','diffusion256','dncnn','plaincnn','realsn'):
                if prior=='diffusion256' and family!='photo':
                    continue
                for level in (1,4):
                    fixed_noise=prior in ('dncnn','plaincnn','realsn')
                    methods=[m for m in MAIN if m!='dpir' or not fixed_noise]
                    yield dict(tag=f'{task}-{prior}-x{level}',task=task,prior=prior,size=256,
                        noise=noise*level,count=counts[family],nfe=50,rerun_hqs=not fixed_noise,
                        sigma=15/255 if fixed_noise else (.04 if prior=='diffusion256' else None),
                        methods=methods+['cap2','guard_off'],phantom=(task=='mri4'))


def run_args(p):
    items=[p['tag'],p['task']]
    for name in ['prior','size','count','begin','noise','threads','seed','nfe','sigma']:
        if p.get(name) is not None:
            items.extend(['--'+name,str(p[name])])
    for name in ['rerun_hqs','phantom','cbsd']:
        if p.get(name):
            items.append('--'+name.replace('_','-'))
    for name in ['fixed','methods']:
        if p.get(name):
            items.extend(['--'+name,*map(str,p[name])])
    return items


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--preset',choices=['quick','cpu','gpu'],default='quick')
    a.add_argument('--out',type=Path,default=Path('replication'))
    a.add_argument('--cache',type=Path,default=Path('.cache'))
    a.add_argument('--filter',default='.',help='Regular expression on tag; no auxiliary studies if filtered')
    a.add_argument('--dry-run',action='store_true')
    args=a.parse_args()
    out=args.out.resolve()
    if out==BUNDLE or BUNDLE in out.parents:
        a.error('Choose an output directory outside the reference results.')
    device='cuda' if args.preset=='gpu' else 'cpu'
    if device=='cuda' and not args.dry_run:
        import torch
        if not torch.cuda.is_available():
            a.error('No CUDA device detected')
    jobs=[p for p in plans(args.preset) if re.search(args.filter,p['tag'])]
    if not jobs:
        a.error('No matching jobs')
    if not args.dry_run:
        out.mkdir(parents=True,exist_ok=True)
        planfile=out/'suite.json'
        config=dict(device=device,plans=jobs)
        if planfile.exists() and json.loads(planfile.read_text())!=config:
            a.error('Plan changed. Choose a new output directory.')
        planfile.write_text(json.dumps(config,indent=2)+'\n')

    def call(name,*argv):
        cmd=[sys.executable,'-m','benchmarks.'+name,*map(str,argv)]
        print(shlex.join(cmd),flush=True)
        if not args.dry_run:
            subprocess.run(cmd,check=True)
    common=['--device',device,'--cache',args.cache]
    for p in jobs:
        folder=out/'runs'/p['tag']
        if (folder/'complete').exists():
            continue
        if folder.exists():
            a.error('Partial run, move aside before retrying: '+str(folder))
        call('run',*run_args(p),*common,'--root',out/'runs')
    call('audit_guard','--root',out/'runs')
    if args.preset!='quick' and args.filter=='.':
        for module,file in [('timing','timing.jsonl'),('deployment','deployment.jsonl'),('deployment','confirm.jsonl'),('deployment','final_split.jsonl'),('tune','tuned.jsonl'),
                            ('physics_audit','physics_audit.json'),('diffusion256','diffusion256.json')]:
            path=out/file
            if not path.exists():
                temp=out/(file+'.part')
                extra=['--figures',out/'figures'] if module=='diffusion256' else []
                if file=='confirm.jsonl':
                    extra=['--confirm']
                if file=='final_split.jsonl':
                    extra=['--final-split']
                call(module,*common,'--out',temp,*extra)
                if not args.dry_run:
                    temp.replace(path)
        for mode in ([],['--operating','--steps','12'],['--stress','--steps','10']):
            for precision in ([],['--recheck64']):
                call('probe',*common,'--output',out,*mode,*precision)
    call('verify','--root',out)


if __name__=='__main__':
    main()
