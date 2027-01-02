"""Check design references and plan consistency; does not validate agent behavior."""
from __future__ import annotations

from graphlib import TopologicalSorter
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def main():
    design = ROOT / "design"
    reqs = json.loads((design / "REQUIREMENTS.json").read_text())["requirements"]
    decisions = json.loads((design / "DECISIONS.json").read_text())["decisions"]
    tasks = json.loads((design / "IMPLEMENTATION.json").read_text())["tasks"]
    groups = [reqs, decisions, tasks]
    for group in groups:
        ids = [item["id"] for item in group]
        assert len(ids) == len(set(ids)), "duplicate ID"
    required = {x["id"] for x in reqs}
    for name, group in (("decisions", decisions), ("implementation", tasks)):
        mapped = {key for x in group for key in x["requirement_ids"]}
        assert mapped == required, (name, "missing", sorted(required - mapped), "unknown", sorted(mapped-required))
    task_ids = {x["id"] for x in tasks}
    for task in tasks:
        assert set(task["depends_on"]) <= task_ids, task["id"]
        assert task["state"] in ("not_implemented", "not_authorized_not_implemented")
    order = list(TopologicalSorter({x["id"]: x["depends_on"] for x in tasks}).static_order())
    by_id = {x["id"]: x for x in tasks}
    assert "ENG-13" in by_id["ENG-12"]["depends_on"], "release must depend on runtime control"
    assert not by_id["ENG-15"]["required_for_current_mode"], "optional service is not a Work dependency"
    for task in tasks:
        if task["required_for_current_mode"]:
            assert all(by_id[k]["required_for_current_mode"] for k in task["depends_on"])
    matrix = (design / "VALIDATION.md").read_text()
    mapped = set(re.findall(r"\bR\d{2}\b", matrix))
    assert required <= mapped, sorted(required-mapped)
    missing = []
    for path in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if "://" in link or link.startswith("#"):
                continue
            target = path.parent / link.split("#")[0]
            if not target.exists():
                missing.append([str(path.relative_to(ROOT)), link])
    assert not missing, missing
    print(json.dumps({"scope": "static_design_integrity_only", "requirements": len(reqs),
        "decisions": len(decisions), "implementation_tasks": len(tasks),
        "plan_acyclic": True, "reference_coverage": True,
        "order": order, "runtime_acceptance": "not_executed"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
