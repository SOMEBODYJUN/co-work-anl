"""Replay the same 15 incoming states through two builds of native QPALM."""

import argparse
import ctypes as ct
import hashlib
from pathlib import Path
import textwrap

import numpy as np
from scipy import sparse

OSQP_EXAMPLE_SHA256 = "d29d2660fe8389f9af77ecc47a8b2b200ed2311ea2369b2eecae8cab5018f033"
TERMINATION_TOLERANCE = 1e-7
STEPS = 15


def native(path):
    solver = ct.CDLL(str(path.resolve())).run_native
    array = np.ctypeslib.ndpointer
    real = array(np.float64, flags="C")
    integer = array(np.int64, flags="C")
    solver.argtypes = [ct.c_int64] * 2 + [integer, integer, real] * 2
    solver.argtypes += [real] * 5 + [ct.c_double] * 4 + [real] * 3
    solver.restype = ct.c_int
    return solver


def csc(matrix):
    return (
        np.ascontiguousarray(matrix.indptr, dtype=np.int64),
        np.ascontiguousarray(matrix.indices, dtype=np.int64),
        np.ascontiguousarray(matrix.data, dtype=np.float64),
    )


def source_mpc(path):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != OSQP_EXAMPLE_SHA256:
        raise ValueError("The MPC example differs from the pinned OSQP source.")
    source = content.decode()
    start = source.index("    # Discrete time model of a quadcopter")
    end = source.index("    # Create an OSQP object", start)
    model = {"np": np, "sparse": sparse}
    exec(textwrap.dedent(source[start:end]), model)
    return model


def solve(solver, hessian, identity, linear, bounds, warm, error_bound_parameters):
    n = len(linear)
    solution = np.zeros(n)
    multiplier = np.zeros(n)
    info = np.zeros(13)
    status = solver(n, n, *hessian, *identity, linear, *bounds, *warm,
                    *error_bound_parameters, solution, multiplier, info)
    if status != 1 or not np.isfinite(solution).all() or not np.isfinite(multiplier).all():
        raise RuntimeError(f"Native QPALM failed: status={status}, diagnostics={info}.")
    return solution, multiplier, info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("osqp_example", type=Path)
    parser.add_argument("build_dir", type=Path)
    args = parser.parse_args()

    model = source_mpc(args.osqp_example)
    transition = model["Ad"].toarray()
    control = model["Bd"].toarray()
    nx, nu = control.shape
    horizon = model["N"]
    n = nu * horizon
    initial_state, target = model["x0"].copy(), model["xr"]
    state_min, state_max = model["xmin"], model["xmax"]
    state_cost = sparse.block_diag([model["Q"]] * horizon + [model["QN"]], format="csc")
    control_cost = sparse.kron(sparse.eye(horizon), model["R"], format="csc")
    control_min = np.tile(model["umin"], horizon)
    control_max = np.tile(model["umax"], horizon)

    state_map = np.zeros(((horizon + 1) * nx, nx))
    control_map = np.zeros(((horizon + 1) * nx, n))
    state_map[:nx] = np.eye(nx)
    for k in range(horizon):
        previous = slice(k * nx, (k + 1) * nx)
        current = slice((k + 1) * nx, (k + 2) * nx)
        columns = slice(k * nu, (k + 1) * nu)
        state_map[current] = transition @ state_map[previous]
        control_map[current] = transition @ control_map[previous]
        control_map[current, columns] = control

    hessian = control_map.T @ (state_cost @ control_map) + control_cost.toarray()
    # R = 0.1 I bounds both Q^{-1} terms by 10. The absolute row sum
    # bounds Q, with slack for floating-point formation of the small QP.
    row_bound = np.max(np.sum(np.abs(hessian), axis=1))
    error_bound = (10.0, 10.0, 1.0001 * float(row_bound), 0.99)
    matrix = csc(sparse.csc_matrix(np.triu(hessian)))
    identity = csc(sparse.eye(n, format="csc"))
    solvers = [native(args.build_dir / name) for name in ("baseline_probe.so", "dd_probe.so")]
    warm = [(np.zeros(n), np.zeros(n)) for _ in solvers]
    results = [[] for _ in solvers]
    output_difference = 0.0
    min_margin = np.inf
    max_kkt = 0.0

    for k in range(STEPS):
        incoming = initial_state.copy()
        linear = control_map.T @ (state_cost @ (state_map @ incoming - np.tile(target, horizon + 1)))
        reference_controls = None
        for index, solver in enumerate(solvers):
            x, y, info = solve(solver, matrix, identity, linear, (control_min, control_max),
                               warm[index], error_bound)
            projected = np.clip(x + y, control_min, control_max)
            stationary = np.linalg.norm(hessian @ x + linear + y, np.inf)
            complementarity = np.linalg.norm(x - projected, np.inf)
            kkt = max(stationary, complementarity)
            native_residuals = info[2:4]
            if (not np.isfinite(kkt) or kkt > TERMINATION_TOLERANCE
                    or not np.isfinite(native_residuals).all()
                    or np.max(native_residuals) > TERMINATION_TOLERANCE):
                raise RuntimeError(f"KKT check failed at step {k}, variant {index}: "
                                   f"independent={kkt}, native={native_residuals}.")
            max_kkt = max(max_kkt, kkt)
            trajectory = (state_map @ incoming + control_map @ x).reshape(-1, nx)
            reconstructed = trajectory[:-1] @ transition.T + x.reshape(-1, nu) @ control.T
            dynamics_error = np.linalg.norm(trajectory[1:] - reconstructed, np.inf)
            margin = min(np.min(trajectory - state_min), np.min(state_max - trajectory))
            if dynamics_error > 1e-12 or not np.isfinite(margin) or margin <= 0:
                raise RuntimeError(f"Original MPC constraints failed at step {k}, variant {index}.")
            min_margin = min(min_margin, margin)
            if reference_controls is None:
                initial_state = transition @ incoming + control @ x[:nu]
                reference_controls = x
            else:
                output_difference = max(output_difference, np.linalg.norm(x - reference_controls, np.inf))
            warm[index] = (x, y)
            results[index].append(info)

    out = np.asarray(results)
    iterations = out[:, :, 0].sum(1).astype(int)
    outer = out[:, :, 1].sum(1).astype(int)
    dd_accepted, dd_checked, dd_positive = out[1, :, 8:11].sum(0).astype(int)
    print(f"problems per variant={STEPS}; horizon={horizon}; decision variables={n}")
    print(f"total iterations={iterations.tolist()}; outer={outer.tolist()}; "
          f"Newton updates={(iterations - outer).tolist()}")
    print(f"max primal={out[:, :, 2].max():.8g}; max dual={out[:, :, 3].max():.8g}; "
          f"independent KKT={max_kkt:.8g}")
    print(f"DD additional acceptances={dd_accepted}; checks={dd_checked}; positive budgets={dd_positive}")
    print(f"minimum defect ratio={out[1, :, 11].min():.12g}; "
          f"maximum DD budget={out[1, :, 12].max():.12g}")
    print(f"minimum original state margin={min_margin:.12g}; max control-vector difference={output_difference:.12g}")


if __name__ == "__main__":
    main()
