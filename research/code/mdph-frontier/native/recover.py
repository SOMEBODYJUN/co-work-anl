"""Fixed-screen + connectivity repair and a robust reweighting ablation on new seeds."""
from filtering import score
from rotation import *
from reconstruct import reconstruct
from scipy.sparse.csgraph import minimum_spanning_tree

def screen(e,z,R,inc,irls):
    if irls:
        for level in [.15,.075,.03,.015,.01,.01,.01,.01]:
            q=evaluate(R,e,z)[0]
            angles=Rotation.from_matrix(q).as_rotvec()
            w=1/np.sqrt(np.sum(angles*angles,axis=1)+level*level)
            L=inc.T@sparse.diags(w)@inc
            grad=inc.T@(w[:,None]*angles)
            factor=splu(L[1:,1:].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0)
            update=np.vstack([np.zeros(3),factor.solve(grad[1:])])
            R=Rotation.from_rotvec(-update).as_matrix()@R
    err=Rotation.from_matrix(evaluate(R,e,z)[0]).magnitude()
    keep=err<=.15
    # Use the lowest residual for each unordered pair including parallel measurements.
    pairs={}
    for k in np.argsort(err)[::-1]:
        i,j=e[k]
        pairs[(min(i,j),max(i,j))]=k
    selected=np.array(list(pairs.values()))
    G=sparse.csr_matrix((err[selected]+1e-9,(e[selected].min(1),e[selected].max(1))),shape=(len(R),len(R)))
    T=minimum_spanning_tree(G).tocoo()
    for i,j in zip(T.row,T.col):keep[pairs[min(i,j),max(i,j)]]=True
    return keep

w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow('data seed rate method status ms edges retained n_bad rejected_bad gap edge_rmse_deg vertex_median_deg vertex_p95_deg'.split())
for tag in ['drone','burghers','lounge']:
    e,clean=graph('maks-'+tag)
    ref=reconstruct(e,clean,mkl=True)[1]
    for seed in (537,571,599,607,641):
        rng=np.random.default_rng(seed)
        idx=rng.permutation(len(e))
        bad=Rotation.random(len(e),random_state=rng).as_matrix()
        for rate in [0,.001,.01,.1]:
            if rate==0 and seed!=537:continue
            z=clean.copy()
            mask=idx[:int(rate*len(e))]
            z[mask]=bad[mask]
            t=clock()
            _,base,raw=reconstruct(e,z,mkl=True)
            initial=clock()-t
            for name in ['raw','MST','IRLS+MST']:
                t=clock()
                if name=='raw':
                    R=base;report=raw;keep=np.ones(len(e),dtype=bool)
                else:
                    inc,_,_=solve_graph(e)
                    keep=screen(e,z,base,inc,name.startswith('IRLS'))
                    _,R,report=reconstruct(e[keep],z[keep],mkl=True)
                duration=initial+clock()-t
                w.writerow([tag,seed,rate,name,report['status'],1000*duration,len(e),int(keep.sum()),
                            len(mask),int((~keep[mask]).sum()),report['gap_bound'],*score(R,ref,e,clean)])
                sys.stdout.flush()
