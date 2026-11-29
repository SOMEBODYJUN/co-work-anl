"""Reproduce the B12 nonauthor review certificate with Python 3 and NumPy.

Run this file in its checked-out location. It verifies the input pins, replays
the two frozen verifiers in a temporary directory, and prints stable JSON.
The independent computations use no functions from either frozen verifier.
"""

import gzip
import hashlib
import itertools
import json
import math
import os
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


LINE = Path(__file__).resolve().parent
REPO = LINE.parents[3]
STUDIO = REPO / "research/runs/ultimate-boss3-20261129-independent/studio"
ARTIFACT_ID = "BOSS3-EVEN-RULING-TRANSLATIONS-AND-ABSOLUTE-ENDPOINT-COVERS-R12"
FREEZE = STUDIO / "freezes" / ARTIFACT_ID / (
    "8799820fc0729abc610d27fec5311118cbf81b38db659120e34cb7c9a8da4d14.json"
)
COLUMNS_SHA = "447d5541048fee765d4c274d517184ca54460d5b42fbdb0ad4e24f16788eccc3"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def file_references(value):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            yield value
        for item in value.values():
            yield from file_references(item)
    elif isinstance(value, list):
        for item in value:
            yield from file_references(item)


def verify_input_pins():
    assert digest(FREEZE.read_bytes()) == (
        "fc6f9d229cf1daef87405e7c3d997459c6c20ee018004bf459c573c301372bfa"
    )
    artifact_ref = read_json(FREEZE)["artifact_ref"]
    assert artifact_ref["revision_pin"] == (
        "1a5a501af94b0cf8576e8500aacaa93491c92c0532d10c65c5d7e0a4419b5775"
    )
    artifact = REPO / artifact_ref["path"]
    assert digest(artifact.read_bytes()) == (
        "dcb95b635691d0283148c563009ddc9666e22310d3aff2f4586c6a82e8985526"
    )
    immutable = REPO / read_json(artifact)["note_ref"]["path"]
    assert immutable.read_bytes() == (LINE / "round012.md").read_bytes()

    manifest12 = LINE / "round012_manifest.json"
    assert digest(manifest12.read_bytes()) == (
        "4663db0de673e5406e282d326b109245ad808655b85a3aed66e479cf0fc7eb84"
    )
    for path in (FREEZE, artifact, manifest12, LINE / "round011_manifest.json"):
        for ref in file_references(read_json(path)):
            raw = (REPO / ref["path"]).read_bytes()
            assert digest(raw) == ref["sha256"], ref
            assert len(raw) == ref.get("bytes", len(raw)), ref

    journal = (LINE / "journal.md").read_bytes()
    assert digest(journal[:44546]) == (
        "9488a9bc1dcde6c38997313c20beed9bcbfa4f45df64c975780d002d417b81f9"
    )
    assert digest(journal[:40490]) == (
        "2d3e0f0a226aca56014225ed7eee0678f6357f363072ab97b06e37aecd1a3594"
    )


def replay_frozen_verifiers():
    certificates = {}
    catalogs = {}
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="boss3-b13-review-") as directory:
        output = Path(directory)
        for number in (11, 12):
            stem = f"round{number:03d}"
            catalog = output / (stem + ".catalog")
            command = [sys.executable, str(LINE / (stem + "_verify.py")), "--catalog", str(catalog)]
            process = subprocess.run(command, cwd=output, env=environment, check=True, capture_output=True)
            assert process.stdout == (LINE / (stem + "_certificate.json")).read_bytes()
            certificates[number] = digest(process.stdout)
            catalogs[number] = catalog.read_bytes()

    compressed = (LINE / "round012_even_catalog.jsonl.gz").read_bytes()
    raw = gzip.decompress(compressed)
    assert raw == catalogs[12]
    assert len(raw) == 1575316
    assert digest(raw) == "378a9a3ed7f51ccb035ee09456e45474b811a239c0cc8884b55c7b2397149d9d"
    assert digest(catalogs[11]) == "6b8b0a6c0d21980120280c38690ce5dba7c3ba5e0995a84d6db5e1c387439900"
    records = [json.loads(line) for line in raw.splitlines()]
    assert len(records) == 9450
    return records, {
        "replayed_certificates_sha256": certificates,
        "replayed_b11_catalog_bytes": len(catalogs[11]),
        "replayed_b11_catalog_sha256": digest(catalogs[11]),
        "b12_compressed_catalog_sha256": digest(compressed),
        "b12_decompressed_catalog_bytes": len(raw),
        "b12_decompressed_catalog_sha256": digest(raw),
    }


