"""Replay v9 against an existing full cache and recheck all quoted slices.

From the study directory with A_SEARCH_DB set. This never rewrites the recorded run.
"""
import hashlib, json, os, sys, subprocess, time, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations

out=Path('outputs/holdout_connections_v9')
log=Path('logs/holdout_connections_v9')
def read(p):
    return json.loads(p.read_text())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def now():
    return datetime.datetime.now(datetime.UTC).isoformat()
def replay(rec):
    argv=[os.environ['A_SEARCH_DB'] if a=='$A_SEARCH_DB' else a for a in rec['argv']]
    result=json.loads(subprocess.check_output([sys.executable,*argv],text=True))
    assert result['mask']=='holdout'
    result.pop('seconds')
    return result

start=time.monotonic()
report=dict(utc=now(),check_sha=sha(Path(__file__)))
lock=read(out/'lock.json')
index=read(log/'index.json')
assert index['lock_sha']==sha(out/'lock.json')
for p,s in (lock['prior']|index['tools']).items():
    assert sha(Path(p))==s
nseed=0
for q in lock['questions'].values():
    for span in q['source']:
        seed=read(Path('inputs')/(span['source_id']+'.json'))['article']
        assert seed['sha']==span['sha'] and seed[span['field']][span['start']:span['end']]==span['quote']
        nseed+=1
old=read(Path('outputs/holdout_connections_v8/queries.json'))['queries']
v8c={h['thread_id'] for q in old.values() for h in q['output']['hits']}
v8r={s['thread_id'] for s in read(Path('outputs/holdout_connections_v8/readback.json'))['threads']}
initial=read(out/'initial.json')
assert len(initial)==12
assert all(lock['locked_utc'] < rec['utc'] for rec in initial.values())
combined=set()
readback=set()
nqueries=ntext=ncomments=nquotes=ncomm=nslots=0
empty=[]
with TemporaryDirectory(dir=Path(os.environ['A_SEARCH_DB']).resolve().parent) as tmp:
    for key,spec in lock['questions'].items():
        pack=read(out/(key+'.json'))
        assert pack['initial_sha']==sha(out/'initial.json') and pack['lock_sha']==index['lock_sha']
        base={key+k:initial[key+k] for k in spec['queries']}
        for k,s in spec['queries'].items():
            assert base[key+k]['result']['terms']==s.split()
        queries=base|pack['iterated']
        assert sum(bool(rec['result']['seed']) for rec in pack['iterated'].values() if 'seed' in rec['result'])<=2
        assert len(pack['iterated'])==6
        screen={}
        for k,rec in queries.items():
            d=rec['result'].copy()
            d.pop('seconds')
            assert d['limit']==5 and d['offset']==0
            if k in pack['iterated']:
                assert d['parent_query'] in queries and queries[d['parent_query']]['utc']<rec['utc']
            assert replay(rec)==d,k
            nqueries+=1
            if not d['hits']:empty.append(k)
            assert len(d['hits'])==len(set(h['thread_id'] for h in d['hits']))
            for i,h in enumerate(d['hits'],1):
                screen.setdefault(h['thread_id'],[]).append([k,i])
                nslots+=1
        combined.update(screen)
        assert len(screen)==pack['first_screen_threads']
        assert len(pack['readback'])<=8
        for row in pack['readback']:
            sid=row['thread']
            assert screen.pop(sid)==row['via']
            assert sid not in readback
            readback.add(sid)
            r=replay(row)
            docs=r['documents']
            assert r['thread_id']==sid
            assert row['sources']==[dict(id=d['source_id'],sha=d['sha'],text_chars=len(d['text']),title_chars=len(d['title'])) for d in docs]
            ntext+=len(docs[0]['text'])
            ncomments+=len(docs)-1
            ncomm+=sum(len(d['text']) for d in docs[1:])
            byid={d['source_id']:d for d in docs}
            for e in row['evidence']:
                d=byid[e['source_id']]
                assert d['sha']==e['sha'] and 0<=e['start']<e['end']<=len(d['text'])
                assert d['text'][e['start']:e['end']]==e['quote']
                nquotes+=1
            (Path(tmp)/(sid+'.json')).write_text(json.dumps({'result':r},ensure_ascii=False))
        assert screen==pack['screen_only']
    # overlap.py reads only the sixteen independently reacquired articles.
    overlap=json.loads(subprocess.check_output([sys.executable,str(log/'overlap.py')],text=True,
        env={**os.environ,'A_SEARCH_DB':str(Path(tmp)/'placeholder')}))
    assert overlap==read(out/'overlap.json')
    pairs=overlap['pairs']
    assert {(r['left'],r['right']) for r in pairs}==set(combinations(sorted(readback),2))
report.update(replayed_queries=nqueries,empty=empty,returned_slots=nslots,distinct_threads=len(combined),v8_candidates_again=sorted(v8c&combined),full_v9_seen_as_v8_candidate=sorted(v8c&readback),v8_full_again=sorted(v8r&readback),full_articles=len(readback),article_text_chars=ntext,full_comments=ncomments,comment_text_chars=ncomm,verified_seed_slices=nseed,verified_candidate_slices=nquotes,checked_pairs=len(pairs),finish_utc=now(),wall_seconds=time.monotonic()-start)
print(json.dumps(report,indent=2,ensure_ascii=False))
