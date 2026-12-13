"""Check and summarize locked holdout artifacts without changing frozen files."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

STUDY = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "tools"))
from phase_costs import ARMS, ROUTES, actor, iso, summary

START_NAMES = ("started_utc", "start_utc", "read_started_utc")
END_NAMES = ("completed_utc", "ended_utc", "end_utc", "record_utc", "recorded_utc")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clock(cost, names):
    return next((value for name in names if (value := iso(cost.get(name))) is not None), None)


def display_chars(cost):
    for name in ("displayed_chars", "display_chars", "input_display_chars"):
        if isinstance(cost.get(name), int):
            return cost[name]
    if all(isinstance(cost.get(name), int) for name in ("source_display_chars", "draft_display_chars")):
        return cost["source_display_chars"] + cost["draft_display_chars"]
    return None


def verify_sources(result, source, path):
    originals = {item["source_id"]: item for item in (source["article"], *source["comments"])}
    if result["source_sha"] != source["article"]["sha"] or set(result["read_sources"]) != originals.keys():
        raise ValueError(f"Source bytes or read scope mismatch in {path}")
    count = 0

    def visit(value):
        nonlocal count
        if isinstance(value, dict):
            if "quote" in value and "source_id" in value:
                text = originals[value["source_id"]][value.get("field", "text")]
                quote = value["quote"]
                start = value.get("start")
                observed = text[start:value.get("end", start + len(quote))] if start is not None else None
                if not quote or (observed != quote if observed is not None else quote not in text):
                    raise ValueError(f"Quote mismatch in {path}: {value!r}")
                count += 1
            for item in value.values():
                visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    visit(result)
    return count


def expected_locks():
    locks = {}
    for folder in (STUDY / "logs").glob("holdout_*"):
        for file in (*folder.glob("locks.jsonl"), *folder.glob("ledger.jsonl")):
            for line in file.read_text(encoding="utf-8").splitlines():
                item = json.loads(line)
                name, checksum = item.get("path"), item.get("sha256")
                if name and checksum:
                    if name in locks and locks[name] != checksum:
                        raise ValueError(f"Conflicting locks for {name}")
                    locks[name] = checksum
        for file in folder.glob("*.lock.json"):
            item = load(file)
            if item.get("path") and item.get("sha256"):
                name, checksum = item["path"], item["sha256"]
                if name in locks and locks[name] != checksum:
                    raise ValueError(f"Conflicting locks for {name}")
                locks[name] = checksum
    return locks


def snapshot():
    frozen = load(STUDY / "protocol/HOLDOUT_FREEZE_v3.json")
    inputs = frozen["holdout_input_file_hashes"]
    locks = expected_locks()
    records = []
    for sid, expected in inputs.items():
        original = STUDY / f"inputs/{sid}.json"
        if sha(original) != expected:
            raise ValueError(f"Input mismatch for {sid}")
        for arm in (*ARMS, "reference"):
            suffix = ".first.json" if arm in ARMS[:2] else ".json"
            path = STUDY / "outputs" / arm / (sid + suffix)
            if not path.exists():
                continue
            relative = str(path.relative_to(STUDY))
            content = path.read_bytes()
            checksum = hashlib.sha256(content).hexdigest()
            if relative in locks and locks[relative] != checksum:
                raise ValueError(f"Changed locked artifact: {relative}")
            result = json.loads(content)
            if result["source_id"] != sid:
                raise ValueError(f"Wrong source ID in {path}")
            cost = result.get("cost", {})
            start = clock(cost, START_NAMES)
            end = clock(cost, END_NAMES)
            records.append({
                "source_id": sid, "arm": arm, "actor": actor(result["reader"]),
                "path": relative, "sha256": checksum,
                "recorded_lock_matches": relative in locks,
                "artifact_chars": len(content.decode()),
                "display_chars": display_chars(cost),
                "interval": [start.isoformat(), end.isoformat()] if start and end and end >= start else None,
                "verified_quotes": verify_sources(result, load(original), path),
            })
    pairs = {(record["source_id"], record["arm"]): record for record in records}
    common = [sid for sid in inputs if all((sid, arm) in pairs for arm in ARMS)]
    return {
        "scope": "Frozen input hashes, reported source coverage, quote locations and observed cost proxies. Does not adjudicate meaning.",
        "holdout_inputs": len(inputs),
        "by_arm": {arm: summary([r for r in records if r["arm"] == arm]) for arm in (*ARMS, "reference")},
        "common_six_artifacts": common,
        "common_routes": {
            route: summary([pairs[sid, arm] for sid in common for arm in arms])
            for route, arms in ROUTES.items()
        },
        "tokens": None, "price": None, "records": records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    result = snapshot()
    if args.save:
        with args.save.open("x", encoding="utf-8") as output:
            json.dump(result, output, ensure_ascii=False, indent=2)
            output.write("\n")
    print(json.dumps({**{arm: data["files"] for arm, data in result["by_arm"].items()},
                      "common_six_artifacts": len(result["common_six_artifacts"]),
                      "recorded_locks_matched": sum(r["recorded_lock_matches"] for r in result["records"]),
                      "verified_quotes": sum(r["verified_quotes"] for r in result["records"])}, ensure_ascii=False))
