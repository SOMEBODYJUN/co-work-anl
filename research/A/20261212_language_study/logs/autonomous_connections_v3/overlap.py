"""Check reuse of the read material by A7's second result without printing that result."""
from arrival import run, DELTA, L, O, stamp, write
import json, hashlib

page=json.loads((L/'old_follow_hits.json').read_text())['A7']['result']
docs=[]
commands=[]
for h in page['hits']:
    x,m=run(['tools/corpus.py','--db',str(DELTA),'thread',h['thread_id'],'--mask','future'])
    d=x['documents'][0]
    docs.append(d)
    commands.append(m)
assert len(docs)==2
a,b=[d['text'] for d in docs]
spans=[]
for r in json.loads((O/'old_read_04.json').read_text())['judgments'][0]['evidence']:
    q=r['quote']
    pos=b.find(q)
    spans.append(dict(a=r['start'],b=pos if pos>=0 else None,chars=len(q)))
# Lower bound on exact shared contiguous text. No person inference.
longest=(0,0,0)
for i in range(0,len(a)-80,80):
    j=b.find(a[i:i+80])
    if j<0: continue
    left,right=0,80
    while left<min(i,j) and a[i-left-1]==b[j-left-1]:
        left+=1
    while i+right<len(a) and j+right<len(b) and a[i+right]==b[j+right]:
        right+=1
    if right+left>longest[0]:
        longest=(right+left,i-left,j-left)
n,i,j=longest
assert a[i:i+n]==b[j:j+n] and n>=80
result=dict(recorded=stamp(),basis='old_follow/A7',comparison='masked CLI, automated evidence match only; no second full human/agent reading or identity inference',
            documents=[{k:d[k] for k in ('source_id','sha')} for d in docs],
            lengths=[len(a),len(b)],evidence_spans=spans,
            exact_shared_lower_bound=dict(chars=n,a_offset=i,b_offset=j,sha256=hashlib.sha256(a[i:i+n].encode()).hexdigest()),
            commands=commands)
write(L/'overlap.json',result)
print(result)
