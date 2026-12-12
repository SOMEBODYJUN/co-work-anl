"""Replay in study root with fresh destinations and Main's full, enriched cache."""
import json, subprocess, hashlib, shlex, datetime, sys, os
from pathlib import Path
out=Path("outputs/connection_independent_resume")
log=Path("logs/connection_independent_resume")
cache=Path(os.environ.get("A_SEARCH_DB",Path.cwd().parents[3]/"a-search-resume.sqlite"))
deps=Path(os.environ.get("A_DEPS",cache.parent/"a-deps"))
work=cache.parent/"a-connection-independent-resume"
work.mkdir(exist_ok=True)
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text())
p=load(out/"plan.json")
assert digest(out/"plan.json")==json.loads((log/"locks.jsonl").read_text().splitlines()[0])['sha256']
assert p["tool_sha"]==digest(Path(p["tool"])) and p["mask"]=="future"
def write(f,obj):
    with f.open("x") as fd:json.dump(obj,fd,ensure_ascii=False,indent=2);fd.write("\n")
def append(f,obj):
    with f.open("a") as fd:fd.write(json.dumps(obj,ensure_ascii=False)+"\n")
def emit(t,kind,**kw):
    print(t,end='')
    append(log/"display.jsonl",dict(utc=utc(),kind=kind,cmd=shlex.join(["python3",*sys.argv]),chars=len(t),**kw))
def call(tag,*params):
    cmd=["python3",p["tool"],"--db",str(cache),*params,"--mask","future"]
    started=utc()
    r=subprocess.run(cmd,env={**os.environ,"PYTHONPATH":str(deps),"PYTHONDONTWRITEBYTECODE":"1"},capture_output=True,text=True)
    append(log/"calls.jsonl",dict(tag=tag,started_utc=started,ended_utc=utc(),command="PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="+str(deps)+" "+shlex.join(cmd),status=r.returncode,stderr=r.stderr,stdout_chars=len(r.stdout)))
    if r.returncode:raise RuntimeError(r.stderr)
    a=json.loads(r.stdout)
    assert a["mask"]=="future"
    return a
def query():
    qdir=out/"queries";qdir.mkdir(exist_ok=True)
    chosen=[];decision=[];summaries=[]
    for label,question in p["questions"].items():
        found={}
        for q in question["search"]:
            name=q["id"];f=qdir/(name+".json")
            if not f.exists():
                args=["search",*q["terms"],"--channel",q["channel"],"--origin","reader","--distinct-threads","--limit",str(p["budget"]["candidate_cap_per_query"])]
                if q["parent"]:args+=["--parent",q["parent"]]
                write(f,call(name,*args))
            a=load(f)
            assert a["terms"]==q["terms"] and a["mask"]=="future" and a["origin"]=="reader" and a["parent_query"]==q["parent"]
            found[name]=[v["thread_id"] for v in a["hits"]]
            summaries.append(dict(query=name,total_sources=a["total_sources"],total_threads=a["total_threads"],returned=found[name]))
        n=0
        while n<4:
            prev=n
            for name,ids in found.items():
                if n>=4:break
                for rank,sid in enumerate(ids,1):
                    if sid not in chosen:
                        chosen.append(sid);n+=1
                        decision.append(dict(slot=label+str(n),from_query=name,rank=rank,thread_id=sid));break
            if prev==n:break
    assert len(chosen)==len(set(chosen))<=8 and p["seed"] not in chosen
    for pick in decision:pick["also_returned"]=[q['query'] for q in summaries if pick['thread_id'] in q['returned'] and pick['from_query']!=q['query']]
    rec=dict(planned_cap=8,summary=summaries,selection=decision,returned_unique=len(set(sum((v["returned"] for v in summaries),[]))),utc=utc())
    write(out/"selection.json",rec);emit(json.dumps(rec,ensure_ascii=False)+"\n","selection")
def fetch():
    rows=[]
    for pick in load(out/"selection.json")["selection"]:
        sid=pick["thread_id"];f=work/(sid+'.json')
        if not f.exists():write(f,call(sid,"thread",sid))
        a=load(f);ds=a["documents"]
        assert a["mask"]=="future" and a["thread_id"]==sid and ds[0]["source_id"]==sid and all(d["thread_id"]==sid for d in ds)
        rows.append(dict(**pick,thread_file_sha=digest(f),article_chars=len(ds[0]['text']),comments=len(ds)-1,comment_chars=sum(len(d["text"]) for d in ds[1:]),sources=[{"source_id":d["source_id"],"sha":d["sha"]} for d in ds]))
    write(out/"threads.json",rows)
    emit(json.dumps([{k:v for k,v in r.items() if k in ["slot","thread_id","article_chars","comments","comment_chars"]} for r in rows])+"\n","inventory")
def show(spec):
    slot,_,part=spec.partition(':')
    pick=next(r for r in load(out/"threads.json") if r["slot"]==slot)
    f=work/(pick["thread_id"]+'.json')
    assert digest(f)==pick["thread_file_sha"]
    text=''.join(f"{slot}.{i} {d['source_id']} {d['year']} {d['title']}\n{d['text']}\n" for i,d in enumerate(load(f)["documents"]))
    lo,hi=map(int,part.split("-")) if part else (0,len(text))
    hi=min(hi,len(text))
    assert 0<=lo<hi<=len(text)
    emit(text[lo:hi],"thread",slot=slot,thread_id=pick["thread_id"],start=lo,end=hi,full_chars=len(text))
if __name__=="__main__":
    if sys.argv[1]=="query":query()
    if sys.argv[1]=="fetch":fetch()
    if sys.argv[1]=="show":
        for val in sys.argv[2:]:show(val)
