#!/usr/bin/env python3
"""NumPy-only H-certified last-iterate self-play benchmark.
Tracks: duplicated-action RPS and finite-Fourier rotational saddle.
Arms: host GDA, residual-only gate, and H profile/drift gate.
"""
from __future__ import annotations
import csv, json, math
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent / 'results'

def simplex(x):
    x=np.asarray(x,float)
    u=np.sort(x)[::-1]; css=np.cumsum(u)-1
    ii=np.nonzero(u-css/(np.arange(len(x))+1)>0)[0]
    th=css[ii[-1]]/(ii[-1]+1) if len(ii) else 0
    return np.maximum(x-th,0)

def A_rps():
    return np.array([[0,0,-1,1],[0,0,-1,1],[1,1,0,-1],[-1,-1,1,0]],float)

def rps_exp(x,y,A):
    return float(max(0,np.max(x@A)-np.min(A@y)))

def rps_dist(x):
    g=np.array([x[0]+x[1],x[2],x[3]])-1/3
    return float(np.sqrt(g[0]**2/2+g[1]**2+g[2]**2))

def split(x): return float(x[0]-x[1])
def restore(x,s):
    z=x.copy(); m=z[0]+z[1]; p0=np.clip((m+s)/2,0,m); z[0]=p0; z[1]=m-p0; return simplex(z)

def rps_run(arm,seed,steps=1200,eta=.10):
    A=A_rps(); x=np.array([.48,.07,.24,.21]); y=np.array([.12,.44,.23,.21]);
    rec=[]; path=tdrift=0.; sw=evals=rej=fb=0; sx=[]; sy=[]
    tol=.45; budget=.018
    for k in range(steps):
        t=k+1; ex=.012*math.sin(.071*t+.3*seed); ey=.012*math.cos(.067*t+.2*seed)
        gx=A@y+np.array([ex,-ex,0,0]); gy=A.T@x+np.array([ey,-ey,0,0])
        px=simplex(x-eta*gx); py=simplex(y+eta*gy); pr=rps_exp(px,py,A)
        td=max(abs(split(px)-split(x)),abs(split(py)-split(y))); evals+=1; rejected=fallback=0
        if arm=='h_gate' and (pr>tol or td>budget):
            px=restore(px,split(x)); py=restore(py,split(y)); evals+=1; rej+=1; fb+=1; rejected=fallback=1
        elif arm=='residual_only' and pr>tol:
            px=simplex(x-.5*eta*gx); py=simplex(y+.5*eta*gy); evals+=1; rej+=1; fb+=1; rejected=fallback=1
        oldx,oldy=x.copy(),y.copy(); x,y=px,py
        step=float(np.linalg.norm(x-oldx)+np.linalg.norm(y-oldy)); tangent=float(abs(split(x)-split(oldx))+abs(split(y)-split(oldy)))
        path+=step; tdrift+=tangent
        if split(x)*split(oldx)<0: sw+=1
        if split(y)*split(oldy)<0: sw+=1
        sx.append(x.copy()); sy.append(y.copy())
        rec.append({'track':'duplicated_rps','arm':arm,'seed':seed,'iteration':k,'last_exploitability':rps_exp(x,y,A),'nash_distance':.5*(rps_dist(x)+rps_dist(y)),'policy_step':step,'cumulative_policy_drift':path,'tangent_step':tangent,'cumulative_tangent_drift':tdrift,'raw_path_length':path,'branch_switches':sw,'validator_evals':evals,'rejected':rejected,'fallback':fallback,'h_surplus':max(0,budget-td)})
    mx=np.mean(sx,axis=0); my=np.mean(sy,axis=0); avg=rps_exp(mx,my,A)
    for r in rec:r['average_exploitability']=avg
    return rec,summary(rec,avg)

# Fourier saddle F=[alpha*u+a*sin(u)+beta*v, alpha*v+a*sin(v)-beta*u]
def F(z,alpha=-.4,a=.4,beta=2.4):
    return np.r_[alpha*z[:2]+a*np.sin(z[:2])+beta*z[2:], alpha*z[2:]+a*np.sin(z[2:])-beta*z[:2]]
def J(z,alpha=-.4,a=.4,beta=2.4):
    q=np.zeros((4,4)); q[:2,:2]=np.diag(alpha+a*np.cos(z[:2])); q[2:,2:]=np.diag(alpha+a*np.cos(z[2:])); q[:2,2:]=beta*np.eye(2); q[2:,:2]=-beta*np.eye(2); return q
def implicit(z,eta=.14):
    w=z-eta*F(z); calls=1
    for _ in range(35):
        r=w+eta*F(w)-z; nr=np.linalg.norm(r)
        if nr<1e-11:return w,calls,float(nr)
        try: d=np.linalg.solve(np.eye(4)+eta*J(w),r)
        except np.linalg.LinAlgError:d=np.linalg.lstsq(np.eye(4)+eta*J(w),r,rcond=None)[0]
        damp=1
        for __ in range(8):
            q=w-damp*d
            if np.linalg.norm(q+eta*F(q)-z)<=nr:w=q;break
            damp*=.5
        else:w-=.1*d
        calls+=1
    return w,calls,float(np.linalg.norm(w+eta*F(w)-z))
def profile(z,v,tau=.14):
    vv=float(v@v)
    if vv<1e-24:return 0,0,0
    h0=float(z@z/vv); slope=float(2*z@v/vv); hs=float((z+tau*v)@(z+tau*v)/vv-tau*tau)
    return h0,slope,max(0,h0+tau*slope-hs)
