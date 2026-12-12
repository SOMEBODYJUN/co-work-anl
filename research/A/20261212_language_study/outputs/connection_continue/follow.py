"""Execute a pre-locked literal/near follow-up with the same historical wrapper."""
import sys
from replay import log,out,w,u,old,load,at,safe,inspect_result,dump,digest,c
name=sys.argv[2]
plan=out/(name+'.plan.json')
d=load(plan)
locks=[u.json.loads(s) for s in (log/'locks.jsonl').read_text().splitlines()]
assert [r['sha256'] for r in locks if r['path']==plan.name]==[digest(plan.read_bytes())]
key,phase=name.split('.')
assert phase in ('follow1','follow2')
parent=d['parent']
ch=parent.split('.')[-1]
assert parent in {q['query_id'] for q in load(old/(key+'.plus.json'))['queries']}
assert ch in ['literal','near'] and d['limit']==6 and d['mask']=='future'
full=c.open_cache(w/'all.sqlite')
h=safe(full)
u.LOG=w/'logs'
u.OUT=w/'outputs'
u.retrieve(w,full,phase,key,parent,d['query_terms'])
r=load(u.OUT/(name+'.json'))
inspect_result(h,full,r)
q,=r['queries']
assert q['parent_query']==parent and q['origin']=='follow-up' and q['terms']==d['query_terms']
assert q['mask']=='future' and q['distinct_threads']
r['plan_sha256']=u.digest(plan)
dump(out/(name+'.hits.json'),r)
full.close()
