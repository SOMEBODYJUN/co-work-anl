"""Spanning tree start and a scalar (n not 3n) sufficient slack test."""
from rotation import *
from scipy.sparse.csgraph import breadth_first_order
import resource
import subprocess
import json
from panel import SCENES

def tree(edges, z, lap):
    n=lap.shape[0]
    parent=breadth_first_order(lap,0,directed=False,return_predecessors=True)[1]
    assert min(parent[1:])>=0
    parent[0]=0
    R=np.repeat(np.eye(3)[None],n,0)
    for e,(i,j) in enumerate([edges.T, edges[:,::-1].T]):
        keep=parent[j]==i
        R[j[keep]]=(z if e==0 else z.transpose(0,2,1))[keep]
    while parent.max():
        R=R[parent] @ R
        parent=parent[parent]
    return polar(R)

def scalar(R,edges,z,inc,fac,delta=.25):
    q,_=evaluate(R,edges,z)
    H=skew(q)[:,[2,0,1],[1,2,0]]
    potential=np.vstack((np.zeros(3),fac.solve((inc.T@H)[1:])))
    c=inc@potential
    k=H-c
    div=np.max(abs(inc.T@k))
    margin=(np.trace(q,axis1=1,axis2=2)-1.)/2-delta
    if min(margin)<=0 or div>1e-8:
        return None,div,None
    # 2|v^T K w| <= margin/2 ||v-w||^2 + 2/margin ||K||^2 ||v||^2
    # Average the two orientations. Inertia with at most one negative pivot
    # permits a translation of v to the positive subspace, simultaneously
    # for each coordinate. Strict shift protects borderline cases.
    load=abs(inc).T @ (np.sum(k*k,axis=1)/margin)
    S=inc.T @ sparse.diags(.5*margin) @ inc-sparse.diags(load+1e-10)
    lu=splu(S.tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0,
            options={'SymmetricMode':True,'Equil':False})
    piv=lu.U.diagonal()
    neg=int((piv<0).sum())
    passed=np.array_equal(lu.perm_r,lu.perm_c) and min(abs(piv))>1e-12 and neg==1
    return float((c*c).sum()/delta) if passed else None,div,neg

def run(scene,rep):
    edges,z=graph('maks-'+scene)
    t=clock()
    inc,lap,fac=solve_graph(edges)
    R0=tree(edges,z,lap)
    init=clock()-t
    t=clock()
    R,h,reject=solve(R0,edges,z,inc,fac,'unit')
    kernel=clock()-t
    t=clock()
    gap,div,neg=scalar(R,edges,z,inc,fac)
    check=clock()-t
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    q,loss=evaluate(R,edges,z)
    grad=np.max(abs(field(q,inc,fac)[0]))
    return [scene,'tree',rep,int(len(R)),int(len(edges)),init*1e3,kernel*1e3,check*1e3,(init+kernel+check)*1e3,
            len(h),loss,grad,gap,div,neg,rss,'done']

if __name__=='__main__':
    if len(sys.argv)>2:
        print(json.dumps(run(sys.argv[1],int(sys.argv[2]))))
    else:
        out=csv.writer(sys.stdout,lineterminator='\n')
        out.writerow('data method rep n m init_ms kernel_ms check_ms total_ms steps loss grad_inf gap divergence negative rss_MiB status'.split())
        for rep in range(int(sys.argv[1])):
            for scene in SCENES:
                try:
                    r=subprocess.run([sys.executable,__file__,scene,str(rep)],capture_output=True,text=True,timeout=25,check=True)
                    out.writerow(json.loads(r.stdout))
                except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as exc:
                    if isinstance(exc,subprocess.CalledProcessError):
                        print(scene,exc.stderr[-400:],file=sys.stderr)
                    out.writerow([scene,'tree',rep]+[None]*13+[type(exc).__name__])
                sys.stdout.flush()
