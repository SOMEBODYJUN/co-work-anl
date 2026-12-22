"""Stock COLMAP global pipeline with bundled adjustment. Same verified input database."""
import json
import os
from pathlib import Path
from time import perf_counter
import sys
import numpy as np
import pycolmap as pc
from colmap_bridge import scene_db
from frontend import load_scene
from experiment import corruption
from reconstruct_scene import align,ply
from backend import angle
from scipy.spatial.transform import Rotation

def main(name):
    with np.load('data/'+name+'.npz') as x:
        data={k:x[k] for k in x.files}
    _,_,R0,C0=load_scene('data/'+name+'_dense/urd',max(data['images'].shape[1:3]))
    aggregate=[]
    seed=int(os.getenv("STRESS_SEED","623"))
    span=np.linalg.norm(np.ptp(C0,axis=0))
    cases=([('records',.2),('records',.4),('cut',0)] if '--records' in sys.argv else [('none',0),('haar',.1),('haar',.3),('alias',.2)])
    if '--holdout' in sys.argv:cases=[('records',.4)]
    for kind,rate in cases:
        tag=kind+str(round(rate*100))
        viewdata=data
        if kind=='records':
            from bad_records import mismatched_records
            viewdata,Z,W,t,bad=mismatched_records(data,rate,seed)
        else:
            Z,W,t,bad=corruption(data,kind,rate,seed)
        for method in ('stock','screened'):
            mask=np.ones(len(Z),bool)
            if method=='screened':
                from backend import rotation_stage
                R,mask,ca=rotation_stage(viewdata,Z,W,'replay',t=t)
                if R is None or ca['status']!='accepted':
                    aggregate.append(dict(scene=name,attack=tag,method=method,status=ca['status'],actual_corrupt=int(bad.sum()),caught=int((bad&~mask).sum()),rejected=int((~mask).sum())))
                    continue
            p=Path('results/stock' if '--holdout' not in sys.argv else f'results/holdout/{seed}')/f'{name}-{tag}-{method}'
            _,db,imgs=scene_db(p,viewdata,Z,t,mask)
            opts=pc.GlobalPipelineOptions()
            opts.random_seed=748
            opts.mapper.random_seed=748
            opts.mapper.rotation_averaging.random_seed=748
            opts.mapper.global_positioning.random_seed=748
            opts.num_threads=1
            opts.mapper.num_threads=1
            opts.multiple_models=False
            opts.decompose_relative_pose=False # injected two-view poses occupy DB explicitly
            opts.mapper.global_positioning.use_gpu=False
            opts.mapper.bundle_adjustment.refine_focal_length=False
            opts.mapper.bundle_adjustment.refine_principal_point=False
            opts.mapper.bundle_adjustment.refine_extra_params=False
            opts.mapper.bundle_adjustment.ceres.use_gpu=False
            target=p/'models';target.mkdir(exist_ok=True)
            start=perf_counter()
            try:
                models=pc.global_mapping(db,imgs,target,opts)
            except RuntimeError as ex:
                aggregate.append(dict(scene=name,attack=tag,method=method,status=str(ex)))
                continue
            duration=1e3*(perf_counter()-start)
            if not models:
                aggregate.append(dict(scene=name,attack=tag,method=method,status='no_model',wall_ms=duration))
                continue
            model=max(models.values(),key=lambda o:o.num_reg_images())
            ids=np.array(sorted(model.reg_image_ids()))
            C=np.array([model.image(int(i)).projection_center() for i in ids])
            R=np.array([model.image(int(i)).cam_from_world().rotation.matrix().T for i in ids])
            Q,s,b=align(R,C,R0[ids-1],C0[ids-1])
            err=angle(Q@R@R0[ids-1].transpose(0,2,1))
            C=C@Q.T*s+b
            xyz=np.array([x.xyz for x in model.points3D.values()]).reshape(-1,3)@Q.T*s+b
            rgb=np.array([x.color for x in model.points3D.values()],dtype=np.uint8).reshape(-1,3)
            ply(p/'aligned.ply',xyz,rgb)
            np.savez(p/'view.npz',X=xyz,rgb=rgb,C=C,R=Q@R,ids=ids)
            row=dict(scene=name,attack=tag,method=method,status='done',cameras=len(C),wall_ms=duration,actual_corrupt=int(bad.sum()),caught=int((bad&~mask).sum()),
                     points=len(xyz),reprojection=model.compute_mean_reprojection_error(),rejected=int((~mask).sum()),
                     angular_p95=float(np.percentile(err,95)),
                     rmse_pct=float(100*np.sqrt(np.mean(np.sum((C-C0[ids-1])**2,axis=1)))/span))
            print('ROW',json.dumps(row),flush=True)
            aggregate.append(row)
    Path(f'results/stock-{name}'+(f'-holdout-{seed}' if '--holdout' in sys.argv else '-records' if '--records' in sys.argv else '')+'.json').write_text(json.dumps(aggregate,indent=2))
if __name__=='__main__':
    main(sys.argv[1])
