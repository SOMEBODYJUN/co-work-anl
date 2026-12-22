"""Equal-objective race with an external gap and orbit-radius test on both outputs."""
from fast import *
import ctypes as ct
import tempfile

HERE=Path(__file__).resolve().parent
lib=ct.CDLL(str(HERE/'libcheck.so'))
p32=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
p64=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.check_spd.argtypes=[ct.c_int,p32,p32,p64]
lib.check_spd.restype=ct.c_int

def spd(mat):
    up=sparse.triu(mat,format='csr')
    up.sum_duplicates()
    up.sort_indices()
    return lib.check_spd(up.shape[0],up.indptr,up.indices,up.data)

def full(R,edges,z,inc,lap,fac,delta=.25):
    q,_=evaluate(R,edges,z)
    H=skew(q)
    d=inc.T @ H.reshape(-1,9)
    pot=np.vstack((np.zeros(9),fac.solve(d[1:])))
    c=(inc@pot).reshape(-1,3,3)
    diag=(abs(inc).T @ (q-H).reshape(-1,9)).reshape(-1,3,3)
    L=connection(q-c,edges,diag)
    err=np.max(abs(L @ np.tile(np.eye(3),(len(R),1))))
    diff=(L-delta*sparse.kron(lap,np.eye(3),format='csc'))[3:,3:]
    # Tiny negative diagonal shift for a numerical margin.
    status=spd(diff-sparse.eye(diff.shape[0],format='csc')*1e-9)
    return (float(np.sum(c**2)/(2*delta)) if status==0 and err<1e-8 else None),status

def one(scene,method,rep):
    if method=="pardiso":
        from reusable import solve_sparse as setup_graph
    else:setup_graph=solve_graph
    edges,z=graph('maks-'+scene)
    n=int(edges.max())+1
    steps=raw_rss=None
    if method.startswith('MAKS'):
        path=Path(os.environ['GRAPH_DATA'])/'maks/data'/(scene+'.g2o')
        with tempfile.NamedTemporaryFile() as f:
            txt=subprocess.check_output([HERE/'maks_driver',path,f.name]+(['1e-8'] if method=='MAKS8' else []),text=True)
            ms,raw_rss=map(float,txt.split('MEASURED')[-1].split())
            steps=txt.count('Iteration ')
            R=np.fromfile(f.name).reshape(3,-1).T.reshape(n,3,3).transpose(0,2,1)
            assert np.max(abs(R @ R.transpose(0,2,1)-np.eye(3)))<1e-8
            assert min(np.linalg.det(R))>.999999
        t=clock()
        inc,lap,fac=setup_graph(edges)
    else:
        t=clock()
        inc,lap,fac=setup_graph(edges)
        R0=tree(edges,z,lap)
        R,h,reject=solve(R0,edges,z,inc,fac,'unit')
        ms=(clock()-t)*1000
        steps=len(h)
        raw_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
        t=clock()
    gap,div,neg=scalar(R,edges,z,inc,fac)
    stage='scalar'
    if gap is None:
        gap,status=full(R,edges,z,inc,lap,fac)
        stage='block'+str(status)
    check=(clock()-t)*1000
    q,loss=evaluate(R,edges,z)
    grad=np.max(abs(field(q,inc,fac)[0]))
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    return [scene,method,rep,n,len(edges),ms,check,ms+check,steps,loss,grad,gap,stage,raw_rss,rss,'done']

if __name__=='__main__':
    if len(sys.argv)>2:
        print(json.dumps(one(sys.argv[1],sys.argv[2],int(sys.argv[3]))))
    else:
        assert spd(sparse.diags([1.,1.]))==0 and spd(sparse.diags([1.,-1.]))!=0
        out=csv.writer(sys.stdout,lineterminator='\n')
        out.writerow('data method rep n m kernel_ms check_ms total_ms steps loss grad_inf gap stage raw_rss_MiB python_rss_MiB status'.split())
        failed=set()
        for rep in range(int(sys.argv[1])):
            for scene in SCENES:
                for mode in (['MAKS8'] if os.getenv('MAKS_LOOSE') else np.roll(['tree','MAKS'],rep)):
                    if (scene,mode) in failed:continue
                    try:
                        r=subprocess.run([sys.executable,__file__,scene,mode,str(rep)],capture_output=True,text=True,timeout=25,check=True)
                        out.writerow(json.loads(r.stdout))
                    except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as exc:
                        if isinstance(exc,subprocess.CalledProcessError):
                            print(scene,mode,exc.stderr[-500:],file=sys.stderr)
                        out.writerow([scene,mode,rep]+[None]*12+[type(exc).__name__])
                        failed.add((scene,mode))
                    sys.stdout.flush()