def enumerate_surface_ball():
    """Meet four plus four integer coordinates on both exact sum and square."""
    vectors = defaultdict(list)
    for d in range(-8, 9):
        budget = d*d + 8
        bound = math.isqrt(budget)
        halves = defaultdict(list)
        for half in itertools.product(range(-bound, bound + 1), repeat=4):
            squares = sum(x*x for x in half)
            if squares <= budget:
                halves[sum(half), squares].append(half)
        for (total, squares), first_halves in halves.items():
            for norm in (0, 2, 4, 6, 8):
                second_halves = halves.get((3*d - total, d*d + norm - squares), [])
                vectors[norm].extend(
                    (d,) + first + second for first in first_halves for second in second_halves
                )
    return vectors


def catalog_types(vectors):
    norm_counts = {norm: len(points) for norm, points in vectors.items()}
    assert norm_counts == {0: 1, 2: 240, 4: 2160, 6: 6720, 8: 17520}
    norm_four = np.asarray(sorted(vectors[4]), dtype=np.int64)
    sign = np.array([-1] + [1]*8)
    residues = [sum((int(a) % 2) << j for j, a in enumerate(point)) for point in norm_four]
    keys = defaultdict(list)
    for i, point in enumerate(norm_four):
        partners = np.flatnonzero(norm_four @ (sign * point) == 2)
        assert len(partners) == 280
        for partner in partners:
            j = int(partner)
            keys[residues[i], residues[j]].append((i, j))
    assert len(keys) == 9450
    for pairs in keys.values():
        assert len(pairs) == 64
        differences = Counter(tuple(norm_four[i] - norm_four[j]) for i, j in pairs)
        assert len(differences) == 16 and set(differences.values()) == {4}

    norms_by_residue = defaultdict(list)
    for norm, points in vectors.items():
        for point in points:
            norms_by_residue[tuple(a % 3 for a in point)].append(norm)
    minima = Counter((min(ns), ns.count(min(ns))) for ns in norms_by_residue.values())
    assert minima == {(0, 1): 1, (2, 1): 240, (4, 1): 2160, (6, 3): 2240, (8, 9): 1920}
    return norm_four, keys, {
        "norm_ball_through_eight": norm_counts,
        "mod_three_minimum_multiplicity_class_count": [[n, m, minima[n, m]] for n, m in sorted(minima)],
        "old_group_secant_types": minima[8, 9] // 2,
        "ordered_norm_four_pairs_at_inner_product_two": sum(map(len, keys.values())),
        "residue_keys": len(keys),
        "normalized_lifts_per_key": 64,
        "distinct_differences_per_key": 16,
        "normalized_lifts_per_difference": 4,
    }


# Surface classes use dH - sum a_i E_i. The first eight exceptional coordinates
# of a vector perpendicular to F and O determine its simple-root coordinates.
SURFACE_FORM = np.diag([1] + [-1]*9)
surface_basis = np.eye(10, dtype=np.int64)
H = surface_basis[0]
E = [None] + [-surface_basis[j] for j in range(1, 10)]
O = E[9]
F = 3*H - sum(E[1:])
ROOTS = np.array([E[j] - E[j+1] for j in range(1, 8)] + [H - E[1] - E[2] - E[3]])
GRAM = -ROOTS @ SURFACE_FORM @ ROOTS.T
IDENTITY = np.eye(20, dtype=np.int64)
FIRST_RULING = H - E[1]
SECOND_RULING = 2*H - sum(E[j] for j in range(2, 6))


def surface_product(left, right):
    return int(left @ SURFACE_FORM @ right)


def root_coordinates(vector):
    residual = vector - vector[0]*ROOTS[7]
    return np.asarray([-sum(residual[1:j+1]) for j in range(1, 8)] + [vector[0]], dtype=np.int64)


def absolute(first=None, second=None, diagonal=0):
    zero = np.zeros(10, dtype=np.int64)
    return np.r_[zero if first is None else first, zero if second is None else second, diagonal]


def plane_coordinates(old):
    p, b, q = old[:3]
    first = (p+b)*O + old[3:11] @ ROOTS + (old[-1]+p+b+q)*F
    second = (q+b)*O + old[11:19] @ ROOTS
    return absolute(first, second, -b)


def old_coordinates(vector):
    first, second, diagonal = vector[:10], vector[10:20], int(vector[-1])

    def mw(divisor):
        degree = surface_product(divisor, F)
        return root_coordinates(divisor - degree*O - (surface_product(divisor, O) + degree)*F)

    p = surface_product(first, F) + diagonal
    q = surface_product(second, F) + diagonal
    k = surface_product(first, O) + surface_product(second, O) - diagonal
    return np.r_[p, -diagonal, q, mw(first), mw(second), k]


