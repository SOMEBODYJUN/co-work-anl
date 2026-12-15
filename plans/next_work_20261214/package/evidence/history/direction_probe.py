"""知情、事后、回顾性。只读指定快照，不重新拟合或校正既有预测。
用法 python -B direction_probe.py REPOSITORY OUTPUT_DIR
标准库。OUTPUT_DIR 必须是不存在的新目录。遇版本不符应另起版本核对映射。
"""
import collections
import csv
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from statistics import mean

root = Path(sys.argv[1])
out = Path(sys.argv[2])
b = root / "research/B/20261213_quant_study/joint_followup"
inputs = [
    (b / "structure/transfer/results/ledger.csv", "9d9a21f39fdd8a9598ecfe29bf6754c2a6ff178eb7b119a391d08602e9ed43f7"),
    (b / "conditional/results/direction_switches.csv", "9fec4f8954005dc9aabe1e37b7f8f371331993ffbf8aec51b621fdf4a56048f6"),
    (root / "data/sources/articles.jsonl", "a7f7aa3dbdb5cea42fb825e6316002e785de5fc9739849f15092662e849346e5"),
    (root / "data/current/application_analysis_wide.csv", "28202d1b630c9b924cf33faba61d949640c0cb7107567c8cb94e4fec92582534")
]
for path, expected in inputs:
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("输入与本诊断版本不同 " + str(path))
def table(index):
    with inputs[index][0].open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))
ledger, saved = table(0), table(1)
wide = {r["application_id"]:r for r in table(3)}
assert len(ledger) == len(set(r["application_id"] for r in ledger)) == 861
source = {}
with inputs[2][0].open(encoding="utf8", newline="\n") as handle:
    for i, line in enumerate(handle,1):
        a = json.loads(line)
        if i in (130,1292,2127):
            source[i] = a
assert i == 2234
x = "M01-A-v0.2:XH-202B7AFE17:A056"
z = "R01-A0265"
f = "V5:A033"
anchors = []
for k, row, ln, lo, hi, phrase in [
    (x,97,130,985,997,"北航-人工智能学院-数学"),
    (z,592,1292,2381,2390,"复旦大数据学院直博"),
    ("R01-A0266",593,1292,2406,2413,"复旦计智院专硕"),
    (f,711,2127,299,312,"中山大学计算机学院计算数学")]:
    a = source[ln]
    record = ledger[row-2]
    assert record["application_id"] == k and record["doc"] == a["source_id"]
    assert a["text"][lo:hi] == phrase
    anchors.append(dict(id=k,ledger_line=row,source_id=a["source_id"],article_line=ln,
                        start=lo,end=hi,text=phrase,article_sha=a["sha"]))
scenarios = {
    "original":{}, "A056_pending":{x:0}, "A056_as_math":{x:-1},
    "A0265_pending":{z:0}, "both_pending":{x:0,z:0},
    "A033_if_by_faculty":{f:1}
}
# 0表示不作为两方向之一。所有情景只变方向，不变原始申请、事实或结果。
def run(mapping,partition="development",mixed=False,current_only=False):
    cells = collections.defaultdict(lambda: {-1:[],1:[]})
    for r in ledger:
        key = r["application_id"]
        if r["used"] != "True" or r["partition"] != partition:
            continue
        w = wide[key]
        assert w["include"] == "1" and r["y"] == w["activity_entry_value"] and r["y"] in {"0","1"}
        if current_only and w["include_current_supported_inference"]!="1":
            continue
        original = {"CS":1,"AI":1,"math":-1,"stats":-1}.get(r["direction"],0)
        assert original == int(float(r["contrast"] or "0"))
        label = mapping.get(key,original)
        if label:
            cells[r["person_id"],r["stage"]][label].append(r)
    details = []
    people = collections.defaultdict(list)
    for (pid,stage),s in sorted(cells.items()):
        m,c = s[-1],s[1]
        if not m or not c:
            continue
        ym,yc = [sum(int(r["y"]) for r in t) for t in (m,c)]
        if mixed and ym+yc in (0,len(m)+len(c)):
            continue
        groups = {r["validation_group"] for r in m+c}
        assert len(groups)==1
        diff = Fraction(yc,len(c))-Fraction(ym,len(m))
        people[pid].append(diff)
        def ids(rows):
            return "|".join(r["application_id"] for r in rows)
        details.append(dict(person=pid,stage=stage,group=groups.pop(),math_n=len(m),math_y=ym,
            cs_n=len(c),cs_y=yc,delta=float(diff),cross_pairs=len(m)*len(c),
            all_discordant=(yc+ym)*(len(m)+len(c)-yc-ym),
            cs_only=yc*(len(m)-ym),math_only=ym*(len(c)-yc),math_ids=ids(m),cs_ids=ids(c)))
    if not details:
        return dict(people=0,person_stages=0,person_delta=None),details
    persons = {p:mean(v) for p,v in people.items()}
    drop = {p:float(mean(v for q,v in persons.items() if p!=q)) for p in persons if len(persons)>1}
    for row in details:
        row["person_delta"]=float(persons[row["person"]])
        row["excluded_person_delta"]=drop.get(row["person"])
    s = {k:sum(r[k] for r in details) for k in
         ("math_n","math_y","cs_n","cs_y","all_discordant","cross_pairs","cs_only","math_only")}
    s.update(person_stages=len(details),people=len(people),events=s["cs_n"]+s["math_n"],
             validation_groups=len({r["group"] for r in details}),
             pooled_delta=s["cs_y"]/s["cs_n"]-s["math_y"]/s["math_n"],
             person_delta=float(mean(persons.values())),loo=[min(drop.values()),max(drop.values())] if drop else [],
             positive=sum(v>0 for v in persons.values()),negative=sum(v<0 for v in persons.values()),
             equal=sum(v==0 for v in persons.values()))
    return s,details

values = {key:run(arg) for key,arg in scenarios.items()}
values["mixed_only"]=run({},mixed=True)
values["transfer"]=run({},partition="transfer")
values["current_supported_only"]=run({},current_only=True)
reference = {(r["person_id"],r["stage"]):r for r in saved}
assert len(reference)==len(values["mixed_only"][1])==16
for d in values["mixed_only"][1]:
    old = reference[d["person"],d["stage"]]
    assert set(old["ids"].split("|"))==set((d["math_ids"]+"|"+d["cs_ids"]).split("|"))
    assert int(old["only_cs_ai_entered_pairs"])==d["cs_only"]
    assert int(old["only_math_stats_entered_pairs"])==d["math_only"]
assert not any("B8404" in d["person"] or "01-0001"==d["person"].split(":")[-1] and d["person"].startswith("M02-A-v0.1:")
               for d in values["original"][1])
baseline = {r["person"] for r in values["original"][1]}
all_rows = []
for name,(s,rows) in values.items():
    if name in scenarios:
        s["lost_people"]=sorted(baseline-{r["person"] for r in rows})
    all_rows.extend(dict(scenario=name,**r) for r in rows)
report = dict(mode="retrospective_posthoc_diagnostic_no_refit",inputs={str(p.relative_to(root)):h for p,h in inputs},
              anchors=anchors,scenarios={name:s for name,(s,rows) in values.items()})
out.mkdir(parents=True,exist_ok=False)
(out/"direction_probe.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
with (out/"direction_strata.csv").open("w",encoding="utf8",newline="") as handle:
    writer = csv.DictWriter(handle,fieldnames=list(all_rows[0]),lineterminator="\n")
    writer.writeheader()
    writer.writerows(all_rows)

