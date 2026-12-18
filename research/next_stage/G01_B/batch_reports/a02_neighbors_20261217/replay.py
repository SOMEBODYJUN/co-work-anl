"""Replay A02 candidate union, family expansion, earlier measurement checks and anchors."""
import csv
import hashlib
import io
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
G = D.parent
N = G.parents[1]
R = N.parents[1]
A = N / "A02"
B = N / "B03"
sys.path.insert(0, str(B))
import leads

inputs = dict(leads.sha)
docs = leads.docs
article = {k: v for k, v in docs.items() if v["kind"] == "article"}
comments = defaultdict(list)
for key, doc in docs.items():
    if doc["kind"] == "comment":
        comments[doc["thread_id"]].append(key)


def data(path):
    inputs[str(path.relative_to(R))] = leads.checksum(path)
    return path.read_text(encoding="utf-8-sig")


def lines(path):
    return list(map(json.loads, data(path).splitlines()))


def table(path):
    return list(csv.DictReader(io.StringIO(data(path)), delimiter="|" if path.suffix == ".psv" else ","))


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def as_csv(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def reference(person):
    meta = json.loads(article[person]["meta"])
    return (meta["platform"], meta["author_key_hash"]) if meta.get("author_key_hash") else None


def rank(sid):
    # Used to order title review, not as eligibility or as evidence.
    t = article[sid]["text"]
    n = len(re.findall(r'(?:问|讲|拷打|介绍|回答|询|展示|演示|聊|提问|要求|汇报)[^。]{0,23}(?:大创|建模|数模|项目|论文|实验|研究|经历|竞赛|设计|创新|文章|模型|实现|负责|比赛|分工|贡献|原理|算法|获奖|课题|作品|课设|[a-zA-Z]{4,})|(?:项目|大创|竞赛|模型|工作|比赛|论文|文章|科研|课题|经历|研究|作品|实验)[^。]{0,20}(?:问|介绍|讲解|拷打|讲了|答|详细|具体|实现|负责|原理)', t))
    return -n, -len(channels[sid]), sid


for file in [D / "replay.py", B / "leads.py", leads.B / "portfolios/v2/readlists.py"]:
    data(file)
for line in data(D / "primary.sha256").splitlines():
    digest, rel = line.split()
    data(R / rel)
    assert digest == inputs[rel]
selection = {r["source_id"]: r for r in table(D / "decisions.psv")}
primary = {r["source_id"]: r for r in table(D / "primary/observations.psv")}
assert {s: row["status"] for s, row in selection.items() if row["status"].startswith("AN")} == {
    s: row["gate"] for s, row in primary.items()}
channels = defaultdict(dict)
f = lines(A / "same_work_followup/search_runs/ranks.jsonl")
for q in f:
    for pos, sid, _ in q["ranks"]:
        channels[sid].setdefault("F", []).append(f"{q['id']}:{pos}")
for i, row in enumerate(lines(A / "same_work_continuation/search_runs/queue.jsonl"), 1):
    channels[row["sid"]]["C"] = i
for i, row in enumerate(lines(A / "tool_replay/search_runs/candidate_order.jsonl"), 1):
    channels[row["source_id"]]["T"] = i
checked_a02 = defaultdict(set)
for entry, code in [("same_work_continuation/relation_decisions", "C"),
                    ("same_work_continuation/tail_full_reads", "Ctail"),
                    ("same_work_followup/relation_decisions", "F"), ("tool_replay/relation_decisions", "T")]:
    for row in lines(A / (entry + ".jsonl")):
        checked_a02[row.get("source_id") or row["thread_id"]].add(code)

# Avoid confusing an earlier rank or search hit with an actual gate record.
screen, full = defaultdict(set), defaultdict(set)
prior = set(data(G / "first_gate_window/prior_ids.txt").split())
for i, folder in enumerate(["first_gate_window", "own_work_window", "third_gate_window_20261217",
                            "fourth_gate_window_20261217"], 1):
    for row in table(G / folder / "candidates.csv"):
        screen[row["source"]].add(str(i))
        if row.get("selected", "1") == "1":
            full[row["source"]].add(str(i))
audit = data(G.parent / "strict_joint_audit_20261217/AUDIT.md")
assert "ZH-FBE2F41AD2" in audit
full["ZH-FBE2F41AD2"].add("audit")
for row in table(G / "fifth_semantic_window_20261217/observations.psv"):
    full[row["source_id"]].add("5")
seen, by_family = defaultdict(list), defaultdict(list)
history = [
    leads.B / "continuation/options_joint_next/evidence.psv", leads.B / "final_joint/actions.psv",
    leads.B / "final_decision/contrasts.psv", R / "research/B/20261214_restarted/joint_structure/sessions.psv",
    N / "B01/behaviour/matrices/base/gates.csv", B / "matrix_vnext.csv", B / "relations/sources.csv",
    B / "paired_followup/scores/matrix.csv", B / "notice_vs_actual/results/gates.csv",
    B / "validation_followup/results/sources.csv"]
history.extend(B / name / "results/matrix.csv" for name in
               "asof_evidence assessment_followup closure_20261215 continuation_4bac3962 credential_replay decision_validation english_transfer final_joint gate_joint material_routes notice_feedback personal_assessment portfolio_gate_check".split())
history.extend(N / "G00_B" / name / "observations.psv" for name in [
    "cold_read_a21ce8c/input", "cold_read_a21ce8c/review/input",
    "continuation_4bac3962/first_outputs/input", "gate_joint_trial", "new_material_trial/first_outputs/input",
    "new_material_trial/retest/input", "new_material_trial/scopes/narrow/input",
    "new_material_trial/scopes/without_named/input", "retest_endpoints_8e24cc8/input"])
history.append(G / "fifth_semantic_window_20261217/observations.psv")
earlier_rows = []
for path in history:
    for n, row in enumerate(table(path), 1):
        sid = row.get("source_id") or row.get("source") or row.get("sid")
        assert sid, (path, row)
        if sid not in docs:
            continue
        thread = docs[sid]["thread_id"]
        family = leads.family(thread)
        seen[thread].append(str(path.relative_to(R)))
        by_family[family].append(thread)
        if thread in selection:
            earlier_rows.append(dict(source_id=thread, family=family, table=str(path.relative_to(R)),
                                     data_row=n, record=next(iter(row.values()))))
source_frames = {r["source_id"]: r for r in table(B / "gate_joint/heldout/locked/frame.csv")}
for sid in primary:
    data(R / "research/A/round03/improved" / (sid + ".json"))
    assert not any("/G00_B/" in v or "/B03/gate_joint/" in v for v in seen[sid])

pool = []
for sid in sorted(channels, key=rank):
    c, fam = channels[sid], leads.family(sid)
    pool.append(dict(source_id=sid, family=fam, followup_ranks=" ".join(c.get("F", [])),
                     continuation_row=c.get("C", ""), tool_row=c.get("T", ""),
                     triage_hits=-rank(sid)[0], a02_decision_files=" ".join(sorted(checked_a02[sid])),
                     G01_prior_mask=int(sid in prior), G01_W1_W4_candidates=" ".join(sorted(screen[sid])),
                     G01_prior_full=" ".join(sorted(full[sid])), earlier_table_hits=len(seen[sid]),
                     family_prior=leads.ids[sid]["family_in_prior"], full_here=int(sid in selection)))

# Check input eligibility with the existing consumer, without using its outputs to choose labels.
sys.path.insert(0, str(B / "gate_joint"))
import run as joint
data(B / "gate_joint/run.py")
gates, _, paths = joint.collect(D / "primary")
for path in paths:
    data(path)
assert {r["source_id"] for r in gates if r["cohort"] == "heldout"} == primary.keys()
assert not [pair for pair in joint.pairs(gates) if pair["cohort"] == "heldout"]

source_list, read = [], []
for sid, decision in selection.items():
    if decision["via"].startswith("ZH-"):
        assert reference(sid) and reference(sid) == reference(decision["via"])
    else:
        assert sid in channels
    key = reference(sid)
    siblings = [k for k in article if key and reference(k) == key and k != sid]
    assert set(siblings) <= selection.keys()
    frame = source_frames.get(sid, {})
    fam = leads.family(sid)
    source_list.append(dict(source_id=sid, **leads.ids[sid], year=article[sid]["year"],
                            author_neighbors=" ".join(sorted(siblings)),
                            comments=len(comments[sid]), prior_mask=int(sid in prior),
                            candidate_windows=" ".join(sorted(screen[sid])),
                            earlier_full_windows=" ".join(sorted(full[sid])),
                            b03_old_frame=frame.get("exclude", "outside"), prior_table_hits=len(seen[sid]),
                            prior_family_table_threads=" ".join(sorted(set(by_family[fam])))))
    for part in [sid] + comments[sid]:
        d = docs[part]
        read.append(dict(thread_id=sid, source_id=part, source_sha=d["sha"], text_sha256=sha(d["text"]),
                         title_chars=len(d["title"]), text_chars=len(d["text"])))

anchors = []
for path in [D / "primary/evidence.psv", D / "context.psv"]:
    for row in table(path):
        doc = docs[row["source_id"]]
        text, q = doc["text"], row["quote"]
        assert text.count(q) == 1 and doc["thread_id"] in selection, row
        start = text.index(q)
        anchors.append(dict(**row, start=start, end=start+len(q), source_sha=doc["sha"]))
assert {docs[r["source_id"]]["thread_id"] for r in anchors} == selection.keys()
# Literal cross-check only. A missing distinct expression does not exclude a paraphrase.
checks = []
for term in ("novel view synthesis", "本地辅助编程", "逆散射", "BMS", "SIMIS", "胡椒：失败",
             "数学研究生面试回忆", "国创主持", "triple AI", "不定椭圆", "贪心神经网络"):
    hits = [s for s, d in docs.items() if term.casefold() in (d["title"]+d["text"]).casefold()]
    checks.append(dict(term=term, hits=len(hits), source_ids=" ".join(sorted(hits))))
stats = dict(input_head="9581464d692a95f040b5f1889ba3eed7ea6e6bbc", owner="/root/same_work",
             candidates={k: sum(k in c for c in channels.values()) for k in "FCT"},
             union=len(channels), union_full_here=len(set(selection) & channels.keys()),
             union_not_full_here=len(channels.keys() - selection.keys()),
             added_by_author_key=len(selection.keys() - channels.keys()),
             candidate_remaining_beyond_G01_here=sum(not full[k] and k not in selection for k in channels),
             candidate_prior_G01_full=sum(bool(full[k]) for k in channels),
             candidate_prior_G01_or_here=sum(bool(full[k]) or k in selection for k in channels),
             full_threads=len(selection), families=len({r["family"] for r in source_list}),
             prior_families=len({r["family"] for r in source_list if r["family_in_prior"]}),
             comments=len(read)-len(selection), title_chars=sum(r["title_chars"] for r in read),
             article_chars=sum(r["text_chars"] for r in read if r["source_id"] == r["thread_id"]),
             comment_chars=sum(r["text_chars"] for r in read if r["source_id"] != r["thread_id"]),
             anchors=len(anchors), platform_tokens=None, money=None, wall_reading_seconds=None)
outputs = {"pool.csv": pool, "source_history.csv": source_list, "read.csv": read, "earlier_rows.csv": earlier_rows,
           "anchors.csv": anchors, "term_hits.csv": checks}
files = {name: as_csv(rows) for name, rows in outputs.items()}
files["receipt.json"] = json.dumps({**stats, "inputs_sha256": inputs}, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
if len(sys.argv) == 1:
    for name, text in files.items():
        assert (D / name).read_bytes() == text.encode("utf-8"), name
elif len(sys.argv) == 2:
    output = Path(sys.argv[1])
    output.mkdir(exist_ok=False)
    for name, text in files.items():
        (output / name).write_bytes(text.encode("utf-8"))
else:
    raise SystemExit("Usage: python3 -B replay.py [new_output_directory]")
print(json.dumps(stats, ensure_ascii=False))
