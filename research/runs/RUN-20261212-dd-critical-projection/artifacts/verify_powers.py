"""Numerically audit the signed-defect identity and the query comparison."""

import cmath
import math


def output(x_normal, x_tangent):
    radius = abs(x_normal)
    # For b(a)=a/4 and epsilon(a)=a²/4, t²=a²+(5/256)a⁴.
    a = radius * math.sqrt(2 / (1 + math.sqrt(1 + 5 * radius**2 / 64)))
    b = a / 4
    j_bound = a**2 / 16
    angle_tangent = 2 * math.asin(j_bound / (2 * max(1, abs(x_tangent))))
    y_tangent = x_tangent * cmath.exp(-1j * angle_tangent)
    j = abs(x_tangent - y_tangent)
    normal_step_squared = b**2 - j**2
    cosine = (radius**2 + a**2 - normal_step_squared) / (2 * radius * a)
    y_normal = x_normal * (a / radius) * cmath.exp(-1j * math.acos(cosine))
    step_squared = abs(x_normal - y_normal)**2 + j**2
    defect = ((x_normal - y_normal) * y_normal.conjugate()).real - j**2
    assert abs(step_squared - b**2) <= 2e-13 * radius**2
    assert defect >= -(1 - radius**2 / 4) * radius**2 / 32 - 2e-13 * radius**2
    return y_normal, y_tangent


def run(alpha, tolerance):
    x_normal, x_tangent = complex(0.5), complex(1)
    length = 0.0
    accumulated_angle = 0.0
    queries = 0
    while abs(x_normal) > tolerance:
        y_normal, y_tangent = output(x_normal, x_tangent)
        step_normal = alpha * (y_normal - x_normal)
        step_tangent = alpha * (y_tangent - x_tangent)
        length += math.hypot(abs(step_normal), abs(step_tangent))
        new_tangent = x_tangent + step_tangent
        accumulated_angle -= cmath.phase(new_tangent / x_tangent)
        x_normal += step_normal
        x_tangent = new_tangent
        queries += 1
    return queries, length, accumulated_angle


if __name__ == "__main__":
    print("tolerance     full queries   midpoint queries   full length   full angle (rad)")
    for tolerance in (0.2, 0.1, 0.05, 0.025):
        full_queries, full_length, full_angle = run(1, tolerance)
        midpoint_queries, _, _ = run(0.5, tolerance)
        print(
            f"{tolerance:9.3f} {full_queries:16,d} {midpoint_queries:18,d}"
            f" {full_length:13.3f} {full_angle:18.3f}"
        )
