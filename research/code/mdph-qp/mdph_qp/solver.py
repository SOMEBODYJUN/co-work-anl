"""Reference solver. Convex QPs only. The algorithm is detailed in docs/03_engine.md."""
from types import SimpleNamespace
from time import perf_counter
import numpy as np
import scipy.sparse as sp
from .factor import FactorSystem
from .scaling import ruiz, row_weights
from .checks import check, norm, ray
from .controller import Schedule


def _csc(x):
    if np.iscomplexobj(x):
        raise ValueError("complex data")
    a = sp.csc_matrix(x,dtype=np.float64,copy=True)
    a.sum_duplicates()
    a.eliminate_zeros()
    a.sort_indices()
    if not np.isfinite(a.data).all():
        raise ValueError("non-finite matrix")
    return a


def _vec(x,n,bound=False):
    if np.iscomplexobj(x):
        raise ValueError("complex vector")
    a = np.array(x,dtype=np.float64,copy=True)
    if a.shape != (n,) or np.isnan(a).any() or (not bound and not np.isfinite(a).all()):
        raise ValueError(f"expected a real vector of length {n}")
    return a


class Solver:
    def setup(self, P,q,A,l,u, *, assume_psd=False, scaling=6, backend='qdldl', **opts):
        import qdldl
        P, A = _csc(P), _csc(A)
        m, n = A.shape
        if n==0 or P.shape != (n,n):
            raise ValueError("dimensions")
        if not sp.tril(P,-1).nnz:
            P = (P+sp.triu(P,1).T).tocsc()
        elif (P-P.T).nnz:
            raise ValueError("P must be symmetric or upper triangular")
        if (P.diagonal()<0).any():
            raise ValueError("negative diagonal; check convexity")
        if not assume_psd and (2*P.diagonal()<np.asarray(abs(P).sum(axis=1)).ravel()).any():
            raise ValueError("PSD not established by diagonal dominance; verify externally before assume_psd=True")
        if not isinstance(scaling,int) or not 0<=scaling<=30:
            raise ValueError("scaling")
        self.matvec = P.dot
        Ps, As, self.D, self.E, self.c = ruiz(P,A,_vec(q,n),scaling)
        self._init(q,A,l,u,**opts)
        self.As = As
        self.W = row_weights(Ps,As)
        if backend == 'bordered':
            from .bordered import BorderedSystem
            self.kernel = BorderedSystem(Ps, As, self.R, self.sigma)
            self.kind = 'bordered'
            return self
        if backend != 'qdldl':
            raise ValueError('backend')
        top = Ps+sp.eye(n,format='csc')*self.sigma
        K = sp.bmat([[top,As.T],[As,-sp.diags(1/self.R)]],format='csc') if m else top
        if not np.isfinite(K.data).all():
            raise ValueError("scaling overflow")
        self.kernel = qdldl.Solver(sp.triu(K,format='csc'), upper=True)
        self.kind = "qdldl"
        return self

    def setup_factor(self,d,F,Sigma,B,q,l,u,**opts):
        n = len(d)
        A = sp.eye(n,format='csc') if B is None else sp.vstack((sp.eye(n),_csc(B)),format='csc')
        self.D,self.E,self.c = np.ones(n),np.ones(A.shape[0]),1.
        self._init(q,A,l,u,**opts)
        self.As = A
        self.kernel = FactorSystem(d,F,Sigma,B,self.R,self.sigma)
        self.W = np.r_[d,np.zeros(A.shape[0]-n)]
        self.matvec = self.kernel.matvec
        self.kind = "factor"
        return self

    def _init(self,q,A,l,u,*,rho=.1,sigma=1e-6,policy="cert",alpha_max=3.2,
              eps_abs=1e-5,eps_rel=1e-5,max_iter=4000,check_every=10,
              trial_budget=32,eps_inf=1e-8,trace=False):
        if policy not in ("fixed","cert","trial"):
            raise ValueError("policy")
        if (not np.isfinite([rho,sigma,eps_abs,eps_rel,eps_inf]).all() or
            min(rho,sigma,eps_abs,eps_inf)<=0 or eps_rel<0 or not 1.6<=alpha_max<=3.8):
            raise ValueError("invalid control settings")
        if not all(isinstance(z,int) for z in (max_iter,check_every,trial_budget)) or min(max_iter,check_every,trial_budget+1)<1:
            raise ValueError("iteration counts")
        self.A,self.sigma = A,sigma
        self.m,self.n = A.shape
        self.policy,self.cap,self.budget = policy,alpha_max,trial_budget
        self.atol,self.rtol,self.inf = eps_abs,eps_rel,eps_inf
        self.limit,self.every,self.trace = max_iter,check_every,trace
        self.update(q=q,l=l,u=u)
        self.R = np.where(self.l==self.u, 1000.*rho, rho)
        self.sqrtM = np.sqrt(np.r_[np.full(self.n,sigma),self.R])
        self.state = np.zeros(self.n+self.m)

    def update(self,*,q=None,l=None,u=None):
        q = self.q if q is None else _vec(q,self.n)
        l = self.l if l is None else _vec(l,self.m,True)
        u = self.u if u is None else _vec(u,self.m,True)
        if np.any(l>u) or np.any(l==np.inf) or np.any(u==-np.inf):
            raise ValueError("invalid bounds")
        qs,lo,hi = self.c*self.D*q,self.E*l,self.E*u
        if (not np.isfinite(qs).all() or (np.isfinite(lo)!=np.isfinite(l)).any()
                or (np.isfinite(hi)!=np.isfinite(u)).any()):
            raise ValueError("scale overflow")
        self.q,self.l,self.u = q,l,u
        self.qs,self.lo,self.hi = qs,lo,hi
        return self

    def warm_start(self, x,y=None):
        a = _vec(x,self.n)/self.D
        p = np.zeros(self.m) if y is None else _vec(y,self.m)*self.c/self.E
        self.state = np.r_[a,self.As@a+p/self.R]
        return self

    def _read(self,w):
        b = w[self.n:]
        z = np.clip(b,self.lo,self.hi)
        return self.D*w[:self.n], self.E*self.R*(b-z)/self.c, z/self.E

    def _step(self,w):
        a,b = w[:self.n],w[self.n:]
        z = np.clip(b,self.lo,self.hi)
        g = self.sigma*a-self.qs
        if self.kind=="qdldl":
            t = self.kernel.solve(np.concatenate((g,2*z-b)))
            h = t[:self.n]
            # Recompute A h to avoid using an inaccurate lower block as a certificate.
        else:
            h = self.kernel.solve(g+self.As.T@(self.R*(2*z-b)))
        ah = self.As@h
        return np.concatenate((a-h,z-ah)), ah

    def solve(self):
        start = perf_counter()
        c = Schedule(self.policy,self.cap,self.budget)
        w = self.state.copy()
        x0,y0,_ = self._read(w)
        pending = None
        log = []
        drops=over=trials=bound_over=0
        max_alpha=0.
        status,cert = "iteration_limit", None
        for i in range(1,self.limit+1):
            r,ah = self._step(w)
            mr = self.sqrtM*r
            energy = float(mr@mr)
            if pending is not None:
                old,backup,old_alpha = pending
                pending = None
                if c.reject(old,np.sqrt(energy)):
                    w=backup
                    over-=int(old_alpha>2)
                    drops+=1
                    if self.trace:
                        log[-1]["rolled_back"]=True
                    continue
            else:
                c.streak=0
            if not np.isfinite(energy):
                status="numerical_error"
                break
            eta=0.
            if self.policy!="fixed" and energy>0:
                diff = ah-np.clip(ah,self.lo,self.hi)
                eta = float(diff@(self.W*diff))/energy
                if not np.isfinite(eta):
                    status="numerical_error"
                    break
            mask=None
            if self.policy=="trial":
                b=w[self.n:]
                mask = (b>=self.hi).astype(np.int8)-(b<=self.lo)
            alpha,trial=c.propose(mr,eta,mask)
            if trial:
                pending=(np.sqrt(energy),w-1.6*r,alpha)
                trials+=1
            if self.trace:
                log.append(dict(call=i,eta_lb=eta,alpha=alpha,trial=trial,
                                fp_norm=np.sqrt(energy),rolled_back=False))
            over+=int(alpha>2)
            bound_over+=int(alpha>2 and not trial)
            max_alpha=max(alpha,max_alpha)
            w=w-alpha*r
            if i%self.every==0 or i==self.limit or energy==0:
                x,y,z=self._read(w)
                stats=check(self.matvec(x),self.q,self.A,self.l,self.u,x,y,self.atol,self.rtol,z)
                if stats["passed"]:
                    status="solved"
                    break
                if i>=max(20,2*self.every) and pending is None and c.budget==self.budget:
                    f,cert=ray(self.A,self.l,self.u,self.q,self.matvec,x-x0,y-y0,self.inf)
                    if f:
                        status=f
                        break
                x0,y0=x,y
        x,y,z=self._read(w)
        stats=check(self.matvec(x),self.q,self.A,self.l,self.u,x,y,self.atol,self.rtol,z)
        if status=="iteration_limit" and stats["passed"]:
            status="solved"
        if np.isfinite(w).all() and status in ("solved","iteration_limit"):
            self.state=w
        info = SimpleNamespace(status=status,iter=i,over2=over,bound_over2=bound_over,
                 trials=trials,rollbacks=drops,max_proposed=max_alpha,
                 run_time=perf_counter()-start,**stats)
        return SimpleNamespace(x=x,y=y,z=z,info=info,certificate=cert,trace=log)
