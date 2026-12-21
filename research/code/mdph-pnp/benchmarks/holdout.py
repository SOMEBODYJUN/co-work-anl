"""Pair-level outcome and budget comparisons on disjoint CBSD68 confirmation splits."""
import argparse
from pathlib import Path
import json
import numpy as np
from .analyze import rows,write_csv
from .figures import plt,save,ink,muted,RED,teal


def comparisons(root,out):
    contrasts=[]
    fig,axes=plt.subplots(1,2,figsize=(12.2,4.3))
    fig.subplots_adjust(left=.07,right=.985,bottom=.16,top=.73,wspace=.21)
    for j,name in enumerate(['confirm','final_split']):
        raw=rows(root/(name+'.jsonl'))
        lookup={(r['index'],r['method']):r for r in raw}
        indices=sorted({i for i,_ in lookup})
        for base in sorted({m for _,m in lookup if m!='hybrid'}):
            ok=[i for i in indices if lookup[i,base]['status']==lookup[i,'hybrid']['status']=='budget']
            if not ok:
                continue
            values=np.array([[lookup[i,'hybrid'][k]-lookup[i,base][k]
                              for k in ('psnr','ssim','lpips','wall_ms')] for i in ok])
            lo,hi=np.quantile(np.random.default_rng(1066).choice(values[:,0],(5000,len(ok))).mean(1),(.025,.975))
            contrasts.append(dict(split=name,baseline=base,n=len(indices),ok=len(ok),db=values[:,0].mean(),
                             lo=lo,hi=hi,ssim=values[:,1].mean(),lpips=values[:,2].mean(),
                             delta_ms=values[:,3].mean(),wins_db=int((values[:,0]>0).sum())))
        ax=axes[j]
        diffs=[lookup[i,'hybrid']['psnr']-lookup[i,'drs1.6']['psnr'] for i in indices]
        ax.axhline(0,color=ink,lw=.9)
        ax.bar(indices,diffs,color=[teal if d>=0 else RED for d in diffs],width=.72)
        ax.set_xticks(indices[::3])
        ax.set_xlabel('CBSD68 image index')
        ax.set_ylabel('PSNR difference  /  dB')
        ax.set_title(f'Hybrid · {11+j} calls     /     {len(indices)} images     /     mean {np.mean(diffs):+.3f} dB',
                     fontsize=11,loc='left',weight='bold',pad=13)
        ax.grid(axis='y',lw=.4,alpha=.4)
    fig.text(.07,.933,'How much quality does each image retain?',fontsize=16,weight='bold')
    fig.text(.07,.865,'Hybrid minus DRS 1.6 at 16 calls   ·   positive values favor the hybrid   ·   independent axes',color=muted)
    write_csv(root/'hybrid.csv',contrasts)
    save(fig,out,'holdout')


if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--root',type=Path,default=Path('results'))
    a.add_argument('--out',type=Path,default=Path('figures'))
    args=a.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    comparisons(args.root,args.out)
