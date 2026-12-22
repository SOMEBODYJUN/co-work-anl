"""Stress the whole stored two-view record, including inlier feature IDs."""
import numpy as np
from scipy.spatial import cKDTree
from frontend import normalized,estimate
from experiment import corruption

def mismatched_records(data,rate,seed):
    z,W,t,chosen=corruption(data,'alias',rate,seed)
    rng=np.random.default_rng(seed)
    e=data['edges']
    n=len(data['K'])
    offset=np.r_[0,np.cumsum(data['sizes'])]
    source=data['links']
    xy=[data['xy'][offset[k]:offset[k+1]] for k in range(n)]
    trees=[cKDTree(p) for p in xy]
    buckets=[source[(source[:,0]==i)&(source[:,1]==j)].copy() for i,j in e]
    actual=np.zeros(len(e),bool)
    for index in np.flatnonzero(chosen):
        i,j=e[index]
        alternate=np.flatnonzero((e[:,0]==i)&(e[:,1]!=j))
        rng.shuffle(alternate)
        for k in alternate:
            a=buckets[k]
            if not len(a):
                continue
            # Reassociate this decoy view's verified locations to nearby
            # real keypoints in the claimed target photo.
            p=e[k,1]
            error,key=trees[j].query(xy[p][a[:,3]])
            order=np.argsort(error)
            _,ind=np.unique(key[order],return_index=True)
            selected=order[ind]
            selected=selected[error[selected]<=3.]
            if len(selected)<50:
                continue
            b=a[selected].copy();b[:,1]=j;b[:,3]=key[selected]
            K=data['K']
            p_result=estimate(normalized(xy[i][b[:,2]],K[i]),
                              normalized(xy[j][b[:,3]],K[j]),
                              (K[i,0,0]+K[j,0,0])*.5)
            if p_result and p_result[2].sum()>=38:
                z[index]=p_result[0];t[index]=p_result[1]
                buckets[index]=b[p_result[2]];actual[index]=True
                break
        if not actual[index]:z[index]=data['Z'][index];t[index]=data['t'][index]
    revised=dict(data,links=np.concatenate(buckets))
    return revised,z,W,t,actual
