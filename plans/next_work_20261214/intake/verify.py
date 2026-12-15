"""Read-only intake checks; this does not validate future research capabilities."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / "plans/next_work_20261214"
PACKAGE = PLAN / "package"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    receipt = json.loads((PLAN / "received_files.json").read_text())
    for item in receipt["files"]:
        path = PACKAGE / item["path"]
        assert path.is_file(), str(path)
        assert path.stat().st_size == item["bytes"], str(path)
        assert digest(path) == item["sha256"], str(path)
    assert len(receipt["files"]) == 605
    internal = 0
    for line in (PACKAGE / "SHA256SUMS.txt").read_text().splitlines():
        if line.strip():
            expected, name = line.split(maxsplit=1)
            assert digest(PACKAGE / name.lstrip("* ")) == expected, name
            internal += 1
    assert internal == 604

    with (PLAN / "TASK_CLAIMS.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    with (PACKAGE / "TASK_CLAIMS.csv").open(encoding="utf-8-sig", newline="") as f:
        originals = list(csv.DictReader(f))
    assert rows == json.loads((PLAN / "TASK_INDEX.json").read_text())
    assert len(rows) == len(originals) == 15
    assert len({r["task_id"] for r in rows}) == 15
    for row, old in zip(rows, originals):
        for key in ("task_id", "title", "owner_role", "dependencies", "required_artifacts", "prompts"):
            assert row[key] == old[key], (row["task_id"], key)
        dispatch = json.loads((ROOT / row["dispatch_manifest"]).read_text())
        assert dispatch["task_id"] == row["task_id"]
        assert dispatch["owner_role"] == row["owner_role"]
        assert dispatch["dependencies"] == row["dependencies"]
        for path in dispatch["full_prompts"] + dispatch["common_background"]:
            assert (ROOT / path).is_file(), path
        for item in dispatch["known_inputs"]:
            assert digest(ROOT / item["path"]) == item["sha256_at_intake"], item["path"]
        if row["task_id"] != "C00":
            assert row["status"] in ("queued", "ready")
            assert row["claimed_by"] == ""
            assert dispatch["started"] is False
            assert row["capability_status"] == row["expansion_status"] == "not_assessed"

    manifest = json.loads((PLAN / "input_manifest.json").read_text())
    for item in manifest["paths"]:
        assert digest(ROOT / item["path"]) == item["sha256"], item["path"]
    for actor in ("Boss1", "Boss2"):
        workspace = ROOT / "archives/college-analysis/workspaces" / actor
        profile = json.loads((workspace / "workspace.json").read_text())
        assert profile["actor"] == actor
        assert profile["save"] == "college-analysis"
        for name in ("TASK.md", "journal.md"):
            assert "plans/next_work_20261214" in (workspace / name).read_text()

    print(json.dumps({
        "received_files": 605,
        "internal_checksums": internal,
        "active_tasks": len(rows),
        "dispatch_manifests": len(rows),
        "persistent_workspaces": ["Boss1", "Boss2"],
        "future_tasks_claimed": 0,
        "errors": [],
        "scope": "original bytes, active task routing, real inputs and workspace pointers; no research capability acceptance",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
