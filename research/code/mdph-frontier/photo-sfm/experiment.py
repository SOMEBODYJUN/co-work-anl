"""Run publicly calibrated scenes. Ground truth is accessed after the solve."""
from pathlib import Path
from time import perf_counter
import csv
import json
import sys
import numpy as np
from scipy.spatial.transform import Rotation
from backend import rotation_stage, topology, angle, evaluate, chordal
from frontend import load_scene
from reconstruct_scene import (positions,make_tracks,triangulate,align,dense_stereo,
                               encode,ply,thumbnails)

CASES=('raw','shonan','plain','gnc','cycle','witness','hybrid')

def corruption(data,kind,rate,seed):
    rng=np.random.default_rng(seed)
    e=data['edges'];n=len(data['K']);m=len(e)
    Z=data['Z'].copy()
    W=data['witness'].copy()
    t=data['t'].copy()
    bad=np.zeros(m,bool)
    if kind=='haar':
        k=rng.choice(m,size=round(rate*m),replace=False)
        bad[k]=True
        Z[k]=Rotation.random(len(k),random_state=rng).as_matrix()
    if kind=='alias':
        k=rng.choice(m,size=round(rate*m),replace=False)
        bad[k]=True
        for j in k:
            others=np.flatnonzero((e[:,0]==e[j,0])&(e[:,1]!=e[j,1]))
            p=rng.choice(others if len(others) else np.flatnonzero(np.arange(m)!=j))
            Z[j]=data['Z'][p];t[j]=data['t'][p]
    if kind in ('cut','shared_cut'):
        gauge=np.repeat(np.eye(3)[None],n,axis=0)
        gauge[n//2:]=Rotation.from_euler("y",35,degrees=True).as_matrix()
        # In the estimated common world frame, piecewise left-rotate each
        # camera. Consistent fit and noncrossing edges are preserved.
        A=chordal(e,Z)
        i,j=e.T
        bad=(i<n//2)!=(j<n//2)
        adj=A[i[bad]].transpose(0,2,1)@gauge[i[bad]].transpose(0,2,1)@gauge[j[bad]]@A[i[bad]]
        Z[bad]=adj@Z[bad]
        if kind=='shared_cut':
            W[bad]=adj@W[bad]
    if kind=='none':
        return Z,W,t,bad
    return Z,W,t,bad

def arm(data,R,keep,refR,refC,tracks,t,groups=None):
    # Distinct translations on corrupted edges are handled separately. Use the
    # same positioning algorithm and raw tracks across all methods.
    e=data['edges']
    t0=perf_counter()
    C,negative=positions(e[keep],t[keep],R,data['info'][keep])
    Q,s,b=align(R,C,refR,refC)
    rerr=angle(Q@R@refR.transpose(0,2,1))
    span=np.linalg.norm(np.ptp(refC,axis=0))
    xyz,rgb,valid,res=triangulate(data,R,C,tracks)
    cameras=C@Q.T*s+b
    orient=Q@R
    re=xyz@Q.T*s+b
    ce=np.linalg.norm(cameras-refC,axis=1)/span
    metrics=dict(rotation_median_deg=float(np.median(rerr)),rotation_p95_deg=float(np.percentile(rerr,95)),
                 camera_rmse_pct=100*float(np.sqrt(np.mean(ce**2))),
                 points=int(valid.sum()),tracks=int(len(valid)),front_support=float(valid.mean()),
                 reproj_median_px=float(np.median(res)),negative_direction=float(negative),
                 geometry_ms=1e3*(perf_counter()-t0))
    if groups is None:
        return metrics,None
    dxyz,drgb=dense_stereo(data,R,C,groups)
    dxyz=dxyz@Q.T*s+b
    cloud=(re[valid],rgb[valid],dxyz,drgb,cameras,orient)
    return metrics,cloud

def evaluate_once(data,refR,refC,tracks,name,kind,rate,seed,methods,render=False,out=None):
    Z,W,t,bad=corruption(data,kind,rate,seed)
    scene_result={}
    rows=[]
    n=len(refR)
    span=np.linalg.norm(np.ptp(refC,axis=0))
    # Same consecutive pairs used for every dense reconstruction.
    pairs=[(int(i),int(j)) for i,j in data['edges'] if j-i==1 and i%2==0]
    for method in methods:
        R,keep,result=rotation_stage(data,Z,W,method,t=t)
        actual=np.count_nonzero(bad)
        rec=int(np.sum(bad&~keep))
        rejected=int((~keep).sum())
        row=dict(scene=name,attack=kind,requested=rate,seed=seed,method=method,
                 edges=len(Z),corrupt=int(actual),rejected=rejected,caught=rec,
                 false_reject=rejected-rec,recall=rec/actual if actual else None,
                 precision=rec/rejected if rejected else None,**result)
        if R is not None:
            m,c=arm(data,R,keep,refR,refC,tracks,t,pairs if render else None)
            row.update(m)
        else:
            c=None
        if render:
            rec_detail=dict(result=row,edge_state=[int(x)*2+int(y) for x,y in zip(bad,keep)])
            if c:
                points,rgb,dense,drgb,C,A=c
                metrics={'dense_points':int(len(dense))}
                rec_detail['result'].update(metrics)
                # Shared fixed scene framing in the viewer, no per-arm smoothing.
                center=refC.mean(0)
                def coords(x):
                    return np.clip((x-center)/span,-40,40).astype('<f4')
                rec_detail['graphics']=[encode(coords(points)),encode(rgb),
                                       encode(coords(dense)),encode(drgb),
                                       coords(C).tolist(),A.tolist()]
                if out:
                    prefix=out/f'{name}-{kind}-{method}'
                    ply(prefix.with_suffix('.ply'),points,rgb)
                    np.savez_compressed(prefix.with_suffix('.npz'),positions=C,rotation=A,retained=keep,bad=bad)
            scene_result[method]=rec_detail
        rows.append(row)
    return rows,scene_result

def run():
    mode=sys.argv[1]
    names=sys.argv[2:] or ['fountain','herzjesu']
    out=Path('results');out.mkdir(exist_ok=True)
    rows=[]
    demo={}
    for name in names:
        with np.load('data/'+name+'.npz') as f:
            data={k:f[k] for k in f.files}
        h=data['images'].shape[1:3]
        _,K,refR,refC=load_scene('data/'+name+'_dense/urd',max(h))
        # Check the convention using a calibration-only audit, excluded from solver inputs.
        E=data['edges']
        error=angle(refR[E[:,0]].transpose(0,2,1)@refR[E[:,1]]@data['Z'].transpose(0,2,1))
        print(name,'camera convention',np.median(error),np.percentile(error,95),flush=True)
        assert np.median(error)<3
        tracks=make_tracks(data)
        if mode=='demo':
            frames={}
            for kind,ratio in (('none',0),('haar',.1),('haar',.3),('alias',.2),('cut',0),('shared_cut',0)):
                key=kind if kind!='haar' else 'haar'+str(round(ratio*100))
                print(name,key,flush=True)
                methods=('raw','shonan','cycle','hybrid','replay')
                r,c=evaluate_once(data,refR,refC,tracks,name,kind,ratio,623,methods,True,
                                  out if name=='fountain' and key in ('none','haar10','haar30') else None)
                frames[key]=c; rows+=r
            span=np.linalg.norm(np.ptp(refC,axis=0))
            cloud,colors,valid,_=triangulate(data,refR,refC,tracks)
            center=refC.mean(0)
            demo[name]=dict(photos=thumbnails(data['images']),edges=E.tolist(),
                            reference=((refC-center)/span).tolist(),reference_rotation=refR.tolist(),
                            reference_cloud=[encode(((cloud[valid]-center)/span).astype('<f4')),encode(colors[valid])],
                            frames=frames,match_count=int(len(data['links'])),photo_size=h)
        elif mode=='sweep':
            for kind,rate in [('none',0),('haar',.1),('haar',.2),('haar',.3),('haar',.4),
                              ('alias',.1),('alias',.2),('alias',.3),('cut',0),('shared_cut',0)]:
                seeds=(31,113,227,449,881,1093,1889,2221,3203,4441,5471,6653) if kind in ('haar','alias') else (31,)
                print(name,kind,rate,flush=True)
                for seed in seeds:
                    r,_=evaluate_once(data,refR,refC,tracks,name,kind,rate,seed,CASES)
                    rows+=r
        else:
            raise ValueError(mode)
    if mode=='demo':
        with (out/'viewer.json').open('w') as f:json.dump(demo,f,allow_nan=False,separators=(',',':'))
    with (out/(mode+'.csv')).open('w') as stream:
        keys=list(dict.fromkeys(key for row in rows for key in row))
        w=csv.DictWriter(stream,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(rows)

if __name__=='__main__':
    run()
