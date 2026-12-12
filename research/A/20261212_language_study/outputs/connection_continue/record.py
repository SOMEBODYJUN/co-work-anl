"""Save manual decisions from stdin with exact spans and search ranks."""
from pathlib import Path
from datetime import datetime,timezone
import sys,json,hashlib
out=Path(__file__).resolve().parent
study=out.parents[1]
log=study/'logs'/'connection_continue'
old=study/'outputs'/'tool_user'
w=Path(sys.argv[1])
action,name=sys.argv[2:4]
load=lambda p:json.loads(p.read_text())
now=lambda:datetime.now(timezone.utc).isoformat()
d=json.load(sys.stdin)
d.update(actor='/root/a_connection_continue',utc=now())
dst=out/(name+'.json')
audit=load(study/'logs'/'tool_user'/'future_mask_audit.json')
def rec(a):
    sid=a['thread_id']
    assert sid not in audit['mask_full']
    raw=load(w/'reads'/(sid+'.json'))
    assert raw['mask']=='future' and raw['thread_id']==sid
    r=raw['documents']
    docs={v['source_id']:v for v in r}
    reads=[json.loads(t) for t in (log/'read.jsonl').read_text().splitlines() if json.loads(t)['thread_id']==sid]
    seen=0
    for i in reads:
        start,end=i['interval']
        assert start<=seen
        seen=max(seen,end)
    assert reads and seen==reads[-1]['rendered_length']
    a['read_sources']=list(docs)
    a['source_sha']=r[0]['sha']
    a['evidence']=[]
    for q in a.pop('quotes'):
        key,field,quote=(sid,'text',q) if type(q)==str else (sid+q[0],*q[1:])
        v=docs[key]
        start=v[field].index(quote)
        assert v[field].count(quote)==1,(key,quote)
        a['evidence'].append(dict(source_id=key,sha=v['sha'],field=field,start=start,end=start+len(quote),quote=quote))
    a['ranks']={}
    for p in ([old/(name.split('.')[0]+'.plus.json')] if 'follow' not in name else [out/('.'.join(name.split('.')[:2])+'.hits.json')]):
        for query in load(p)['queries']:
            for i,h in enumerate(query['hits'],1):
                if h['thread_id']==sid:
                    a['ranks'][query['query_id']]=dict(rank=i,source_id=h['source_id'])
for a in d.get('decisions',[]):rec(a)
if action=='lock':
    assert d['parent'].endswith('.literal') or d['parent'].endswith('.near')
    assert d['parent'].startswith(name.split('.')[0]+'.plus.')
    assert d['limit']==6 and d['mask']=='future'
else:
    assert d['decisions']
with dst.open('x') as f:
    print(json.dumps(d,ensure_ascii=False,indent=2),file=f)
with (log/'locks.jsonl').open('a') as f:
    print(json.dumps(dict(utc=now(),path=dst.name,sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),argv=['record.py','$W',action,name])),file=f)
print(dst.name)
