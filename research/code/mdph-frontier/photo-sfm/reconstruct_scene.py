"""Common downstream camera positioning and triangulation for all rotation arms."""
import numpy as np
import cv2 as cv
from scipy.spatial.transform import Rotation
from scipy import sparse
from scipy.spatial import cKDTree
from PIL import Image
from pathlib import Path
import base64
import io
from backend import angle,matT

def positions(edges,t,R,info):
    n=len(R)
    directions=-np.einsum('eij,ej->ei',R[edges[:,1]],t)
    m=len(edges)
    B=np.zeros((m,n))
    B[np.arange(m),edges[:,0]]=-1
    B[np.arange(m),edges[:,1]]=1
    # A fixed scale constraint for every arm, selected using primary match support.
    quality=np.minimum(500,info[:,0])*np.minimum(info[:,1],35)
    k=np.argmax(quality)
    d=directions[k]
    scale=np.kron(B[k,1:],d)
    b=np.kron(B[:,1:],np.eye(3)).reshape(m,3,3*(n-1))
    proj=np.eye(3)-directions[:,:,None]*directions[:,None,:]
    P=proj@b
    w=np.clip(np.sqrt(info[:,0]/150),.5,2)
    for _ in range(5):
        A=(np.sqrt(w)[:,None,None]*P).reshape(3*m,-1)
        # KKT solve with camera 0 at origin and one scalar scale.
        q=np.block([[A.T@A+1e-10*np.eye(A.shape[1]),scale[:,None]],[scale[None,:],np.zeros((1,1))]])
        v=np.linalg.solve(q,np.r_[np.zeros(A.shape[1]),1.])[:-1]
        C=np.vstack((np.zeros(3),v.reshape(n-1,3)))
        err=np.linalg.norm((P@v[...,None])[...,0],axis=1)
        w=np.clip(np.sqrt(info[:,0]/150),.5,2)/np.maximum(.025,err)
    return C,float(np.mean(np.sum((B@C)*directions,axis=1)<0))

def make_tracks(data,min_views=3,max_tracks=30000):
    offsets=np.r_[0,np.cumsum(data['sizes'])]
    N=offsets[-1]
    parent=np.arange(N)
    visibility=np.repeat(1 << np.arange(len(data['sizes'])),data['sizes'])
    def root(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]]
            a=parent[a]
        return a
    for i,j,a,b in data['links']:
        p,q=root(offsets[i]+a),root(offsets[j]+b)
        if p!=q and not (visibility[p]&visibility[q]):
            parent[q]=p
            visibility[p]|=visibility[q]
    groups={}
    for node in range(N):
        r=root(node)
        if int(visibility[r]).bit_count()>=min_views:
            groups.setdefault(r,[]).append(node)
    groups=list(groups.values())
    rng=np.random.default_rng(6502)
    if len(groups)>max_tracks:
        groups=[groups[i] for i in np.sort(rng.choice(len(groups),max_tracks,replace=False))]
    tracks=np.repeat(np.arange(len(groups)),list(map(len,groups)))
    idx=np.concatenate(groups)
    views=np.searchsorted(offsets,idx,side='right')-1
    return tracks,views,data['xy'][idx]

def triangulate(data,R,C,tracks):
    tid,vid,xy=tracks
    n=tid[-1]+1
    K=data['K'][vid]
    rays=np.c_[((xy-K[:,:2,2])/K[:,[0,1],[0,1]]),np.ones(len(xy))]
    u=np.einsum('eij,ej->ei',R[vid],rays)
    u/=np.linalg.norm(u,axis=1,keepdims=True)
    proj=np.eye(3)-u[:,:,None]*u[:,None,:]
    A=np.zeros((n,3,3)); b=np.zeros((n,3))
    np.add.at(A,tid,proj)
    np.add.at(b,tid,np.einsum('eij,ej->ei',proj,C[vid]))
    X=np.linalg.solve(A+1e-9*np.eye(3),b[...,None])[...,0]
    cam=np.einsum('eji,ej->ei',R[vid],X[tid]-C[vid])
    pixel=(K@cam[...,None])[...,0]
    err=np.linalg.norm(pixel[:,:2]/np.maximum(pixel[:,2:3],1e-8)-xy,axis=1)
    num=np.bincount(tid)
    rms=np.sqrt(np.bincount(tid,err**2)/num)
    positive=np.bincount(tid,(cam[:,2]>0).astype(float))==num
    plausible=positive & (rms<=8.)
    color_i=np.r_[0,np.cumsum(num)[:-1]]
    images=data['images']
    coords=np.clip(np.rint(xy[color_i]).astype(int),0,[images.shape[2]-1,images.shape[1]-1])
    colors=images[vid[color_i],coords[:,1],coords[:,0],::-1]
    return X,colors,plausible,rms

