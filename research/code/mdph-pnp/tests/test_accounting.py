from copy import deepcopy

import pytest

from benchmarks.analyze import check, calc, compare


def trial(m='mdph',k=5):
    return dict(tag='smoke', family='photo', method=m, index=2, prior='ffdnet', task='motion',
                size=64, initial={}, noise=.01, limit=k, nfe=k, status='budget',
                history=[dict(nfe=j,residual=1/j,alpha=1.6,net_ms=1.,update_ms=.1,rejected=False,
                         elapsed_ms=j+1.,psnr=20+j,ssim=.8,lpips=.15,measurement_rms=.01)
                         for j in range(1,k+1)])


def test_termination_is_not_a_hit():
    a=trial()
    a['history'][-1].update(alpha=None,residual=101)
    a['status']='diverged'
    assert check(a)['diverged']==1
    fixed,_,hits=calc([a,trial('drs1.6')])
    assert all(r['hit']==0 and r['ms'] is None for r in compare(hits) if r['method']=='mdph')
    assert next(r for r in fixed if r['method']=='mdph')['ok']==0


def test_guard_audit_detects_overlooked_trial():
    a=trial()
    a['history'][1]['alpha']=2.3
    a['history'][2]['residual']=1.19
    with pytest.raises(ValueError,match='rejected'):
        check(a)
    fixed=deepcopy(a)
    fixed['history'][2].update(alpha=None,rejected=True)
    assert check(fixed)['rejected']==1


def test_short_hqs_can_change_prefix():
    a=trial('dpir',8)
    b=trial('dpir@5')
    b['history'][-1]['psnr']=31.
    fixed,_,_=calc([a,b])
    assert fixed[0]['psnr']==31 and fixed[-1]['psnr']==28
