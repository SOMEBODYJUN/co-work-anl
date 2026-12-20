"""Deterministic finite-sensing formation branch probe.

The compactly supported edge potential has a connected desired branch and a
separate disconnected zero branch.  A single implicit proximal equation is
constructed to have both roots.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

N = 4
ell = 1.0
rho = 1.75
h = 20.0
gamma = 1.0
kappa = 1.0
edges = [(0, 1), (1, 2), (2, 3)]
q_star = np.arange(N, dtype=float)

def edge_potential_derivative(distance: float) -> float:
    """Derivative of 1/2 (d-ell)^2 (1-d/rho)^4 on d<rho."""
    if distance >= rho:
        return 0.0
    u = 1.0 - distance / rho
    return kappa * (distance - ell) * u**4 - 2.0 * kappa * (distance - ell)**2 * u**3 / rho

def gradV(q: np.ndarray) -> np.ndarray:
    g = np.zeros_like(q)
    for i, j in edges:
        delta = q[j] - q[i]
        d = abs(delta)
        if d == 0.0:
            continue
        force = edge_potential_derivative(d) * np.sign(delta)
        g[i] -= force
        g[j] += force
    return g

def sensing_components(q: np.ndarray) -> int:
    parent = list(range(N))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    for i, j in edges:
        if abs(q[j] - q[i]) < rho:
            union(i, j)
    return len({find(i) for i in range(N)})

# A connected root near the desired formation.  The alternating perturbation
# pushes each neighboring pair apart under a sufficiently large implicit step.
delta = 0.20 * np.array([1.0, -1.0, 1.0, -1.0])
q_conn = q_star + delta
g_conn = gradV(q_conn)
p_conn = -h * g_conn / (1.0 + h * gamma)
x_q = q_conn - h * p_conn
x_p = p_conn + h * (g_conn + gamma * p_conn)
# x_p is zero by construction.  The disconnected root is exactly (x_q,0),
# because all sensing edges at x_q are outside the compact support.
q_disc = x_q.copy()
p_disc = np.zeros(N)

res_conn = np.linalg.norm(np.r_[x_q - q_conn + h * p_conn,
                                x_p - p_conn - h * (g_conn + gamma * p_conn)])
res_disc = np.linalg.norm(np.r_[x_q - q_disc + h * p_disc,
                                x_p - p_disc - h * (gradV(q_disc) + gamma * p_disc)])

assert res_conn < 1e-12
assert res_disc < 1e-12
assert sensing_components(q_conn) == 1
assert sensing_components(q_disc) > 1
assert np.linalg.norm(gradV(q_disc)) < 1e-12

# H-profile quantities for the connected edge relative to the translation
# manifold S_conn.  The alternating mode has zero translation component, so
# D is zero on this deliberately selected edge.  A separate pose-mode edge
# below verifies the exact D identity.
translation = np.ones(N) / np.sqrt(N)
def profile_parameters(q, p, g):
    shape = q - q_star
    shape -= np.dot(shape, translation) * translation
    p_normal = p - np.dot(p, translation) * translation
    vq, vp = -p, g + gamma * p
    vn = np.dot(vq, vq) + np.dot(vp, vp)
    a0 = np.dot(shape, shape) + np.dot(p, p)
    a1 = 2.0 * (-np.dot(shape, p_normal) + np.dot(p, vp))
    a2 = np.dot(p_normal, p_normal) + np.dot(vp, vp)
    hcoef = a2 / vn - 1.0
    h0 = a0 / vn
    m = a1 / vn + 2.0 * hcoef * h
    D = -hcoef * h * h
    Q = (a0 + a1 * h + a2 * h * h) / vn
    return h0, Q, m, D, vn
q0, q1, m, D, vnorm_sq = profile_parameters(q_conn, p_conn, g_conn)

# Pure translation velocity edge, with a nearby connected state.  The
# identity ||F||^2 D = h^2 ||P_T p||^2 is checked exactly from the profile.
q_pose = q_star + np.array([0.08, -0.08, 0.08, -0.08])
p_pose = 0.25 * np.ones(N)
g_pose = gradV(q_pose)
_, _, _, D_pose, vn_pose = profile_parameters(q_pose, p_pose, g_pose)
identity_lhs = vn_pose * D_pose
identity_rhs = h**2 * np.dot(p_pose, translation)**2
assert abs(identity_lhs - identity_rhs) < 1e-10

print("connected_root", q_conn.tolist(), p_conn.tolist())
print("disconnected_root", q_disc.tolist(), p_disc.tolist())
print("input", x_q.tolist(), x_p.tolist())
print("proximal_residuals", res_conn, res_disc)
print("components", sensing_components(q_conn), sensing_components(q_disc))
print("connected_profile", {"H0": q0, "Q": q1, "m": m, "D": D})
print("pose_surplus_identity", {"lhs": identity_lhs, "rhs": identity_rhs})

result = {
    "connected_root": {"q": q_conn.tolist(), "p": p_conn.tolist()},
    "disconnected_root": {"q": q_disc.tolist(), "p": p_disc.tolist()},
    "input": {"q": x_q.tolist(), "p": x_p.tolist()},
    "proximal_residuals": {"connected": float(res_conn), "disconnected": float(res_disc)},
    "components": {"connected": sensing_components(q_conn), "disconnected": sensing_components(q_disc)},
    "connected_profile": {"H0": float(q0), "Q": float(q1), "m": float(m), "D": float(D)},
    "pose_surplus_identity": {"lhs": float(identity_lhs), "rhs": float(identity_rhs)},
}
Path(__file__).with_name("branch_probe_results.json").write_text(json.dumps(result, indent=2))
