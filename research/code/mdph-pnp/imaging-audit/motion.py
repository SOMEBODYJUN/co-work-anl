"""Known and perturbed motion calibration on Levin's actual 255px recordings."""
import argparse
from pathlib import Path
import json
import importlib.util
from time import perf_counter
import numpy as np
from scipy.io import loadmat
from scipy.ndimage import rotate
import torch
from mdph_pnp.denoisers import load_denoiser
from shared.protocol import run,count_applied,metric

HERE=Path(__file__).resolve().parent
PILOT_SHIFT=((0,1),(0,-1),(1,1),(-2,3),(0,0),(-4,4),(-2,2),(-2,2))

class MeasuredBlur:
    def __init__(self,kernel,shape,device,degree):
        f=kernel.astype('float32')
        f/=f.sum()
        if degree:
            f=rotate(f,degree,reshape=False,order=1,mode='constant').clip(0)
            f/=f.sum()
        psf=np.zeros(shape,dtype=np.float32)
        st=[n//2-k//2 for n,k in zip(shape,f.shape)]
        psf[st[0]:st[0]+f.shape[0],st[1]:st[1]+f.shape[1]]=f
        self.H=torch.fft.fft2(torch.fft.ifftshift(torch.tensor(psf,device=device)))
        self.power=self.H.abs().square()
    def init(self,y):
        return y.clone()
    def prox(self,z,y,lam,warm=None):
        return torch.fft.ifft2((torch.fft.fft2(z)+lam*self.H.conj()*torch.fft.fft2(y))/(1+lam*self.power)).real
    def forward(self,x):
        return torch.fft.ifft2(torch.fft.fft2(x)*self.H).real

def read(case,size,degree,device):
    name='im%02d_ker%02d'%case
    d=loadmat(HERE/'levin/Levin_data'/f'{name}.mat')
    Y=np.roll(d['y'],tuple(-np.array(PILOT_SHIFT[case[1]-1])),axis=(0,1))
    X=d['x']
    if size:
        q=(Y.shape[0]-size)//2
        Y=Y[q:q+size,q:q+size]
        X=X[q:q+size,q:q+size]
    X=np.array(X,dtype=np.float32,order='C')
    Y=torch.tensor(Y,dtype=torch.float32,device=device)
    op=MeasuredBlur(d['f'][::-1,::-1],X.shape,device,degree)
    edge=max(d['f'].shape)//2+3
    return name,op,X,Y,(slice(edge,-edge),slice(edge,-edge))

def restormer(device):
    path=HERE/'upstream/restormer/basicsr/models/archs/restormer_arch.py'
    spec=importlib.util.spec_from_file_location('upstream_restormer',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    net=mod.Restormer(inp_channels=3,out_channels=3,dim=48,num_blocks=[4,6,6,8],
        num_refinement_blocks=4,heads=[1,2,4,8],ffn_expansion_factor=2.66,
        bias=False,LayerNorm_type='WithBias',dual_pixel_task=False)
    state=torch.load(HERE/'weights/restormer_motion.pth',weights_only=True,map_location='cpu')
    net.load_state_dict(state['params']);net.eval().requires_grad_(False).to(device)
    def apply(y):
        h,w=y.shape
        rgb=torch.nn.functional.pad(y[None,None].expand(1,3,h,w),(0,-w%8,0,-h%8),mode='reflect')
        return net(rgb)[0,:,:h,:w].mean(0)
    return apply

def execute(args):
    torch.set_num_threads(args.threads);torch.set_num_interop_threads(1)
    if args.fast:
        torch.backends.mkldnn.conv.fp32_precision='bf16'
    target=HERE/'motion-results';target.mkdir(exist_ok=True)
    net=load_denoiser(args.prior,HERE/'weights',args.device)
    with torch.inference_mode():net(torch.zeros((args.size or 255,)*2,device=args.device),.025)
    output=target/(args.out or args.mode);output.mkdir(exist_ok=True)
    dt=args.degree
    if args.mode=='pilot':
        grid=[('adaptive',l,s) for l in (30.,130.,520.) for s in (.012,.027)]
        grid.extend(('hqs',l,s) for l in (.3,1.3,4.35) for s in (.008,.018))
        cases=[(1,k) for k in args.kernels]
    else:
        picked=json.loads((target/'selected.json').read_text())
        l,s=picked['pnp'];lh,sh=picked['hqs']
        names=['drs1.0','drs1.6','drs1.8','drs2.2','drs2.5','aa5-1.6',
               'adaptive','cap2','noguard','guard2.2','hqs']
        if args.arms:names=args.arms.split(',')
        grid=[(m,lh,sh) if m=='hqs' else (m,l,s) for m in names]
        cases=[(j,k) for j in args.images for k in args.kernels]
    rest=restormer(args.device) if args.restormer else None
    if rest:
        with torch.inference_mode(): rest(torch.zeros((args.size or 255,)*2,device=args.device))
    with (output/'results.jsonl').open('w') as raw,(output/'trace.jsonl').open('w') as trace:
        for e,case in enumerate(cases):
            name,op,X,Y,region=read(case,args.size,dt,args.device)
            inp=metric(Y.cpu().numpy(),X,region)
            meta=dict(case=name,degree=dt,size=len(X),prior=args.prior,threads=args.threads,
                      precision='bf16_conv' if args.fast else 'fp32',device=args.device,input_psnr=inp['psnr'],
                      crop_border=region[0].start)
            data={'ref':X,'input':Y.cpu().numpy()}
            if rest:
                t=perf_counter()
                with torch.inference_mode():x=rest(Y).cpu().numpy()
                elapsed=(perf_counter()-t)*1000
                row=dict(**meta,**metric(x,X,region),arm='restormer',nfe=1,status='budget',
                         budget=args.steps,lam=None,sigma=None,high=None,used=None,rollback=0,
                         wall_ms=elapsed)
                raw.write(json.dumps(row,allow_nan=False)+'\n')
                data['restormer_1']=x
            for k in np.roll(np.arange(len(grid)),e%len(grid)):
                method,lam,sigma=grid[k]
                result=run(op,net,Y,method,lam=lam,sigma=sigma,noise=.01,steps=args.steps,
                           save=(5,8,10,12,16,25),start=49/255)
                trace.write(json.dumps({**meta,'arm':method,'lam':lam,'sigma':sigma,
                    'status':result.status,'history':result.history},allow_nan=False)+'\n')
                trace.flush()
                for nfe,x in result.snapshots.items():
                    x=x.detach().cpu().numpy().copy()
                    row=metric(x,X,region)
                    high,used=count_applied(result,nfe,method)
                    log=result.history[nfe-1]
                    row.update({**meta,'arm':method,'lam':lam,'sigma':sigma,
                        'nfe':nfe,'high':high,'used':used,'budget':args.steps,
                        'status':result.status if nfe==result.nfe else 'prefix',
                        'rollback':sum(v['rejected'] for v in result.history[:nfe]),
                        'prior_ms':sum(v['net_ms'] for v in result.history[:nfe]),
                        'wall_ms':log['elapsed_ms']})
                    raw.write(json.dumps(row,allow_nan=False)+'\n')
                    data[f'{method}_{nfe}']=x
                raw.flush()
                print(name,args.size,dt,method,lam,sigma,result.status,result.nfe,
                      round(metric(result.x.cpu().numpy(),X,region)['psnr'],3),flush=True)
            np.savez_compressed(output/f'{name}.npz',**data)
    if args.mode=='pilot':
        g={}
        for line in (output/'results.jsonl').read_text().splitlines():
            r=json.loads(line)
            if r['nfe']==args.steps:g.setdefault((r['arm'],r['lam'],r['sigma']),[]).append(r['psnr'])
        board=sorted([(float(np.mean(v)),k) for k,v in g.items() if len(v)==len(cases)],reverse=True)
        print('PILOT',board,flush=True)
        selected={}
        for arm,label in [('adaptive','pnp'),('hqs','hqs')]:
            _,(_,l,s)=next((a,b) for a,b in board if b[0]==arm)
            selected[label]=[l,s]
        (target/'selected.json').write_text(json.dumps(selected))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['pilot','heldout'])
    p.add_argument('--size',type=int,default=96)
    p.add_argument('--steps',type=int,default=10)
    p.add_argument('--device',default='cpu')
    p.add_argument('--threads',type=int,default=2)
    p.add_argument('--prior',default='drunet')
    p.add_argument('--fast',action='store_true')
    p.add_argument('--restormer',action='store_true')
    p.add_argument('--images',type=int,nargs='+',default=[2,3,4])
    p.add_argument('--kernels',type=int,nargs='+',default=[2,4,6,8])
    p.add_argument('--arms')
    p.add_argument('--degree',type=float,default=8.)
    p.add_argument('--out')
    execute(p.parse_args())
