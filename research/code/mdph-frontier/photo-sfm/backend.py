"""Rotation averaging with edge witnessing and an a posteriori optimality check."""
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation
from rotation import (solve_graph,initial_point,evaluate,certificate,solve,field,shonan)

def angle(R):
    return np.rad2deg(Rotation.from_matrix(R).magnitude())

def matT(x):
    return x.swapaxes(-1,-2)

def topology(edges,n,keep):
    e=edges[keep]
    adjacency=csr_matrix((np.ones(len(e)), (e[:,0],e[:,1])), shape=(n,n))
    cc,_=connected_components(adjacency,directed=False)
    active=np.bincount(e.ravel(),minlength=n)
    return cc,active

def chordal(edges,z):
    inc,lap,fac=solve_graph(edges)
    return initial_point(edges,z,lap.diagonal())

def inner(edges,z):
    inc,lap,fac=solve_graph(edges)
    init=initial_point(edges,z,lap.diagonal())
    R,h,rejects=solve(init,edges,z,inc,fac,'unit',budget=160,tol=1e-7)
    grad=float(np.max(abs(field(evaluate(R,edges,z)[0],inc,fac)[0])))
    return R, len(h), grad

def weighted_init(edges,Z,weights,n):
    from rotation import connection, polar
    degree=np.bincount(edges.ravel(),weights=np.repeat(weights,2),minlength=n)
    A=connection(Z*weights[:,None,None],edges,degree[:,None,None]*np.eye(3))
    fac=splu(A[3:,3:],permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0)
    H=np.vstack((np.eye(3),fac.solve(-A[3:,:3].toarray())))
    return polar(matT(H.reshape(-1,3,3)))

def cycles(edges,Z,n):
    lookup={(a,b):(j,Z[j]) for j,(a,b) in enumerate(edges)}
    lookup.update({(b,a):(j,Z[j].T) for j,(a,b) in enumerate(edges)})
    samples=[]
    for j,(a,b) in enumerate(edges):
        ij=[]
        for k in range(n):
            if (a,k) in lookup and (k,b) in lookup:
                p,Y=lookup[a,k]; q,X=lookup[k,b]
                ij.append((p,q,float(angle(Y@X@Z[j].T))))
        samples.append(np.array(ij).reshape(-1,3))
    score=np.array([np.median(s[:,2]) if len(s) else 30. for s in samples])
    for beta in (.02,.04,.08,.16,.32):
        new=score.copy()
        for j,s in enumerate(samples):
            if not len(s):
                continue
            u=-beta*(score[s[:,0].astype(int)]+score[s[:,1].astype(int)])
            w=np.exp(u-u.max())
            new[j]=np.dot(w,s[:,2])/w.sum()
        score=new
    return score,np.array([len(a) for a in samples])

def robust(edges,Z,n,cycle_scores=None,method='gnc'):
    weights=np.ones(len(Z))
    if cycle_scores is not None:
        weights=.003+.997/(1+(cycle_scores/6)**2)
    R=weighted_init(edges,Z,weights,n)
    B,_,_=solve_graph(edges)
    for scale in (65,30,15,7,3,1.5,1.5):
        for _ in range(4):
            Q=evaluate(R,edges,Z)[0]
            axial=Rotation.from_matrix(Q).as_rotvec()
            r=np.rad2deg(np.linalg.norm(axial,axis=1))
            # Geman-McClure continuation, damped weighted log-map step.
            w=np.maximum(1e-6,1/(1+(r/scale)**2)**2)
            if method=='irls':
                w=1/np.maximum(1., r)
            grad=B.T@(w[:,None]*axial)
            L=B.T@diags(w)@B
            d=splu(L[1:,1:].tocsc(),permc_spec='MMD_AT_PLUS_A').solve(grad[1:])
            delta=np.vstack((np.zeros((1,3)),d))
            size=np.max(np.linalg.norm(delta,axis=1))
            R=Rotation.from_rotvec(-delta*min(1.,.5/max(1e-12,size))).as_matrix()@R
    residual=angle(evaluate(R,edges,Z)[0])
    # Keep at most a fixed 2.5-degree error. An unsupported cut is a review.
    return R, residual<=2.5

