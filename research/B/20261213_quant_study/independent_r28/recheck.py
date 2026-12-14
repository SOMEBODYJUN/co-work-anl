"""Independent finite-state audit. Python stdlib, frozen inputs from ea61f6f only."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from functools import cache
from hashlib import sha256
from io import StringIO
from itertools import product
import json
import math
from pathlib import Path
import re
from statistics import mean
from subprocess import check_output
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REVISION = "ea61f6f0c3e16b9101f0b4395eff5db8c37cf0e0"
CONT = "research/B/20261213_quant_study/continuation/"
REP = CONT + "report_replication/"
HASHES = {}


def blob(path):
    b = check_output(["git", "cat-file", "blob", REVISION + ":" + path], cwd=ROOT)
    HASHES[path] = sha256(b).hexdigest()
    return b.decode("utf8")


def table(path):
    data = blob(path)
    return list(csv.DictReader(StringIO(data), delimiter="|" if path.endswith(".psv") else ","))


def write(path, data):
    with path.open("w", encoding="utf8", newline="") as f:
        out = csv.DictWriter(f, data[0], lineterminator="\n")
        out.writeheader()
        out.writerows(data)


def indices(text, snippet):
    # Lookahead includes overlapping literal matches.
    return [m.start() for m in re.finditer("(?=" + re.escape(snippet) + ")", text)]


def locate(text, snippet, zone):
    starts = indices(text, snippet)
    hits = [a for a in starts if a >= zone[0] and a + len(snippet) <= zone[1]]
    if len(hits) != 1:
        raise ValueError((zone, snippet, hits))
    return hits[0], hits[0] + len(snippet), len(starts)


def read_fourth(out):
    rows = table(REP + "observations.psv")
    scope = {r["scope"]: r for r in table(REP + "scopes.psv")}
    queue = {r["rank"]: r for r in table(REP + "locked/queue.csv")}
    decisions = table(REP + "dispositions.psv")
    assert Counter(r["rank"] for r in decisions) == Counter(queue.keys())
    assert {r["rank"] for r in decisions if r["decision"] == "include"} == {r["rank"] for r in rows}
    assert len({(r["scope"],r["target"]) for r in rows}) == len(rows)
    docs = {r["source_id"]: r for r in map(json.loads,StringIO(blob("data/sources/articles.jsonl")))}
    comments = list(map(json.loads,StringIO(blob("data/sources/comments.jsonl"))))
    commentary = Counter(r["thread_id"] for r in comments)
    evidence = (HERE / "evidence.psv").read_bytes()
    HASHES["local:evidence.psv"] = sha256(evidence).hexdigest()
    extra = {(r["scope"],r["target"]):r for r in csv.DictReader(StringIO(evidence.decode()),delimiter="|")}
    assert set(extra) == {(r["scope"],r["target"]) for r in rows if r["start"]=="1"}
    anchors, areas, findings = [], {}, []
    for r in rows:
        label = r["scope"]
        q = queue[r["rank"]]
        sid = q["source_id"]
        doc = docs[sid]
        assert q["sha"] == doc["sha"]
        r.update(source_id=sid,family=q["family"])
        text = doc["text"]
        full = (0, len(text))
        a,b = [locate(text,scope[label][key],full)[0] for key in ("start_marker","end_marker")]
        assert a < b
        assert areas.setdefault(label,(a,b)) == (a,b)
        r.update(scope_start=a,scope_end=b)
        for key in ("listed","heading","content","source_evidence"):
            if not r[key]:
                continue
            begin,end,num = locate(text,r[key],(a,b) if key == "listed" else full)
            anchors.append(dict(scope=label,source=sid,target=r["target"],field=key,begin=begin,
                                end=end,scope_start=a,scope_end=b,document_matches=num,
                                first_document_match=indices(text,r[key])[0],snippet=r[key]))
            r[key+"_start"],r[key+"_end"] = begin,end
        r.update(level="")
        if r["start"]=="1":
            d = extra[label,r["target"]]
            begin,end,_ = locate(text,d["anchor"],full)
            if r["heading"]:
                # Check the anchor is inside this project's section.
                heads = sorted(locate(text,t["heading"],full)[0] for t in rows
                               if t["scope"] == label and t["heading"])
                next_head = min([i for i in heads if i > r["heading_start"]] + [len(text)])
                assert r["heading_start"] <= begin and end <= next_head
            r["level"] = d["level"]
            findings.append(dict(**d,source_id=sid,source_sha=doc["sha"],
                                 text_sha256=sha256(text.encode()).hexdigest(),begin=begin,end=end,
                                 captured_comments=commentary[sid]))
    write(out/"locations.csv",anchors)
    write(out/"traces.csv",findings)
    return rows


# A row contributes one symbol in {excluded, admitted-only, admitted-and-started}.
# Rows with the same recorded (entry,start,detail) have the same allowed symbols.
# Enumerate integer counts per symbol rather than individual row permutations.
def possibilities(e,a,d):
    allowed = {(0,0),(1,0),(1,1)}
    return [(j,k) for j,k in sorted(allowed) if e in ("?",str(j)) and a in ("?",str(k))]


def blocks(key,count):
    e,a,d = key
    allowed = possibilities(e,a,d)
    assert allowed
    for j in range(count+1):
        for k in range(j+1):
            if ((count-j and (0,0) not in allowed) or (j-k and (1,0) not in allowed)
                    or (k and (1,1) not in allowed)):
                continue
            yield j,d*j,k,d*k


def reachable(rows):
    grouped = Counter(rows)
    return sorted({tuple(map(sum,zip(*parts)))
                   for parts in product(*(blocks(key,count) for key,count in grouped.items()))})


def panel(rows,scope="scope",family="family",entry="strict_e",start="strict_a",detail="expanded"):
    by_scope = defaultdict(list)
    owner = {}
    for row in rows:
        s = row[scope]
        assert owner.setdefault(s,row[family]) == row[family]
        by_scope[s].append((row[entry],row[start],int(row[detail])))
    return {s:(owner[s],reachable(records)) for s,records in by_scope.items()}


@cache
def moments(n,m,k,w):
    # [z^m] product_i (1 + w_i z) over n items. D is d/d log(w).
    # All integer arithmetic for w=1,2. No hypergeometric routines or support formula.
    z = [1]+[0]*m
    d = [0]*(m+1)
    for i in range(n):
        active = int(i < k)
        weight = w if active else 1
        for j in range(min(m,i+1),0,-1):
            d[j] += weight * (d[j-1] + active*z[j-1])
            z[j] += weight * z[j-1]
    return z[m], d[m]


def fit(training):
    assert all(len(cases)==1 for family,cases in training.values())
    def derivative(beta):
        odds = math.exp(beta)
        val = beta/2
        for _,[(n,m,k,x)] in training.values():
            z,d = moments(n,m,k,odds)
            val += d/z-x
        return val
    low,high = -1,1
    while derivative(low)>0:
        low *= 2
    while derivative(high)<0:
        high *= 2
    for i in range(75):
        middle=(low+high)/2
        if derivative(middle)>0:
            high = middle
        else:
            low = middle
    assert abs(derivative(middle)) < 1e-11
    return math.exp(middle)


def informative(state):
    n,m,k,x = state
    return 0 < m < n and 0 < k < n


@cache
def gain(state,w):
    n,m,k,x = state
    if not informative(state) or w==1:
        return 0.
    z0 = moments(n,m,k,1)[0]
    zw = moments(n,m,k,w)[0]
    return math.log(z0*w**x/zw)/n


def slope(state):
    n,m,k,x = state
    if not n:
        return Fraction()
    z,d = moments(n,m,k,1)
    return (x-Fraction(d,z))/n


def aggregate(groups, func, extreme):
    owners=defaultdict(list)
    for owner,states in groups.values():
        owners[owner].append(extreme(map(func,states)))
    return mean(mean(items) for items in owners.values())


def summarize(name,groups,w,dropped=""):
    sub = {s:g for s,g in groups.items() if g[0]!=dropped}
    line = dict(panel=name,dropped_family=dropped,scopes=len(sub),families=len({g[0] for g in sub.values()}),
                informative_always=sum(all(map(informative,g[1])) for g in sub.values()),
                informative_possible=sum(any(map(informative,g[1])) for g in sub.values()),odds=w)
    for key,op in [("low",min),("high",max)]:
        line["slope_"+key]=str(aggregate(sub,slope,op))
        line["gain_"+key]=aggregate(sub,lambda state: gain(state,w),op)
    return line


def recode(new,levels,how="heading",start="start",fixes=None):
    converted=[]
    for r in new:
        a = r[start]
        if a=="1" and r["level"] not in levels:
            a = "?"
        if fixes:
            a = fixes.get((r["scope"],r["target"]),a)
        converted.append(dict(r,evidence_start=a,expanded=int(bool(r[how]))))
    return panel(converted,entry="entry",start="evidence_start")


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    train = [r for r in table(CONT+"naming_transfer/results/matrix.csv")
             if r["scope"] not in {"early","grouped","lab_only","own_phase","wrong_track"}
             and "?" not in [r["entry"],r["start"]]]
    beta_weight = fit(panel(train,scope="slice",entry="entry",start="start"))
    old={}
    for file,owner in (("report_layers/results/matrix.csv","family"),
                      ("started_within_entry/extension/measured/formal.csv","dependence_group"),
                      ("report_calibration/fresh/measured/formal.csv","family")):
        sub = panel([r for r in table(CONT+file) if r["use"]=="formal"],family=owner)
        assert not set(sub)&set(old)
        old.update(sub)
    new = read_fourth(out)
    full = {"act","process","award"}
    exam = {"act","process"}
    first_person = {"act"}
    base = recode(new,full)
    assert not set(base)&set(old)
    model = {
        "new_strict_headings":base,
        "new_strict_project_content":recode(new,full,how="content"),
        "new_camp_participation_headings":recode(new,full,start="camp_participation"),
        "old_pooled":old,
        "pooled_with_new_strict_headings":old|base,
        "exam_in_section":recode(new,exam),
        "first_person_act":recode(new,first_person),
        "pool_changing_fourth_only":old|recode(new,exam),
        "pool_first_person_fourth_only":old|recode(new,first_person),
    }
    scores,states,events=[],[],[]
    for name,groups in model.items():
        for w in (1,2,beta_weight):
            scores.append(summarize(name,groups,w))
            if name in ("new_strict_headings","pooled_with_new_strict_headings"):
                for owner in sorted({g[0] for g in groups.values()}):
                    scores.append(summarize(name,groups,w,owner))
        if name.startswith("pool") or name=="old_pooled":
            continue
        for scope,(owner,poss) in groups.items():
            for st in poss:
                n,m,k,x=st
                states.append(dict(panel=name,scope=scope,family=owner,entry=n,detailed=m,opened=k,common=x,
                                   gain_at_odds_two=gain(st,2),gain_trained=gain(st,beta_weight)))
    for r in new:
        if r["level"] or (r["scope"] in ("NUM_S","BAS_S") and r["entry"]=="1" and r["start"]=="?"):
            for val in ("0","1"):
                for levels,name in ((full,"original"),(exam,"exam_in_section"),(first_person,"first_person_act")):
                    if r["level"] in levels:
                        continue
                    group=recode(new,levels,fixes={(r["scope"],r["target"]):val})
                    summ=summarize(name,group,2)
                    events.append(dict(panel=name,scope=r["scope"],target=r["target"],opened_if_confirmed=val,
                                       gain_low=summ["gain_low"],gain_high=summ["gain_high"]))
    write(out/"scores.csv",scores)
    write(out/"states.csv",states)
    write(out/"followup.csv",events)
    (out/"run.json").write_text(json.dumps(dict(frozen=REVISION,python=sys.version.split()[0],
          hashes=HASHES,fitted_odds=beta_weight,development_rows=len(train),levels=Counter(r["level"] for r in new),
          n_rows=len(new),n_joint_table=sum("?" not in (r["table_entry"],r["table_start"]) for r in new),
          n_joint_full=sum("?" not in (r["entry"],r["start"]) for r in new),
          n_joint_camp=sum("?" not in (r["entry"],r["camp_participation"]) for r in new)),
          ensure_ascii=False,indent=2)+"\n")


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output",type=Path)
    main(cli.parse_args().output)
