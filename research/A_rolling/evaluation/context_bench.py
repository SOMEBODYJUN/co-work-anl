"""Reproduce structural before/after context measurements on a DB copy."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

REPO = Path(__file__).resolve().parents[3]


def measure(path):
    text = path.read_text(encoding="utf-8")
    return {"chars": len(text), "lines": len(text.splitlines()), "bytes": path.stat().st_size}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--approved", required=True, type=Path)
    p.add_argument("--baseline", required=True, type=Path)
    p.add_argument("--work", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    root = args.work.resolve()
    if root.exists():
        raise SystemExit("Use an unused work directory")
    shutil.copytree(args.approved, root)
    # The approved input is read-only; apply current source to a separate copy.
    approved_files = [x.relative_to(root) for x in root.rglob("*") if x.is_file()]
    for relative in approved_files:
        if "state" not in relative.parts and relative.name != "PACKAGE_MANIFEST.json" and (REPO / relative).is_file():
            shutil.copyfile(REPO / relative, root / relative)
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    records = []

    def call(label, command, expected=0):
        result = subprocess.run(command, cwd=root, capture_output=True, text=True)
        for stream in ("stdout", "stderr"):
            (out / (label + "." + stream + ".txt")).write_text(getattr(result, stream), encoding="utf-8")
        records.append({"label": label, "command": command, "exit": result.returncode, "expected": expected})
        assert result.returncode == expected, (label, result.stderr)
        return result.stdout

    module = root / "research/A_rolling"
    tool = module / "knowledge.py"
    db = module / "state/knowledge.sqlite"
    before_db = hashlib.sha256(db.read_bytes()).hexdigest()
    prefix = [sys.executable, str(tool), "--db", str(db)]
    for mode in ("startup", "periodic"):
        call(mode, [sys.executable, str(module / "refresh_context.py"), "--db", str(db),
                    "--mode", mode, "--out", str(module / (mode + ".json"))])
    run = module / "state/bench_queue"
    call("prepare", prefix + ["prepare-round", "--out", str(run)])
    for role in ("research", "review"):
        if role == "review":
            with (run / "research.md").open("a", encoding="utf-8") as f:
                f.write("\nSynthetic structural fixture only; no model reading or judgment claimed.\n")
            call("finish", prefix + ["finish-research", "--run", str(run)])
        call(role, prefix + ["packet", "--repo", str(root), "--run", str(run), "--role", role,
                             "--stage", "formal", "--out", str(run / "packets" / role)])
    baseline = args.baseline.resolve()
    old_root = baseline / "copy"
    pairs = {
        "startup": (old_root / "research/A_rolling/state/startup.md", module / "startup.md"),
        "periodic": (old_root / "research/A_rolling/state/periodic.md", module / "periodic.md"),
    }
    for role in ("research", "review"):
        for name in ("first_read", "context"):
            pairs[role + "_" + name] = (
                old_root / "research/A_rolling/state/test_queue/packets" / role / (name + ".md"),
                run / "packets" / role / (name + ".md"))
    comparisons = {}
    for name, (old, new) in pairs.items():
        comparisons[name] = {"before": measure(old), "after": measure(new)}
        # Normalize only machine locations so the diff highlights real content.
        left = old.read_text().replace(str(old_root), "${REPO}")
        right = new.read_text().replace(str(root), "${REPO}")
        diff = difflib.unified_diff(left.splitlines(), right.splitlines(), fromfile="before", tofile="after")
        (out / (name + ".diff")).write_text("\n".join(diff) + "\n", encoding="utf-8")
    methods = {}
    for relative in ("research/A_rolling/context/RESEARCH_GUIDE.md",
                     "research/knowledge_transfer/06_现实推断操作.md", "research/knowledge_transfer/07_Claim判断传承.md"):
        methods[relative] = (args.approved / relative).read_bytes() == (root / relative).read_bytes()
    assert all(methods.values())
    old_common=(args.approved/"research/A_rolling/prompts/common.md").read_text()
    new_common=(root/"research/A_rolling/prompts/common.md").read_text()
    (out/"common.diff").write_text("\n".join(difflib.unified_diff(old_common.splitlines(),new_common.splitlines(),fromfile="approved",tofile="current"))+"\n")
    assert hashlib.sha256(db.read_bytes()).hexdigest() == before_db
    report = {"comparisons": comparisons, "commands": records, "methods_byte_identical_to_approved": methods,
              "database_unchanged": True, "note": "Structural synthetic fixture only. Live model trials are separate."}
    (out / "comparison.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"comparisons": comparisons, "exits": [x["exit"] for x in records]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
