"""Rotation-only graph refinement versus native GTSAM Shonan."""
from pathlib import Path
from time import perf_counter as clock
import os
import csv
import sys
import gtsam as gt
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation

DATA = Path(gt.__file__).parent / 'Data'


def polar(matrix):
    u, _, vt = np.linalg.svd(matrix)
    u[..., :, 2] *= np.linalg.det(u @ vt)[..., None]
    return u @ vt


def stereo():
    tracks = np.loadtxt(DATA / 'VO_stereo_factors00.txt')
    frames = [tracks[tracks[:,0] == k] for k in range(int(tracks[:,0].max())+1)]
    indices, observations = [], []
    for i, a in enumerate(frames):
        for j in range(i+1, min(i+9, len(frames))):
            b = frames[j]
            _, ia, ib = np.intersect1d(a[:,1], b[:,1], return_indices=True)
            x, y = a[ia,-3:], b[ib,-3:]
            if len(x) < 12:
                continue
            keep = np.ones(len(x), dtype=bool)
            for _ in range(3):
                xc = x - x[keep].mean(axis=0)
                yc = y - y[keep].mean(axis=0)
                rot = polar(xc[keep].T @ yc[keep])
                residual = np.linalg.norm(xc - yc @ rot.T, axis=1)
                keep = residual <= np.quantile(residual, 0.8)
            indices.append((i,j))
            observations.append(rot)
    _, index = np.unique(np.array(indices).ravel(),return_inverse=True)
    return index.reshape(-1,2), np.array(observations)


