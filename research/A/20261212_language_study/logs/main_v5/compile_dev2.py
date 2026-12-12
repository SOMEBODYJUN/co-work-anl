"""Reproduce the finite dev2 comparison; coverage is not an accuracy score."""
import datetime
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ARMS = ("primary", "independent", "m0", "m0_extra", "m1", "m2")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compile_results():
    ids = [x["source_id"] for x in json.loads(
        (BASE / "protocol/materials.json").read_text())["materials"] if x["phase"] == "dev2"]
    files = []
    for folder in ("dev2_eval_v4", "dev2_eval_v5_group1", "dev2_eval_v5_group2"):
        files.extend(sorted((BASE / "analysis" / folder).glob("verdict_*.json")))
    rows = {}
    for path in files:
        item = json.loads(path.read_text())
        sid = item["source_id"]
        if sid in rows:
            raise ValueError(f"Duplicate verdict for {sid}")
        if sid not in ids:
            raise ValueError(f"Non-dev2 source: {sid}")
        for arm, record in item["arms"].items():
            assert digest(BASE / record["path"]) == record["sha256"], (sid, arm)
        rows[sid] = {"path": str(path.relative_to(BASE)), "sha256": digest(path), **item}
    if set(ids) != set(rows):
        raise ValueError(f"Missing verdicts: {set(ids) - set(rows)}")
    counts = {arm: {mark: 0 for mark in ("+", "~", "-")} for arm in ARMS}
    for row in rows.values():
        for arm, values in row["coverage_by_arm"].items():
            for value in values.values():
                if value not in counts[arm]:
                    raise ValueError((row["source_id"], arm, value))
                counts[arm][value] += 1
    return {"utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "scope": "24 purpose-selected dev2 materials; informed development adjudication. Counts concern the finite reference distinctions only, not whole-document accuracy, exhaustive recall, population rates or independent mechanism effects. Full findings preserve errors outside the reference and errors retained in secondary fields.",
            "source_count": len(rows), "finite_reference_counts": counts,
            "rows": [rows[sid] for sid in ids], "tokens": None, "price": None}


if __name__ == "__main__":
    result = compile_results()
    output = BASE / "analysis/dev2_comparison_v5.json"
    with output.open("x") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"source_count": result["source_count"],
                      "finite_reference_counts": result["finite_reference_counts"]}))
