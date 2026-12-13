"""Summarize source-paired finite coverage and recorded route costs."""
import argparse
import json
from pathlib import Path
import sys

STUDY = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "logs/main_v6"))
from holdout_snapshot import ARMS, ROUTES, load, sha, snapshot, summary


def summarize():
    sources = list(load(STUDY / "protocol/HOLDOUT_FREEZE_v3.json")["holdout_input_file_hashes"])
    inventory = snapshot()
    artifacts = {(item["source_id"], item["arm"]): item for item in inventory["records"]}
    verdicts = {}
    for directory in ("holdout_eval_v8", "main_v8/adjudication", "main_v9/adjudication"):
        folder = STUDY / "analysis" / directory
        for path in sorted(folder.glob("*.json")):
            verdict = load(path)
            sid = verdict["source_id"]
            if sid in verdicts or sources[verdict["position"] - 1] != sid:
                raise ValueError(f"Duplicate or out-of-order verdict: {path}")
            if sha(STUDY / verdict["original"]["path"]) != verdict["original"]["sha256"]:
                raise ValueError(f"Original changed after adjudication: {path}")
            locked = {item["arm"]: item["sha256"] for item in verdict["locked_artifacts"]}
            needed = set(ARMS) - ({"m0", "m0_extra"} if verdict["position"] == 2 else set())
            if needed != {arm for arm, grade in verdict["coverage"].items() if grade is not None}:
                raise ValueError(f"Missing marks or unexpected stages: {path}")
            for arm in (*needed, "reference"):
                record = artifacts[(sid, arm)]
                if not record["recorded_lock_matches"] or record["sha256"] != locked.get(arm):
                    raise ValueError(f"Unverified input to adjudication: {sid} {arm}")
            for grade in verdict["coverage"].values():
                if grade is None:
                    continue
                marks = grade["targets"]
                if (len(marks) != verdict["targets"] or set(marks) - set("10p")
                        or grade["covered"] != marks.count("1") or grade["partial"] != marks.count("p")):
                    raise ValueError(f"Inconsistent marks: {path}")
            verdicts[sid] = verdict

    paired = [sid for sid in sources if sid in verdicts and sid in inventory["common_six_artifacts"]]
    totals = {}
    for arm in ARMS:
        grades = [verdicts[sid]["coverage"][arm] for sid in paired]
        delta = [grade["covered"] - verdicts[sid]["coverage"]["primary"]["covered"]
                 for sid, grade in zip(paired, grades)]
        totals[arm] = {
            "covered": sum(grade["covered"] for grade in grades),
            "partial": sum(grade["partial"] for grade in grades),
            "sources_above_primary": sum(value > 0 for value in delta),
            "sources_tied_primary": sum(value == 0 for value in delta),
            "sources_below_primary": sum(value < 0 for value in delta),
        }
    comparisons = {}
    for earlier, later in (("independent", "m2"), ("m0_extra", "m2"), ("m1", "m2")):
        changes = {"gained_full_targets": 0, "lost_full_targets": 0,
                   "sources_above_earlier": 0, "sources_tied_earlier": 0, "sources_below_earlier": 0}
        for sid in paired:
            grades = verdicts[sid]["coverage"]
            old, new = grades[earlier]["targets"], grades[later]["targets"]
            changes["gained_full_targets"] += sum(a != "1" and b == "1" for a, b in zip(old, new))
            changes["lost_full_targets"] += sum(a == "1" and b != "1" for a, b in zip(old, new))
            delta = new.count("1") - old.count("1")
            changes["sources_above_earlier"] += delta > 0
            changes["sources_tied_earlier"] += delta == 0
            changes["sources_below_earlier"] += delta < 0
        comparisons[f"{earlier}_to_{later}"] = changes
    return {
        "frozen_sources": len(sources),
        "adjudicated_sources": [sid for sid in sources if sid in verdicts],
        "all_routes_paired": paired,
        "adjudicated_without_all_routes": [sid for sid in sources if sid in verdicts and sid not in paired],
        "still_to_adjudicate": [sid for sid in sources if sid not in verdicts],
        "paired_finite_targets": sum(verdicts[sid]["targets"] for sid in paired),
        "finite_coverage": totals,
        "paired_finite_changes": comparisons,
        "files_by_arm": {arm: info["files"] for arm, info in inventory["by_arm"].items()},
        "same_source_route_costs": {
            name: summary([artifacts[sid, arm] for sid in paired for arm in arms])
            for name, arms in ROUTES.items()
        },
        "tokens": None,
        "price": None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    report = json.dumps(summarize(), ensure_ascii=False, indent=2) + "\n"
    if args.save:
        with args.save.open("x", encoding="utf-8") as output:
            output.write(report)
    print(report, end="")
