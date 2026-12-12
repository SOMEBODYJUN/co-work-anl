"""Verify citations, read coverage and retrieval costs. Run in a study copy with cache."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys
from collections import Counter
out=Path(__file__).resolve().parent
study=out.parents[1]
log=study/'logs'/'connection_continue'
old=study/'outputs'/'tool_user'
prev=study/'logs'/'tool_user'
w=Path(sys.argv[1])
load=lambda p:json.loads(p.read_text())
lines=lambda p:[json.loads(s) for s in p.read_text().splitlines()]
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sys.flags.optimize==0
block=set(load(prev/'future_mask_audit.json')['mask_full'])
plan=load(old/'query_plan.json')
qkeys=[r['key'] for r in plan['questions']]
seeds={r['seed'] for r in plan['questions']}
sources={}
def read(s):
    assert s not in block
    r=load(w/'reads'/(s+'.json'))
    assert r['mask']=='future' and r['thread_id']==s
    docs={v['source_id']:v for v in r['documents']}
    return docs
def meta(s):
    d=list(read(s).values())
    return dict(title_chars=len(d[0]['title']),body_chars=len(d[0]['text']),comment_chars=sum(len(o['text']) for o in d[1:]),comments=len(d)-1)
def cost(ids):
    ids=list(ids)
    r={k:sum(sources[i][k] for i in ids) for k in ['body_chars','comments','comment_chars','title_chars']}
    r.update(threads=len(ids),body_and_comment_chars=r['body_chars']+r['comment_chars'])
    return r
def incoming(s):
    return s not in seeds and int(hashlib.sha256(s.encode()).hexdigest(),16)%3==0
def narrow(d):
    return {k:d[k] for k in ['body_chars','comments','comment_chars','title_chars']}
def table(rec):
    return {v['query_id'].split('.')[-1]:[h['thread_id'] for h in v['hits']] for v in rec['queries']}
def report(rec):
    t=table(rec)
    ids=set(sum(t.values(),[]))
    assert ids==set(r['thread_id'] for r in rec['threads'])
    for r in rec['threads']:
        sid=r['thread_id']
        assert narrow(r)==meta(sid)
        sources[sid]=meta(sid)
        assert {k:v['sha'] for k,v in read(sid).items()}==r['ids_and_sha']
    u={}
    base=['literal','near','blocking','sorted']
    for ch,j in zip(t,rec['queries']):
        other=set(i for z in base if z!=ch for i in t.get(z,[]))
        u[ch]=dict(source_universe_hits=j['total_sources'],thread_universe_hits=j['total_threads'],
            returned=t[ch],only_here_vs_other_base=sorted(set(t[ch])-other) if ch in base else None,
            cost_if_read_alone=cost(t[ch]),query_seconds=j['seconds'])
    return dict(total=cost(ids),raw_slots=sum(map(len,t.values())),query_seconds=sum(q['seconds'] for q in rec['queries']),channels=u)
recs={}
summary=dict(rounds={},delta={},rerun=load(log/'replay.json')['completed'])
for phase in ('old','plus'):
    for k in qkeys:
        key=k+'.'+phase
        rec=load(old/(key+'.json'))
        recs[key]=rec
        summary['rounds'][key]=report(rec)
for s in seeds:sources[s]=meta(s)
def ids(key):return {t['thread_id'] for t in recs[key]['threads']}
for k in qkeys:
    a,b=ids(k+'.old'),ids(k+'.plus')
    assert not any(map(incoming,a))
    left,right=table(recs[k+'.old']),table(recs[k+'.plus'])
    summary['delta'][k]=dict(cost_newly_selected=cost(b-a),cost_common=cost(a&b),cost_displaced=cost(a-b),
        incoming=sorted(s for s in b-a if incoming(s)),old_promoted=sorted(s for s in b-a if not incoming(s)),
        displaced=sorted(a-b),per_channel={c:dict(in_=sorted(set(right[c])-set(left[c])),out=sorted(set(left[c])-set(right[c]))) for c in left})
initial=set().union(*(ids(k+'.old') for k in qkeys))
updated=set().union(*(ids(k+'.plus') for k in qkeys))
summary['original_retrieval']=dict(old=cost(initial),plus=cost(updated),overlap=cost(initial&updated),
    newly_selected=cost(updated-initial),displaced=cost(initial-updated),union=cost(initial|updated))
old_requests=lines(prev/'read.jsonl')
old_ids={i for r in old_requests for i,_ in r['requested']}
assert not old_ids-(initial|updated)
summary['old_read_log']=dict(request_batches=len(old_requests),requested_once_per_thread=cost(old_ids),other_fetched_ids=sorted((initial|updated)-old_ids),
    caution='原使用者请求所涉整串规模，不能证实每次渲染完整；未重算其首读或模型消费。')
cites=Counter()
def verify(a,who):
    sid=a['thread_id']
    docs=read(sid)
    if who=='continuation':
        assert a['read_sources']==list(docs)
        assert a['source_sha']==docs[sid]['sha']
    for e in a.get('evidence',[]):
        doc=docs[e['source_id']]
        assert doc['sha']==e['sha'] and doc[e['field']][e['start']:e['end']]==e['quote']
        cites[who]+=1
for key in ['prior.old','dispute.old','vacancy.old','vacancy.plus']:
    for a in load(old/(key+'.decisions.json'))['decisions']:verify(a,'previous')
covered={}
seen=set(initial|updated|seeds)
summary['follow']={}
for p in sorted(out.glob('*.hits.json')):
    key=p.name.split('.hits')[0]
    rec=load(p)
    assert rec['plan_sha256']==digest(out/(key+'.plan.json'))
    recs[key]=rec
    assert load(out/(key+'.plan.json'))['utc']<=rec['start_utc']
    summary['follow'][key]={**report(rec),'marginal':cost(ids(key)-seen),
       'simulated_batch':{s:('incoming' if incoming(s) else 'old') for s in ids(key)}}
    seen.update(ids(key))
for r in lines(log/'locks.jsonl'):
    p=out/r['path']
    assert digest(p)==r['sha256']
    key='.'.join(p.name.split('.')[:2])
    for a in load(p).get('decisions',[]):
        verify(a,'continuation')
        sid=a['thread_id']
        ranks={v['query_id']:dict(rank=i,source_id=h['source_id']) for v in recs[key]['queries'] for i,h in enumerate(v['hits'],1) if h['thread_id']==sid}
        assert a['ranks']==ranks
        covered.setdefault(key,set()).add(sid)
for key,s in covered.items():
    assert s==ids(key)|({'ZH-B84C9CCF97'} if key=='dispute.plus' else set())
readlog=lines(log/'read.jsonl')
actual={r['thread_id'] for r in readlog}
assert actual==set.union(*covered.values())
for i in actual:
    end=0
    for r in [t for t in readlog if t['thread_id']==i]:
        assert r['interval'][0]<=end and narrow(r)==sources[i]
        end=max(end,r['interval'][1])
    assert end==r['rendered_length']
core=ids('prior.plus')|ids('dispute.plus')
args=lines(log/'argv.jsonl')
done=datetime.now(timezone.utc)
summary.update(citation_slices_checked=cites,continuation=dict(full_threads=cost(actual),
      required_plus=cost(core),selected_by_original_old=cost(core&initial),new_in_required_plus=cost(core-initial),
      new_follow_excluding_seeds=cost(actual-core-seeds),extra_seeds=cost(actual&seeds-core),
      intervals=len(readlog),read_commands=sum(a['argv'][2]=='read' for a in args),
      rendered_requested_including_ids=sum(t['interval'][1]-t['interval'][0] for t in readlog),
      one_truncation_reopened='ZH-4A9749EB58 [5500,8500), 包含前后已显示的重叠',
      locked_decision_and_plan_writes=len(lines(log/'locks.jsonl')),read_window=[readlog[0]['utc'],readlog[-1]['utc']],
      last_decision_utc=lines(log/'locks.jsonl')[-1]['utc'],as_of_check=done.isoformat(),tokens=None,price=None,
      seconds_from_replay_to_check=(done-datetime.fromisoformat(args[0]['utc'])).total_seconds(),
      decision_and_plan_file_chars=sum(len((out/r['path']).read_text()) for r in lines(log/'locks.jsonl'))))
print(json.dumps(summary,ensure_ascii=False,indent=2))
