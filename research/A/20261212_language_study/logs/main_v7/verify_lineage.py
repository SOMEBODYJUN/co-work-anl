"""Verify the declared parent artifacts and actors for the frozen holdout routes."""

import json
import sys
from pathlib import Path

STUDY = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "logs" / "main_v6"))
from holdout_snapshot import load, snapshot


def verify():
    state = snapshot()
    artifacts = {
        (record["source_id"], record["arm"]): record for record in state["records"]
    }
    links_by_arm = dict.fromkeys(("m0", "m0_extra", "m1", "m2"), 0)
    for (sid, arm), record in artifacts.items():
        if not record["recorded_lock_matches"]:
            raise ValueError(f"Missing artifact lock: {record['path']}")
        if arm not in links_by_arm:
            continue
        content = load(STUDY / record["path"])
        if arm in ("m0", "m0_extra"):
            parent_arm = "primary" if arm == "m0" else "m0"
            parents = {parent_arm: (content["previous_path"], content["previous_sha"])}
        elif arm == "m1":
            parents = {"primary": (content["primary_path"], content["primary_sha256"])}
        else:
            parents = {
                first_arm: (details["path"], details["sha256"])
                for first_arm, details in content["input_first_refs"].items()
            }
            if set(parents) != {"primary", "independent"}:
                raise ValueError(f"Wrong first-read inputs for {sid}")
        for original_arm, locator in parents.items():
            parent = artifacts[(sid, original_arm)]
            if locator != (parent["path"], parent["sha256"]):
                raise ValueError(f"Parent path or SHA mismatch: {record['path']}")
            same_actor = parent["actor"] == record["actor"]
            expect_same_actor = arm in ("m0", "m0_extra")
            if same_actor != expect_same_actor:
                raise ValueError(f"Wrong reader for {record['path']}")
            links_by_arm[arm] += 1

    for sid, arm in artifacts:
        if arm != "reference":
            continue
        paired_actors = [
            artifacts[(sid, other_arm)]["actor"]
            for other_arm in ("primary", "independent", "m1", "m2")
            if (sid, other_arm) in artifacts
        ]
        if artifacts[(sid, arm)]["actor"] in paired_actors:
            raise ValueError(f"Reference reader overlaps a case's experimental arms: {sid}")
        if len(paired_actors) != len(set(paired_actors)):
            raise ValueError(f"Experimental roles overlap: {sid}")
    return {
        "method": "SHA and attributed-actor integrity, based on saved artifacts and locks",
        "files_by_arm": {name: info["files"] for name, info in state["by_arm"].items()},
        "checked_parent_links": links_by_arm,
        "combined_files": len(artifacts),
        "matching_publication_locks": sum(r["recorded_lock_matches"] for r in state["records"]),
        "located_quotes": sum(r["verified_quotes"] for r in state["records"]),
        "common_six_artifacts": len(state["common_six_artifacts"]),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
