"""Run from study directory. Cache and replay copies stay outside the repository."""
from pathlib import Path
import hashlib, json, sys, subprocess, time
import importlib.metadata as md
from datetime import datetime, timezone

study = Path(__file__).resolve().parents[2]
out = study/'outputs'/'connection_continue'
log = study/'logs'/'connection_continue'
w = Path(sys.argv[1]).resolve()
assert study.parents[2] not in w.parents and sys.flags.optimize == 0
old = study/'outputs'/'tool_user'
evidence = study/'logs'/'tool_user'
load = lambda p: json.loads(p.read_text())
digest = lambda b: hashlib.sha256(b).hexdigest()
at = lambda: datetime.now(timezone.utc).isoformat()
audit = load(evidence/'future_mask_audit.json')
def dump(p,d):
    with p.open('x') as f:
        print(json.dumps(d,ensure_ascii=False,indent=2),file=f)
def run(cmd):
    with (log/'argv.jsonl').open('a') as f:
        print(json.dumps(dict(utc=at(), argv=cmd),ensure_ascii=False),file=f)
run([Path(sys.argv[0]).name,'$W',*sys.argv[2:]])
sys.path.insert(0,str(study/'tools'))
stamp = at()
# Execute the old file in a fresh module with its original path for ROOT and manifest.
import types
c=types.ModuleType("corpus")
c.__file__=str(study/'tools'/'corpus.py')
b=subprocess.check_output(['git','show',audit['source_at']+':research/A/20261212_language_study/tools/corpus.py'],cwd=study)
assert digest(b)==audit['hashes']['tools/corpus.py']
sys.modules['corpus']=c
exec(compile(b,c.__file__,'exec'),c.__dict__)
import tool_user_run as u
assert u.corpus is c
hashes={k:digest((study/k).read_bytes()) for k in ['tools/tool_user_run.py','tools/corpus_extra.py','protocol/materials.json','tools/requirements-tools.txt']}
assert hashes['tools/tool_user_run.py']=='3f3f456212e5af371f5428a80fb8ee7410b7253727731a795e00cafc860ce29a'
for k in ['tools/corpus_extra.py','protocol/materials.json']:
    assert hashes[k]==audit['hashes'][k]
assert u.digest(old/'query_plan.json')==(evidence/'query_plan.sha256').read_text().split()[0]
def safe(full):
    h=c.masked_threads(full,'future')
    assert h==set(audit['mask_full']) and len(h)==78
    return h
def inspect_result(h,db,d):
    threads={t['thread_id']:t for t in d['threads']}
    assert set(threads)=={hit['thread_id'] for q in d['queries'] for hit in q['hits']}
    assert not h.intersection(threads)
    for t,r in threads.items():
        rows=db.execute("select source_id,sha from docs where thread_id=?",(t,))
        assert dict(rows)==r['ids_and_sha']
    for q in d['queries']:
        assert q['mask']=='future' and q['limit']==6 and q['distinct_threads']
        assert not q['seed'] or c.root_of(db,q['seed']) not in h
        for v in q['hits']:
            t=v['thread_id']
            assert v['sha']==threads[t]['ids_and_sha'][v['source_id']]
            row=db.execute("select * from docs where source_id=?",(v['source_id'],)).fetchone()
            assert row['kind']==v['kind'] and row['thread_id']==t
            for span in v['evidence']:
                assert span['match']==row[span['field']][span['start']:span['end']]
def no_time(d):
    return {k:no_time(v) for k,v in d.items() if k not in ('seconds','cli_seconds','start_utc','completed_utc','reused','first_fetches')} if type(d)==dict else list(map(no_time,d)) if type(d)==list else d
if sys.argv[2]=='replay':
    versions={key:md.version(key) for key,ver in [line.split('==') for line in (study/'tools/requirements-tools.txt').read_text().splitlines()]}
    result=dict(started=stamp,source_at=audit['source_at'],sha256={**hashes,'tools/corpus.py':digest(b)},python=sys.version,versions=versions,
        query_plan_sha256=u.digest(old/'query_plan.json'),build=c.build(w/'all.sqlite'),replayed={})
    full=c.open_cache(w/'all.sqlite')
    h=safe(full)
    u.extra.enrich(full,w/'all.sqlite')
    u.OUT=w/'outputs'
    u.LOG=w/'logs'
    for dr in (u.OUT,u.LOG): dr.mkdir()
    (u.OUT/'query_plan.json').write_bytes((old/'query_plan.json').read_bytes())
    locks=[json.loads(s) for s in (evidence/'retrieval_locks.jsonl').read_text().splitlines()]
    for add in (False,True):
        u.build_batch(w/'batch.sqlite',full,add)
        info=load(u.LOG/('append.json' if add else 'old.json'))
        result['plus' if add else 'old']={k:v for k,v in info.items() if k!='index'}
        db=c.open_cache(w/'batch.sqlite')
        for lock in locks:
            name=lock['file']
            key,phase,_=name.split('.')
            if (phase=='plus')!=add: continue
            assert u.digest(old/name)==lock['sha256']
            d=load(old/name)
            inspect_result(h,db,d)
            u.retrieve(w,full,phase,key,None,None)
            re=load(u.OUT/name)
            inspect_result(h,db,re)
            assert no_time(re)==no_time(d)
            result['replayed'][name]=dict(saved_sha=lock['sha256'],mask_future=True,source_and_spans_checked=True,
                same_query_hits_and_thread_metadata=True,queries=len(d['queries']),threads=len(d['threads']))
        db.close()
    for q in load(old/'query_plan.json')['questions']:
        sid=q['seed']
        assert sid not in h
        res=u.cli(w/'batch.sqlite',['thread',sid],h)
        assert any(r['source_id']==q['source_id'] and r['sha']==q['source_sha'] and q['quote'] in r['text'] for r in res['documents'])
        cache=w/'reads'/(sid+'.json')
        if not cache.exists(): dump(cache,res)
    result.update(completed=at(),future_families_members=len(h))
    dump(log/'replay.json',result)
    full.close()
elif sys.argv[2]=='read':
    assert load(log/'replay.json')['future_families_members']==78
    allowed={q['seed'] for q in load(old/'query_plan.json')['questions']}
    for name in [*load(log/'replay.json')['replayed'],*[p.name for p in out.glob('*.hits.json')]]:
        allowed.update(t['thread_id'] for t in load((out if 'hits' in name else old)/name)['threads'])
    for arg in sys.argv[3:]:
        sid,*s=arg.split(':')
        assert sid in allowed and sid not in audit['mask_full']
        r=load(w/'reads'/(sid+'.json'))
        assert r['mask']=='future' and r['thread_id']==sid
        d=r['documents']
        text=''.join('\n['+v['source_id']+'] '+(v['title']+'\n' if i==0 else '')+v['text'] for i,v in enumerate(d))
        a,z=map(int,s) if s else (0,len(text))
        z=min(z,len(text))
        print(sid,a,z,len(text),text[a:z])
        with (log/'read.jsonl').open('a') as f:
            print(json.dumps(dict(utc=at(),thread_id=sid,interval=[a,z],rendered_length=len(text),body_chars=len(d[0]['text']),title_chars=len(d[0]['title']),
                comments=len(d)-1,comment_chars=sum(len(x['text']) for x in d[1:]))),file=f)
