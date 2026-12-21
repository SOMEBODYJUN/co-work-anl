"""Check paid trials, aggregate the independent budget tests, and regenerate tables."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
import json
import numpy as np
from .analyze import rows, write_csv, check, LABEL, analyze, avg
from .paired import evaluate


def deployment(path):
    rr=rows(path)
    conf=path.stem=='confirm'
    sizes=dict(mdph=11 if conf else 12,dpir=16,aa5=16,**{'drs1.6':16})
    if conf:
        sizes.update({'drs1.8':16,'hybrid':11,'hybrid2':11})
    ix=range(22,42) if conf else range(2,12)
    if path.stem=='final_split':
        sizes.update({'drs1.8':16,'hybrid':12,'hybrid2':12,'aa5fixed':12})
        ix=range(42,68)
    grouped=defaultdict(dict)
    for r in rr:
        check(r)
        m=r['method']
        if r['limit']!=sizes[m] or r['seed']!=141+r['index'] or r['index'] in grouped[m]:
            raise ValueError('Plan mismatch')
        grouped[m][r['index']]=r
    base=grouped['drs1.6']
    out=[]
    for m in sizes:
        trial=grouped[m]
        if sorted(trial)!=list(ix):
            raise ValueError('Incomplete holdout')
        ok=[i for i in ix if base[i]['status']==trial[i]['status']=='budget']
        chosen=[trial[i] for i in ok]
        d=np.array([trial[i]['psnr']-base[i]['psnr'] for i in ok])
        if ok:
            draws=np.random.default_rng(1066).choice(d,size=(5000,len(d)),replace=True).mean(1)
            lo,hi=np.quantile(draws,[.025,.975])
            saving=100*(1-mean(r['wall_ms'] for r in chosen)/mean(base[i]['wall_ms'] for i in ok))
        else:
            lo=hi=saving=None
        out.append(dict(dataset=path.stem,method=m,n=len(ix),ok=len(ok),nfe=sizes[m],
                        **avg(chosen,['psnr','ssim','lpips','wall_ms']),saved_pct=saving,
                        delta_db=d.mean() if ok else None,lo=lo,hi=hi,
                        both_ge=sum(trial[i]['psnr']>=base[i]['psnr'] and trial[i]['ssim']>=base[i]['ssim'] for i in ok),
                        calls=sum(r['nfe'] for r in trial.values()),
                        rollbacks=sum(check(r)['rejected'] for r in trial.values()),
                        validated_over2=sum(check(r)['validated_over2'] for r in trial.values())))
    return out


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--root',type=Path,default=Path('results'))
    root=a.parse_args().root
    stats=analyze(root)
    evaluate(root)
    labels=dict(LABEL,hybrid2='AA5 + Cap 2',aa5fixed='AA5 at 1.6')
    output=[]
    for name in ('deployment','confirm','final_split'):
        if not (root/(name+'.jsonl')).exists():
            continue
        data=deployment(root/(name+'.jsonl'))
        output+=data
        lines=[r'\clearpage',r'\begin{table}[htbp]\centering\small',
               r'\caption{'+('CBSD68, 20 images at 128 px.' if name=='confirm' else 'CBSD68, 26 images at 128 px.' if name=='final_split' else 'Set12, 10 images at 256 px.')+
               r' Motion deblurring with FFDNet, fixed budgets.}',
               r'\begin{tabular}{lrrrrr}\hline',r'Method & NFE & PSNR & SSIM & LPIPS & ms \\ \hline']
        for r in data:
            values=['--' if r[k] is None else f'{r[k]:.4f}' for k in ('psnr','ssim','lpips','wall_ms')]
            lines.append(' & '.join([labels[r['method']],str(r['nfe'])]+values)+r' \\')
        lines.extend([r'\hline\end{tabular}',r'\end{table}'])
        with (root/'tables.tex').open('a') as fh:
            fh.write('\n'.join(lines)+'\n')
    write_csv(root/'deployment.csv',output)
    audit={'main':dict(stats)}
    for name in ('tuned','timing','deployment','confirm','final_split','diffusion256'):
        path=root/(name+('.json' if name=='diffusion256' else '.jsonl'))
        if path.exists():
            aux=Counter()
            for r in (json.loads(path.read_text())['trials'] if name=='diffusion256' else rows(path)):
                r.setdefault('limit',{'tuned':8,'timing':15,'diffusion256':5}.get(name))
                aux.update(check(r))
            audit[name]=dict(aux)
    (root/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(audit)


if __name__=='__main__':
    main()
