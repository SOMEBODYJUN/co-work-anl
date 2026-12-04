"""Reproduce the root-selection comparison for finite-range alignment."""

import platform

import numpy as np
import scipy
from scipy.linalg import helmert
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components


def cases():
    size = 16
    yield "path", np.c_[0.28 * np.arange(size), np.zeros(size)], [
        (i, i + 1) for i in range(size - 1)
    ]
    size = 32
    angles = 2 * np.pi * np.arange(size) / size
    yield "ring", 1.4 * np.c_[np.cos(angles), np.sin(angles)], [
        (i, (i + 1) % size) for i in range(size)
    ]
    for side in (8, 12):
        coords = 0.28 * np.array([(i, j) for i in range(side) for j in range(side)])
        edges = [(i * side + j, (i + 1) * side + j)
                 for i in range(side - 1) for j in range(side)]
        edges += [(i * side + j, i * side + j + 1)
                  for i in range(side) for j in range(side - 1)]
        yield "grid", coords, edges


def compare(name, initial_position, edges):
    n = len(initial_position)
    src, dst = np.array(edges).T
    mean_zero_basis = helmert(n).T
    differences = mean_zero_basis[src] - mean_zero_basis[dst]
    identity = np.eye(n - 1)
    initial_lengths = np.linalg.norm(initial_position[src] - initial_position[dst], axis=1)
    radius = 0.35
    gap0, *_, largest = np.linalg.eigvalsh(differences.T @ differences)
    gap = (1 - np.max(initial_lengths) - np.sqrt(2) * radius) * gap0
    lipschitz = np.sqrt(2) * largest
    assert gap > 0

    signs = (-1.0) ** np.arange(n)
    initial_velocity = np.c_[signs - signs.mean(), np.zeros(n)]
    target_speed = min(0.75 * gap * radius, 0.5 * gap**2 / lipschitz)
    initial_velocity *= target_speed / np.linalg.norm(initial_velocity)
    initial_modes = mean_zero_basis.T @ initial_velocity
    edge_speeds = np.linalg.norm(initial_velocity[src] - initial_velocity[dst], axis=1)
    moving = edge_speeds > 0
    h = 1.05 * np.max((1 + initial_lengths[moving]) / edge_speeds[moving])
    coarse_step = (1 - np.max(initial_lengths)) / (np.sqrt(2) * target_speed)
    assert h > coarse_step

    def weights(position):
        lengths = np.linalg.norm(position[src] - position[dst], axis=1)
        return np.maximum(1 - lengths, 0)

    def matrix(position):
        return identity + h * differences.T @ (weights(position)[:, None] * differences)

    def components(position):
        active = weights(position) > 0
        graph = csr_matrix((np.ones(np.count_nonzero(active)), (src[active], dst[active])), shape=(n, n))
        return connected_components(graph, directed=False, return_labels=False)

    def evaluate(position, rhs, displacement):
        candidate = position + mean_zero_basis @ displacement
        residual = np.linalg.norm(matrix(candidate) @ displacement - rhs) / np.linalg.norm(rhs)
        return candidate, residual

    detached = initial_position + h * initial_velocity
    edge_forces = weights(detached)[:, None] * (initial_velocity[src] - initial_velocity[dst])
    alignment = np.zeros_like(initial_velocity)
    np.add.at(alignment, src, edge_forces)
    np.add.at(alignment, dst, -edge_forces)
    detached_residual = h * np.linalg.norm(alignment) / target_speed
    detached_components = components(detached)
    assert detached_residual < 1e-10 and detached_components >= 2
    assert np.linalg.norm(detached - initial_position) > radius

    position, modes = initial_position.copy(), initial_modes
    accumulated = 0.0
    first_residual = first_ratio = first_updates = None
    theta = 0.1
    effective_gap = (1 - theta) * gap
    assert target_speed < effective_gap * radius
    assert target_speed * lipschitz < gap**2
    for outer_step in range(5):
        rhs = h * modes
        previous_speed = np.linalg.norm(modes)
        trial = position
        for updates in range(1, 101):
            displacement = np.linalg.solve(matrix(trial), rhs)
            candidate, residual = evaluate(position, rhs, displacement)
            next_speed = np.linalg.norm(displacement) / h
            assert np.linalg.norm(candidate - initial_position) <= radius
            if residual <= 1e-10 and residual * previous_speed <= theta * h * gap * next_speed:
                break
            trial = candidate
        else:
            raise RuntimeError("Picard iteration exceeded its budget")
        assert next_speed <= previous_speed / (1 + h * effective_gap) * (1 + 1e-10)
        assert components(candidate) == 1
        accumulated += np.linalg.norm(displacement)
        assert accumulated + next_speed / effective_gap <= target_speed / effective_gap * (1 + 1e-10)
        if outer_step == 0:
            first_residual, first_ratio, first_updates = residual, next_speed / target_speed, updates
        position, modes = candidate, displacement / h
    print(f"{name:4} N={n:3d} h/h_coarse={h / coarse_step:5.2f} "
          f"detached_components={detached_components:2d} detached_res={detached_residual:.2e} "
          f"accepted_res={first_residual:.2e} first_speed_ratio={first_ratio:.2e} "
          f"first_solves={first_updates} drift/budget={accumulated * effective_gap / target_speed:.3f}")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}")
    for case in cases():
        compare(*case)
