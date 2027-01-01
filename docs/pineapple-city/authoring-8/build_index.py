"""Index and check design documents; this does not run or validate the game."""
from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "legacy": "legacy-production-8.json",
    "surface": "surface-production-8.json",
    "frontier": "frontier-production-8.json",
}


def read_json(name):
    def reject_constant(value):
        raise ValueError(f"Non-finite JSON number: {value}")

    result = json.loads((ROOT / name).read_text(), parse_constant=reject_constant)

    def check_numbers(value):
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"Non-finite JSON number in {name}")
        if isinstance(value, dict):
            for child in value.values():
                check_numbers(child)
        elif isinstance(value, list):
            for child in value:
                check_numbers(child)

    check_numbers(result)
    return result


def resolve(record, cache):
    if "$ref" not in record:
        return record
    name, pointer = record["$ref"].split("#", 1)
    if name not in cache:
        cache[name] = read_json(name)
    value = cache[name]
    for part in pointer.strip("/").split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def ids_below(value):
    found = set()
    if isinstance(value, dict):
        if isinstance(value.get("id"), str):
            found.add(value["id"])
        for child in value.values():
            found.update(ids_below(child))
    elif isinstance(value, list):
        for child in value:
            found.update(ids_below(child))
    return found


def expected_group(scene_id):
    if scene_id.startswith("S6-"):
        return "surface"
    if scene_id.startswith("F6-"):
        return "frontier"
    return "legacy"


