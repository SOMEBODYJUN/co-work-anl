"""Shared-geometry Coulomb batch. CUDA is opt-in and never silently emulated."""
import argparse
import io
import json
from pathlib import Path
import subprocess
from time import perf_counter as clock

import numpy as np

HERE = Path(__file__).resolve().parent
CONTACT = HERE.parent / "contact" / "contact"


def prepare(scene, count, cases, tau):
    vectors = []
    W = None
    for seed in range(6, 6 + min(cases, count)):
        data = subprocess.check_output([CONTACT, "--export", scene, str(seed)])
        mat = np.loadtxt(io.BytesIO(data))
        if W is None:
            W = np.ascontiguousarray(mat[:, :-1])
        elif not np.array_equal(mat[:, :-1], W):
            raise ValueError("Separate different geometries into distinct batches")
        vectors.append(mat[:, -1].copy())
    n = len(W)
    assert W.shape == (n, n) and 0 < n <= 120 and n % 3 == 0
    np.testing.assert_allclose(W.T, W, atol=1e-12)
    assert np.linalg.eigvalsh(W)[0] > -1e-11 and min(W.diagonal()) > 0
    b = np.stack(vectors)[np.arange(count) % len(vectors)]
    t = clock()
    H = np.eye(n) + tau * W
    L = np.linalg.cholesky(H)
    R = np.linalg.solve(L, np.eye(n))
    A = R.T @ R
    np.testing.assert_allclose(H @ A, np.eye(n), atol=1e-9)
    bias = -tau * (b @ A.T)
    print(json.dumps(dict(cholesky_map_bias_check_ms=(clock()-t)*1000,
                          n=n, batch=count, seeds=len(vectors), tau=tau)))
    return A, W, bias, b


def norm(x):
    return np.linalg.norm(x, axis=-1)


def physical(W, b, p):
    x = p.reshape(len(b), -1, 3)
    u = (p @ W.T + b).reshape(x.shape)
    f = u.copy()
    t = norm(u[:, :, 1:])
    f[:, :, 0] += t
    diag = W.diagonal()[::3]
    z = x - f / diag[None, :, None]
    l = norm(z[:, :, 1:])
    h = np.maximum(0, (l + z[:, :, 0]) / 2)
    c = np.concatenate((h[:, :, None], z[:, :, 1:] *
                        (h / np.maximum(1e-300, l))[:, :, None]), axis=2)
    y = np.where((l <= z[:, :, 0])[:, :, None], z, c)
    pn = x[:, :, 0]
    weight = np.maximum(1e-30, pn.sum(1))
    diss = pn*t + (x[:, :, 1:] * u[:, :, 1:]).sum(2)
    return dict(natural=(norm(x-y)*diag).max(1),
                penetration=np.maximum(0, -u[:, :, 0].min(1)),
                complementarity=np.abs(pn*u[:, :, 0]).sum(1)/weight,
                dissipation=np.abs(diss).sum(1)/weight,
                cone=np.maximum(0, (norm(x[:, :, 1:])-pn).max(1)))


def reference(data, budget, tol, bb, cap=16., guard=True):
    A, W, c, b = data
    count = len(b)
    z, prev, impulse = [np.zeros_like(b) for _ in range(3)]
    alpha = np.ones(count)
    prior = np.zeros(count)
    stats = np.zeros((count, 4))
    ids = np.arange(count)
    for k in range(1, budget + 1):
        y = z[ids] @ A.T + c[ids]
        x = 2*y - z[ids]
        v = x.reshape(len(ids), -1, 3)
        v[:, :, 0] = np.maximum(0, v[:, :, 0])
        radius = np.maximum(1e-300, norm(v[:, :, 1:]))
        v[:, :, 1:] *= np.minimum(1, v[:, :, 0]/radius)[:, :, None]
        r = x-y
        if k % 10 == 0 or k == budget:
            error = physical(W, b[ids], x)["natural"]
            done = (error <= tol) | (error > 1e12) | (k == budget)
            end = ids[done]
            impulse[end] = x[done]
            stats[end, 0] = k
            stats[end, 3] = error[done]
            ids, r = ids[~done], r[~done]
            if not len(ids):
                break
        if not bb:
            z[ids] += r
            continue
        d = prev[ids] - r
        den = (d*d).sum(1)
        num = alpha[ids] * (prev[ids]*d).sum(1)
        step = np.clip(num / np.where(den > 0, den, 1.), .5, cap)
        step[(den == 0) | (k == 1)] = 1.
        res = (r*r).sum(1)
        bad = bool(guard) & (alpha[ids] > 1.8) & (res > 4*prior[ids])
        undo = ids[bad]
        z[undo] += (1-alpha[undo, None])*prev[undo]
        stats[undo, 2] += 1
        alpha[undo] = 1.
        go = ids[~bad]
        alpha[go], prev[go], prior[go] = step[~bad], r[~bad], res[~bad]
        stats[go, 1] += alpha[go] > 2
        z[go] += alpha[go, None]*prev[go]
    return impulse, stats


