"""Run the unweighted rotation stage on external data."""
from fast import tree, solve_graph, solve, scalar, certificate, field, evaluate
import json
import argparse
from pathlib import Path
from time import perf_counter
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial.transform import Rotation
import numpy as np

def reconstruct(edges, rotations, *, mkl=False, reuse=False):
    t=perf_counter()
    e=np.asarray(edges)
    z=np.asarray(rotations,float)
    if not (e.ndim==2 and e.shape[1]==2 and len(e)>0 and np.issubdtype(e.dtype,np.integer)):
        raise ValueError('nonempty integer pairs required')
    ids,idx=np.unique(e.ravel(),return_inverse=True)
    e=idx.reshape(-1,2)
    adj=csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(ids),len(ids)))
    if np.any(e[:,0]==e[:,1]) or connected_components(adj,directed=False,return_labels=False)!=1:
        raise ValueError('one connected component with no self loop required')
    if (z.shape!=(len(e),3,3) or not np.all(np.isfinite(z)) or
        np.max(abs(np.linalg.det(z)-1))>1e-9 or np.max(abs(z@z.transpose(0,2,1)-np.eye(3)))>1e-9):
        raise ValueError('invalid rotation')
    if reuse:
        from reusable import solve_sparse
        inc,lap,fac=solve_sparse(e)
    else:inc,lap,fac=solve_graph(e)
    X=tree(e,z,lap)
    R,h,rejects=solve(X,e,z,inc,fac,'unit')
    stage='scalar'
    try: gap=scalar(R,e,z,inc,fac)[0]
    except RuntimeError: gap=None
    if gap is None:
        stage='block'
        if mkl:
            from duel import full
            gap,status=full(R,e,z,inc,lap,fac)
            stage='pardiso:'+str(status)
        else:
            try: gap=certificate(R,e,z,inc,lap,fac)[0]
            except RuntimeError: gap=None
    Q,loss=evaluate(R,e,z)
    grad=float(np.max(abs(field(Q,inc,fac)[0])))
    if gap is not None and not np.isfinite(gap):gap=None
    radius=None if gap is None else float(np.sqrt(32*gap))
    d=float(np.linalg.norm(inc@(X@R.transpose(0,2,1)).reshape(-1,9)))
    passed=gap is not None and gap<=1e-6 and grad<=1e-6
    return ids,R[0].T@R,dict(status='numerical_pass' if passed else 'review',nodes=len(ids),
        edges=len(e),loss=float(loss),grad_inf=grad,steps=len(h),backtracks=rejects,
        test=stage,gap_bound=gap,edge_radius=radius,edge_displacement=d,
        strict_drop=bool(radius is not None and d>2*radius),total_ms=1000*(perf_counter()-t))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('g2o',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--rotation-only-unweighted',action='store_true',required=True)
    p.add_argument('--mkl',action='store_true')
    a=p.parse_args()
    edges=[];q=[]
    with a.g2o.open() as f:
        for line in f:
            s=line.split()
            if not s or s[0].startswith(('#','VERTEX_')) or s[0]=='FIX':continue
            if s[0]!='EDGE_SE3:QUAT' or len(s)<10:raise ValueError('expected EDGE_SE3:QUAT')
            edges.append([int(s[1]),int(s[2])]);q.append([float(v) for v in s[6:10]])
    ids,R,report=reconstruct(edges,Rotation.from_quat(q).as_matrix(),mkl=a.mkl,reuse=a.mkl)
    res=json.dumps(report,allow_nan=False,indent=2)
    with a.output.open('xb') as stream:np.savez(stream,ids=ids,R=R,report=res)
    print(res)
    if report['status']!='numerical_pass':raise SystemExit(2)
