"""Replay marginal, attendance, and capacity constraints. No person-level imputation."""
import argparse
import csv
from fractions import Fraction as F
from hashlib import sha256
import json
from math import ceil, floor
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PRIOR = Path("research/B/20261213_quant_study/continuation/cohort_exposure")
# Targeted replay queries after exploration, not a held-out test.
RULES = dict(
    paired=r'(?:入营|入围|参营|参与夏令营|个人里面有)[^。\d]{0,8}\d{1,3}[^。]{0,19}(?:优营|优秀营员|入围|拿到面试机会|本校生)[^。\d]{0,4}\d{1,3}',
    jlu=r'(?:吉大(?:计算机|计科|.{0,3}开放日)|吉林大学.{0,4}计算机)',
    ruc=r'人大(?:信院|信息学院)?工程(?:博|硕博)|斩杀和没来参加',
    witness=r'等离子体物理夏令营|学科教学（数学）预推免入营',
    zju=r'入营了90人',
)


def read(path, sep="|"):
    with path.open(encoding="utf8", newline="") as src:
        return list(csv.DictReader(src, delimiter=sep))


def save(path, records):
    with path.open("w", encoding="utf8", newline="") as dst:
        writer = csv.DictWriter(dst, list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def check_sources(root, out):
    paths = [root / "data/sources" / f"{kind}.jsonl" for kind in ("articles", "comments")]
    paths += [root / PRIOR / "counts.psv", root / PRIOR / "results/bounds.csv"]
    old = read(paths[2])
    old_sources = {r["source_id"] for r in old}
    paths += [HERE / p for p in ("review.psv", "evidence.psv")]
    disposition, observations = map(read, paths[4:])
    reviewed = {r["source_id"]: r for r in disposition}
    assert len(reviewed) == len(disposition)
    src = {}
    hits = {}
    lengths = []
    for p in paths[:2]:
        with p.open(encoding="utf8") as f:
            for i, line in enumerate(f, 1):
                d = json.loads(line)
                sid = d["source_id"]
                assert sid not in src
                src[sid] = d
                text = d["title"] + d["text"]
                rules = [rule for rule, pattern in RULES.items() if re.search(pattern, text)]
                if rules:
                    hits[sid] = "|".join(rules)
            lengths.append(i)
    assert set(hits) == set(reviewed), set(hits) ^ set(reviewed)
    save(out / "candidates.csv", [dict(**reviewed[sid], rules=rules,
        old_count_source=int(sid in old_sources), source_sha=src[sid]["sha"])
        for sid, rules in hits.items()])
    anchors, vals = [], {}
    for r in observations:
        sid, key, span = r["source_id"], r["id"], r["evidence"]
        d = src[sid]
        assert d["thread_id"] in hits and d["text"].count(span) == 1 and key not in vals, key
        start = d["text"].index(span)
        anchors.append(dict(id=key, source_id=sid, source_sha=d["sha"],
            text_sha256=sha256(d["text"].encode()).hexdigest(), start=start,
            end=start+len(span), year=d["year"], kind=d["kind"], evidence=span))
        vals[key] = dict((k, int(v)) for k, v in (s.split("=") for s in r["values"].split()))
        assert all(str(v) in span for v in vals[key].values())
    save(out / "anchors.csv", anchors)
    threads = sorted({src[r["source_id"]]["thread_id"] for r in observations})
    structure = []
    for sid in threads:
        author = json.loads(src[sid]["meta"]).get("author_key_hash")
        same = [s for s, d in src.items() if s != sid and d["kind"] == "article" and author
                and json.loads(d["meta"]).get("author_key_hash") == author]
        comments = [s for s, d in src.items() if d["thread_id"] == sid and s != sid]
        structure.append(dict(thread=sid, old_count_source=int(sid in old_sources),
            collected_comments=len(comments), same_key_other_articles=len(same),
            relevant_key_matches="|".join(s for s in same if s in hits or s=="ZH-9A181AAE50")))
    save(out / "structure.csv", structure)
    meta = dict(articles=lengths[0], comments=lengths[1], candidates=len(hits),
                anchored_spans=len(anchors), anchored_threads=len(threads),
                outside_prior_counts=sorted(set(threads)-old_sources),
                inputs={str(p.relative_to(root)) if p in paths[:4] else p.name:
                        sha256(p.read_bytes()).hexdigest() for p in paths + [Path(__file__)]})
    (out / "inputs.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2)+"\n",
                                    encoding="utf8")
    baseline = {(r["id"], r["mode"]): r for r in read(paths[3], ",")}
    return vals, baseline


def capacity(x, out):
    ca, cp, da, dp = [x["j7"][k] for k in ("ca", "cp", "da", "dp")]
    rows = []
    # Counterfactual transfers of unfilled professional places to academic applicants.
    # No applicant is counted twice. Further withdrawals here are hypothetical.
    for withdraw in range(da+1):
        active = da - withdraw
        a_short = max(0, active-ca)
        p_spare = max(0, cp-dp)
        for transfer in range(min(a_short, p_spare)+1):
            served = min(ca, active)+min(cp, dp)+transfer
            gap = active+dp-served
            assert gap >= max(0, active+dp-ca-cp)
            rows.append(dict(evidence="j7", academic_withdrawals=withdraw,
                  academic_active=active, professional_active=dp, academic_gap=a_short,
                  spare_professional_before=p_spare, transfers=transfer,
                  best_served=served, minimum_unserved=gap,
                  coverage_ceiling=F(served, active+dp)))
    save(out / "capacity.csv", rows)


def subgroup(x, out):
    n, k, kh = [x["b1"][j] for j in ("n","k","kh")]
    ko = k-kh
    states = []
    for h in range(max(n//2+1, kh), n-ko+1):
        other = n-h
        gap = F(kh,h)-F(ko,other)
        possible = [(F(kh,ah)-F(ko,ao),h-ah+other-ao) for ah in range(kh,h+1)
                    for ao in range(ko,other+1)]
        flips = [absent for g, absent in possible if gap*g < 0]
        states.append(dict(evidence="b1", home_admitted_to_camp=h, other_admitted_to_camp=other,
            home_share=F(kh,h), other_share=F(ko,other), gap=gap,
            attendance_states=len(possible), gap_attended_low=min(t[0] for t in possible),
            gap_attended_high=max(t[0] for t in possible),
            min_absences_for_strict_reversal=min(flips, default=None)))
    save(out / "subgroup.csv", states)
    return states


def compute(x, baseline, out):
    results = []

    def bounds(keys, mode, metric, nums):
        values = set(nums)
        assert all(key in x for key in keys.split("+")) and values
        results.append(dict(evidence=keys, scenario=mode, metric=metric, lower=min(values),
                            upper=max(values)))

    def fixed(keys, mode, metric, val):
        bounds(keys, mode, metric, [val])

    z = x["z1"]
    assert z["n"]-z["early"]-z["day"] == z["a"]
    fixed("z1","reported","interview_per_invited",F(z["a"],z["n"]))
    fixed("z1","reported","intake_per_interview",F(z["k"],z["a"]))
    assert F(z["k"],z["a"]) == F(baseline["zju","exact_counts"]["outcome_per_attendee_low"])
    s = x["s1"]
    attendance = range(s["k"]+1, s["n"])
    bounds("s1","both_loss_groups","sat",attendance)
    bounds("s1","both_loss_groups","qualified_per_sat",(F(s["k"],a) for a in attendance))
    fixed("s1","seven_seats","maximum_seats_per_qualified",F(s["cap_scenario"],s["k"]))
    old = baseline["ruc-sz","with_narrative_constraints"]
    assert [min(attendance),max(attendance)] == [int(old["attendance_"+v]) for v in ("low","high")]
    r = x["r1"]
    for m in (0,1):
        a = range(r["a"]+m, r["n"]+1)
        mode = "nested_gates" if not m else "at_least_one_loss_after_start"
        bounds("r1+r4",mode,"started",a)
        bounds("r1+r4",mode,"interview_per_started",(F(r["a"],t) for t in a))
        bounds("r1+r4",mode+"_nine_seats","seats_per_started",(F(r["cap_scenario"],t) for t in a))

    j, l, b = x["j1"], x["j7"], x["j8"]
    assert F(b["k"],b["a"]) == F(x["j9"]["pct"],100)
    for name, den in [("invited",b["n"]), ("offline",b["a"])]:
        fixed("j8","reported","excellent_per_"+name,F(b["k"],den))
    fixed("j8","reported","offline_per_invited",F(b["a"],b["n"]))
    bounds("j8","all_excellent_sat_offline","sat",range(b["k"],b["a"]+1))
    bounds("j8","all_excellent_sat_offline","excellent_per_sat",
           (F(b["k"],a) for a in range(b["k"],b["a"]+1)))
    cap, demand = l["ca"]+l["cp"], l["da"]+l["dp"]
    for k, keys in [(b["k"],"j7+j8"), (l["k_late"],"j7")]:
        fixed(keys,"common_pool","seats_per_excellent",F(cap,k))
        fixed(keys,"registrants_all_excellent","registered_per_excellent",F(demand,k))
    # Compare each roster to its own report. The tolerance is relative to each report.
    low, high = sorted((j["n"], b["n"]))
    delta = {c:max(F(abs(c-y),y) for y in (low,high)) for c in range(low,high+1)}
    fixed("j1+j8","same_invitation_scope","minimum_relative_discrepancy",min(delta.values()))
    for tol in (5,10):
        prior = baseline["jlu",f"reported_approx_{tol}pct"]
        for k, field in (("a","attendance"),("k","outcome")):
            assert int(prior[field+"_low"]) <= b[k] <= int(prior[field+"_high"])
    for n, evidence in [(x["n1"],"n1"),(x["h1"],"h1"),(x["b1"],"b1")]:
        fixed(evidence,"reported","excellent_per_invited",F(n["k"],n["n"]))
        bounds(evidence,"all_excellent_sat","sat",range(n["k"],n["n"]+1))
    n = x["n3"]
    for m in (0,1):
        mode = "sat_rank_strict_plus" if m else "sat_rank_inclusive_plus"
        cand = range(n["rank"]+m, n["n"]+1)
        bounds("n3+n4",mode,"machine_sat",cand)
        bounds("n3+n4",mode,"machine_sat_per_invited",(F(i,n["n"]) for i in cand))
    h = x["h1"]
    for pool in range(max(h["k"], h["f"]),h["n"]+1):
        crosses = range(max(0,h["k"]+h["f"]-pool),min(h["k"],h["f"])+1)
        bounds("h1",f"same_pool_{pool}","both_excellent_and_provisional",crosses)
        bounds("h1",f"same_pool_{pool}","provisional_per_excellent",(F(i,h["k"]) for i in crosses))
    groups = subgroup(x,out)
    for col in ("home_admitted_to_camp","gap"):
        bounds("b1","reported_majority",col,(r[col] for r in groups))
    p = x["p1"]
    other = p["n"]-p["nh"]
    bounds("p1+p2","interview_pool","shortlisted",range(p["kh"],p["kh"]+other+1))
    bounds("p1+p2","interview_pool","home_minus_other",
           (F(p["kh"],p["nh"])-F(i,other) for i in range(other+1)))
    g = x["g1"]
    split = [(g["k1"], g["wait1"]), (g["k2"], g["wait2"])]
    a = g["a_center"]
    for tol in (0,5,10):
        att = range(ceil(a*F(100-tol,100)),floor(a*F(100+tol,100))+1)
        bounds("g1",f"attendance_tolerance_{tol}pct","excellent_per_attendee",
               (F(k,t) for k,_ in split for t in att))
        bounds("g1",f"attendance_tolerance_{tol}pct","excellent_or_waitlist_per_attendee",
               (F(k+w,t) for k,w in split for t in att))
    m = range(x["g2"]["m_low"],x["g2"]["m_high"]+1)
    bounds("g1+g2","typical_interview_invites","excellent_per_interview_invited",
           (F(k,t) for k,_ in split for t in m))
    d = x["d1"]
    for add in (0,1):
        for name, field in (("invited","n_floor"), ("interview_invited","m_floor")):
            fixed("d1","inclusive_plus" if not add else "strict_plus",
                  f"upper_bound_masters_per_{name}",F(d["k"],d[field]+add))
    save(out / "bounds.csv", results)
    capacity(x, out)


def run(root, out):
    out.mkdir(exist_ok=True,parents=True)
    x, baseline = check_sources(root, out)
    compute(x,baseline,out)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    p.add_argument("output",type=Path)
    args = p.parse_args()
    run(args.root.resolve(), args.output)
