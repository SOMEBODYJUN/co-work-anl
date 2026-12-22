"""Use COLMAP's real rotation estimator and triangulator with common input."""
import os
import sys
from pathlib import Path
from time import perf_counter
import json
import numpy as np
import pycolmap as pc
import cv2 as cv
from backend import rotation_stage,angle
from experiment import corruption
from frontend import load_scene
from reconstruct_scene import positions,align,ply

def scene_db(base,data,Z,t,keep):
    p=Path(base)
    p.mkdir(parents=True,exist_ok=True)
    im=p/'images'
    im.mkdir(exist_ok=True)
    d=p/'graph.db'
    if d.exists():
        d.unlink()
    rec=pc.Reconstruction()
    h,w=data['images'].shape[1:3]
    offsets=np.r_[0,np.cumsum(data['sizes'])]
    for i,K in enumerate(data['K']):
        idx=i+1
        camera=pc.Camera(camera_id=idx,model='PINHOLE',width=w,height=h,
                         params=[K[0,0],K[1,1],K[0,2],K[1,2]],has_prior_focal_length=True)
        rec.add_camera_with_trivial_rig(camera)
        name=f'{i:03}.jpg'
        if not (im/name).exists():
            cv.imwrite(str(im/name),data['images'][i],[cv.IMWRITE_JPEG_QUALITY,95])
        img=pc.Image(name=name,keypoints=data['xy'][offsets[i]:offsets[i+1]],
                     camera_id=idx,image_id=idx)
        rec.add_image_with_trivial_frame(img)
    with pc.Database.open(str(d)) as db:
        for x in rec.cameras.values():db.write_camera(x,use_camera_id=True)
        for x in rec.rigs.values():db.write_rig(x,use_rig_id=True)
        for x in rec.frames.values():db.write_frame(x,use_frame_id=True)
        for x in rec.images.values():
            db.write_image(x,use_image_id=True)
            k=x.image_id-1
            db.write_keypoints(x.image_id,np.array(data['xy'][offsets[k]:offsets[k+1]],dtype=np.float32))
        for k in np.flatnonzero(keep):
            i,j=data['edges'][k]
            cols=data['links'];mask=(cols[:,0]==i)&(cols[:,1]==j)
            matches=np.array(cols[mask,2:],dtype=np.uint32)
            geo=pc.TwoViewGeometry()
            geo.cam2_from_cam1=pose(Z[k].T,t[k])
            geo.config=int(pc.TwoViewGeometryConfiguration.CALIBRATED)
            geo.inlier_matches=matches
            db.write_matches(int(i)+1,int(j)+1,matches)
            db.write_two_view_geometry(int(i)+1,int(j)+1,geo)
    return rec,d,im

def pose(a,b):
    return pc.Rigid3d(pc.Rotation3d(np.array(a,order='C')),b)

def official_ra(rec,d,e):
    options=pc.DatabaseCacheOptions()
    options.min_num_matches=20
    db=pc.Database.open(str(d))
    cache=pc.DatabaseCache.create(db,options)
    g=pc.PoseGraph()
    g.load(cache.correspondence_graph)
    opts=pc.RotationEstimatorOptions()
    t=perf_counter()
    ok=pc.run_rotation_averaging(opts,g,rec,[])
    dt=1e3*(perf_counter()-t)
    db.close()
    if not ok:
        return None,dt,None
    return np.array([rec.image(i+1).cam_from_world().rotation.matrix().T
                     for i in range(rec.num_images())]),dt,np.array([g.get_edge(int(i)+1,int(j)+1).valid for i,j in e])

