"""Build candidate groups, exposure *indicators* and locked raw packets from supplied snapshot."""
from pathlib import Path
import json, re, time, hashlib, collections, sys, datetime
t=time.perf_counter()
d=Path(__file__).resolve().parent
V=d.parents[1]/'review_workspace'
R=V/'input/repository'
A=R/'research/A/20261212_language_study'
def sha(x):return hashlib.sha256(x).hexdigest()
def jl(p):
    with p.open('r',encoding='utf-8',newline='\n') as f:return [json.loads(s) for s in f]
articles={a['source_id']:a for a in jl(R/'data/sources/articles.jsonl')}
cc=collections.defaultdict(list)
for c in jl(R/'data/sources/comments.jsonl'):cc[c['thread_id']].append(c)
assert len(articles)==2234 and sum(map(len,cc.values()))==6254
# Follow A/tools/select_materials.py's union by non-empty entire whitespace-normalised text or platform-author key.
parent={s:s for s in articles}
def find(s):
    while parent[s]!=s: parent[s]=parent[parent[s]];s=parent[s]
    return s
keys={}
for s,a in articles.items():
    m=json.loads(a['meta']) if isinstance(a['meta'],str) else a['meta']
    kk=[('text',sha(re.sub(r'\s+','',a['text']).encode()))] if a['text'].strip() else []
    if m.get('author_key_hash'):kk.append(('author',str(m.get('platform')),m['author_key_hash']))
    for k in kk:
        if k in keys:parent[find(s)]=find(keys[k])
        else:keys[k]=s
fams=collections.defaultdict(list)
for s in articles:fams[find(s)].append(s)
for m in json.loads((A/'protocol/materials.json').read_text())['materials']:assert find(m['source_id'])==m['family']
def readout(s):
    a=articles[s]
    return '\n'.join(f"{j['source_id']} {j['title']}\n{j['text']}" for j in [a,*cc[s]])
def size(s):return len(articles[s]['text'])+sum(len(c['text']) for c in cc[s])
def exposure():
    ref=collections.defaultdict(set);files=0
    for root in [R/'research',R/'prompts',R/'verification',V/'output',V/'reviews']:
        for p in sorted(root.rglob('*')):
            if not p.is_file() or p.suffix.lower() not in ['.md','.json','.jsonl','.txt','.csv','.tsv','.psv','.py']:continue
            ids={s.decode() for s in re.findall(rb'(?:[A-Z]{2})-[0-9A-F]{10}',p.read_bytes())}
            files+=1
            for s in ids & articles.keys():ref[find(s)].add(str(p.relative_to(V)))
    print('files',files,'families',len(fams),'without ID reference',len(fams.keys()-ref.keys()))
    return {k:sorted(ref[k]) for k in fams}
if __name__=='__main__':
    if len(sys.argv)>1:
        for s in sys.argv[1:]:print(readout(s))
        sys.exit(0)
    ex=exposure();rows=[]
    for s,a in articles.items():
        text=a['text']+' '+a['title'];f=find(s)
        pat=['夏令营|入营|优营','预推|九推|预报名','补录|递补|候补|替补|鸽|海王','放弃|没去|冲突|决定|选择','面试|面谈|复试','导师|名额|双选|套磁','保研|推免','offer|上岸|录取']
        hit=sum(bool(re.search(p,text,re.I)) for p in pat)
        if hit>=3:
            rows.append([len(ex[f]),-hit,size(s),s,f,a['title'],len(cc[s])])
    (d/'logs/scout.json').write_text(json.dumps(sorted(rows),ensure_ascii=False,indent=1)+'\n')
    print('candidates',len(rows))
    for r in sorted(rows)[:95]:print(*r)
    print('elapsed_seconds',time.perf_counter()-t,'end',datetime.datetime.now(datetime.timezone.utc))