def slice_product(x, y, first_slice):
    left, right, dx = x[:10], x[10:20], x[-1]
    other_left, other_right, dy = y[:10], y[10:20], y[-1]
    ruling = FIRST_RULING if first_slice else SECOND_RULING
    if not first_slice:
        left, right = right, left
        other_left, other_right = other_right, other_left
    return (
        surface_product(ruling, left) * (surface_product(F, other_right) + dy)
        + surface_product(ruling, other_left) * (surface_product(F, right) + dx)
        + 2 * surface_product(right, other_right)
        + dy * surface_product(ruling, right) + dx * surface_product(ruling, other_right) - 2*dx*dy
    )


def prototype_translation(power):
    first = absolute(first=FIRST_RULING)
    second = absolute(second=SECOND_RULING)
    v = 2*(absolute(diagonal=1) - absolute(first=E[1]))
    v += sum(absolute(first=E[j]) for j in range(2, 6))
    v -= sum(absolute(second=E[j]) for j in range(6, 10))
    assert slice_product(v, v, True) == slice_product(v, v, False) == -8

    columns = []
    for standard in IDENTITY:
        x = plane_coordinates(standard)
        assert np.array_equal(old_coordinates(x), standard)
        h = slice_product(x, second, True)
        assert h == slice_product(x, first, False)
        base_second = power*slice_product(x, v, True) + 4*power*power*h
        base_first = power*slice_product(x, v, False) + 4*power*power*h
        columns.append(old_coordinates(x - power*h*v + base_first*first + base_second*second))
    return np.asarray(columns).T


def verify_words_and_columns(records, norm_four, keys):
    prototype = prototype_translation(1)
    inverse_prototype = prototype_translation(-1)
    square_prototype = prototype_translation(2)
    assert np.array_equal(prototype @ inverse_prototype, IDENTITY)
    assert np.array_equal(prototype @ prototype, square_prototype)
    alpha0 = root_coordinates(FIRST_RULING - 2*O - 2*F)
    beta0 = root_coordinates(SECOND_RULING - 2*O - 2*F)

    reflections = []
    for j in range(8):
        root_action = np.eye(8, dtype=np.int64)
        root_action[j, :] -= GRAM[j, :]
        reflection = IDENTITY.copy()
        reflection[3:11, 3:11] = root_action
        reflection[11:19, 11:19] = root_action
        reflections.append(reflection)

    column_hash = hashlib.sha256()
    maximum_length = 0
    for record, key in zip(records, sorted(keys)):
        assert tuple(record["residues"]) == key
        i, j = min(keys[key])
        assert np.array_equal(record["alpha"], norm_four[i])
        assert np.array_equal(record["beta"], norm_four[j])
        word = record["simple_reflections"]
        maximum_length = max(maximum_length, len(word))
        marking = IDENTITY.copy()
        inverse = IDENTITY.copy()
        for letter in word:
            reflection = reflections[letter - 1]
            marking = reflection @ marking
            inverse = inverse @ reflection
        assert np.array_equal(marking @ inverse, IDENTITY)
        alpha = marking[3:11, 3:11] @ alpha0
        beta = marking[11:19, 11:19] @ beta0
        assert np.array_equal((alpha @ ROOTS)[:9], norm_four[i])
        assert np.array_equal((beta @ ROOTS)[:9], norm_four[j])
        action = marking @ prototype @ inverse
        assert np.array_equal(action @ (marking @ inverse_prototype @ inverse), IDENTITY)
        assert np.array_equal(action @ action, marking @ square_prototype @ inverse)

        # Compare (7) with the conjugated two-slice calculation in all columns.
        degree = np.r_[4, 2, 4, -2*GRAM @ alpha, -2*GRAM @ beta, 4]
        linear = np.r_[0, 2, 0, beta, alpha, 1]
        quadratic = np.r_[8, 0, 8, 4*alpha, 4*beta, 0]
        closed = IDENTITY + np.outer(linear, degree) + np.outer(quadratic, degree + IDENTITY[1])
        assert np.array_equal(action, closed)
        for column in action.T:
            column_hash.update((",".join(map(str, column)) + "\n").encode("ascii"))

    assert column_hash.hexdigest() == COLUMNS_SHA
    return {
        "individually_replayed_plane_words": len(records),
        "maximum_word_length": maximum_length,
        "independently_conjugated_slice_columns": len(records)*len(IDENTITY),
        "column_sha256": column_hash.hexdigest(),
        "signed_inverse_and_square_matrices_checked_per_type": 2,
    }


def main():
    verify_input_pins()
    records, replay = replay_frozen_verifiers()
    norm_four, keys, census = catalog_types(enumerate_surface_ball())
    matrices = verify_words_and_columns(records, norm_four, keys)
    result = {"reviewed_manuscript_sha256": digest((LINE / "round012.md").read_bytes())}
    result.update(replay)
    result.update(census)
    result.update(matrices)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