def triangulator(rec,R,C,d,im,out):
    for i in range(len(C)):
        frame=rec.frame(i+1)
        frame.set_cam_from_world(i+1,pose(R[i].T,-R[i].T@C[i]))
        rec.register_frame(i+1)
    opts=pc.IncrementalTriangulatorOptions()
    opts.random_seed=54
    opts.ignore_two_view_tracks=True
    options=pc.DatabaseCacheOptions()
    options.min_num_matches=20
    db=pc.Database.open(str(d))
    cache=pc.DatabaseCache.create(db,options)
    tri=pc.IncrementalTriangulator(cache.correspondence_graph,rec)
    t=perf_counter()
    for i in range(len(C)):
        tri.triangulate_image(opts,i+1)
    tri.complete_all_tracks(opts)
    tri.merge_all_tracks(opts)
    duration=1e3*(perf_counter()-t)
    rec.update_point_3d_errors()
    rec.extract_colors_for_all_images(im)
    rec.write(out)
    return rec,duration

def run(scene):
    with np.load('data/'+scene+'.npz') as store:
        data={k:store[k] for k in store.files}
    _,_,refR,refC=load_scene('data/'+scene+'_dense/urd',max(data['images'].shape[1:3]))
    span=np.linalg.norm(np.ptp(refC,axis=0))
    rows=[]
    for kind,ratio in (('none',0),('haar',.1),('haar',.3),('alias',.2)):
        tag=kind+str(round(ratio*100))
        Z,W,t,bad=corruption(data,kind,ratio,623)
        for method in ('COLMAP','hybrid','COLMAP_same_mask'):
            if method=='COLMAP':
                keep=np.ones(len(Z),bool)
                rstate={}
                R=None
            else:
                R,keep,rstate=rotation_stage(data,Z,W,'replay',t=t)
                if R is None: continue
            p=Path('results/colmap')/f'{scene}-{tag}-{method}'
            rec,d,im=scene_db(p,data,Z,t,keep)
            ra_ms=rstate.get('fit_ms')
            if method.startswith('COLMAP'):
                R,ra_ms,native_keep=official_ra(rec,d,data['edges'][keep])
                if R is None:
                    rows.append(dict(scene=scene,attack=tag,arm=method,status='native_ra_failed'))
                    continue
                accepted=keep.copy()
                accepted[keep]=native_keep
                if not np.array_equal(accepted,keep):
                    from backend import topology
                    keep=accepted
                    if topology(data['edges'],len(R),keep)[0]!=1:
                        rows.append(dict(scene=scene,attack=tag,arm=method,status='native_graph_disconnected'))
                        continue
                    rec,d,im=scene_db(p,data,Z,t,keep)
            C,_=positions(data['edges'][keep],t[keep],R,data['info'][keep])
            out=p/'model';out.mkdir(exist_ok=True)
            cloud,tri_ms=triangulator(rec,R,C,d,im,out)
            R1=np.array([cloud.image(i+1).cam_from_world().rotation.matrix().T for i in range(len(C))])
            C1=np.array([cloud.image(i+1).projection_center() for i in range(len(C))])
            assert np.max(abs(R1-R))<1e-8 and np.max(abs(C1-C))<1e-8
            Q,s,b=align(R1,C1,refR,refC)
            pts=np.array([x.xyz for x in cloud.points3D.values()]).reshape(-1,3)@Q.T*s+b
            rgb=np.array([x.color for x in cloud.points3D.values()],dtype=np.uint8).reshape(-1,3)
            ply(p/'aligned.ply',pts,rgb)
            np.savez(p/'view.npz',X=pts,rgb=rgb,C=C1@Q.T*s+b,R=Q@R1)
            row=dict(scene=scene,attack=tag,arm=method,ra_ms=ra_ms,tri_ms=tri_ms,
                     pruned=int((~keep).sum()),caught=int((bad&~keep).sum()),cert=rstate.get('certificate') if method=='hybrid' else None,
                     angular_p95=float(np.percentile(angle(Q@R1@refR.transpose(0,2,1)),95)),
                     center_rmse_percent=float(100*np.sqrt(np.mean(np.sum((C1@Q.T*s+b-refC)**2,axis=1)))/span),
                     points=len(pts),reprojection=float(cloud.compute_mean_reprojection_error()))
            rows.append(row)
            print('ROW',json.dumps(row),flush=True)
    Path(f'results/colmap-{scene}.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    run(sys.argv[1])
