"""Native Pinocchio solves on MuJoCo hand snapshots or the C++ stress cases."""
import csv
import io
import os
from pathlib import Path
import subprocess
import sys
import time
import numpy as np
import mujoco as mj
import pinocchio as pin

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / 'contact' / 'contact'
TOL = 1e-5


def hand_cases(seeds=range(4,12)):
    base = Path(os.environ['HAND_ASSETS'])
    controls = np.array([0,0,0,.85,.9,0,.85,.9,0,.85,.9,.2,0,.85,.9,.9,.6,0,.25,-.6])
    for shape in ('block','egg','pen'):
        model = mj.MjModel.from_xml_path(str(base / f'manipulate_{shape}.xml'))
        for seed in seeds:
            rng = np.random.default_rng(seed)
            d = mj.MjData(model)
            target = controls * rng.uniform(.88,1.12,len(controls))
            for k in range(301):
                d.ctrl[:] = target * min(1,k/100)
                if k in (50,75,100,150,200,250,300):
                    mj.mj_forward(model,d)
                    assert d.ncon > 0
                    J = []
                    for c in d.contact:
                        rows = np.zeros((3,model.nv))
                        for sign,g in zip((-1,1),c.geom):
                            jac = np.empty_like(rows)
                            mj.mj_jac(model,d,jac,None,c.pos,model.geom_bodyid[g])
                            rows += sign * jac
                        J.extend(c.frame.reshape(3,3) @ rows)
                    mass = np.empty((model.nv,model.nv))
                    mj.mj_fullM(model,d,mass)
                    L = np.linalg.cholesky(mass)
                    free = d.qvel + model.opt.timestep * d.qacc_smooth
                    whitened = np.linalg.solve(L,np.array(J).T).T
                    velocity = L.T @ free
                    buf = io.StringIO()
                    print(model.nv,d.ncon,file=buf)
                    print(*np.ones(model.nv),file=buf)
                    print(*velocity,file=buf)
                    np.savetxt(buf,whitened,fmt='%.17g')
                    yield shape,seed,k,whitened @ whitened.T,whitened @ velocity,buf.getvalue()
                mj.mj_step(model,d)


def synthetic_cases():
    for label in ['grasp','jam','stack','slip']:
        for seed in range(30,42):
            arr = np.loadtxt(io.StringIO(subprocess.check_output(
                [BIN,'--export',label,str(seed)],text=True)))
            yield label,seed,0,arr[:,:-1],arr[:,-1],None


def diagnostics(W,b,impulses):
    impulse = impulses.reshape(-1,3)
    speed = (W @ impulses+b).reshape(-1,3)
    scale = 1/np.diag(W)[::3]
    corrected = speed.copy()
    corrected[:,0] += np.linalg.norm(speed[:,1:],axis=1)
    trial = impulse - scale[:,None]*corrected
    normal = trial[:,0].copy()
    tangent = np.linalg.norm(trial[:,1:],axis=1)
    mid = np.abs(normal)<tangent
    trial[normal<=-tangent] = 0
    trial[mid,0] = .5*(normal[mid]+tangent[mid])
    trial[mid,1:] *= (trial[mid,0]/tangent[mid])[:,None]
    natural = np.max(np.linalg.norm(trial-impulse,axis=1)/scale)
    den = max(1e-30,impulse[:,0].sum())
    friction = np.abs(impulse[:,0]*np.linalg.norm(speed[:,1:],axis=1) +
                      (impulse[:,1:]*speed[:,1:]).sum(axis=1)).sum()/den
    comp = np.abs(impulse[:,0]*speed[:,0]).sum()/den
    return natural,max(0.,-speed[:,0].min()),comp,friction


def native(W, b, budget, repeats, tau):
    # Pin uses (t1,t2,n), here all external problems are (n,t1,t2).
    order = np.arange(len(b)).reshape(-1,3)[:,[1,2,0]].flatten()
    model = pin.Model()
    cm, cd = pin.StdVec_ConstraintModel(), pin.StdVec_ConstraintData()
    for _ in range(len(b)//3):
        c = pin.PointContactConstraintModel(model)
        c.setFriction(1.)
        cm.append(c)
        cd.append(c.createData())
    for method in ('PGS','PGS14','ADMM','ADMM5','ADMM5Tune'):
        tag = 'PGS' if method.startswith('PGS') else 'ADMM'
        timing = []
        settings = getattr(pin,tag+'SolverSettings')()
        settings.max_iterations = budget
        settings.solve_ncp = True
        if method == 'PGS14':
            settings.over_relaxation = 1.4
        if method == 'ADMM5Tune':
            settings.rho_init = 1/tau
            settings.tau = 1.
        if method.startswith('ADMM5'):
            settings.anderson_capacity = 5
        for _ in range(repeats):
            solver = getattr(pin,tag+'ConstraintSolver')(len(b))
            result = getattr(pin,tag+'SolverResult')()
            op = pin.DelassusOperatorDense(W[np.ix_(order,order)].copy())
            g = b[order]
            start = time.perf_counter_ns()
            solver.solve(op,g,cm,cd,settings,result)
            timing.append((time.perf_counter_ns()-start)/1e3)
            impulses = np.zeros_like(b)
            impulses[order] = result.retrieveConstraintImpulses()
        yield 'Pin'+method, result.iterations, np.median(timing), diagnostics(W,b,impulses)


def compare(writer, case, budget, repeats):
    label,seed,k,W,b,buf = case
    rank = np.linalg.matrix_rank(W)
    tau = {'grasp':1600,'jam':1600,'stack':1600,'slip':4}.get(label,1/np.median(np.diag(W)[::3]))
    args = [BIN, '--import' if buf else label, '1', str(tau), str(budget),
            str(repeats), str(TOL), str(seed)]
    std = subprocess.check_output(args,text=True,input=buf)
    prefix = [label,seed,k,len(b)//3,rank,budget]
    for r in csv.DictReader(io.StringIO(std)):
        writer.writerow(prefix+[r['method'],r['tau'],r['it'],r['us'],r['high'],r['restart'],
                                r['natural'],r['penetration'],r['complementarity'],r['dissipation']])
    for name, steps, us, metrics in native(W,b,budget,repeats,tau):
        writer.writerow(prefix+[name,None,steps,us,None,None,*metrics])


if __name__ == '__main__':
    writer = csv.writer(sys.stdout)
    writer.writerow('scene seed frame nc rank budget method tau steps us over2 resets natural closing complementarity friction'.split())
    for source in [hand_cases,synthetic_cases]:
        for sample in source():
            for budget in [20,40]:
                compare(writer,sample,budget,int(sys.argv[1]))
            sys.stdout.flush()
