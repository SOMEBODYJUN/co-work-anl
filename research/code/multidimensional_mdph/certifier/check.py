#!/usr/bin/env python3
"""Exercise exact certificates, malformed claims, and curvature assumptions."""
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

import mdph_certify as m


ROOT = Path(__file__).resolve().parent
CASES = {
    "simplex_2d": "5/18", "simplex_3d": "51/160", "simplex_4d": "46/125",
    "slope_bound": "5/2", "unbounded": None, "infeasible": None,
}


def rejected(call):
    try:
        call()
    except (ValueError, ZeroDivisionError):
        return
    raise AssertionError("An invalid certificate or input was accepted")


def main():
    rows = []
    for name, bound in CASES.items():
        data = json.loads((ROOT / (name + ".json")).read_text())
        saved = json.loads((ROOT / (name + ".certificate.json")).read_text())
        found = m.solve(data)
        assert m.verify(data, saved)["verified"]
        assert m.verify(data, found)["verified"]
        if bound is not None:
            assert saved["upper"] == found["upper"] == bound
            assert saved["verification"]["exact_lp_optimum"]
            assert found["verification"]["exact_lp_optimum"]
            tampered = deepcopy(saved)
            tampered["upper"] = str(Fraction(bound) - 1)
            rejected(lambda: m.verify(data, tampered))
            tampered = deepcopy(saved)
            tampered["flow_covariance"][0][0] = "999"
            rejected(lambda: m.verify(data, tampered))
            tampered = deepcopy(saved)
            tampered["multipliers"][0] = "-1"
            rejected(lambda: m.verify(data, tampered))
        rows.append({"case": name, **found["verification"]})
    data = json.loads((ROOT / "simplex_2d.json").read_text())
    bad = deepcopy(data)
    bad["objective"][0] = 7
    rejected(lambda: m.compile_case(bad))
    bad = deepcopy(data)
    bad["curvature"] = [[1, 2], [2, 1]]
    rejected(lambda: m.compile_case(bad))
    bad = deepcopy(data)
    bad["gram"] = [[1, 1], [1, 1]]
    rejected(lambda: m.compile_case(bad))
    rejected(lambda: m.rational(0.1))
    assert m.rational(json.loads("1.00000000000000000001", parse_float=str)) > 1
    assert m.rational(json.loads("1e-400", parse_float=str)) > 0
    # -S omits site packages: verification remains independent of SciPy/SymPy.
    exact = subprocess.run([sys.executable, "-S", str(ROOT / "mdph_certify.py"), "verify",
                            str(ROOT / "simplex_4d.json"),
                            str(ROOT / "simplex_4d.certificate.json")],
                           capture_output=True, text=True, check=True)
    assert json.loads(exact.stdout)["exact_lp_optimum"]
    print(json.dumps({"checks": rows, "tamper_rejections": 15,
                      "binary_float_input_rejected": True,
                      "decimal_tokens_preserved": True,
                      "standard_library_verifier": True}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