def graph(tag):
    if tag.startswith("maks-"):
        path=Path(os.environ["GRAPH_DATA"])/"maks/data"/(tag[5:]+".g2o")
        with path.open() as f:
            rows=np.array([s.split()[1:10] for s in f if s.startswith("EDGE_SE3:QUAT ")],float)
        return rows[:,:2].astype(int),Rotation.from_quat(rows[:,5:9]).as_matrix()
    if tag.startswith('garage'):
        path = Path(os.environ['GRAPH_DATA']) / 'mola/datasets/g2o/parking-garage.g2o'
        with path.open() as f:
            rows = np.array([s.split()[1:10] for s in f if s.startswith('EDGE_SE3:QUAT ')],float)
        rotation = Rotation.from_quat(rows[:,5:9]).as_matrix()
        if tag == 'garage_outlier':
            rng = np.random.default_rng(314159)
            idx = rng.choice(len(rows), size=len(rows)//10, replace=False)
            rotation[idx] = Rotation.random(len(idx), random_state=rng).as_matrix()
        return rows[:,:2].astype(int), rotation
    if tag == 'stereo':
        return stereo()
    filename = 'sphere2500.txt' if tag.startswith('sphere25') else 'sphere_smallnoise.graph'
    with open(DATA / filename) as f:
        rows = np.array([s.split()[1:9] for s in f if s.startswith('EDGE3 ')],float)
    rotations = Rotation.from_euler('xyz', rows[:,5:8]).as_matrix()
    if 'outlier' in tag:
        rng = np.random.default_rng(314159)
        ind = rng.choice(len(rows), size=len(rows)//10, replace=False)
        rotations[ind] = Rotation.random(len(ind), random_state=rng).as_matrix()
    return rows[:,:2].astype(int), rotations


def solve_graph(edges):
    n = edges.max()+1
    m = len(edges)
    inc = sparse.coo_matrix((np.tile([1., -1.],m),
                             (np.repeat(np.arange(m),2),edges.ravel())),shape=(m,n)).tocsr()
    lap = (inc.T @ inc).tocsc()
    return inc, lap, splu(lap[1:,1:],permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0)


def connection(blocks, edges, diagonal):
    n = len(diagonal)
    i, j = edges.T
    ix = np.arange(3)
    r,c = np.broadcast_arrays(3*i[:,None,None]+ix[None,:,None],
                              3*j[:,None,None]+ix[None,None,:])
    upper = sparse.coo_matrix((-blocks.ravel(),(r.ravel(),c.ravel())), shape=(3*n,3*n))
    diag = sparse.bsr_matrix((diagonal, np.arange(n),np.arange(n+1)),shape=(3*n,3*n))
    return (diag + upper + upper.T).tocsc()


def initial_point(edges, measurements, degree):
    lap = connection(measurements, edges, degree[:,None,None]*np.eye(3))
    factor = splu(lap[3:,3:],permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0)
    stack = np.vstack((np.eye(3), factor.solve(-lap[3:,:3].toarray())))
    return polar(stack.reshape(-1,3,3).transpose(0,2,1))


def skew(matrix):
    return (matrix - matrix.swapaxes(1,2)) * 0.5


def evaluate(R, edges, measurements):
    blocks = R[edges[:,0]] @ measurements @ R[edges[:,1]].transpose(0,2,1)
    return blocks, 0.5*np.sum((blocks-np.eye(3))**2)


def field(blocks, inc, factor):
    angular = skew(blocks)[:,[2,0,1],[1,2,0]]
    gradient = inc.T @ angular
    direction = np.vstack((np.zeros(3), factor.solve(gradient[1:])))
    return gradient, direction - direction.mean(axis=0)


def solve(R, edges, measurements, inc, factor, mode, budget=80, tol=1e-6):
    blocks, loss = evaluate(R, edges, measurements)
    history = []
    rejects = 0
    for _ in range(budget):
        grad, direction = field(blocks, inc, factor)
        if np.max(np.abs(grad)) < tol:
            break
        alpha = 1.
        if mode.startswith('secant') and history:
            step = history[-1] * previous
            change = previous - direction
            den = np.sum(change * (last_grad-grad))
            if den > 1e-16:
                alpha = np.clip(np.sum(step * (last_grad-grad)) / den, .35,
                                2.0 if mode == 'secant2' else 2.8)
        previous, last_grad = direction, grad
        while True:
            new_R = Rotation.from_rotvec(-alpha*direction).as_matrix() @ R
            new_blocks, new_loss = evaluate(new_R, edges, measurements)
            if new_loss <= loss + 1e-13:
                break
            alpha *= .5
            rejects += 1
            if alpha < 1e-7:
                return R, history, rejects
        R, blocks, loss = new_R, new_blocks, new_loss
        history.append(alpha)
    return R, history, rejects


def certificate(R, edges, measurements, inc, lap, factor, delta=.25):
    # Repair skew divergence with the minimum-energy flow.
    blocks, _ = evaluate(R, edges, measurements)
    div = inc.T @ skew(blocks).reshape(-1,9)
    potential = np.vstack((np.zeros(9),factor.solve(div[1:])))
    flow = (inc @ potential).reshape(-1,3,3)
    corrected = blocks - flow
    diag = (abs(inc).T @ (blocks-skew(blocks)).reshape(-1,9)).reshape(-1,3,3)
    slack = connection(corrected, edges, diag)
    diff = (slack - delta*sparse.kron(lap,np.eye(3),format='csc'))[3:,3:]
    lu = splu(diff,permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0,
              options={'SymmetricMode':True,'Equil':False})
    pivots = lu.U.diagonal()
    ok = np.array_equal(lu.perm_r,lu.perm_c) and np.min(pivots)>1e-8
    error = float(np.max(np.abs(slack @ np.tile(np.eye(3),(len(R),1)))))
    bound = np.sum(flow**2)/(2*delta) if ok and error < 1e-8 else None
    return bound, error, pivots.min()


def shonan(edges, measurements, R, certify, direct):
    noise = gt.noiseModel.Isotropic.Sigma(3,1.)
    obs = [gt.BinaryMeasurementRot3(int(i),int(j),gt.Rot3(r),noise)
           for (i,j),r in zip(edges,measurements)]
    initial = gt.Values()
    for k,rot in enumerate(R):
        initial.insert(k,gt.Rot3(rot))
    lm = gt.LevenbergMarquardtParams.CeresDefaults()
    if direct:
        lm.setRelativeErrorTol(1e-12)
    params = gt.ShonanAveragingParameters3(lm, 'CHOLESKY' if direct else 'JACOBI')
    params.setCertifyOptimality(certify)
    if direct:
        params.setKarcherWeight(0.)
    t0 = clock()
    engine = gt.ShonanAveraging3(obs,params)
    t1 = clock()
    result, eigenvalue = engine.run(initial,3,5 if certify else 3)
    t2 = clock()
    return np.array([result.atRot3(k).matrix() for k in range(len(R))]), t1-t0,t2-t1,eigenvalue


def run(tag, repeats, output):
    edges, meas = graph(tag)
    n = edges.max()+1
    start = clock()
    inc, lap, factor = solve_graph(edges)
    setup = clock()-start
    start = clock()
    R0 = initial_point(edges,meas,lap.diagonal())
    init = clock()-start
    _, base = evaluate(R0,edges,meas)
    writer = csv.writer(output)
    modes = ['unit','secant2','secant28','shonan-local','shonan-full','shonan-chol','shonan-chol-full']
    if 'outlier' in tag:
        modes = [mode for mode in modes if not mode.endswith('full')]
    for rep in range(repeats):
        for mode in np.roll(modes,rep):
            run_setup = setup
            bound = rowerr = pivot = eig = None
            steps = over = rejects = None
            if mode.startswith('shonan'):
                R,run_setup,duration,eig = shonan(edges,meas,R0,mode.endswith('full'), 'chol' in mode)
            else:
                t0 = clock()
                R,steps_taken,rejects = solve(R0,edges,meas,inc,factor,mode)
                duration = clock()-t0
                steps = len(steps_taken)
                over = sum(a>2 for a in steps_taken)
            blocks,loss = evaluate(R,edges,meas)
            grad = np.max(abs(field(blocks,inc,factor)[0]))
            t0 = clock()
            bound,rowerr,pivot = certificate(R,edges,meas,inc,lap,factor)
            check_time = clock()-t0
            writer.writerow([tag,n,len(edges),rep,mode,init,base,run_setup,duration,
                             steps,over,rejects,loss,grad,eig,check_time,bound,rowerr,pivot])
            output.flush()


if __name__=='__main__':
    print('dataset,n,m,rep,solver,shared_init_s,initial_loss,setup_s,solve_s,steps,over2,backtracks,loss,grad_inf,shonan_lambda,external_check_s,gap_upper,row_error,min_pivot', flush=True)
    for tag in sys.argv[2:]:
        run(tag,int(sys.argv[1]),sys.stdout)
