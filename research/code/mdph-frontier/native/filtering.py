"""Exploratory rescue. No access to the clean graph or corrupt indices while fitting."""
import csv,sys
import numpy as np
from scipy.spatial.transform import Rotation
from rotation import graph, evaluate, polar
from reconstruct import reconstruct
from time import perf_counter as clk

def fit(e,z):
    t=clk()
    _,R,report=reconstruct(e,z,mkl=True)
    raw=R.copy(),report.copy(),clk()-t
    # One fixed residual cutoff in test, not a claim of a universal threshold.
    q=evaluate(R,e,z)[0]
    angles=Rotation.from_matrix(q).magnitude()
    keep=angles<=.15
    if np.all(keep):
        return raw,raw,keep
    if not np.any(keep) or len(np.unique(e[keep]))!=len(R):
        return raw,(None,{'status':'disconnected'},clk()-t),keep
    try:
        _,R,report=reconstruct(e[keep],z[keep],mkl=True)
    except ValueError as exc:
        if 'connected' not in str(exc):raise
        return raw,(None,{'status':'disconnected'},clk()-t),keep
    return raw,(R,report,clk()-t),keep

def score(x,ref,e,clean):
    if x is None:return [None]*3
    q=evaluate(x,e,clean)[0]
    consistency=Rotation.from_matrix(q).magnitude()
    rel=x@ref.transpose(0,2,1)
    y=rel@polar(rel.mean(axis=0)).T
    err=Rotation.from_matrix(y).magnitude()
    return [np.rad2deg(np.sqrt(np.mean(consistency**2))),np.rad2deg(np.median(err)),np.rad2deg(np.percentile(err,95))]

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('dataset seed rate arm status solve_ms edges removed true_removed gap edge_rmse_deg vertex_median_deg vertex_p95_deg'.split())
    for name in ['drone','burghers','lounge']:
        e,clean=graph('maks-'+name)
        ref=reconstruct(e,clean,mkl=True)[1]
        for seed in (104729,104759,104761,104773,104779):
            rng=np.random.default_rng(seed)
            idx=rng.permutation(len(e))
            bad=Rotation.random(len(e),random_state=rng).as_matrix()
            for rate in [0,.001,.01,.1]:
                if rate==0 and seed!=104729:continue
                z=clean.copy()
                mask=idx[:int(rate*len(e))]
                z[mask]=bad[mask]
                raw,revised,keep=fit(e,z)
                for label,(R,report,dt) in [('raw',raw),('screened',revised)]:
                    out.writerow([name,seed,rate,label,report['status'],1e3*dt,len(e),
                        int((~keep).sum()) if label=='screened' else 0,
                        int((~keep[mask]).sum()) if label=='screened' else 0,
                        report.get('gap_bound'),*score(R,ref,e,clean)])
                sys.stdout.flush()
