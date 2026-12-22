"""Regression and identity checks; no private or external data required."""
import numpy as np
from scipy.spatial.transform import Rotation
from reconstruct import reconstruct
from rotation import graph, evaluate, skew, solve_graph, certificate
from fast import scalar

rng=np.random.default_rng(139)
count=0
for n in [3,8,20,64]:
    e=np.stack(np.triu_indices(n,k=1),axis=-1)
    i,j=e.T
    inc,lap,fac=solve_graph(e)
    truth=Rotation.random(n,random_state=rng).as_matrix()
    z=truth[i].transpose(0,2,1)@truth[j]
    ids,R,report=reconstruct(e*7+9,z)
    assert report['status']=='numerical_pass'
    assert np.allclose(R,truth[0].T@truth,atol=1e-9)
    for scale in (1e-5,.001,.02,.2):
        noise=Rotation.from_rotvec(rng.normal(size=(len(e),3))*scale).as_matrix()
        noisy=z@noise
        Q,loss=evaluate(R,e,noisy)
        H=skew(Q)
        pot=np.vstack((np.zeros(9),fac.solve((inc.T@H.reshape(-1,9))[1:])))
        C=(inc@pot).reshape(-1,3,3)
        assert np.max(abs(inc.T@(H-C).reshape(-1,9)))<1e-9
        bound=certificate(R,e,noisy,inc,lap,fac)[0]
        cheap=scalar(R,e,noisy,inc,fac)[0]
        if cheap is not None:assert bound is not None and np.isclose(cheap,bound)
        for sigma in (.001,.01,.2,1.):
            A=Rotation.from_rotvec(rng.normal(size=(n,3))*sigma).as_matrix()
            _,other=evaluate(A@R,e,noisy)
            E=np.sum((A[i]-A[j])**2)
            sym=Q-H
            slack=(2*np.trace(sym,axis1=1,axis2=2).sum()
                   -2*np.trace(A[i]@(Q-C)@A[j].transpose(0,2,1),axis1=1,axis2=2).sum())
            coupling=2*np.trace(A[i]@C@A[j].transpose(0,2,1),axis1=1,axis2=2).sum()
            assert np.isclose(2*(other-loss),slack-coupling,atol=1e-9)
            assert abs(coupling)<=2*np.linalg.norm(C)*np.sqrt(E)+1e-9
            if bound is not None:
                assert slack>=.25*E-1e-9 and other>=loss-bound-1e-9
            count+=1

for edges in ([[1,1],[1,2]],[[0,1],[2,3]]):
    try:reconstruct(edges,np.tile(np.eye(3),(2,1,1)))
    except ValueError:pass
    else:raise AssertionError('invalid graph accepted')
# Consistent but wrong rotations are indistinguishable without an external sensor.
e=np.array([[0,1],[1,2],[2,0]])
A=Rotation.from_euler('z',[[0],[.7],[-.9]]).as_matrix()
_,R,report=reconstruct(e,A[e[:,0]].transpose(0,2,1)@A[e[:,1]])
assert report['status']=='numerical_pass' and np.linalg.norm(R-np.eye(3))>1.
print(count,'identities, shortcut implication, frame invariance and corrupt-consistent negative control PASS')
