"""Replay exact A19/A20 receipts and two finite local tests. Run with Python 3."""

from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys


LINE = Path(__file__).resolve().parent
WORKSPACE = LINE.parent
REPO = WORKSPACE.parents[2]
RUN = REPO / "research/runs" / WORKSPACE.name
COMMIT = "3344da59991ed94f9ba711217b29c1d760badfa6"
FREEZES = {
    "A19": (
        "BOSS3-FOURFOLD-SUPPORTED-NU2-ABUNDANCE-AND-EXACT-GRAPH-MULTIPLICITY-R19",
        "ae96d1bb4a252162d039fc1467053e443b299c6c88014596945e19bf3d3e52a4",
        "5f4db79a68640f3c935c795c65551e215512301b5e807abe524402f010a8ef13",
    ),
    "A20": (
        "BOSS3-FOURFOLD-ARBITRARY-BOUNDARY-NUMERICAL-SEMIAMPLENESS-R20",
        "621f9791b61bec012f61a95f3944512e822006369954536a947449db8cf1d028",
        "c480d6be6fabdf9a8de9366c884e82739498dfcd79522e8b34159dc13612c593",
    ),
}


def fingerprint(data):
    return {"bytes": len(data), "sha256": sha256(data).hexdigest()}


def frozen_inputs():
    audited = {}
    for name, (artifact, revision, wrapper_sha) in FREEZES.items():
        path = RUN / "studio/freezes" / artifact / (revision + ".json")
        data = path.read_bytes()
        wrapper = json.loads(data)
        assert sha256(data).hexdigest() == wrapper_sha
        rows = []
        for ref in wrapper["content_refs"]:
            obs = fingerprint((REPO / ref["path"]).read_bytes())
            assert obs["sha256"] == ref["sha256"], ref["path"]
            rows.append({"path": ref["path"], **obs})
        aref = wrapper["artifact_ref"]
        assert any(r["path"] == aref["path"] and r["sha256"] == aref["sha256"] for r in rows)
        audited[name] = {"wrapper": fingerprint(data), "revision": revision, "refs": rows}
    manifest_path = WORKSPACE / "records/numerical-semiampleness-primary-input-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    source = Path(manifest["source_root"])
    if not source.is_dir():
        source = REPO.parent / "openai-math-primary"
    assert manifest["source_commit"] == COMMIT
    assert subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip() == COMMIT
    primary = []
    for entry in manifest["files"]:
        path = entry["path"]
        data = (source / path).read_bytes()
        blob = subprocess.check_output(["git", "-C", str(source), "show", COMMIT + ":" + path])
        assert data == blob and fingerprint(data) == {k: entry[k] for k in ("bytes", "sha256")}, path
        primary.append(entry)
    assert (len(audited["A19"]["refs"]), len(audited["A20"]["refs"]), len(primary)) == (17, 18, 46)
    return {"freezes": audited, "source_commit": COMMIT, "manifest": fingerprint(manifest_path.read_bytes()), "primary": primary}


def complete_chart_traces():
    # On a target chart the algebra has coordinates x_i^ell=u_i, h^ell=1.
    # Compute the literal matrix trace on its full monomial basis at four fibres.
    counts = {}
    for r in (1, 2):
        checked = 0
        for ell in (2, 3, 4):
            basis = list(product(range(ell), repeat=r + 1))
            degree = ell ** (r + 1)
            assert len(basis) == degree
            for coordinates in product((0, 2), repeat=r):
                rhs = (*coordinates, 1)
                for exponents in product(range(ell + 1), repeat=r + 1):
                    trace = 0
                    for monomial in basis:
                        powers = [divmod(a + b, ell) for a, b in zip(exponents, monomial)]
                        if tuple(rem for _, rem in powers) == monomial:
                            entry = 1
                            for value, (power, _) in zip(rhs, powers):
                                entry *= value ** power
                            trace += entry
                    expected = 0
                    if all(a % ell == 0 for a in exponents):
                        expected = degree
                        for value, a in zip(rhs, exponents):
                            expected *= value ** (a // ell)
                    assert trace == expected
                    checked += 1
        counts[str(r)] = checked
    return counts


def regular_cuts():
    # Coupled lifts x^2+s*y and y^3+s*(x+1), with a nonreduced central fibre.
    # Check both reduction orders at every critical monomial over C[s]/s^q.
    counts = {}
    for q in range(1, 7):
        @lru_cache(maxsize=None)
        def normal(i, j, k, prefer_x):
            if k >= q:
                return {}
            if i < 2 and j < 3:
                return {(i, j, k): 1}
            if i >= 2 and (prefer_x or j < 3):
                terms = [normal(i - 2, j + 1, k + 1, prefer_x)]
            else:
                terms = [normal(i + 1, j - 3, k + 1, prefer_x), normal(i, j - 3, k + 1, prefer_x)]
            answer = {}
            for term in terms:
                for monomial, coefficient in term.items():
                    answer[monomial] = answer.get(monomial, 0) - coefficient
            return {m: c for m, c in answer.items() if c}

        checked = 0
        for i, j, k in product(range(2, 9), range(3, 9), range(q)):
            assert normal(i, j, k, True) == normal(i, j, k, False)
            checked += 1
        basis = list(product(range(2), range(3), range(q)))
        for power in range(q + 1):
            surviving = [normal(i, j, k + power, True) for i, j, k in basis if k + power < q]
            assert len({next(iter(v)) for v in surviving}) == 6 * (q - power)
        counts[str(q)] = {"order_tests": checked, "vector_space_dimension": len(basis)}
    return counts


def main():
    result = frozen_inputs()
    result["line"] = {n: fingerprint((LINE / n).read_bytes()) for n in (
        "dispatch-round021.md", "round019.md", "round019-kernel-check.py",
        "round020.md", "round020-graph-check.py", Path(__file__).name,
    )}
    journal = (LINE / "journal.md").read_bytes()
    result["prefixes"] = {str(n): fingerprint(journal[:n]) for n in (48042, 50921)}
    assert result["prefixes"]["50921"]["sha256"] == "d220d7de31d54b8bfdf6c8dd3567932de525be04d0d36b12ced05744b318708b"
    assert result["prefixes"]["48042"]["sha256"] == "bd284a373d99f783d419d9f9b80cb74fba76432b7fe54363d3516e003b62c70f"
    result["replays"] = {
        n: subprocess.check_output([sys.executable, str(LINE / n)], text=True).splitlines()
        for n in ("round019-kernel-check.py", "round020-graph-check.py")
    }
    result["chart_multiplication_traces_by_base_dimension"] = complete_chart_traces()
    result["two_coupled_cuts_by_thickness"] = regular_cuts()
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