def cuda_runner(data, args):
    import cupy as cp
    count, n = data[-1].shape
    threads = 32 if n <= 96 else 64
    kernel = cp.RawKernel((HERE/"batch.cu").read_text(), "solve_batch",
                          options=("--std=c++17",))
    kernel.compile()
    host = [np.ascontiguousarray(m.T if i < 2 else m) for i, m in enumerate(data)]
    dev = [cp.empty(m.shape, dtype=cp.float64) for m in host]
    output = [cp.empty((count, m), dtype=cp.float64) for m in (n, 4)]
    stream = cp.cuda.get_current_stream()
    stream.synchronize()
    t = clock()
    for buf, m in zip(dev, host):
        buf.set(m)
    stream.synchronize()
    print(json.dumps(dict(h2d_ms=(clock()-t)*1000,
                          array_bytes=sum(x.nbytes for x in dev+output),
                          shared_bytes_per_block=kernel.attributes["shared_size_bytes"],
                          registers_per_thread=kernel.attributes["num_regs"],
                          device=str(cp.cuda.runtime.getDeviceProperties(cp.cuda.Device().id)["name"]))))

    def run(bb):
        values = (np.int32(n), np.int32(args.steps), np.float64(args.tol), np.int32(bb))
        params = (*dev, *output, *values)
        start, stop = cp.cuda.Event(), cp.cuda.Event()
        # Validate a short prefix against an independent recurrence. Long
        # trajectories can diverge under different rounding or branch choices.
        sample = min(count, 9)
        steps = min(5, args.steps)
        probe = (*dev, *output, values[0], np.int32(steps), *values[2:])
        kernel((sample,), (threads,), probe)
        small = (*data[:2], data[2][:sample], data[3][:sample])
        expected = reference(small, steps, args.tol, bb)
        for buf, check in zip(output, expected):
            np.testing.assert_allclose(buf[:sample].get(), check, rtol=1e-7, atol=1e-8)
        kernel((count,), (threads,), params)
        stream.synchronize()
        durations = []
        for _ in range(args.repeat):
            start.record()
            kernel((count,), (threads,), params)
            stop.record()
            stop.synchronize()
            durations.append(cp.cuda.get_elapsed_time(start, stop))
        t = clock()
        outputs = [m.get() for m in output]
        return outputs[0], outputs[1], dict(cuda_kernel_ms=durations, d2h_ms=(clock()-t)*1000)
    return run


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--backend", choices=("cuda", "numpy"), default="numpy")
    p.add_argument("--scene", choices=("grasp", "slip", "stack"), default="grasp")
    p.add_argument("--batch", type=int, default=4096)
    p.add_argument("--cases", type=int, default=24)
    p.add_argument("--steps", type=int, default=2000)
    p.add_argument("--repeat", type=int, default=7)
    p.add_argument("--tol", type=float, default=1e-5)
    p.add_argument("--tau", type=float)
    a = p.parse_args()
    tau = a.tau if a.tau is not None else (4 if a.scene == "slip" else 1600)
    if (min(a.batch, a.steps, a.repeat, a.cases) < 1 or a.batch > (2**31-1)//120
            or a.steps >= 2**31-1 or not np.isfinite(tau+a.tol) or min(tau, a.tol) <= 0):
        p.error("Invalid batch, iteration count or solver parameters")
    data = prepare(a.scene, a.batch, a.cases, tau)
    if a.backend == "cuda":
        run = cuda_runner(data, a)
    for bb in (False, True):
        if a.backend == "cuda":
            x, stats, times = run(bb)
        else:
            t = clock()
            x, stats = reference(data, a.steps, a.tol, bb)
            times = dict(numpy_ms=(clock()-t)*1000)
        errors = physical(data[1], data[3], x)
        if not np.isfinite(stats).all() or not np.isfinite(list(errors.values())).all():
            raise FloatingPointError("Non-finite solution or residual")
        np.testing.assert_allclose(errors["natural"], stats[:, 3], rtol=1e-7, atol=1e-10)
        failed = np.unique(6 + np.flatnonzero(errors["natural"] > a.tol) % a.cases)
        print(json.dumps(dict(failed_seeds=failed.tolist(), scene=a.scene, backend=a.backend, method="IBBguard" if bb else "IDR",
                              budget=a.steps, tol=a.tol, ok=int((errors["natural"]<=a.tol).sum()),
                              steps=int(stats[:, 0].sum()), high=int(stats[:, 1].sum()),
                              restarts=int(stats[:, 2].sum()),
                              worst={k: float(v.max()) for k, v in errors.items()}, **times)))


if __name__ == "__main__":
    main()
