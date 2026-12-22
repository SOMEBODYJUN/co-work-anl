"""Save exact-quaternion certificate inputs independently of photo assets."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from experiment import corruption
from backend import rotation_stage
from check_certificate import verify
p=Path('results/certificates');p.mkdir(parents=True,exist_ok=True)
for name in ['fountain','herzjesu']:
    with np.load('data/'+name+'.npz') as x:
        data={k:x[k] for k in x.files}
    for a,f,m in [('none',0,'replay'),('haar',.1,'replay'),('haar',.3,'replay'),
                  ('alias',.2,'replay'),('shared_cut',0,'hybrid')]:
        Z,W,t,bad=corruption(data,a,f,623)
        R,mask,log=rotation_stage(data,Z,W,m,t=t)
        if R is None:continue
        info=dict(scene=name,attack=a,rate=f,arm=m,seed=623,delta=.25,
                  edges=data['edges'][mask].tolist(),
                  R_xyzw=Rotation.from_matrix(R).as_quat().tolist(),
                  Z_xyzw=Rotation.from_matrix(Z[mask]).as_quat().tolist())
        fpath=p/f'{name}_{a}{int(f*100)}_{m}.json'
        fpath.write_text(json.dumps(info,indent=2))
        v=verify(info)
        print(fpath.name,json.dumps(v),flush=True)
        assert v['proved'] and v['upper_gap']<1e-6