def select(data,Z,W,method,t=None):
    e=data['edges']; n=len(data['K'])
    trusted=np.isfinite(W).all(axis=(1,2))&(data['info'][:,2]>=30)&(data['info'][:,3]>.8)
    disagreement=np.full(len(e),np.nan)
    disagreement[trusted]=angle(Z[trusted]@matT(W[trusted]))
    cycle,support=cycles(e,Z,n) if method in ('cycle','hybrid') else (None,None)
    if method in ('raw','shonan','plain'):
        return np.ones(len(e),bool),trusted,disagreement
    if method in ('gnc','cycle','irls'):
        _,mask=robust(e,Z,n,cycle,'irls' if method=='irls' else 'gnc')
        return mask,trusted,disagreement
    if method in ('witness','hybrid','replay'):
        mask=trusted&(disagreement<=2.)
        if method=='replay':
            from pixel_audit import audit
            ok, _, _=audit(data,Z,t)
            mask &= ok
        if method in ('hybrid','replay') and topology(e,n,mask)[0]==1:
            # Recheck geometry with a robust fit. Never reinsert unsupported edges.
            _,keep=robust(e[mask],Z[mask],n,None)
            updated=mask.copy(); updated[mask]=keep
            if topology(e,n,updated)[0]==1:
                mask=updated
        return mask,trusted,disagreement
    raise ValueError(method)

def rotation_stage(data,Z,W,method,t=None):
    from time import perf_counter
    start=perf_counter()
    e=data['edges'];n=len(data['K'])
    mask,trusted,disagreement=select(data,Z,W,method,t=t)
    after_screen=perf_counter()
    cc,degree=topology(e,n,mask)
    result={'kept':int(mask.sum()),'connected':cc==1,'min_degree':int(degree.min()),
            'screen_ms':1e3*(after_screen-start),'status':'disconnected','support':int(trusted.sum())}
    if cc!=1:
        return None, mask, result
    g=e[mask];z=Z[mask]
    if method=='raw':
        R=chordal(g,z)
        steps=0
    elif method=='shonan':
        init=chordal(g,z)
        try:
            R,_,_,lam=shonan(g,z,init,True,True)
            result['shonan_mode']='native_full'
        except RuntimeError:
            R,_,_,lam=shonan(g,z,init,False,True)
            result['shonan_mode']='local_fallback'
        result['shonan_lambda']=float(lam)
        steps=None
    else:
        R,steps,_=inner(g,z)
    mid=perf_counter()
    inc,lap,fac=solve_graph(g)
    gap,rerr,pivot=certificate(R,g,z,inc,lap,fac)
    objective=float(evaluate(R,g,z)[1])
    # Graph-conditioned absolute tolerance in the summed chordal objective.
    valid=gap is not None and gap<=1e-6
    heldout=angle(evaluate(R,e[trusted],W[trusted])[0]) if np.any(trusted) else []
    independent=method in ('witness','hybrid','replay')
    # Every accepted edge has a matching witness. Each camera needs two
    # retained edges. This does not establish independent physical truth.
    without_one=False
    if independent and degree.min()>=2:
        without_one=all(topology(g,n,np.arange(len(g))!=k)[0]==1 for k in range(len(g)))
    result.update(status='accepted' if valid and independent and without_one else
                         'optimality_only' if valid else 'review',
               certificate=bool(valid), image_gate=bool(independent and without_one),
               bridge_free=bool(without_one),steps=steps,objective=objective,gap=gap,
               row_error=rerr,min_pivot=float(pivot),fit_ms=1e3*(mid-after_screen),
               cert_ms=1e3*(perf_counter()-mid),
               heldout_p95_deg=float(np.percentile(heldout,95)) if len(heldout) else None)
    return R,mask,result
