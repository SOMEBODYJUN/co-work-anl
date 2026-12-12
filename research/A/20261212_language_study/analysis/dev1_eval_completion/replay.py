"""Replay dev1 development decisions, preserving the source-specific evidence units.

No model calls. Use --check to verify saved output without writing, --write to rebuild.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
ARMS = ("primary", "independent", "m0", "m1", "m2")
BASE = "primary"
EVALS = ("current", "finish", "main", "completion")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def confirm(ok, detail):
    if not ok:
        raise ValueError(detail)


def check_evidence(evidence, sources, sid):
    origin = sources[evidence.get("source_id", sid)]
    start = evidence.get("offset", evidence.get("start"))
    quote = evidence["quote"]
    end = start + len(quote)
    confirm(start >= 0 and origin[evidence.get("field", "text")][start:end] == quote
            and evidence.get("end", end) == end, (sid, evidence))


def statuses(verdict, available):
    """Convert only the explicit distinction status. Leave 'not_observed' out."""
    coverage = verdict["coverage"]
    if isinstance(coverage, dict):
        confirm(verdict["coverage_order"] == available, verdict["source_id"])
        for key, links in coverage.items():
            confirm(len(links) == len(available) and all(links), (verdict["source_id"], key))
            yield key, {arm: "~" if link.startswith("部分 ") else "+"
                        for arm, link in zip(available, links)}
        return
    for row in coverage:
        values = {}
        for arm, item in row["by_arm"].items():
            status = item if isinstance(item, str) else item["status"]
            if status == "not_observed":
                confirm(arm == "m0" and arm not in available, verdict["source_id"])
                continue
            confirm(status in {"+", "~", "?", "!", "-"}, status)
            values[arm] = status
        confirm(set(values) == set(available), (values, available))
        yield row["id"], values


def collect(material):
    sid = material["source_id"]
    vp, = [p for g in EVALS if (
        p := STUDY / "analysis" / ("dev1_eval_" + g) / ("verdict_" + sid + ".json")).exists()]
    rp = vp.with_name("reference_" + sid + ".json")
    ip = STUDY / "inputs" / (sid + ".json")
    v, r, src = map(read, (vp, rp, ip))
    confirm(sid == v["source_id"] == r["source_id"] == src["article"]["source_id"], sid)
    confirm(r["source_sha"] == src["article"]["sha"], sid)
    sources = {item["source_id"]: item for item in [src["article"], *src["comments"]]}
    recorded = v.get("reference_sha256", v.get("reference", {}).get("sha256"))
    confirm(recorded == digest(rp) or (recorded is None and sid == "ZH-91A3B44E4F"), sid)
    targets = r.get("targets") or {t["id"]: t for t in r["distinctions"]}
    num_quotes = 0
    for target in targets.values():
        for part in target["evidence"]:
            check_evidence(part, sources, sid)
            num_quotes += 1
    for issue in v.get("issues", []):
        for e in issue.get("evidence", []):
            check_evidence(e, sources, sid)
    for issue in v.get("comparisons", []):
        for q in issue["quotes"]:
            confirm(q in src["article"]["text"], (sid, q))
    chars = {}
    for arm in ARMS:
        suffix = ".first.json" if arm in ("primary", "independent") else ".json"
        p = STUDY / "outputs" / arm / (sid + suffix)
        meta = v["arms"].get(arm)
        if not meta:
            confirm(arm == "m0" and not p.exists(), sid)
            continue
        confirm(p == STUDY / meta["path"] and digest(p) == meta["sha256"], p)
        answer = read(p)
        confirm(answer["source_id"] == sid, p)
        # Estimate size of a fixed subset only, never a token or quality score.
        chars[arm] = {"artifact": len(p.read_text(encoding="utf-8")),
                      "process_and_statements": len(answer["process"]) +
                      sum(len(c["statement"]) for c in answer["claims"])}
    observations = list(statuses(v, list(chars)))
    confirm([key for key, _ in observations] == list(targets), (sid, observations))
    return {k: material[k] for k in ("source_id", "family", "selection_stratum", "batch")} | {
        "verdict": str(vp.relative_to(STUDY)), "verdict_sha256": digest(vp),
        "reference_sha256": digest(rp), "reference_hash_in_verdict": bool(recorded),
        "reference_quotes_checked": num_quotes, "input_sha256": digest(ip),
        "chars": chars, "targets": dict(observations)}


def summarize(rows):
    result = {"sources": len(rows), "families": len({x["family"] for x in rows}),
              "strata": dict(Counter(x["selection_stratum"] for x in rows)),
              "batches": dict(Counter(x["batch"] for x in rows)), "by_arm": {}}
    for arm in ARMS:
        docs = [x for x in rows if arm in x["chars"]]
        if not docs:
            result["by_arm"][arm] = None
            continue
        counts, pairs, different = Counter(), Counter(), []
        for doc in docs:
            for key, states in doc["targets"].items():
                counts[states[arm]] += 1
                a, b = states[BASE], states[arm]
                pairs[a + "→" + b] += 1
                if a != b:
                    different.append(doc["source_id"] + "/" + key + " " + a + "→" + b)
        lengths = {}
        for kind in ("artifact", "process_and_statements"):
            lengths[kind] = {"chars": sum(x["chars"][arm][kind] for x in docs),
                             "longer_than_P_docs": sum(
                                 x["chars"][arm][kind] > x["chars"][BASE][kind] for x in docs)}
        result["by_arm"][arm] = {
            "observed_docs": len(docs), "target_status": dict(counts),
            "docs_with_any_nonplus": [x["source_id"] for x in docs if any(
                item[arm] != "+" for item in x["targets"].values())],
            "vs_P_same_target": dict(pairs), "differences": different, "size": lengths}
    return result


def coverage_report():
    materials = [m for m in read(STUDY / "protocol/materials.json")["materials"]
                 if m["phase"] == "dev1"]
    rows = [collect(m) for m in sorted(materials, key=lambda item: item["source_id"])]
    complete = [row for row in rows if "m0" in row["chars"]]
    missing = [row for row in rows if "m0" not in row["chars"]]
    confirm(len(rows) == len({x["source_id"] for x in rows}) == 24 and len(complete) == 18, "dev1")
    groups = {"complete18": complete, "all24": rows, "missing6": missing}
    stats = {key: summarize(items) for key, items in groups.items()}
    # Consume only the published summaries, never re-add overlapping batch durations.
    cost = read(STUDY / "analysis/dev1_observed_costs.json")["summaries"]
    for group, budget in (("complete18", "complete_five_outputs"), ("all24", "all_dev1")):
        for arm, val in stats[group]["by_arm"].items():
            rec = cost[budget][arm]
            confirm((rec["files"], rec["artifact_chars"]) ==
                    (val["observed_docs"], val["size"]["artifact"]["chars"]), (group, arm))
            val["reported_actor_union_seconds_sum"] = rec["actor_wall_seconds_sum"]
    stats["by_evaluation_directory"] = {
        g: summarize([x for x in rows if "/dev1_eval_" + g + "/" in x["verdict"]]) for g in EVALS}
    return {"scope": "Original dev1 finite distinction judgments, not accuracy. Missing arms excluded per item. P, I and final arms are not independent observations.",
            "groups": stats, "documents": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    report = coverage_report()
    outputs = {"coverage.json": report}
    for name, obj in outputs.items():
        body = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
        path = HERE / name
        if args.write:
            path.write_text(body, encoding="utf-8")
        else:
            confirm(path.read_text(encoding="utf-8") == body, path)
    print("Verified", ", ".join(outputs), len(report["documents"]), "dev1 sources")


if __name__ == "__main__":
    main()
