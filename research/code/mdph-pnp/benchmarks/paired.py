"""Paired differences for actual fixed-budget policies; no truth-dependent stopping."""
import argparse
from collections import defaultdict
from pathlib import Path
from statistics import mean

import numpy as np

from .analyze import read, write_csv, group, valid, ORDER


def evaluate(root):
    runs,_=read(root)
    groups=defaultdict(dict)
    for r in runs:
        groups[group(r)][r['method'],r['index']]=r
    output=[]
    for tag,rr in sorted(groups.items()):
        idx=sorted(i for m,i in rr if m=='mdph')
        if not idx:
            continue
        for baseline in ORDER:
            if not all((baseline,i) in rr for i in idx):
                continue
            for k,b in [(8,8),(12,16),(16,16),(8,16)]:
                if min(rr['mdph',i]['limit'] for i in idx)<max(k,b):
                    continue
                pairs=[]
                for i in idx:
                    left=rr['mdph',i]
                    right=rr.get((baseline+'@'+str(b),i),rr[baseline,i])
                    if len(valid(left))>=k and len(valid(right))>=b:
                        pairs.append((valid(left)[k-1],valid(right)[b-1]))
                if not pairs:
                    continue
                diff=np.array([[l[metric]-r[metric] for metric in ('psnr','ssim','lpips')] for l,r in pairs])
                lo,hi=(None,None)
                if len(pairs)>=5:
                    rng=np.random.default_rng(1066)
                    draws=rng.choice(diff[:,0],(5000,len(pairs)),replace=True)
                    lo,hi=np.quantile(draws.mean(1),[.025,.975])
                lm,rm=[mean(p[j]['elapsed_ms'] for p in pairs) for j in (0,1)]
                output.append(dict(tag=tag,baseline=baseline,mdph_nfe=k,base_nfe=b,n=len(idx),ok=len(pairs),
                  psnr=diff[:,0].mean(),lo=lo,hi=hi,ssim=diff[:,1].mean(),lpips=diff[:,2].mean(),
                  both_ge=int(((diff[:,0]>=0)&(diff[:,1]>=0)).sum()),mdph_ms=lm,base_ms=rm,
                  ms_saved_pct=100*(1-lm/rm),nfe_saved_pct=100*(1-k/b)))
    write_csv(root/'paired.csv',output)
    return output


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('results'))
    print(len(evaluate(p.parse_args().root)),'paired contrasts')