def fourier_run(arm,seed,steps=1000,eta=.14):
    rng=np.random.default_rng(seed); z=np.array([1.65,-1.35,1.2,-1.8])+0.03*rng.normal(size=4)
    rec=[]; path=evals=sw=rej=fb=0; zs=[]; tol=1.; budget=.23
    for k in range(steps):
        old=z.copy(); v=F(z); p=z-eta*v; cres=np.linalg.norm(F(p)); h0,sl,sur=profile(z,v,eta); st=np.linalg.norm(p-z); evals+=1; rejected=fallback=0
        if arm=='residual_only' and cres>tol:
            p=z-.5*eta*v; evals+=1; rej+=1;fb+=1;rejected=fallback=1
        elif arm=='h_gate':
            drop=float(z@z-p@p); need=.025*eta*eta*float(v@v)
            if cres>tol or st>budget or drop<need:
                p,calls,inner=implicit(z,eta); evals+=calls;rej+=1;fb+=1;rejected=fallback=1
                if inner>1e-7 or np.linalg.norm(F(p))>np.linalg.norm(v):p=z.copy()
        z=p; step=float(np.linalg.norm(z-old)); path+=step; sw += int(old@z<0); zs.append(z.copy())
        rec.append({'track':'fourier_saddle','arm':arm,'seed':seed,'iteration':k,'last_exploitability':float(np.linalg.norm(F(z))),'nash_distance':float(np.linalg.norm(z)),'policy_step':step,'cumulative_policy_drift':path,'tangent_step':step,'cumulative_tangent_drift':path,'raw_path_length':path,'branch_switches':sw,'validator_evals':evals,'rejected':rejected,'fallback':fallback,'h_H0':h0,'h_slope':sl,'h_surplus':sur})
    avg=np.linalg.norm(F(np.mean(zs,axis=0)))
    for r in rec:r['average_exploitability']=float(avg)
    return rec,summary(rec,float(avg))

def summary(rec,avg):
    return {'track':rec[0]['track'],'arm':rec[0]['arm'],'seed':rec[0]['seed'],'steps':len(rec),'initial_exploitability':rec[0]['last_exploitability'],'last_exploitability':rec[-1]['last_exploitability'],'average_policy_exploitability':float(avg),'mean_last_exploitability':float(np.mean([r['last_exploitability'] for r in rec])),'final_nash_distance':rec[-1]['nash_distance'],'policy_drift':rec[-1]['cumulative_policy_drift'],'tangent_drift':rec[-1]['cumulative_tangent_drift'],'raw_path_length':rec[-1]['raw_path_length'],'branch_switches':rec[-1]['branch_switches'],'validator_evals':rec[-1]['validator_evals'],'validator_overhead':rec[-1]['validator_evals']/len(rec),'rejections':sum(r['rejected'] for r in rec),'fallbacks':sum(r['fallback'] for r in rec)}

def write_csv(path,rows):
    keys=[]
    for r in rows:
        for k in r:
            if k not in keys:keys.append(k)
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)

def main():
    OUT.mkdir(parents=True,exist_ok=True); arms=['host_gda','residual_only','h_gate']; rows=[]; sums=[]
    for arm in arms:
      for seed in (0,1,2):
        r,s=rps_run(arm,seed);rows+=r;sums.append(s);r,s=fourier_run(arm,seed);rows+=r;sums.append(s)
    write_csv(OUT/'iteration_metrics.csv',rows)
    payload={'experiment':'h_certified_last_iterate_selfplay','summaries':sums,'config':{'arms':arms,'seeds':[0,1,2],'rps_steps':1200,'fourier_steps':1000,'rps_eta':.10,'fourier_eta':.14}}
    (OUT/'summary.json').write_text(json.dumps(payload,indent=2,sort_keys=True))
    lines=['# H-certified last-iterate self-play benchmark','','NumPy-only exact duplicated-action RPS and finite-Fourier saddle. The host is explicit GDA. The residual arm shortens high-residual proposals. The H arm additionally checks a distance-profile energy drop and tangent/step budget, then uses an implicit correction or retains the last certified state.','', '| track | arm | seed | last exp. | average exp. | final distance | policy drift | tangent drift | switches | eval/update | rejects |','|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for s in sums:lines.append(f"| {s['track']} | {s['arm']} | {s['seed']} | {s['last_exploitability']:.4g} | {s['average_policy_exploitability']:.4g} | {s['final_nash_distance']:.4g} | {s['policy_drift']:.4g} | {s['tangent_drift']:.4g} | {s['branch_switches']} | {s['validator_overhead']:.3f} | {s['rejections']} |")
    lines += ['', '## Interpretation','', 'Duplicated RPS has a non-isolated Nash set because actions 0 and 1 are exact duplicates. Its aggregate exploitability can be low while the current duplicate split moves. The H arm limits this tangent branch movement. The Fourier row is a rotational/nonconvex saddle with an exact origin distance oracle. This is an exact synthetic benchmark and does not claim to replace OpenSpiel OGDA, EG or CFR on ordinary stationary games.','', '## Reproduction','', '```bash','python3 research/code/last_iterate_selfplay/last_iterate_selfplay_experiment.py','```']
    (OUT/'report.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(payload,indent=2))
if __name__=='__main__':main()
