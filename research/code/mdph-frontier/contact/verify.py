"""Independently recompute velocity and physical errors from W, b and impulses."""
import csv
import io
from subprocess import check_output

import numpy as np


def run(*args, stdin=None):
    return check_output(['./contact', *map(str, args)], input=stdin, text=True)


def read_matrix(*args, stdin=None):
    return np.loadtxt(io.StringIO(run(*args, stdin=stdin)), ndmin=2)


def metrics(mat, x):
    w, b = mat[:, :-1], mat[:, -1]
    v = (w @ x.ravel() + b).reshape((-1, 3))
    step = 1./np.diag(w)[::3]
    f = v.copy()
    t = np.linalg.norm(v[:, 1:], axis=1)
    f[:, 0] += t
    z = x - step[:, None]*f
    # Ray through the closest generatrix of the Lorentz cone.
    length = np.linalg.norm(z[:, 1:], axis=1)
    projected = np.zeros_like(z)
    for i, (a, h) in enumerate(zip(z[:, 0], length)):
        if a >= h:
            projected[i] = z[i]
        elif a > -h:
            projected[i] = (a+h)*.5*np.r_[1., z[i, 1:]/h]
    n = x[:, 0]
    return dict(natural=max(np.linalg.norm(projected-x, axis=1)/step),
                penetration=max(0., -min(v[:, 0])),
                complementarity=np.abs(n*v[:, 0]).sum()/n.sum(),
                dissipation=np.abs(n*t+(x[:, 1:]*v[:, 1:]).sum(1)).sum()/n.sum())


def check():
    with open('results.csv') as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 21*96
    checked = 0
    for row in rows:
        if row['method'] != 'Safe':
            continue
        scene, seed, tau = row['scene'], row['seed'], row['tau']
        mat = read_matrix('--export', scene, seed)
        x = read_matrix('--witness', scene, seed, 'Safe', tau)
        W = mat[:, :-1]
        assert np.max(np.abs(W-W.T)) < 1e-12
        assert np.linalg.eigvalsh(W)[0] > -1e-11
        assert (np.linalg.norm(x[:, 1:], axis=1) - x[:, 0]).max() <= 1e-12
        got = metrics(mat, x)
        # Rebuild with the same compiler and FP target for bitwise trajectory replay.
        for key, val in got.items():
            np.testing.assert_allclose(val, float(row[key]), rtol=6e-5, atol=5e-12)
        assert int(got['natural'] <= 1e-5) == int(row['ok'])
        checked += 1
    assert checked == 96
    # Dense whitened J with >12 nonzero terms in each row.
    rng = np.random.default_rng(1)
    J = rng.normal(size=(6, 30))
    free = rng.normal(size=30)
    payload = '30 2\n'+' '.join(map(str, np.r_[np.ones(30), free, J.ravel()]))
    actual = read_matrix('--export', 'import', 0, stdin=payload)
    np.testing.assert_allclose(actual, np.c_[J@J.T, J@free], atol=1e-12)
    # Single-contact analytic test. Normal impulse 1, sliding direction (3,4)/5.
    case = '3 1\n1 1 1\n-1 3 4\n1 0 0\n0 1 0\n0 0 1\n'
    for m in ('Safe', 'PGS', 'AA5'):
        p = read_matrix('--witness', 'import', 0, m, 1, stdin=case)
        np.testing.assert_allclose(p, [[1., -.6, -.8]], atol=2e-5)
    with open('batch.csv') as f:
        batch = list(csv.DictReader(f))
    for name in ('AA5', 'IAA5', 'Safe'):
        by_thread = {(r['ok'],r['steps']) for r in batch if r['method']==name}
        assert len(by_thread)==1
    print('PASS: 96 independent physical checks, dense import, analytic sliding, batch consistency')


if __name__ == '__main__':
    check()