def align(R,C,refR,refC):
    from rotation import polar
    Q=polar((refR@matT(R)).sum(axis=0))
    # One common orientation gauge, then scale and translation only.
    A=C@Q.T
    A0=A-A.mean(0)
    B0=refC-refC.mean(0)
    scale=max(1e-10,float(np.sum(A0*B0)/max(1e-15,np.sum(A0*A0))))
    shift=refC.mean(0)-scale*A.mean(0)
    return Q,scale,shift

def dense_stereo(data,R,C,pairs,max_points=160000):
    """Independent common fixed-pose SGBM; image colors and rays determine 3D."""
    im=data['images']
    h,w=im[0].shape[:2]
    points=[];colors=[]
    for i,j in pairs:
        k1,k2=data['K'][[i,j]]
        q=R[j].T@R[i]
        t=R[j].T@(C[i]-C[j])
        a,b,p1,p2,disp_to_3d,_,_=cv.stereoRectify(k1,np.zeros(5),k2,np.zeros(5),(w,h),q,t.reshape(3,1),alpha=0)
        if abs(p2[1,3])>1e-9:
            # The fixed demo includes horizontal rectified pairs.
            continue
        rect=[]
        for image,k,T,P in ((im[i],k1,a,p1),(im[j],k2,b,p2)):
            m1,m2=cv.initUndistortRectifyMap(k,np.zeros(5),T,P[:,:3],(w,h),cv.CV_32FC1)
            rect.append(cv.remap(image,m1,m2,cv.INTER_LINEAR))
        g1,g2=[cv.cvtColor(x,cv.COLOR_BGR2GRAY) for x in rect]
        n=256
        lo=-n if p2[0,3]>0 else 0
        def estimate(a0,b0,start):
            s=cv.StereoSGBM_create(minDisparity=start,numDisparities=n,blockSize=5,P1=200,P2=800,
                                  disp12MaxDiff=1,uniquenessRatio=11,speckleWindowSize=80,
                                  speckleRange=2,mode=cv.STEREO_SGBM_MODE_SGBM_3WAY)
            return s.compute(a0,b0).astype('float32')/16
        d=estimate(g1,g2,lo)
        rightlo=-lo-n
        dR=estimate(g2,g1,rightlo)
        xyz=cv.reprojectImageTo3D(d,disp_to_3d)
        y,x=np.indices((h,w))
        jx=np.clip(np.rint(x-d).astype(int),0,w-1)
        valid=(d>lo+.1)&(dR[y,jx]>rightlo+.1)&(np.abs(d+dR[y,jx])<=1)&(x-d>=0)&(x-d<w)
        valid &= np.isfinite(xyz).all(2)&(xyz[:,:,2]>0)&(g1>4)
        valid &= (x%3==0)&(y%3==0)
        v=xyz[valid] @ a @ R[i].T+C[i]
        points.append(v);colors.append(rect[0][valid][:,::-1])
    if not points:
        return np.empty((0,3)),np.empty((0,3),dtype=np.uint8)
    X,c=np.concatenate(points),np.concatenate(colors)
    if len(X)>max_points:
        k=np.linspace(0,len(X)-1,max_points,dtype=int)
        X,c=X[k],c[k]
    return X,c

def shape_metric(X,ref,scale):
    if not len(X) or not len(ref):
        return None
    return float(np.median(cKDTree(ref).query(X)[0])/scale)

def encode(a):
    return base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()

def thumbnails(images):
    out=[]
    for im in images:
        item=Image.fromarray(im[:,:,::-1])
        item.thumbnail((208,145))
        buf=io.BytesIO();item.save(buf,'JPEG',quality=78)
        out.append('data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode())
    return out

def ply(path,X,color):
    keep=np.isfinite(X).all(1)
    cloud=np.empty(np.count_nonzero(keep),dtype=[('x','<f4'),('y','<f4'),('z','<f4'),
                                                ('r','u1'),('g','u1'),('b','u1')])
    for k,name in enumerate('xyz'):
        cloud[name]=X[keep,k]
    for k,name in enumerate('rgb'):
        cloud[name]=color[keep,k]
    with Path(path).open('wb') as f:
        f.write(('ply\nformat binary_little_endian 1.0\nelement vertex %d\n'
                 'property float x\nproperty float y\nproperty float z\nproperty uchar red\n'
                 'property uchar green\nproperty uchar blue\nend_header\n'%len(cloud)).encode())
        f.write(cloud.tobytes())
