"""Replay epipolar constraints against the original image correspondences."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from backend import angle
from frontend import normalized

def audit(data,Z,t):
    e=data['edges']
    offset=np.r_[0,np.cumsum(data['sizes'])]
    i,j,a,b=data['links'].T
    xy0=data['xy'][offset[i]+a];xy1=data['xy'][offset[j]+b]
    H=data['K']
    left=np.c_[(xy0-H[i,:2,2])/H[i][:,[0,1],[0,1]],np.ones(len(i))]
    right=np.c_[(xy1-H[j,:2,2])/H[j][:,[0,1],[0,1]],np.ones(len(j))]
    # Pixel correspondences are those verified by the original camera pair.
    # They are immutable in measurement-corruption experiments.
    q=np.empty(len(e))
    f=np.empty(len(e))
    n=np.empty(len(e),int)
    for k,(u,v) in enumerate(e):
        used=(i==u)&(j==v)
        a0=left[used];b0=right[used]
        trans=t[k]/max(1e-15,np.linalg.norm(t[k]))
        f0=np.cross(trans,a0@Z[k])
        f1=np.cross(b0,trans)@Z[k].T
        z=np.sum(b0*f0,axis=1)
        sep=np.abs(z)/np.sqrt(np.sum(f0[:,:2]**2+f1[:,:2]**2,axis=1)+1e-25)
        focal=(H[u,0,0]+H[v,0,0])*.5
        d=sep*focal
        q[k]=np.median(d)
        f[k]=np.mean(d<=2.5)
        n[k]=len(d)
    return (q<=1.75)&(f>=.65)&(n>=38),q,f
