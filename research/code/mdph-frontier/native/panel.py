"""Isolated held-out rotation-only panel. Linux ru_maxrss includes imports and data."""
from rotation import *
import resource
import subprocess
import json

SCENES=['burghers','car','cubicle_SO3','drone','grid3D_SO3','lounge','rim_SO3',
        'smallGrid3D_SO3','stonewall','torus3D_SO3']
HEADER='data method rep n m init_ms setup_ms kernel_ms check_ms total_ms steps loss grad_inf native_lambda gap row_error min_pivot shifted_ok shifted_ms rss_MiB status'.split()

def shifted(R,e,z,acc=1e-6):
    # Standard uncorrected SDP slack plus a uniform diagonal loading.
    q,_=evaluate(R,e,z)
    sym=q-skew(q)
    diag=np.zeros_like(R)
    np.add.at(diag,e[:,0],sym)
    np.add.at(diag,e[:,1],sym)
    L=connection(q,e,diag)
    test=L+sparse.eye(3*len(R),format='csc')*(2*acc/(3*len(R)))
    lu=splu(test,permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0,
            options={'SymmetricMode':True,'Equil':False})
    return int(np.array_equal(lu.perm_r,lu.perm_c) and np.min(lu.U.diagonal())>0)

def run(label,mode,rep):
    edges,z=graph('maks-'+label)
    n=int(edges.max()+1)
    assert len(np.unique(edges))==n
    degree=np.bincount(edges.ravel())
    t=clock()
    R0=initial_point(edges,z,degree)
    init=clock()-t
    eig=steps=None
    if mode=='unit':
        t=clock()
        inc,lap,fac=solve_graph(edges)
        setup=clock()-t
        t=clock()
        R,h,_=solve(R0,edges,z,inc,fac,'unit')
        duration=clock()-t
        steps=len(h)
    else:
        R,setup,duration,eig=shonan(edges,z,R0,True,mode=='chol')
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    if mode!='unit':
        inc,lap,fac=solve_graph(edges)
    t=clock()
    gap,error,pivot=certificate(R,edges,z,inc,lap,fac)
    check=clock()-t
    if mode=='unit':
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    t=clock()
    ok=shifted(R,edges,z)
    shift=clock()-t
    q,loss=evaluate(R,edges,z)
    grad=np.max(abs(field(q,inc,fac)[0]))
    return [label,mode,rep,n,len(edges),init*1e3,setup*1e3,duration*1e3,check*1e3,
            (init+setup+duration+(check if mode=='unit' else 0))*1e3,
            steps,loss,grad,eig,gap,error,pivot,ok,shift*1e3,rss,'done']

if __name__=='__main__':
    if len(sys.argv)>2:
        print('OUTPUT'+json.dumps(run(sys.argv[1],sys.argv[2],int(sys.argv[3]))))
    else:
        out=csv.writer(sys.stdout,lineterminator='\n')
        out.writerow(HEADER)
        failed=set()
        for rep in range(int(sys.argv[1])):
            for scene in SCENES:
                for mode in np.roll(['unit','chol','jacobi'],rep):
                    if (scene,mode) in failed:continue
                    try:
                        r=subprocess.run([sys.executable,__file__,scene,mode,str(rep)],
                                         capture_output=True,text=True,timeout=25,check=True)
                        vals=json.loads(r.stdout.split('OUTPUT')[-1])
                    except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as exc:
                        if isinstance(exc,subprocess.CalledProcessError):
                            print(scene,mode,exc.stderr[-400:],file=sys.stderr)
                        vals=[scene,mode,rep]+[None]*(len(HEADER)-4)+[type(exc).__name__]
                        failed.add((scene,mode))
                    out.writerow(vals)
                    sys.stdout.flush()
