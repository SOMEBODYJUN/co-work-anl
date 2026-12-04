import argparse
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from scipy.optimize import root


def load_local(path):
    """Read the dense and 3-by-3 block formats used by the three selected files."""
    data = iter(path.read_text().split())

    def integers(count):
        return [int(next(data)) for _ in range(count)]

    def reals(count):
        return np.array([float(next(data)) for _ in range(count)])

    dim, contacts, kind, n, m = integers(5)
    assert dim == 3 and n == m == 3 * contacts
    if kind == 0:
        assert integers(2) == [n, n]
        matrix = reals(n * n).reshape((n, n), order="F")
    else:
        assert kind == 1
        blocks, rows, cols = integers(3)
        assert rows == cols == contacts
        offsets = [3 * i for i in range(1, contacts + 1)]
        assert integers(rows) == integers(cols) == offsets
        assert integers(2) == [rows + 1, blocks]
        pointers, columns = integers(rows + 1), integers(blocks)
        matrix = np.zeros((n, n))
        for row in range(rows):
            for k in range(pointers[row], pointers[row + 1]):
                col = columns[k]
                assert integers(1) == [k]
                block = reals(9).reshape((3, 3), order="F")
                matrix[3 * row:3 * (row + 1), 3 * col:3 * (col + 1)] = block
    q, mu = reals(n), reals(contacts)
    assert next(data, None) is None
    return matrix, q, mu


def report_spectra(source):
    for name in ("FrictionContact3D_1c.dat", "BoxesStack1-i100000-32.hdf5.dat", "Capsules-i100-889.dat"):
        matrix, _, _ = load_local(source / name)
        values = np.linalg.eigvalsh((matrix + matrix.T) / 2)
        largest = values[-1]
        rank = np.count_nonzero(values > 1e-10 * largest)
        asymmetry = np.linalg.norm(matrix - matrix.T) / np.linalg.norm(matrix)
        print(f"{name}: n={len(values)}, positive_count={rank}, min={values[0]:.8g}, "
              f"max={largest:.8g}, relative_asymmetry={asymmetry:.8g}")


def report_contact_step(source):
    matrix, q, friction = load_local(source / "FrictionContact3D_1c.dat")
    mu = friction[0]
    x = np.zeros(3)
    alpha = 10.0
    gamma = 1 / (np.linalg.norm(matrix, 2) + alpha)

    def correction(velocity):
        return np.array([mu * np.linalg.norm(velocity[1:]), 0, 0])

    def project(r):
        a = r[0]
        b = np.linalg.norm(r[1:])
        if b <= mu * a:
            return r
        if a + mu * b <= 0:
            return np.zeros(3)
        normal = (a + mu * b) / (1 + mu**2)
        return np.r_[normal, (mu * normal / b) * r[1:]]

    def residual(y, shift_inside_correction):
        velocity = matrix @ y + q
        shift = alpha * (y - x)
        corrected_at = velocity + shift if shift_inside_correction else velocity
        regularized = velocity + shift + correction(corrected_at)
        return y - project(y - gamma * regularized)

    for inside in (False, True):
        solution = root(lambda y: residual(y, inside), x, tol=1e-12).x
        own_residual = np.linalg.norm(residual(solution, inside))
        original_residual = np.linalg.norm(residual(solution, False))
        assert own_residual < 1e-12
        if inside:
            assert 1.40e-4 < original_residual < 1.41e-4
        print(f"shift_inside_g={inside}: y={solution.tolist()}, own_residual={own_residual:.8g}, "
              f"original_PPA_natural_residual={original_residual:.8g}")


