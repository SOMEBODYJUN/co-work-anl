"""Reproduce the v9 searches or read a full candidate. Run from the study directory."""
import json, sys, os, subprocess, time, hashlib, datetime
from pathlib import Path
OUT=Path('outputs/holdout_connections_v9')
LOG=Path('logs/holdout_connections_v9')
db=Path(os.environ["A_SEARCH_DB"])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.UTC).isoformat()
lock=json.loads((OUT/'lock.json').read_text())
def call(args):
    start=now()
    t=time.monotonic()
    out=subprocess.check_output([sys.executable,*args],text=True)
    return dict(argv=args,utc=start,wall_seconds=time.monotonic()-t,stdout_chars=len(out),result=json.loads(out))
def write(p,d):
    with p.open('x') as f: json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
def query(q,parent,mode,terms):
    args=['--mask','holdout','--origin','v9-followup','--limit','5']
    if parent: args.extend(['--parent',parent])
    if mode=='T': args=['tools/thread_query.py','--db',str(db),'--cross-source-only',*args,*terms]
    else:
        args=['tools/corpus.py','search',*args,'--distinct-threads','--channel',dict(N='near',U='union').get(mode,'literal')]
        args.extend((['--seed'] if mode=='U' else [])+terms)
    cmd=call(args)
    cmd['argv']=['$A_SEARCH_DB' if v==str(db) else v for v in cmd['argv']]
    d=cmd['result']
    print(q, d['total_threads'],d.get('selected_pool_threads',''),d.get('author_key',''))
    for h in d['hits']:
        print(h['thread_id'],h.get('channels',''),h.get('title',''), ' '.join(f"{s.get('source_id','')}" + ' '.join(e['context'] for e in s['evidence']) for s in h.get('support',[h])))
    return cmd
def init():
    import importlib.metadata as im
    rec=dict(start=now(),lock_sha=sha(OUT/'lock.json'),python=sys.version,packages={n:im.version(n) for n in ['numpy','pandas','scipy','scikit-learn','recordlinkage','jellyfish']},tools={str(p):sha(p) for p in (Path('tools')/n for n in ['corpus.py','corpus_extra.py','thread_query.py'])},distributions={p.name:sha(p) for p in db.parent.glob('*.whl')})
    for op in ['build','enrich']: rec[op]=call(['tools/corpus.py',op])
    write(LOG/'index.json', rec)
    queries={q+k:query(q+k,None,k,s.split()) for q,v in lock['questions'].items() for k,s in v['queries'].items()}
    write(OUT/'initial.json',queries)
def read(sid):
    f=db.parent/(sid+'.json')
    if not f.exists():
        cmd=call(['tools/corpus.py','thread',sid,'--mask','holdout'])
        write(f,cmd)
    cmd=json.loads(f.read_text())
    for doc in cmd['result']['documents']:
        print(doc['source_id'],doc['year'],doc['title'],len(doc['text']),doc['text'])
    return cmd
if __name__=='__main__':
    action,*rest=sys.argv[1:]
    if action=='init':init()
    elif action=='read':
        for sid in rest:read(sid)
    else:
        q,parent,mode,*terms=rest
        write(db.parent/(q+'.json'),query(q,parent,mode,terms))
