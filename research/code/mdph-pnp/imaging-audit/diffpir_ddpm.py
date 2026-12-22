"""Published DiffPIR iteration, matched to the Google DDPM used by split arms."""
import json
from time import perf_counter
import numpy as np
import torch
from mdph_pnp.denoisers import load_denoiser
from motion import read,HERE
from shared.protocol import metric

@torch.inference_mode()
def attempt(net,op,y,seed,nfe=8,sigma_y=.01,weight=7.,zeta=.3):
    generator=torch.Generator(device=y.device).manual_seed(seed)
    def noise(x):
        return torch.randn(x.shape,device=x.device,dtype=x.dtype,generator=generator)
    total=len(net.scales)
    schedule=[total-1-min(total-1,int(s)) for s in np.sqrt(np.linspace(0,(total-1)**2,nfe))]
    scales=net.scales
    first=scales[schedule[0]]/scales[net.timestep(sigma_y)]
    x=(2*y-1).expand(1,3,*y.shape)*first
    x=x+np.sqrt(max(0.,1-first**2))*noise(x)
    frames={};trace=[]
    t0=perf_counter()
    for k,t in enumerate(schedule):
        a=scales[t];b=np.sqrt(1-a*a)
        t1=perf_counter()
        eps=net.network(x.contiguous(memory_format=torch.channels_last),t,return_dict=False)[0]
        ms=(perf_counter()-t1)*1e3
        u=((x-b*eps)/a).clamp(-1,1)
        strength=(b/a)**2/(weight*sigma_y*sigma_y)
        z=op.prox((u+1)*.5,y,strength)
        if k+1 in (5,nfe):
            frames[k+1]=z.mean(1)[0].cpu().numpy().copy()
        trace.append(dict(nfe=k+1,t=t,lambda_prox=strength,net_ms=ms,elapsed_ms=(perf_counter()-t0)*1e3))
        if k+1<nfe:
            a1=scales[schedule[k+1]]
            direction=(x-a*(2*z-1))/b
            x=a1*(2*z-1)+np.sqrt(1-a1*a1)*(np.sqrt(1-zeta)*direction+np.sqrt(zeta)*noise(x))
    return frames,trace

def main():
    torch.set_num_threads(2);torch.set_num_interop_threads(1)
    name,op,x,y,region=read((4,8),128,8.,'cpu')
    net=load_denoiser('diffusion256',HERE/'weights')
    with torch.inference_mode():net(y,.027)
    output=HERE/'motion-results/diffpir';output.mkdir(exist_ok=True)
    raw=[];trace=[]
    for seed in (0,13,71):
        frames,log=attempt(net,op,y,seed)
        data=dict(ref=x,input=y.numpy())
        for nfe,img in frames.items():
            raw.append(dict(case=name,arm='diffpir-update',size=128,degree=8.,seed=seed,nfe=nfe,
                budget=8,prior='diffusion256',device='cpu',lam=7.,sigma=None,status='budget',
                crop_border=region[0].start,input_psnr=metric(y.numpy(),x,region)['psnr'],
                wall_ms=log[nfe-1]['elapsed_ms'],high=None,used=None,rollback=0,**metric(img,x,region)))
            data[f'diffpir-update_{nfe}']=img
        trace.append(dict(case=name,seed=seed,arm='diffpir-update',history=log))
        name2=name if seed==0 else name+f'-seed{seed}'
        np.savez_compressed(output/name2,**data)
        print(seed,raw[-1],flush=True)
        (output/'results.jsonl').write_text(''.join(json.dumps(r,allow_nan=False)+'\n' for r in raw))
        (output/'trace.jsonl').write_text(''.join(json.dumps(r,allow_nan=False)+'\n' for r in trace))
if __name__=='__main__':main()