def build():
    source = read_json("scene-manifests-7.json")
    details = read_json("detailed-scenes-7.json")
    archetypes = read_json("interaction-archetypes-7.json")
    prototypes = {entry["id"]: entry for entry in archetypes["archetypes"]}
    cache = {"detailed-scenes-7.json": details}
    old = {entry["id"]: entry for entry in source["scenes"]}
    old_actions = {a["id"] for s in details["scenes"] for a in s["interactions"]}
    old_action_targets = {a["id"]: set(a["targets"])
                         for s in details["scenes"] for a in s["interactions"]}
    errors, rows, seen_scenes, referenced_actions = [], [], set(), set()
    all_actions = set()
    traced_targets = {}
    totals = Counter()
    groups = {}

    for group, filename in GROUPS.items():
        document = read_json(filename)
        if document.get("status") != "paper-selected-unvalidated":
            errors.append(f"{filename}: incorrect validation status")
        group_counts = Counter()
        for position, scene in enumerate(document["scenes"]):
            sid = scene["id"]
            label = f"{filename}:{sid}"
            if sid in seen_scenes or sid not in old:
                errors.append(f"{label}: duplicate or unknown scene")
                continue
            seen_scenes.add(sid)
            if expected_group(sid) != group:
                errors.append(f"{label}: wrong group")
            original = old[sid]
            if scene.get("status") != "paper-selected-unvalidated":
                errors.append(f"{label}: incorrect validation status")
            for field in ("frame", "layout", "fixedObjects", "decorative", "interactions",
                          "assetTasks", "acceptanceCases", "decisions", "continuity", "status"):
                if not scene.get(field):
                    errors.append(f"{label}: empty {field}")
            bounds = scene["layout"].get("bounds", {})
            if not all(k in bounds and isinstance(bounds[k], list) and len(bounds[k]) == 3
                       for k in ("min", "max")):
                errors.append(f"{label}: invalid bounds")
            elif any(a >= b for a, b in zip(bounds["min"], bounds["max"])):
                errors.append(f"{label}: inverted bounds")
            for field in ("surfaces", "portals", "routes"):
                if not scene["layout"].get(field):
                    errors.append(f"{label}: no layout {field}")

            original_fixed = [resolve(r, cache) for r in original["fixedObjects"]]
            original_slots = [resolve(r, cache) for r in original["dynamicSlots"]]
            fixed = {entry["id"]: entry for entry in scene["fixedObjects"]}
            slots = {entry["id"]: entry for entry in scene["dynamicSlots"]}
            if len(fixed) != len(scene["fixedObjects"]) or len(slots) != len(scene["dynamicSlots"]):
                errors.append(f"{label}: repeated object or slot ID")
            for name, expected, actual in (("fixed", original_fixed, fixed),
                                          ("slots", original_slots, slots)):
                if {x["id"] for x in expected} != set(actual):
                    errors.append(f"{label}: {name} IDs differ from source")
            required, enabled = set(), set()
            for entry in original_fixed:
                required.update((entry["id"], cap) for cap in entry["capabilities"])
            for entry in original_slots:
                required.update((entry["id"], cap)
                                for cap in entry.get("binding", {}).get("capabilities", []))
            for entry in list(fixed.values()) + list(slots.values()):
                module = entry if "archetype" in entry else entry.get("binding", {})
                capabilities = module.get("capabilities", [])
                enabled.update((entry["id"], cap) for cap in capabilities)
                if module:
                    module_ids = [module["archetype"]] + [c["archetype"]
                                  for c in module.get("components", [])]
                    if any(i not in prototypes for i in module_ids):
                        errors.append(f"{label}:{entry['id']}: unknown module")
                    else:
                        allowed = set().union(*(set(prototypes[i]["capabilities"])
                                                for i in module_ids))
                        if not set(capabilities) <= allowed:
                            errors.append(f"{label}:{entry['id']}: invalid capability")
            if required - enabled:
                errors.append(f"{label}: source capabilities removed")

            geometry = ids_below(scene["layout"]) | ids_below(scene["fixedObjects"]) | ids_below(scene["dynamicSlots"])
            acceptance_ids = {case["id"] for case in scene["acceptanceCases"]}
            if len(acceptance_ids) != len(scene["acceptanceCases"]):
                errors.append(f"{label}: repeated acceptance ID")
            action_ids = {action["id"] for action in scene["interactions"]}
            actual = set()
            for action in scene["interactions"]:
                aid = action["id"]
                if aid in all_actions:
                    errors.append(f"{label}: duplicate action {aid}")
                all_actions.add(aid)
                key = (action["targetId"], action["capability"])
                actual.add(key)
                if key not in enabled:
                    errors.append(f"{label}:{aid}: action not enabled")
                if action.get("ruleRef") not in prototypes:
                    errors.append(f"{label}:{aid}: unknown rule")
                for field in ("geometryRefs", "input", "preconditions", "phases", "commit",
                              "cancel", "failure", "feedback", "persistence", "dogSolo", "acceptanceRefs"):
                    if not action.get(field):
                        errors.append(f"{label}:{aid}: empty {field}")
                if set(action.get("geometryRefs", [])) - geometry:
                    errors.append(f"{label}:{aid}: unresolved geometry")
                if set(action.get("acceptanceRefs", [])) - acceptance_ids:
                    errors.append(f"{label}:{aid}: unresolved acceptance")
                refs = action.get("sourceActionRef", [])
                if not isinstance(refs, list):
                    errors.append(f"{label}:{aid}: sourceActionRef must be array")
                else:
                    referenced_actions.update(refs)
                    for ref in refs:
                        traced_targets.setdefault(ref, set()).add(action["targetId"])
            missing = enabled - actual
            if missing:
                errors.append(f"{label}: missing operations {sorted(missing)}")

            asset_targets = set()
            known_targets = set(fixed) | set(slots) | ids_below(scene["decorative"])
            for task in scene["assetTasks"]:
                target = task.get("targetId")
                if target:
                    asset_targets.add(target)
                    if target not in known_targets:
                        errors.append(f"{label}: unknown asset target {target}")
                for field in ("actions", "handoff"):
                    if isinstance(task.get(field), list) and set(task[field]) - action_ids:
                        errors.append(f"{label}: unresolved asset action in {field}")
                for part in task.get("contactPasses", []):
                    if part.get("actionRef") not in action_ids:
                        errors.append(f"{label}: unresolved asset contact action")
                for field in ("socketRefs", "contactRefs", "contact", "bodyRefs"):
                    if isinstance(task.get(field), list) and set(task[field]) - geometry:
                        errors.append(f"{label}: unresolved asset geometry in {field}")
            if (set(fixed) | set(slots)) - asset_targets:
                errors.append(f"{label}: object or slot without asset/state task")
            questions = Counter(original["openQuestions"])
            decisions = Counter(decision.get("sourceQuestion", "") for decision in scene["decisions"])
            if questions - decisions:
                errors.append(f"{label}: source questions without decisions")
            for decision in scene["decisions"]:
                for field in ("selected", "unit", "condition", "validationThreshold", "adjustWhen"):
                    if not decision.get(field):
                        errors.append(f"{label}: empty decision {field}")

            counts = Counter(scenes=1, fixedObjects=len(fixed), dynamicSlots=len(slots),
                             sourceCapabilityKeys=len(required), enabledCapabilityKeys=len(enabled),
                             operations=len(scene["interactions"]), sourceQuestions=sum(questions.values()),
                             decisions=len(scene["decisions"]), assetTasks=len(scene["assetTasks"]),
                             acceptanceCases=len(scene["acceptanceCases"]),
                             localPortals=len(scene["layout"]["portals"]),
                             witnessRoutes=len(scene["layout"]["routes"]))
            group_counts.update(counts)
            rows.append({"id": sid, "name": scene.get("name", scene.get("label", original["name"])),
                         "group": group, "specRef": f"{filename}#/scenes/{position}",
                         "sourceRef": f"scene-manifests-7.json#/scenes/{list(old).index(sid)}",
                         "status": scene["status"], "counts": dict(counts),
                         "coverage": {"missingCapabilityKeys": len(missing),
                                      "unansweredSourceQuestions": sum((questions - decisions).values())}})
        groups[group] = {"file": filename, "counts": dict(group_counts)}
        totals.update(group_counts)

    if seen_scenes != set(old):
        errors.append(f"Scene set differs: missing={sorted(set(old)-seen_scenes)}")
    if referenced_actions != old_actions:
        errors.append(f"Old action trace differs: missing={sorted(old_actions-referenced_actions)}, "
                      f"unknown={sorted(referenced_actions-old_actions)}")
    for old_action, targets in old_action_targets.items():
        if targets - traced_targets.get(old_action, set()):
            errors.append(f"{old_action}: old target not traced {sorted(targets-traced_targets.get(old_action, set()))}")
    report = {"version": 8, "status": "paper-selected-unvalidated",
              "sourceHead": "e4d69c12485f9b010f2b2fb37f28277aa67200ed",
              "meaning": "Coverage of declared design content; not proof of runtime, art, physics, performance or fun.",
              "groups": groups, "totals": dict(totals), "oldKeyActionsTraced": len(referenced_actions & old_actions),
              "checks": {"passed": not errors, "errors": errors}, "scenes": rows}
    if errors:
        print(json.dumps({"passed": False, "errorCount": len(errors), "errors": errors[:100]}, ensure_ascii=False))
        raise SystemExit(1)
    (ROOT / "production-index-8.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"passed": True, "totals": dict(totals), "oldKeyActionsTraced": len(old_actions)}, ensure_ascii=False))


if __name__ == "__main__":
    build()
