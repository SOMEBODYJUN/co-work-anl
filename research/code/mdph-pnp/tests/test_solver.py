import inspect
import pytest
import torch

from mdph_pnp import MDPHPnPSolver, MDPHController
from mdph_pnp.operators import make_operator
from mdph_pnp.denoisers import load_denoiser


def test_no_reference_argument_and_prefix_invariance():
    assert set(inspect.signature(MDPHPnPSolver.solve).parameters)=={'self','y','max_nfe','capture'}
    op=make_operator('blur',32)
    measurement=torch.full((32,32),.3)
    solver=MDPHPnPSolver(op,load_denoiser('bilateral'))
    a=solver.solve(measurement,12,capture=[5])
    b=solver.solve(measurement,5)
    torch.testing.assert_close(a.snapshots[5],b.x)
    assert [h['alpha'] for h in a.history[:5]]==[h['alpha'] for h in b.history]


class Identity:
    def init(self,y):
        return y

    def prox(self,z,y,lam,warm=None):
        return z


def test_aggressive_rejection_charges_forward_and_restores_plain_step():
    args=[]
    def net(x,sigma):
        args.append(x.clone())
        if len(args)==3:
            return x*80
        return x*.8
    result=MDPHPnPSolver(Identity(),net).solve(torch.ones(4,4),4,capture=range(1,5))
    assert result.nfe==len(args)==4
    assert result.history[1]['alpha']>2
    assert result.history[2]['rejected']
    torch.testing.assert_close(result.snapshots[2],result.snapshots[3])
    torch.testing.assert_close(args[3],args[1]*(1-.2*1.2))
    assert result.history[-1]['alpha']==1.2


def test_rolling_history_tracks_hybrid_tail():
    c=MDPHController(aggressive_steps=1)
    for i,n in enumerate((1.,.1,.05,.03),1):
        c.choose(torch.tensor([n]),torch.zeros(1),n,i)
    assert c.reject(.13,True)
    assert not c.history


@pytest.mark.parametrize('method',['drs1.0','drs1.8','drs2.5','dpir','mdph','aa3','aa5','hybrid'])
def test_charged_nfe_and_no_extra_calls(method):
    counter=[]
    def net(x,sigma):
        counter.append(sigma)
        return x*.98
    solver=MDPHPnPSolver(Identity(),net,method=method)
    result=solver.solve(torch.ones(8,8),15)
    assert len(counter)==len(result.history)==result.nfe==15
    if method=='dpir':
        assert counter[0]>counter[-1]
    if method=='mdph':
        assert max(h['alpha'] for h in result.history)<=2.8
        assert max(h['alpha'] for h in result.history[10:])<=1.6


def test_unrecoverable_network_failure_is_explicit():
    result=MDPHPnPSolver(Identity(),lambda x,s:x*torch.nan).solve(torch.ones(4,4),2)
    assert result.status=='nonfinite' and result.nfe==1


def test_closed_form_is_not_exact_interpolation():
    op=make_operator('mri4',32)
    y=op.forward(torch.ones(32,32))
    z=torch.zeros(32,32)
    torch.testing.assert_close(op.prox(z,y,3.),torch.full_like(z,.75))
