"""Reproduce M1: keep or amend first claims and add source-specific findings from reader's stdin."""
from datetime import datetime, timezone
import json, pathlib, hashlib, sys
def now(): return datetime.now(timezone.utc)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(data):return json.dumps(data,ensure_ascii=False,indent=2)+"\n"
packet=json.load(sys.stdin)
reader=dict(agent='/root/a_dev1_informed_retry2',model='gpt-6.3-astra',effort='xhigh')
pair=packet["pair"]
log=f'logs/informed/dev1_m1_attempt2_{pair:02d}.json'
prepared=[]
start=packet["reads"][0]["utc"]
command="python3 logs/informed/lock_m1.py < reader judgments and read trace (stdin)"
assert not pathlib.Path(log).exists()
for sid,change in packet['rows'].items():
    primary=pathlib.Path(f"outputs/primary/{sid}.first.json")
    reference=pathlib.Path(f"inputs/{sid}.json")
    obj=json.loads(primary.read_text())
    inp=json.loads(reference.read_text())
    article=inp["article"]
    sources=[article]+inp["comments"]
    lookup={s['source_id']:s for s in sources}
    assert obj['read_sources']==list(lookup) and obj['source_sha']==article['sha'] and obj['batch'].startswith('dev1')
    assert obj["input_sha256"]==sha(reference)
    t=now()
    obj.update(reader=reader,attempt=2,mode="m1",primary_sha256=sha(primary),process=change["process"],research_value=change['value'])
    old={c["id"]:c for c in obj["claims"]}
    def resolve(ref):
        n,q=ref
        field="title" if n=="T" else "text"
        s=sources[0 if n=="T" else n]
        if q not in s[field]:raise ValueError((sid,n,q))
        return dict(source_id=s["source_id"],quote=q,field=field,start=s[field].index(q))
    corrected={}
    removed=change.get("remove",{})
    for cid,(reason,patch) in change.get("fix",{}).items():
        corrected[cid]=reason
        if "refs" in patch:patch['evidence']=list(map(resolve,patch.pop("refs")))
        if "extra" in patch:old[cid]["evidence"].extend(map(resolve,patch.pop("extra")))
        old[cid].update(patch)
    new=[]
    for n,(sub,ob,stage,kind,st,sup,refs) in enumerate(change.get('add',[])):
        new.append(dict(id=f"m{n+1}",subject=sub,object=ob,stage=stage,type=kind,statement=st,support=sup,evidence=list(map(resolve,refs))))
    obj["revision_delta"]=dict(retained=[c for c in old if c not in corrected and c not in removed],corrected=corrected,deleted=removed,added={c["id"]:c["statement"] for c in new},basis="对照primary first。修订及新增的短引与阶段在同ID的claims中。",note=change['note'])
    obj["claims"]=[c for k,c in old.items() if k not in removed]+new
    for c in obj['claims']:
        c.setdefault('support',("推断，支持与限制见本条陈述" if "推断" in c['type'] else "材料内有据，限于所标来源及其陈述性质"))
        c["time"]=c['stage']
        assert c["evidence"]
        for evidence in c["evidence"]:
            source=lookup[evidence["source_id"]]
            k=evidence["start"]
            q=evidence["quote"]
            assert source[evidence["field"]][k:k+len(q)]==q
            evidence['source_year']=source["year"]
    for q in obj["questions"]:q['provenance']='primary first，M1保留'
    obj['questions'].extend(dict(question=q,discriminator=d,query=u,executed=False,provenance='M1回读新增，已见初稿') for q,d,u in change.get("q",[]))
    obj["uncertainties"]+=change.get('u',[])
    obj['cost']=dict(article_chars=len(article['text']),comment_chars=sum(len(c['text']) for c in inp["comments"]),comments=len(inp["comments"]),first_file_chars=len(primary.read_text()),input_file_chars=len(reference.read_text()),read_log=log,write_command=command,started_utc=start,completed_utc=t.isoformat(),shared_batch_seconds_to_prepare=(t-datetime.fromisoformat(start.replace("Z","+00:00"))).total_seconds(),time_note="从本组首次读取初稿到两篇写入准备，区间重叠，按一组计一次。展示字符含格式和元数据，以日志为准。校验程序复取文件不算模型阅读。",tokens=None,amount=None)
    out=pathlib.Path(f"outputs/m1/{sid}.json")
    assert not out.exists()
    prepared.append((out,dump(obj),dict(sid=sid,primary_sha256=sha(primary),input_sha256=sha(reference),claims=len(obj['claims']),quotes=sum(len(c['evidence']) for c in obj['claims']),read_sources=len(sources))))
rows=[]
for out,s,meta in prepared:
    with out.open('x') as f:f.write(s)
    assert json.loads(out.read_text())["source_id"]==meta['sid']
    rows.append(dict(**meta,file=str(out),output_chars=len(s),sha256=sha(out)))
end=now()
info=dict(reader=reader,attempt=2,pair=pair,mode='m1',reads=packet['reads'],start_utc=start,end_utc=end.isoformat(),shared_wall_s=(end-datetime.fromisoformat(start.replace("Z","+00:00"))).total_seconds(),write_command=command,outputs=rows,tokens=None,amount=None)
with open(log,'x') as f:f.write(dump(info))
print(log,rows)
