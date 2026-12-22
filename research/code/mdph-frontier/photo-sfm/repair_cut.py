"""Try replacing incompatible rotations with a separate pixel fit.
This retry edits only rotation; translation must independently pass pixel replay.
"""
import json
import numpy as np
from pathlib import Path
from experiment import corruption,arm
from frontend import load_scene
from reconstruct_scene import make_tracks
from backend import rotation_stage
from pixel_audit import audit

final=[]
for name in ('fountain','herzjesu'):
    with np.load('data/'+name+'.npz') as file:
        data={k:file[k] for k in file.files}
    _,_,refR,refC=load_scene('data/'+name+'_dense/urd',max(data['images'].shape[1:3]))
    tracks=make_tracks(data)
    for kind,fraction in [('cut',0),('shared_cut',0),('haar',.4),('alias',.3)]:
        Z,W,t,bad=corruption(data,kind,fraction,623)
        R,keep,desc=rotation_stage(data,Z,W,'replay',t=t)
        row=dict(scene=name,attack=kind,rate=fraction,bad=int(bad.sum()),first=desc['status'])
        if desc['status']!='accepted':
            trusted=np.isfinite(W).all(axis=(1,2))&(data['info'][:,2]>=30)&(data['info'][:,3]>.8)
            try_edge=~keep&trusted
            test=Z.copy()
            test[try_edge]=W[try_edge]
            compatible,_,_=audit(data,test,t)
            patched=try_edge&compatible
            changed=Z.copy()
            changed[patched]=W[patched]
            ret,ok,d=rotation_stage(data,changed,W,'replay',t=t)
            row.update(after=d['status'],patched=int(patched.sum()),kept_repairs=int((ok&patched).sum()),
                       injected_repaired=int((bad&ok&patched).sum()),certificate=d.get('certificate'),gap=d.get('gap'))
            if ret is not None:
                stats,_=arm(data,ret,ok,refR,refC,tracks,t)
                row.update(stats)
                row["map_release"] = bool(d["status"]=="accepted"
                    and stats["front_support"]>=.50 and stats["reproj_median_px"]<=5.)
        final.append(row)
        print(json.dumps(row),flush=True)
Path('results/repair.json').write_text(json.dumps(final,indent=2)+'\n')
