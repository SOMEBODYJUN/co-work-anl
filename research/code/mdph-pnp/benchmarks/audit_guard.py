"""Independent read-only replay of default safeguards and charged NFE from JSONL."""
from argparse import ArgumentParser
from collections import Counter, deque
import json
import math
from pathlib import Path


def check(row):
    """Raise at the first inconsistent decision. An untested last proposal earns no credit."""
    method = row["method"].partition("@")[0]
    steps = row["history"]
    if not 0 < len(steps) == row["nfe"] <= row["limit"]:
        raise ValueError("NFE differs from charge log or exceeds limit")
    norms = deque(maxlen=3)
    pending = False
    previous_alpha = 0.
    initial = 0.
    total = Counter(rows=1, calls=len(steps))
    for i, step in enumerate(steps, 1):
        if step["nfe"] != i:
            raise ValueError(f"NFE {i}: discontinuous charge log")
        norm = step["residual"]
        finite = norm is not None and math.isfinite(norm)
        if finite and norm < 0:
            raise ValueError(f"NFE {i}: negative norm")
        if i == 1 and finite:
            initial = max(norm, 1e-6)
        reject = pending and (not finite or norm > 1.18 * max(norms))
        if step["rejected"] is not reject:
            raise ValueError(f"NFE {i}: expected rejected={reject}")
        if reject:
            if step["alpha"] is not None:
                raise ValueError(f"NFE {i}: rejected call generated new relaxation")
            total["rejected"] += 1
            pending = False
            previous_alpha = 0.
            norms.clear()
            continue
        if not finite or norm > 100 * initial:
            expected = "diverged" if finite else "nonfinite"
            if row["status"] != expected or i != len(steps) or step["alpha"] is not None:
                raise ValueError(f"NFE {i}: expected terminal {expected}")
            total[expected] += 1
            return total
        if previous_alpha > 2:
            total["validated_over2"] += 1
        norms.append(norm)
        alpha = step["alpha"]
        if method != "dpir" and (alpha is None or not math.isfinite(alpha) or alpha <= 0):
            raise ValueError(f"NFE {i}: missing or invalid relaxation")
        if method in ("mdph", "cap2", "hybrid", "hybrid2", "guard_off"):
            if not 1.2 <= alpha <= (2. if method in ("cap2","hybrid2") else 2.8):
                raise ValueError(f"NFE {i}: out-of-range adaptive relaxation")
        pending = method in ("hybrid","hybrid2") or (method in ("mdph", "cap2") and alpha > 1.8)
        previous_alpha = alpha or 0.
    if row["status"] != "budget" or len(steps) != row["limit"]:
        raise ValueError("unexplained early termination or incorrect return status")
    return total


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("results/runs"))
    args = parser.parse_args()
    files = sorted(args.root.glob("*/raw.jsonl"))
    if not files:
        parser.error("no run logs found")
    good = Counter()
    errors = 0
    for path in files:
        with path.open(encoding="utf8") as f:
            for number, line in enumerate(f, 1):
                row = {}
                try:
                    row = json.loads(line)
                    good.update(check(row))
                except (KeyError, TypeError, ValueError) as exc:
                    print(f"{path}:{number} {row.get('method')} {row.get('family')}"
                          f"[{row.get('index')}]: {exc}")
                    errors += 1
    print(json.dumps({"files": len(files), "errors": errors, "consistent": good}, sort_keys=True))
    return int(errors != 0)


if __name__ == "__main__":
    raise SystemExit(main())
