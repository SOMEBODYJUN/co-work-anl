"""Verify and replay the three public QPLIB grid quadratic programs."""

import argparse
import hashlib
from math import isclose, sqrt
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory

SHA256 = {
    "QPLIB_8790": "e9605d515f9e4eb89634fdb0a8ee0561489b11997ad2402668fa36ddfef6d2ac",
    "QPLIB_8792": "8b0555d0468fadae11441875b31eeeae774e7974772994f592af23ef28bad962",
    "QPLIB_8991": "fc5257b9a21edda9f80a7c0ef8ac42151523a68b5be5e7eb26348b6a9dcb3db5",
}


def convert(source, directory):
    content = source.read_bytes()
    lines = iter(content.decode().splitlines())

    def fields():
        return next(lines).partition("#")[0].split()

    name = fields()[0]
    if name not in SHA256 or hashlib.sha256(content).hexdigest() != SHA256[name]:
        raise ValueError(f"Public instance does not match its pinned bytes: {source}")
    assert fields() == ["CCB"] and fields() == ["minimize"]
    n, entries = int(fields()[0]), int(fields()[0])
    side = round(sqrt(n))
    assert side**2 == n
    diagonal, edges = {}, set()
    columns = [[] for _ in range(n)]
    for _ in range(entries):
        lower, upper, raw_value = fields()
        row, column, value = int(upper) - 1, int(lower) - 1, float(raw_value)
        assert 0 <= row <= column < n
        if row == column:
            assert row not in diagonal
            diagonal[row] = value
        else:
            assert value == -1 and (row, column) not in edges
            first_i, first_j = divmod(row, side)
            last_i, last_j = divmod(column, side)
            assert abs(first_i - last_i) + abs(first_j - last_j) == 1
            edges.add((row, column))
        columns[column].append((row, value))
    assert len(edges) == 2 * side * (side - 1) and len(diagonal) == n
    for row, value in diagonal.items():
        i, j = divmod(row, side)
        missing = (i == 0) + (i + 1 == side) + (j == 0) + (j + 1 == side)
        assert 4 - missing / 2 <= value <= 4

    def vector():
        values = [float(fields()[0])] * n
        for _ in range(int(fields()[0])):
            index, value = fields()
            values[int(index) - 1] = float(value)
        return values

    linear = vector()
    constant, infinity = float(fields()[0]), float(fields()[0])
    lower, upper = vector(), vector()
    modulus = 2 / (side * (side + 1))
    output = directory / f"{name}.txt"
    with output.open("w") as stream:
        print(n, entries, modulus, 8, constant, file=stream)
        for column in columns:
            print(len(column), file=stream)
            for row, value in sorted(column):
                print(row, value, file=stream)
        for cost, low, high in zip(linear, lower, upper, strict=True):
            print(cost, -1e20 if low <= -0.99 * infinity else low,
                  1e20 if high >= 0.99 * infinity else high, file=stream)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build_dir", type=Path)
    parser.add_argument("instances", type=Path, nargs=3)
    args = parser.parse_args()
    binary = args.build_dir.resolve() / "qplib_probe"
    with TemporaryDirectory(dir=args.build_dir) as tmp:
        files = [convert(path, Path(tmp)) for path in args.instances]
        assert {file.stem for file in files} == SHA256.keys()
        for file in files:
            print(file.stem)
            results = []
            for mode in ("0", "1"):
                run = check_output([str(binary), mode, str(file), "1e7", "1e4"], text=True)
                print(run.strip())
                metrics = dict(item.split("=", 1) for item in run.split() if "=" in item)
                assert int(metrics["status"]) == 1 and float(metrics["KKT"]) < 1e-8
                assert int(metrics["fallback"]) == 0
                results.append(float(metrics["objective"]))
            assert isclose(*results, rel_tol=1e-9, abs_tol=1e-9)


if __name__ == "__main__":
    main()
