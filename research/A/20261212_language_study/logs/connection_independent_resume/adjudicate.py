"""Manually supplied interpretations. Verify coordinates against full, masked source threads."""
import json,sys,shlex,hashlib,datetime
from pathlib import Path
from run import out,log,work,p,load,utc,write,append,digest
seed=json.loads(Path("inputs",p["seed"]+".json").read_text())
assert seed["article"]["sha"]==p["seed_sha"]
assert digest(Path(p["first"]))==p["sha256"]
src={"S":[seed["article"],*seed["comments"]]}
displays=[json.loads(line) for line in (log/"display.jsonl").read_text().splitlines()]
rows=load(out/"threads.json")
for row in rows:
    sid=row["thread_id"];slot=row["slot"];f=work/(sid+".json")
    assert digest(f)==row["thread_file_sha"]
    src[slot]=load(f)["documents"]
    views=[v for v in displays if v.get("slot")==slot]
    assert views and set(range(views[0]["full_chars"]))==set(i for v in views for i in range(v["start"],v["end"]))
    assert [d["source_id"] for d in src[slot]]==[s["source_id"] for s in row["sources"]]
def locate(spec):
    key,q=spec.split(":",1)
    slot,_,n=key.partition(".")
    d=src[slot][int(n or 0)]
    field="title" if q.startswith("T=") else "text"
    if field=="title":q=q[2:]
    start=d[field].find(q);end=start+len(q)
    assert q and start>=0 and d[field][start:end]==q,(key,q)
    return dict(source_id=d["source_id"],field=field,quote=q,start=start,end=end,source_sha=d["sha"])
def save(label):
    crow=[r for r in rows if r["slot"].startswith(label)]
    details=[];meta={}
    for line in sys.stdin.read().splitlines():
        if not line:continue
        parts=line.split("|")
        if len(parts)==2:meta[parts[0]]=parts[1];continue
        keys,kind,subject,claim,effect,*specs=parts
        assert specs
        evidence=[locate(q) for q in specs]
        for k in keys.split(","):
            assert k in src and any(e["source_id"] in [d["source_id"] for d in src[k]] for e in evidence),k
        details.append(dict(id=label+str(len(details)+1).zfill(2),threads=keys.split(","),kind=kind,subject=subject,statement=claim,implication=effect,evidence=evidence))
    assert set(r["slot"] for r in crow).issubset(set(v for d in details for v in d["threads"]))
    assert {"before","after","unresolved","retrieval"}<=set(meta)
    q=p["questions"][label]
    a=dict(plan="outputs/connection_independent_resume/plan.json",plan_sha=digest(out/"plan.json"),reader=p["reader"],seed=p["seed"],seed_sha=p["seed_sha"],first_sha=p["sha256"],question=q["original"],pointer=q["json_pointer"],selected=crow,reader_notes=meta,claims=details,completed_utc=utc())
    f=out/(label+".json");write(f,a)
    lock=dict(path=str(f),sha256=digest(f),locked_utc=utc(),artifact_chars=len(f.read_text()),claims=len(details),citations=sum(len(d["evidence"]) for d in details),cmd=shlex.join(["python3",*sys.argv])+" (stdin: reader interpretation)")
    append(log/"locks.jsonl",lock);print(lock)
def finish():
    calls=[json.loads(v) for v in (log/"calls.jsonl").read_text().splitlines()]
    locks=[json.loads(v) for v in (log/"locks.jsonl").read_text().splitlines()]
    assert all(digest(Path(k["path"]))==k["sha256"] for k in locks)
    full={d["source_id"]:d for docs in src.values() for d in docs}
    for label in "AB":
        for c in load(out/(label+".json"))["claims"]:
            for e in c["evidence"]:
                d=full[e["source_id"]];assert e["source_sha"]==d["sha"] and d[e["field"]][e["start"]:e["end"]]==e["quote"]
    qfiles=sorted((out/"queries").glob("*.json"))
    rfiles=qfiles+[out/(f+".json") for f in ("selection","threads","plan","A","B")]
    rec=dict(reader=p["reader"],started_utc=p["created_utc"],completed_utc=utc(),calls=len(calls),failed_calls=sum(c["status"]!=0 for c in calls),query_rows=sum(len(load(f)["hits"]) for f in qfiles),distinct_candidates=load(out/"selection.json")["returned_unique"],full_threads=len(rows),full_comments=sum(r["comments"] for r in rows),article_chars=sum(r["article_chars"] for r in rows),comment_chars=sum(r["comment_chars"] for r in rows),thread_display_chars=sum(d["chars"] for d in displays if d["kind"]=="thread"),selection_inventory_chars=sum(d["chars"] for d in displays if d["kind"]!="thread"),tool_stdout_chars=sum(c["stdout_chars"] for c in calls),artifact_chars={str(f):len(f.read_text()) for f in rfiles},verified_citations=sum(r.get("citations",0) for r in locks),note="工具输出字符含JSON及未展示的其他候选片段。全文展示含标题、来源、年份、换行，已按展示区间校验完整。种子沿用本人首读，查阅共同说明、原问题、查询程序和另看8个首位锚词不计作新读正文。墙钟从事前计划至结果核验，含写脚本与解释。缓存由Main重建。",tokens=None,price=None)
    write(log/"completed.json",rec)
    print(rec)
if __name__=="__main__":
    try:
        if sys.argv[1]=="verify":finish()
        else:save(sys.argv[1])
    except Exception as e:
        append(log/"failed_checks.jsonl",dict(utc=utc(),error=str(e),command=shlex.join(["python3",*sys.argv])));raise
