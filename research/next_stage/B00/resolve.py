"""Recompute one person's reported preparation and outcome at each project gate.
Usage from the repository root: python -B research/next_stage/B00/resolve.py <new directory>
"""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
from statistics import mean
from collections import defaultdict

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ROOT / "research/B/20261213_quant_study"
NEXT = ROOT / "research/B/20261214_restarted"
Q = ROOT / "plans/next_work_20261214/package/evidence/prior_review/reviews"
J = B / "final_joint"
sys.path.insert(0, str(J))
import replay

hashes = {}
diffs = []


def pin(p):
    with p.open("rb") as fp:
        h = sha256()
        for block in iter(lambda: fp.read(262144), b""):
            h.update(block)
    hashes[str(p.relative_to(ROOT))] = h.hexdigest()
    return p


def read(path):
    return replay.read_rows(pin(path), "|" if path.suffix == ".psv" else ",")


def save(path, rows):
    with path.open("x", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter="|" if path.suffix == ".psv" else ",", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def change(consumer, metric, old, revised, scope):
    diffs.append(dict(consumer=consumer, metric=metric, old=old, revised=revised, scope=scope))


def one(rows, name, key):
    r, = [r for r in rows if r[name] == key]
    return r


def known(rows, *fields):
    return sum(all(r[k] in ("0", "1") for k in fields) for r in rows)


def summaries(rows, name):
    estimates = []
    for group in ("all_prepared_invited", "omit_tasks"):
        for basis in ("direct", "context"):
            counts = defaultdict(list)
            for r in rows:
                if r["eligibility"] != "1" or r["did_prepare"] != "1":
                    continue
                if group == "omit_tasks" and r["gate"] in {"assignment", "mentor_task"}:
                    continue
                timing = r["timing"] if basis == "context" or r["basis"] == "direct" else "unknown"
                counts[r["family"]].append(timing)
            events = [v for family in counts.values() for v in family]
            record = dict(version=name, subset=group, evidence=basis, gates=len(events), families=len(counts))
            for end, options in (("low", {"after"}), ("high", {"after", "unknown"})):
                record[f"after_count_{end}"] = sum(t in options for t in events)
                record[f"family_rate_{end}"] = mean(Fraction(sum(t in options for t in group), len(group))
                                                    for group in counts.values())
            estimates.append(record)
    return estimates


def gates(out):
    out.mkdir()
    for p in (Path(replay.__file__), J/"screen.py", B/"joint_followup/options/retrieve.py",
              J/"locked/candidates.csv", J/"follow_locked/candidates.csv", replay.DB, replay.A_INPUT):
        pin(p)
    # Re-execute the unchanged code and match all five frozen tables before applying evidence.
    old, anchors, old_a = replay.assemble()
    for name, rows in [("matrix", old), ("evidence", anchors), ("a_evidence", old_a),
                       ("timing", replay.score(old)), ("windows", replay.windows(old))]:
        assert read(J / f"results/{name}.csv") == [
            {k: "" if v is None else str(v) for k,v in r.items()} for r in rows], name
    actions = read(replay.INPUT)
    reviewed, = read(Q / "batch2_math_use/J17_action_only.psv")
    a1 = one(read(B / "continuation/gate_contrast_next/results/paths.csv"), "id", "A1")
    route = one(read(NEXT / "project_conditions/v1/results/matrix.csv"), "route", "ZH-D0F494F9CA-744-752")
    a = one(actions, "key", "J09")
    assert a["advanced"] == "?" and a["source_id"] == a1["source"] == route["sid"]
    assert route["entry"] == a1["admit"] == a1["W"] == "1" and a1["unit"] == "NJU_CS"
    assert a["phase"] == a1["stage"] == route["phase"] == "summer" and route["quote"] == "南大计算机硕士√"
    a.update(advanced="0", anchors=a["anchors"] + "~南大计算机硕士√x线上机试考图论和编译原理"
             "~一小时做30单选+30多选~最后也是提前10min交卷黯然离场,也是不出意料的挂了",
             measurement="初筛后约七天，实际准备不到三天。作者称机试，实为线上选择题，交卷后自述未通过。")
    b = one(actions, "key", "J17")
    sig = one(read(B / "contact/signals/paths.psv"), "unit", "44")
    cred = one(read(B / "joint_followup/credentials/results/matrix.csv"), "id", "C06")
    event = one(read(HERE / "derived_vnext/structure_transfer/events.csv"), "key", "ZH-E3D4B25BB8_pre_03")
    assert b["source_id"] == sig["source_id"] == cred["source"] == event["sid"] == reviewed["source_id"]
    assert sig["stage"] == reviewed["phase"] == "joint" and sig["local"] == event["entry"] == "1"
    assert event["name"] in reviewed["anchors"] and "入营后实际按模板准备" in cred["note"]
    assert b["did_prepare"] == b["advanced"] == "?" and reviewed["key"] == "J17"
    b.update(reviewed)
    save(out/"actions.psv", actions)
    original = replay.INPUT
    try:
        replay.INPUT = out/"actions.psv"
        new, evidence, a_anchors = replay.assemble()
    finally:
        replay.INPUT = original
    assert len(old) == len(new) == 32 and a_anchors == old_a
    assert [r["key"] for r,s in zip(old, new, strict=True) if r != s] == ["J09", "J17"]
    assert replay.windows(old) == replay.windows(new)
    for r in new:
        r.update(order_extra="", reported_phase="", outcome_scope="legacy_unreviewed", same_gate_result="",
                 other_source="")
        if r["key"] == "J09":
            assert r["source_sha"] == a1["sha"] == route["sha"]
            r.update(reported_phase=route["phase"], outcome_scope="online_choice_test",
                     same_gate_result=r["advanced"], other_source="A1;" + route["route"])
        if r["key"] == "J17":
            assert r["source_sha"] == cred["source_sha"]
            r.update(reported_phase=event["phase"], order_extra="?", outcome_scope="interview_only_camp",
                     same_gate_result=r["advanced"], other_source="44;C06;" + event["key"])
    for name, rows in [("matrix",new), ("evidence",evidence), ("timing",replay.score(new)),
                       ("windows",replay.windows(new))]:
        save(out/f"{name}.csv", rows)
    first, second = summaries(old,"frozen"), summaries(new,"revised")
    save(out/"after_signal.csv",first + second)
    for x,y in zip(first, second, strict=True):
        for k in ["gates", "families", "after_count_low", "after_count_high", "family_rate_low", "family_rate_high"]:
            change("final_joint",k,x[k],y[k],x["subset"]+"/"+x["evidence"])
    for fields in [("did_prepare",), ("eligibility","opened","did_prepare"), ("advanced",),
                   ("eligibility","opened","did_prepare","advanced")]:
        change("final_joint","known_"+"_".join(fields),known(old,*fields),known(new,*fields),"32 paths")
    assert known(new, "advanced") == 24 and known(new,"eligibility","opened","did_prepare","advanced") == 22
    change("final_joint","confirmed_prepared",sum(r["did_prepare"]=="1" for r in old),
           sum(r["did_prepare"]=="1" for r in new),"32 paths")
    change("final_joint","windows",len(replay.windows(old)),len(replay.windows(new)),"all rows identical")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    out = p.parse_args().out.resolve()
    out.mkdir()
    for path in (HERE/"resolve.py", ROOT/"data/sources/articles.jsonl", ROOT/"data/sources/comments.jsonl"):
        pin(path)
    gates(out/"gates")
    with (ROOT/"data/sources/articles.jsonl").open() as f:
        docs = {r["source_id"]:r for r in map(json.loads, f)}
    import windows
    pin(HERE/"windows.py")
    windows.run(out/"slots", B, HERE, docs, pin, read, save, change)
    save(out/"consumer_diffs.csv",diffs)
    (out/"inputs.json").write_text(json.dumps(hashes, sort_keys=True, indent=2, ensure_ascii=False)+"\n")


if __name__ == "__main__":
    main()
