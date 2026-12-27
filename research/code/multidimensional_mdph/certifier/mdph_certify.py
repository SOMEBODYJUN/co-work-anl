#!/usr/bin/env python3
"""Find finite MDPH bounds numerically; accept only exact rational witnesses.

The verify subcommand uses only the Python standard library. A certificate is
conditional on the supplied common-window curvature and chosen-anchor data.
It does not certify that an operator has these properties.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


def rational(value):
    if isinstance(value, (bool, float)):
        raise ValueError("Use integers or exact strings, not Boolean or binary-float input data")
    return F(str(value))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def matrix(values):
    return [[rational(v) for v in row] for row in values]


def positive(matrix_, strict=False):
    """Exact symmetric Schur-complement test, including zero pivots."""
    n = len(matrix_)
    if any(len(row) != n for row in matrix_):
        return False
    if any(matrix_[i][j] != matrix_[j][i] for i in range(n) for j in range(n)):
        return False
    a = [row[:] for row in matrix_]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        pivots = [i for i in range(len(a)) if a[i][i] > 0]
        if not pivots:
            return not strict and all(v == 0 for row in a for v in row)
        p = pivots[0]
        if p:
            a[0], a[p] = a[p], a[0]
            for row in a:
                row[0], row[p] = row[p], row[0]
        pivot = a[0][0]
        a = [[a[i][j] - a[i][0] * a[0][j] / pivot
              for j in range(1, len(a))] for i in range(1, len(a))]
    return True


def compile_case(data):
    nodes = matrix(data["nodes"])
    if len(nodes) < 2 or not nodes[0]:
        raise ValueError("At least two nodes and one physical coordinate are required")
    n, k = len(nodes), len(nodes[0])
    if any(len(t) != k for t in nodes):
        raise ValueError("Node dimensions differ")
    gram, curvature = matrix(data["gram"]), matrix(data["curvature"])
    if len(gram) != k or len(curvature) != k:
        raise ValueError("Matrix dimensions differ from the slice")
    if not positive(gram, strict=True):
        raise ValueError("Gram must be positive definite; first quotient dependent directions")
    if not positive(curvature):
        raise ValueError("Curvature must be symmetric positive semidefinite")
    weights = [rational(v) for v in data["objective"]]
    if len(weights) != n or sum(weights) != 0:
        raise ValueError("Objective must have one zero-total-mass weight per node")
    metric = [[gram[i][j] - curvature[i][j] for j in range(k)] for i in range(k)]
    width = n * (k + 1)
    rows, bounds, labels = [], [], []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            d = [nodes[j][a] - nodes[i][a] for a in range(k)]
            row = [F(0)] * width
            row[j], row[i] = F(1), F(-1)
            for a in range(k):
                row[n + i * k + a] = -d[a]
            rows.append(row)
            bounds.append(sum((d[a] * metric[a][b] * d[b]
                               for a in range(k) for b in range(k)), F(0)))
            labels.append({"kind": "support", "from": i, "to": j})
    for index, constraint in enumerate(data.get("slope_constraints", [])):
        coefficients = matrix(constraint["coefficients"])
        if len(coefficients) != n or any(len(row) != k for row in coefficients):
            raise ValueError("Slope coefficients must have shape (nodes, slice_dimension)")
        rows.append([F(0)] * n + [v for row in coefficients for v in row])
        bounds.append(rational(constraint["upper"]))
        labels.append({"kind": "slope", "index": index,
                       "name": constraint.get("name", str(index))})
    objective = weights + [F(0)] * (n * k)
    return {"nodes": nodes, "k": k, "n": n, "width": width,
            "gram": gram, "curvature": curvature, "metric": metric,
            "rows": rows, "bounds": bounds, "objective": objective, "labels": labels}


def values(items):
    return [rational(v) for v in items]


def feasible(rows, bounds, x):
    return len(x) == len(rows[0]) and all(dot(row, x) <= bound for row, bound in zip(rows, bounds))


def flow_geometry(problem, multipliers):
    k = problem["k"]
    xi = [[F(0)] * k for _ in range(k)]
    for multiplier, label in zip(multipliers, problem["labels"]):
        if label["kind"] != "support":
            continue
        i, j = label["from"], label["to"]
        d = [problem["nodes"][j][a] - problem["nodes"][i][a] for a in range(k)]
        for a in range(k):
            for b in range(k):
                xi[a][b] += multiplier * d[a] * d[b]
    deduction = sum((problem["curvature"][i][j] * xi[j][i]
                     for i in range(k) for j in range(k)), F(0))
    return xi, deduction


def verify(data, certificate):
    problem = compile_case(data)
    rows, bounds, objective = problem["rows"], problem["bounds"], problem["objective"]
    kind = certificate["kind"]
    if kind == "finite_bound":
        multipliers = values(certificate["multipliers"])
        if len(multipliers) != len(rows) or any(v < 0 for v in multipliers):
            raise ValueError("Dual multipliers have wrong length or negative entries")
        for j, target in enumerate(objective):
            if sum((multipliers[i] * rows[i][j] for i in range(len(rows))), F(0)) != target:
                raise ValueError("Exact dual cancellation failed")
        upper = dot(multipliers, bounds)
        if upper != rational(certificate["upper"]):
            raise ValueError("Claimed upper bound differs from the witness")
        xi, deduction = flow_geometry(problem, multipliers)
        if "flow_covariance" in certificate and matrix(certificate["flow_covariance"]) != xi:
            raise ValueError("Displayed flow covariance differs from the witness")
        if "curvature_deduction_for_this_flow" in certificate:
            if rational(certificate["curvature_deduction_for_this_flow"]) != deduction:
                raise ValueError("Displayed curvature deduction differs from the witness")
        exact_optimum = False
        if "primal" in certificate:
            x = values(certificate["primal"])
            if not feasible(rows, bounds, x) or dot(objective, x) != upper:
                raise ValueError("Exact primal feasibility or equality failed")
            exact_optimum = True
        return {"verified": True, "kind": kind, "upper": str(upper),
                "exact_lp_optimum": exact_optimum}
    if kind == "infeasible":
        multipliers = values(certificate["multipliers"])
        if len(multipliers) != len(rows) or any(v < 0 for v in multipliers):
            raise ValueError("Invalid Farkas multipliers")
        for j in range(problem["width"]):
            if sum((multipliers[i] * rows[i][j] for i in range(len(rows))), F(0)) != 0:
                raise ValueError("Farkas variable cancellation failed")
        if dot(multipliers, bounds) >= 0:
            raise ValueError("Farkas constant is not strictly negative")
        return {"verified": True, "kind": kind}
    if kind == "unbounded":
        x, ray = values(certificate["primal"]), values(certificate["ray"])
        if not feasible(rows, bounds, x):
            raise ValueError("Unboundedness witness has no feasible base")
        if len(ray) != problem["width"] or any(dot(row, ray) > 0 for row in rows):
            raise ValueError("Recession direction is invalid")
        if dot(objective, ray) <= 0:
            raise ValueError("Recession direction does not increase the objective")
        return {"verified": True, "kind": kind,
                "scope": "Unbounded finite geometry model; no algorithmic impossibility is implied"}
    raise ValueError("Unknown certificate kind")


def reconstruct(equalities, rhs, numerical):
    """Reconstruct a rational affine solution, then let the verifier decide."""
    import sympy as sp
    if len(numerical) == 0:
        return []
    variables = sp.symbols("v0:" + str(len(numerical)))
    if not equalities:
        return [F(str(float(v))).limit_denominator(10**8) for v in numerical]
    a = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row] for row in equalities])
    b = sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in rhs])
    solutions = sp.linsolve((a, b), variables)
    if solutions is sp.EmptySet or not solutions:
        raise ValueError("Numerical active set has no exact solution")
    expression = next(iter(solutions))
    assignments = {symbol: sp.Rational(F(str(float(numerical[i]))).limit_denominator(10**8))
                   for i, symbol in enumerate(variables)}
    return [F(str(v.subs(assignments))) for v in expression]


def primal_reconstruct(rows, bounds, numerical):
    active = [i for i, (row, bound) in enumerate(zip(rows, bounds))
              if abs(float(bound) - sum(float(a) * b for a, b in zip(row, numerical))) < 1e-7]
    return reconstruct([rows[i] for i in active], [bounds[i] for i in active], numerical)


def dual_reconstruct(rows, target, numerical):
    support = [i for i, v in enumerate(numerical) if v > 1e-9]
    if not support:
        candidate = [F(0)] * len(rows)
        if any(target):
            raise ValueError("Numerical dual support is empty")
        return candidate
    candidate = reconstruct([[rows[i][j] for i in support] for j in range(len(target))],
                            target, [numerical[i] for i in support])
    result = [F(0)] * len(rows)
    for i, v in zip(support, candidate):
        result[i] = v
    return result


def strings(items):
    return [str(v) for v in items]


def solve(data):
    import numpy as np
    from scipy.optimize import linprog
    p = compile_case(data)
    rows, bounds, objective = p["rows"], p["bounds"], p["objective"]
    a, b = np.array(rows, dtype=float), np.array(bounds, dtype=float)
    c = np.array(objective, dtype=float)
    result = linprog(-c, A_ub=a, b_ub=b, bounds=[(None, None)] * p["width"], method="highs")
    if result.status == 0:
        dual = dual_reconstruct(rows, objective, -result.ineqlin.marginals)
        certificate = {"kind": "finite_bound", "upper": str(dot(dual, bounds)),
                       "multipliers": strings(dual)}
        try:
            primal = primal_reconstruct(rows, bounds, result.x)
            if feasible(rows, bounds, primal) and dot(objective, primal) == dot(dual, bounds):
                certificate["primal"] = strings(primal)
        except ValueError:
            pass
        xi, deduction = flow_geometry(p, dual)
        certificate["flow_covariance"] = [strings(row) for row in xi]
        certificate["curvature_deduction_for_this_flow"] = str(deduction)
    elif result.status == 2:
        m = len(rows)
        find = linprog(np.array(bounds, dtype=float),
                       A_eq=np.vstack([a.T, np.ones(m)]),
                       b_eq=np.r_[np.zeros(p["width"]), 1.0], bounds=[(0, None)] * m, method="highs")
        if not find.success:
            raise ValueError("Numerical infeasibility has no reconstructed witness")
        # The zero target admits the all-zero solution; preserve the normalization
        # explicitly when reconstructing a Farkas witness.
        support = [i for i, v in enumerate(find.x) if v > 1e-9]
        part = reconstruct([[rows[i][j] for i in support] for j in range(p["width"])]
                           + [[F(1)] * len(support)], [F(0)] * p["width"] + [F(1)],
                           [find.x[i] for i in support])
        dual = [F(0)] * m
        for i, v in zip(support, part):
            dual[i] = v
        certificate = {"kind": "infeasible", "multipliers": strings(dual)}
    elif result.status == 3:
        base = linprog(np.zeros(p["width"]), A_ub=a, b_ub=b,
                       bounds=[(None, None)] * p["width"], method="highs")
        direction = linprog(-c, A_ub=a, b_ub=np.zeros(len(rows)),
                            bounds=[(-1, 1)] * p["width"], method="highs")
        if not base.success or not direction.success:
            raise ValueError("Could not find an exact unboundedness candidate")
        primal = primal_reconstruct(rows, bounds, base.x)
        ray_rows = rows + [[F(int(i == j)) for j in range(p["width"])] for i in range(p["width"])]
        ray_rows += [[-v for v in row] for row in ray_rows[len(rows):]]
        ray_bounds = [F(0)] * len(rows) + [F(1)] * (2 * p["width"])
        ray = primal_reconstruct(ray_rows, ray_bounds, direction.x)
        certificate = {"kind": "unbounded", "primal": strings(primal), "ray": strings(ray)}
    else:
        raise ValueError("Numerical search did not solve the model: " + result.message)
    certificate["verification"] = verify(data, certificate)
    certificate["assumptions"] = [
        "One common closed target and the stated curvature on a common convex window",
        "Slope constraints concern the specified chosen nearest anchors",
        "Exact finite-geometry sharpness requires the codimension/window conditions of C544",
        "No full operator graph, global curvature, or oracle interpolation is certified"]
    return certificate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("solve")
    search.add_argument("case", type=Path)
    search.add_argument("--output", type=Path)
    check = sub.add_parser("verify")
    check.add_argument("case", type=Path)
    check.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.case.read_text(), parse_float=str)
        if args.command == "solve":
            result = solve(data)
        else:
            result = verify(data, json.loads(args.certificate.read_text(), parse_float=str))
    except (ValueError, KeyError, TypeError, ZeroDivisionError, OSError) as exc:
        parser.exit(2, "No exact certificate accepted: " + str(exc) + "\n")
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.command == "solve" and args.output:
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
