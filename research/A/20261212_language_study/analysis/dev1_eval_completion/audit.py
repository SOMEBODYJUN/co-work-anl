"""Verify the literal anchors of human dev1 rulings and report source and issue counts.

Run from any directory with python3 audit.py --write or --check. No other stages read.
"""
import argparse
import csv
import json
import sys

sys.dont_write_bytecode = True
from replay import HERE, STUDY, ARMS, coverage_report, confirm, read


def spans(arm):
    """Do not let quote lists, retrieval words, origin or delta count as actual findings."""
    for name in ("process", "research_value"):
        yield name, arm[name]
    for claim in arm["claims"]:
        for key in ("statement", "basis_and_scope", "boundary", "kind", "stage", "subject", "subject_object"):
            if key in claim:
                yield claim["id"] + "/" + key, claim[key]
    for i, note in enumerate(arm["uncertainties"]):
        yield "uncertainties/" + str(i), note
    for i, q in enumerate(arm["questions"]):
        for key in ("question", "discriminator", "would_change", "change_evidence"):
            if key in q:
                yield f"questions/{i}/{key}", q[key]


def locate(fields, snippet, context):
    locations = [f"{field}@{text.index(snippet)}" for field, text in fields
                 if isinstance(text, str) and snippet in text]
    confirm(snippet and locations, (context, snippet))
    return locations


def count(items, ids, arms):
    output = {}
    for arm in arms:
        sample = [(sid, item) for sid, item, hits in items if sid in ids and arm in hits]
        output[arm] = {"issues": len(sample), "docs": len({sid for sid, _ in sample}),
                       "issue_ids": [item for _, item in sample]}
    return output


def run():
    docs = coverage_report()["documents"]
    material = {}
    for row in docs:
        sid = row["source_id"]
        src = read(STUDY / "inputs" / (sid + ".json"))
        raw = [(s["source_id"] + "/" + field, s[field])
               for s in [src["article"], *src["comments"]] for field in ("title", "text") if field in s]
        verdict = read(STUDY / row["verdict"])
        arms = {k: list(spans(read(STUDY / v["path"]))) for k, v in verdict["arms"].items() if v}
        material[sid] = raw, arms, row["targets"]
    collections = {"useful_addition": [], "also_in_I": [], "correct": [], "narrow": [],
                   "introduced": [], "lost": [], "risk": [], "attribution_dispute": []}
    trace = {}
    for case in read(HERE / "residual_risks.json")["cases"]:
        sid = case["source_id"]
        raw, arms, targets = material[sid]
        key = case["id"]
        confirm(key not in trace and set(case["target"].split(",")) <= set(targets), key)
        trace[key] = {"source_id": sid, "source": [locate(raw, q, sid) for q in case["quotes"]],
                      "arms": {k: [locate(arms[k], q, (sid, k)) for q in snippets]
                               for k, snippets in case["actual"].items()}}
        for name, group in collections.items():
            if name in case:
                confirm(set(case[name]) <= set(case["actual"]), key)
                group.append((sid, key, case[name]))
    with (HERE / "additions.tsv").open(encoding="utf-8", newline="") as stream:
        for num, row in enumerate(csv.DictReader(stream, delimiter="\t"), 2):
            sid = row["source_id"]
            raw, arms, _ = material[sid]
            key = "additions.tsv:" + str(num)
            confirm(row["distinction"] and None not in row, key)
            hits = {k: locate(arms[k], row[k], (sid, k)) for k in ARMS[1:] if row[k]}
            trace[key] = {"source_id": sid, "source": locate(raw, row["raw_quote"], sid),
                          "arms": hits}
            collections["useful_addition"].append((sid, key, hits))
            if "independent" in hits:
                collections["also_in_I"].append((sid, key, hits))
    groups = {}
    complete = {sid for sid, (_, arms, _) in material.items() if "m0" in arms}
    for name, ids, included in (("complete18", complete, ["m0", "m1", "m2"]),
                                ("all24", set(material), ["m1", "m2"])):
        groups[name] = {category: count(items, ids, included)
                        for category, items in collections.items()}
        selected = [(sid, key, hits) for sid, key, hits in collections["useful_addition"] if sid in ids]
        groups[name]["selected_addition_issues"] = len(selected)
        groups[name]["present_in_all_compared_finals"] = [
            key for _, key, hits in selected if set(included) <= set(hits)]
    # Check the two quantitative distinctions used in the synthesis.
    confirm([[d for d in range(n, 1664) if (2*p-1)*d <= 20000*n < (2*p+1)*d]
             for n, p in zip([223, 359, 450, 452, 148], [1342, 2166, 2714, 2726, 897])]
            == [[1662], [], [1658], [1658], [1650]], "reported subsidy denominators")
    confirm(set(zip((17, 17, 18), (18, 16, 16))) &
            set(zip((16, 16, 17), (17, 18, 18))) == {(17, 18)}, "rank intersection")
    return {"scope": "Selected development issues only. The same issue can appear in multiple arms. No score. Counts reflect manual labels, not programmatic semantic validation.",
            "groups": groups, "locations": trace}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = run()
    data = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    dest = HERE / "judgments.json"
    if args.write:
        dest.write_text(data, encoding="utf-8")
    else:
        confirm(dest.read_text(encoding="utf-8") == data, dest)
    for group, parts in result["groups"].items():
        print(group)
        for name, values in parts.items():
            print(name, {k: (r["issues"], r["docs"]) for k, r in values.items()}
                  if isinstance(values, dict) else values)
