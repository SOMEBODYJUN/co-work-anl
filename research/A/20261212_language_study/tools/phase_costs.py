"""Observed reading routes; no inferred tokens, prices or matched-budget claim."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path

from compare_observed_costs import actor, iso, merge_seconds

BASE = Path(__file__).resolve().parents[1]
ARMS = ("primary", "independent", "m0", "m0_extra", "m1", "m2")
ROUTES = {
    "self_check": ("primary", "m0"),
    "extra_self_check": ("primary", "m0", "m0_extra"),
    "informed_reread": ("primary", "m1"),
    "independent_fusion": ("primary", "independent", "m2"),
}


def summary(records):
    intervals = defaultdict(list)
    for record in records:
        if record["interval"]:
            intervals[record["actor"]].append(tuple(map(iso, record["interval"])))
    unions = {name: merge_seconds(parts)[0] for name, parts in intervals.items()}
    return {
        "files": len(records),
        "artifact_chars": sum(r["artifact_chars"] for r in records),
        "recorded_input_display_chars": sum(r["display_chars"] for r in records if r["display_chars"] is not None),
        "files_with_display_counter": sum(r["display_chars"] is not None for r in records),
        "files_with_valid_interval": sum(bool(r["interval"]) for r in records),
        "observed_seconds_by_actor": unions,
        "actor_interval_union_seconds_sum": sum(unions.values()),
    }


def run(phase):
    manifest = json.loads((BASE / "protocol/materials.json").read_text())
    ids = [row["source_id"] for row in manifest["materials"] if row["phase"] == phase]
    records = []
    for sid in ids:
        for arm in ARMS:
            name = sid + (".first" if arm in ARMS[:2] else "") + ".json"
            path = BASE / "outputs" / arm / name
            if not path.exists():
                continue
            raw = path.read_bytes()
            data = json.loads(raw)
            cost = data.get("cost", {})
            start = next((iso(cost.get(k)) for k in ("started_utc", "start_utc", "read_started_utc") if iso(cost.get(k))), None)
            end = next((iso(cost.get(k)) for k in ("completed_utc", "record_utc", "recorded_utc") if iso(cost.get(k))), None)
            display = next((cost[k] for k in ("displayed_chars", "display_chars", "input_display_chars")
                            if isinstance(cost.get(k), (int, float))), None)
            records.append({
                "source_id": sid, "arm": arm, "actor": actor(data.get("reader", {})),
                "path": str(path.relative_to(BASE)), "sha256": hashlib.sha256(raw).hexdigest(),
                "artifact_chars": len(raw.decode()), "display_chars": display,
                "interval": [start.isoformat(), end.isoformat()] if start and end and end >= start else None,
            })
    complete = {
        route: [sid for sid in ids if all(any(r["source_id"] == sid and r["arm"] == arm for r in records) for arm in arms)]
        for route, arms in ROUTES.items()
    }
    # Same sources, all complete routes. Missing arms are not zero-cost routes.
    comparison_sets = {
        "shared_all_routes": [sid for sid in ids if all(sid in complete[route] for route in ROUTES)],
        "extra_self_vs_independent": [sid for sid in ids if sid in complete["extra_self_check"] and sid in complete["independent_fusion"]],
        "original_three_routes": [sid for sid in ids if all(sid in complete[route] for route in ("self_check", "informed_reread", "independent_fusion"))],
    }
    return {
        "phase": phase, "tokens": None, "price": None,
        "scope": "Recorded source-level intervals and displayed/artifact characters. Merge overlapping intervals within each actor, also across arms of a route. Wall intervals include thinking, interleaving and waits. Common background/indexing/publication/adjudication and unlogged work excluded. Actor sums are not parallel elapsed time. Characters are not tokens. Extra reread is not an exact compute-budget match.",
        "per_arm": {arm: summary([r for r in records if r["arm"] == arm]) for arm in ARMS},
        "complete_source_ids_by_route": complete,
        "comparison_source_sets": comparison_sets,
        "route_summaries": {
            name: {
                route: summary([r for r in records if r["source_id"] in selected and r["arm"] in arms])
                for route, arms in ROUTES.items()
            }
            for name, selected in comparison_sets.items()
        },
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("dev1", "dev2", "holdout"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.phase)
    with args.output.open("x") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({"phase": args.phase, "per_arm": result["per_arm"],
                      "complete_routes": {k: len(v) for k, v in result["complete_source_ids_by_route"].items()}}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
