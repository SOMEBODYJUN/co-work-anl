"""Run in study root. read first, then source using the first display receipt, then lock from a UTF-8 transcript.
Transcript lines: process; value; uncertainty; delta; ?question|evidence|query; kind|scope|claim|quote|... .
Quote prefixes: t: for title, n: for comment number (1-based), else article.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,re
def now():return datetime.now(timezone.utc).isoformat()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
def save(path,o):
    data=json.dumps(o,ensure_ascii=False,indent=2)+'\n'
    with path.open('x',encoding='utf8') as f:f.write(data)
    return len(data)
time=now()
mode,num=sys.argv[1:3]
frozen=json.loads(Path('protocol/HOLDOUT_FREEZE_v3.json').read_text())['holdout_input_file_hashes']
sid=list(frozen)[int(num)-1]
p=Path('outputs/primary/'+sid+'.first.json')
s=Path('inputs/'+sid+'.json')
out=Path('outputs/m1/'+sid+'.json')
lock=Path('logs/holdout_m1_v9/'+sid+'.lock.json')
assert int(num) in (21,22,23,24) and not out.exists() and not lock.exists()
digest_p=digest(p)
ledger=None
for lf in ['logs/holdout_primary_v3/locks.jsonl','logs/holdout_primary_resume/locks.jsonl','logs/holdout_primary_v7/ledger.jsonl']:
    if not Path(lf).exists():continue
    for line in Path(lf).read_text().splitlines():
        if str(p) in line and json.loads(line).get('path')==str(p):
            assert json.loads(line)['sha256']==digest_p
            ledger=lf
assert ledger
cmd=f'python3 logs/holdout_m1_v9/read_lock.py {mode} {num}'
if mode=='first':
    show=p.read_text()
    print(js({'started_utc':time,'draft_display_chars':len(show),'sha256':digest_p,'cmd':cmd}))
    print(show)
    sys.exit()
receipt=json.loads(sys.argv[3])
assert receipt['sha256']==digest_p and receipt['started_utc']<=time
assert digest(s)==frozen[sid]
src=json.loads(s.read_text())
a=src['article'];co=src['comments'];docs=[a,*co]
if mode=='source':
    show=s.read_text()
    print(js({**receipt,'source_started_utc':time,'source_display_chars':len(show),'source_cmd':cmd+' <first-receipt>'}))
    print(show)
    sys.exit()
assert mode in ('check','lock') and receipt['source_started_utc']<=time
transcript=sys.stdin.read().strip()
lines=transcript.splitlines()
process,value,unc,delta,*content=lines
claims=[];questions=[]
for l in content:
    if l.startswith('?'):
        q,e,t=l[1:].split('|');questions.append(dict(question=q,evidence_to_change=e,query=t));continue
    k,scope,statement,*quotes=l.split('|');assert quotes
    evidence=[]
    for q in quotes:
        i=0;field='text'
        if q.startswith('t:'):field='title';q=q[2:]
        elif re.match(r'^\d+:',q):j,q=q.split(':',1);i=int(j)
        d=docs[i];pos=d[field].find(q)
        assert q and pos>=0,(i,q)
        evidence.append(dict(source_id=d['source_id'],source_sha=d['sha'],field=field,quote=q,start=pos,end=pos+len(q)))
    claims.append(dict(id=len(claims)+1,kind=k,scope=scope,statement=statement,evidence=evidence))
assert claims and questions
end=now()
cost=dict(started_utc=receipt['started_utc'],source_started_utc=receipt['source_started_utc'],ended_utc=end,
    wall_seconds=(datetime.fromisoformat(end)-datetime.fromisoformat(receipt['started_utc'])).total_seconds(),
    article_chars=len(a['text']),comments=len(co),comment_chars=sum(len(c['text']) for c in co),
    commands=[receipt['cmd'],receipt['source_cmd'],*receipt.get('extra_commands',[]),cmd+' <source-receipt> < transcript'],
    source_display_chars=receipt['source_display_chars'],draft_display_chars=receipt['draft_display_chars'],
    input_file_sha256=frozen[sid],tokens=None,price=None,
    review_runs=receipt.get('review_runs',[]), command_count=3+len(receipt.get('extra_commands',[])))
r=dict(source_id=sid,source_sha=a['sha'],stage='m1',reader=dict(agent='/root/holdout_m1_v9',model='gpt-6.3-astra',effort='xhigh',config_source='Main confirmed explicit spawn arguments, fork_turns=none. Internal model fingerprint unavailable.'),
    primary_path=str(p),primary_sha256=digest_p,primary_lock=ledger,read_sources=[d['source_id'] for d in docs],
    process=process,claims=claims,questions=questions,queries_executed=[],uncertainties=unc,research_value=value,revision_delta=delta,cost=cost)
assert r['source_id']==a['source_id']
if mode=='check':
    show=transcript+'\n\n'+s.read_text()
    print(js(dict(review_utc=time,command=cmd+' <source-receipt> < transcript',result_display_chars=len(transcript),source_display_chars=len(s.read_text()),transcript_sha256=hashlib.sha256(transcript.encode()).hexdigest())))
    print(show)
    sys.exit()
assert cost['review_runs']
size=save(out,r)
o=dict(path=str(out),source_id=sid,sha256=digest(out),utc=now(),primary_sha256=digest_p,output_chars=size,cost=cost,reader=r['reader'],read_sources=r['read_sources'],input_file_sha256=frozen[sid],primary_path=str(p),primary_lock=ledger)
reloaded=json.loads(out.read_text())
assert reloaded==r
for c in reloaded['claims']:
    for e in c['evidence']:
        doc=next(x for x in docs if x['source_id']==e['source_id'])
        assert doc['sha']==e['source_sha'] and doc[e['field']][e['start']:e['end']]==e['quote']
save(lock,o)
print(sid,o['sha256'],size,len(claims),len(co),cost['wall_seconds'])
