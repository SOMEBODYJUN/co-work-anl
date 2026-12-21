import numpy as np
import scipy.sparse as sp
import pytest
from mdph_qp import Solver
from mdph_qp.scaling import row_weights,ruiz
from mdph_qp.controller import Schedule
from mdph_qp.checks import ray


@pytest.mark.parametrize("kind", ["fixed","cert","trial"])
def test_bound_dual_and_atomic_update(kind):
    n=750
    a=Solver().setup(sp.eye(n),-2*np.ones(n),sp.eye(n),np.zeros(n),np.ones(n),
                     policy=kind,trace=True,eps_abs=1e-8,eps_rel=1e-8)
    first=a.solve()
    assert first.info.status=="solved"
    np.testing.assert_allclose(first.x,1,atol=4e-8)
    np.testing.assert_allclose(first.y,1,atol=4e-8)
    if kind=="cert":
        assert first.info.bound_over2>0
        assert all(t["alpha"]<=1.6+t["eta_lb"] for t in first.trace)
    old=a.kernel
    with pytest.raises(ValueError):
        a.update(q=-np.ones(n),l=2*np.ones(n))
    assert a.q[0]==-2 and old is a.kernel
    a.update(q=np.ones(n))
    r=a.solve()
    np.testing.assert_allclose(r.x,0,atol=4e-8)
    np.testing.assert_allclose(r.y,-1,atol=4e-8)
    assert r.info.passed and old is a.kernel


def test_scaling_and_unsymmetric():
    P=np.array([[1e-8,0.],[0,1e8]])
    A=sp.diags([1e-8,1e8])
    q=np.array([1.,2.])
    p,a,d,e,c=ruiz(sp.csc_matrix(P),A.tocsc(),q,10)
    np.testing.assert_allclose(p.toarray(),c*(d[:,None]*P*d))
    np.testing.assert_allclose(a.toarray(),e[:,None]*A.toarray()*d)
    with pytest.raises(ValueError):
        Solver().setup([[1,2],[3,1]],q,A,[1,1],[2,2])
    with pytest.raises(ValueError):
        Solver().setup([[1,2],[2,1]],q,A,[1,1],[2,2])
    with pytest.raises(ValueError):
        Solver().setup([[-1]],[-1],[[1]],[0],[1])


def test_rays():
    a=Solver().setup([[1]],[0],[[1],[1]],[-np.inf,1],[0,np.inf])
    r=a.solve()
    assert r.info.status=="primal_infeasible_approx"
    np.testing.assert_allclose(r.certificate,[1,-1],atol=1e-8)
    b=Solver().setup([[0]],[-1],[[1]],[0],[np.inf])
    z=b.solve()
    assert z.info.status=="dual_infeasible_approx" and z.certificate[0]>0
    assert ray(b.A,b.l,b.u,b.q,b.matvec,np.zeros(1),np.ones(1),1e-8)==(None,None)


def test_rollback_state_machine():
    c=Schedule('trial',3.2,3)
    c.propose(np.array([1.]),0.,np.array([0]))
    a,trial=c.propose(np.array([.8]),0.,np.array([0]))
    assert trial and a==1.8
    assert not c.reject(1,1.04)
    assert c.reject(1.04,1.1)
    assert c.cool==12 and c.prev==1.6 and c.last_r is None
    assert c.reject(1,np.nan)


def test_exact_energy_and_row_weight():
    rng=np.random.default_rng(319)
    for _ in range(50):
        n,m=12,29
        A=rng.normal(size=(m,n))
        A[rng.random(A.shape)<.65]=0.
        A[0]=0
        diag=rng.uniform(.2,2,size=n)
        P=np.diag(diag)
        R=rng.uniform(.5,1.2,size=m)
        sigma=.03
        star=rng.normal(size=n)
        pstar=rng.normal(size=m)
        zstar=A@star
        q=-P@star-A.T@pstar
        lo=zstar-1.*(pstar>0)
        hi=zstar+1.*(pstar<0)
        u,b=rng.normal(size=n),rng.normal(size=m)
        z=np.clip(b,lo,hi)
        p=R*(b-z)
        h=np.linalg.solve(P+sigma*np.eye(n)+A.T@(R[:,None]*A),sigma*u-q+A.T@(R*(2*z-b)))
        d,e=u-h,z-A@h
        lhs=sigma*d@(h-star)+(R*e)@(b-e-zstar-pstar/R)
        rhs=(h-star)@P@(h-star)+(p-pstar)@(z-zstar)
        assert abs(lhs-rhs)<1e-9
        w=row_weights(sp.csc_matrix(P),sp.csc_matrix(A))
        assert np.linalg.eigvalsh(P-A.T@(w[:,None]*A)).min()>-1e-9
        delta=A@h-np.clip(A@h,lo,hi)
        assert lhs>=delta@(w*delta)-1e-10


def test_unconstrained_and_zero_row():
    r=Solver().setup([[2.]],[4.],sp.csc_matrix((0,1)),[],[]).solve()
    assert r.info.passed and abs(r.x[0]+2)<1e-4
    s=Solver().setup([[0.]],[0.],[[0.]],[0.],[0.]).solve()
    assert s.info.passed and np.isfinite(s.x).all()


def test_warm_start_preserves_exact_kkt():
    a=Solver().setup([[1e3]],[-2e3],[[1]],[0],[1],eps_abs=1e-8,eps_rel=1e-8)
    r=a.warm_start([1.],[1e3]).solve()
    assert r.info.passed and r.info.iter<=10


def test_actual_rollback_trace():
    rng=np.random.default_rng(33)
    n=500
    d=10**rng.uniform(-3,1,size=n)
    q=rng.normal(size=n)
    s=Solver().setup(sp.diags(d),q,sp.eye(n),-np.ones(n),np.ones(n),
           rho=1,scaling=0,policy='trial',trace=True,eps_abs=1e-7,eps_rel=1e-7,max_iter=1500)
    r=s.solve()
    assert r.info.passed and r.info.rollbacks>=1 and r.info.trials<=32
    assert r.info.rollbacks==sum(t["rolled_back"] for t in r.trace)
    assert r.info.iter==len(r.trace)+r.info.rollbacks
    np.testing.assert_allclose(r.x,np.clip(-q/d,-1,1),atol=2e-5)


def test_deterministic_reparameterizations():
    rng=np.random.default_rng(937)
    for _ in range(100):
        n=48
        diag=rng.uniform(.4,2,n)
        A=sp.eye(n,format='csc')
        s=Solver().setup(sp.diags(diag),np.zeros(n),A,-np.ones(n),np.ones(n),
                     eps_abs=1e-7,eps_rel=1e-7,rho=.5)
        for _ in range(3):
            q=rng.normal(size=n)
            result=s.update(q=q).solve()
            assert result.info.passed
            np.testing.assert_allclose(result.x,np.clip(-q/diag,-1,1),atol=2e-6)
