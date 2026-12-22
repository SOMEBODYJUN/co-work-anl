"""Predeclared lower-lambda probe using development image 01 only."""
import argparse,json
from statistics import mean
from pathlib import Path
import torch,numpy as np
from mdph_pnp.denoisers import load_denoiser
from shared.protocol import run,metric,count_applied
from motion import HERE, read

def main():
    torch.set_num_threads(2);torch.set_num_interop_threads(1)
    cache=HERE/'weights'
    net=load_denoiser('drunet',cache)
    scan=[]
    data=HERE/'motion-results/low-lambda';data.mkdir(exist_ok=True)
    for method in ('adaptive','cap2','drs1.6','aa5-1.6'):
        for l in (3.,10.,30.):
            for s in (.01,.025):
                vals=[]
                for i in (4,8):
                    _,op,X,Y,stage=read((1,i),96,8.,'cpu')
                    x=run(op,net,Y,method,lam=l,sigma=s,noise=.01,steps=8,save=(8,))
                    vals.append(metric(x.x.cpu().numpy(),X,stage)['psnr'])
                scan.append(dict(method=method,lam=l,sigma=s,mean_psnr=mean(vals)))
                (data/'pilot-low.json').write_text(json.dumps(scan,indent=2))
                print(scan[-1],flush=True)
    chosen={}
    for method in ('adaptive','cap2','drs1.6','aa5-1.6'):
        chosen[method]=max((v for v in scan if v['method']==method),key=lambda x:x['mean_psnr'])
    (data/'selected.json').write_text(json.dumps(chosen,indent=2))
    raw=[]; logs=[]
    for n in (2,3,4):
        case,op,X,Y,region=read((n,8),96,8.,'cpu')
        arrays=dict(ref=X,input=Y.numpy())
        params={**chosen,'adaptive-same-cap2':chosen['adaptive'],'hqs':dict(lam=.3,sigma=.008)}
        for m,c in params.items():
            mode='cap2' if m=='adaptive-same-cap2' else m
            z=run(op,net,Y,mode,lam=c['lam'],sigma=c['sigma'],noise=.01,steps=8,save=(5,8),start=49/255)
            for nfe,a in z.snapshots.items():
                x=a.cpu().numpy()
                arrays[f'{m}_{nfe}']=x
                high,used=count_applied(z,nfe,mode)
                raw.append(dict(case=case,arm=m,lam=c['lam'],sigma=c['sigma'],degree=8,size=96,prior='drunet',
                    device='cpu',crop_border=region[0].start,input_psnr=metric(Y.numpy(),X,region)['psnr'],
                    nfe=nfe,budget=8,high=high,used=used,status=z.status,wall_ms=z.history[nfe-1]['elapsed_ms'],
                    rollback=sum(t['rejected'] for t in z.history[:nfe]),**metric(x,X,region)))
            logs.append(dict(case=case,arm=m,status=z.status,history=z.history))
        np.savez_compressed(data/f'{case}.npz',**arrays)
        for file,content in [('results.jsonl',raw),('trace.jsonl',logs)]:
            (data/file).write_text(''.join(json.dumps(row,allow_nan=False)+'\n' for row in content))
if __name__=='__main__':main()
