"""Offline geometric audit. X and R share the world frame unless pinned is explicitly requested."""
from duel import *
from scipy.sparse.csgraph import shortest_path

def metric(X,R,r):
    n=len(R)
    H=(X @ R.transpose(0,2,1)).sum(axis=0)
    O=polar(H)
    s=np.linalg.svd(H,compute_uv=False)
    slope=s[1]+np.sign(np.linalg.det(H))*s[2]
    d0=np.linalg.norm(X-O@R)
    shift=np.sqrt(n)*np.linalg.norm(O-np.eye(3))
    if r is None or slope<=0:
        return [d0,shift,None,None,None,None]
    slack=r+np.sqrt(8*n*r*(d0+r)/slope)
    lower=max(0.,shift-slack,np.linalg.norm(H-H.T)/(2*np.sqrt(n)))
    return [d0,shift,slack,max(0.,lower**2-r**2),int(d0>2*r),int(lower>d0+r)]

def run(scene,w):
    edges,z=graph('maks-'+scene)
    inc,lap,fac=solve_graph(edges)
    x=tree(edges,z,lap)
    path=shortest_path(abs(lap),directed=False,indices=0,unweighted=True)
    assert np.isfinite(path).all()
    for tol in [1e-6,1e-11]:
        R,h,_=solve(x,edges,z,inc,fac,'unit',tol=tol)
        gap,_,_=scalar(R,edges,z,inc,fac)
        if gap is None:
            gap,_=full(R,edges,z,inc,lap,fac)
        r=None if gap is None else np.sqrt(8*gap/.25*path.sum())
        for name,B in [('centered',R),('pinned',R[0].T @ R)]:
            w.writerow([scene,tol,len(h),name,gap,r,*metric(x,B,r)])
        sys.stdout.flush()

if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('data tol steps frame gap vertex_radius aligned_displacement gauge_shift uncertainty surplus_lower strict_drop fixed_fails'.split())
    for scene in SCENES:
        run(scene,w)
