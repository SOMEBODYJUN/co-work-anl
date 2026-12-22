"""Deterministic edge corruption at fixed budgets. No filtering, raw least squares."""
from rotation import *
from reconstruct import reconstruct
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow('graph seed corruption n m steps objective grad_inf gate gap test ms'.split())
for name in ['drone','burghers','lounge']:
    e,z=graph('maks-'+name)
    for seed in (852,619,1701):
        rng=np.random.default_rng(seed)
        idx=rng.permutation(len(e))
        bad=Rotation.random(len(e),random_state=rng).as_matrix()
        for size in [0,.001,.01,.1]:
            if size==0 and seed!=852:continue
            Q=z.copy()
            corrupt=idx[:int(size*len(idx))]
            Q[corrupt]=bad[corrupt]
            _,_,r=reconstruct(e,Q,mkl=True)
            w.writerow([name,seed,size,r['nodes'],len(e),r['steps'],r['loss'],r['grad_inf'],r['status'],r['gap_bound'],r['test'],r['total_ms']])
            sys.stdout.flush()