def report_nonmonotonicity(source):
    cases = (
        ("BoxesStack1-i100000-32.hdf5.dat", -190.6, -190.5),
        ("Capsules-i100-889.dat", -0.676, -0.675),
    )
    for name, lower, upper in cases:
        matrix, q, friction = load_local(source / name)
        trial = np.zeros_like(q)
        trial[::3] = 1
        slip = (matrix @ trial + q).reshape(-1, 3)[:, 1:]
        slip_norm = np.linalg.norm(slip, axis=1)
        assert np.all(slip_norm > 0)
        jacobian = matrix.copy()
        tangent_rows = matrix.reshape(-1, 3, len(q))[:, 1:, :]
        jacobian[::3] += friction[:, None] * np.einsum(
            "ik,ikj->ij", slip / slip_norm[:, None], tangent_rows, optimize=True
        )
        _, directions = np.linalg.eigh((jacobian + jacobian.T) / 2)
        perturbed = trial + 1e-8 * directions[:, 0]
        for point in (trial, perturbed):
            blocks = point.reshape(-1, 3)
            assert np.all(np.linalg.norm(blocks[:, 1:], axis=1) < friction * blocks[:, 0])

        def contact_field(point):
            velocity = (matrix @ point + q).reshape(-1, 3)
            velocity[:, 0] += friction * np.linalg.norm(velocity[:, 1:], axis=1)
            return velocity.ravel()

        step = perturbed - trial
        secant = np.dot(contact_field(perturbed) - contact_field(trial), step) / np.dot(step, step)
        assert lower < secant < upper
        print(f"{name}: interior_contact_secant={secant:.8g}, min_slip={min(slip_norm):.8g}")


def report_redundant_sticking():
    contact_jacobian = np.array([[0, 1, 0], [1, 0, 0], [0, 1, 1], [1, 0, -1]])
    matrix = contact_jacobian @ contact_jacobian.T
    spectrum = np.linalg.eigvalsh(matrix)
    self_stress = np.array([1, 1, -1, -1])
    transverse = np.array([-1, 1, 1, -1]) / 2
    assert np.all(matrix @ self_stress == 0)
    assert np.array_equal(matrix @ transverse, [0, 0, 1, -1])
    friction = 0.1
    correction = np.array([0, 0, friction, 0])
    assert np.dot(correction, self_stress) < 0
    gamma = friction * spectrum[-1]
    modulus = spectrum[1] - gamma
    h, kappa = 2.0, 0.95
    assert h * gamma**2 < modulus
    scale = 1 / (h * modulus)
    delta = np.sqrt(1 + scale**2) - scale / kappa
    assert 0.1236 < delta < 0.1237
    print(f"redundant_sticking: modulus={modulus:.8g}, h_max={modulus/gamma**2:.8g}, "
          f"accepted_relative_error={delta:.8g}")


def report_dd1_work():
    with localcontext() as context:
        context.prec = 80
        kappa = Decimal(19) / 20
        real_f = -Decimal(7) / 32
        imag_f = -Decimal(5) * Decimal(39).sqrt() / 32
        cases = (("C455", Decimal(5) / 4 - 1 / kappa, (8, 53)),
                 ("I13_limit", Decimal(3) / 16, (9, 70)))
        # All outer inputs are rotations and scalings of 1. The inner solve
        # has the same normalized output at each outer step.
        for label, delta, expected in cases:
            real_y, imag_y = Decimal(1), Decimal(0)
            for updates in range(100):
                real_e = (1 + real_f) * real_y - imag_f * imag_y - 1
                imag_e = (1 + real_f) * imag_y + imag_f * real_y
                y_norm = (real_y**2 + imag_y**2).sqrt()
                if real_e**2 + imag_e**2 <= (delta * y_norm)**2:
                    break
                real_y -= real_e / 2
                imag_y -= imag_e / 2
            else:
                raise ValueError("The inner iteration exceeded its evaluation budget")
            assert 0 < y_norm <= kappa
            outer_steps = 0
            remaining = Decimal(1)
            while remaining > Decimal("1e-8"):
                remaining *= y_norm
                outer_steps += 1
            assert (updates, outer_steps) == expected
            print(f"{label}: inner_updates={updates}, outer_steps={outer_steps}, "
                  f"F_evaluations={outer_steps * (updates + 1)}, final_distance={remaining:.8g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reproduce the DD application assessment diagnostics")
    parser.add_argument("siconos_data", type=Path, help="path to Siconos numerics/src/FrictionContact/test/data")
    args = parser.parse_args()
    report_spectra(args.siconos_data)
    report_contact_step(args.siconos_data)
    report_nonmonotonicity(args.siconos_data)
    report_redundant_sticking()
    report_dd1_work()
