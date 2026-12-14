"""Literal retrieval from frozen corpus. Candidates, never applicant facts."""
import collections, csv, hashlib, json, re, sqlite3, sys
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parents[3]
A=ROOT/'research/A/20261212_language_study/outputs/m2'
B=ROOT/'research/B/20261213_quant_study'
U=B/'continuation/interaction_next/results/units.csv'
db=sqlite3.connect((ROOT/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True)
db.row_factory=sqlite3.Row
docs={r['source_id']:dict(r) for r in db.execute('select source_id,thread_id,kind,title,sha,text from source_documents order by source_id')}
units=[r for r in csv.DictReader(U.open()) if r['panel'] in {'development','lists','transfer','new','v1','rescue'}]
sources=sorted({r['sid'] for r in units})
legacy=list(db.execute("""select distinct source_id,feature,person_id,fact_id from current_fact_evidence
where lower(feature) like '%paper%' or lower(feature) like '%competition%' or lower(feature) like '%research%' or lower(feature) like '%award%' or lower(feature) like '%contest%'"""))
topic=r'项目|科研|论文|竞赛|比赛|大创|国创|一作|二作|三作|共一|美赛|国赛|省[一二三]|数模|数竞|国[一二三]|蓝桥|icpc|ccpc|acm|建模|实验室|挑战杯|在投|课题|预印本|CCF|大挑|小挑'
probe=rf'问.{{0,18}}?(?:{topic})|(?:{topic}).{{0,16}}?(?:提问|问了|拷打|细节|追问|深挖|八股)'
def save(out,name,rows):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def windows(text,pat,l,r):
    ans=[]
    for m in re.finditer(pat,text,re.I):
        a=max(0,m.start()-l); b=min(len(text),m.end()+r)
        if ans and a<=ans[-1][1]:ans[-1][1]=b
        else:ans.append([a,b])
    return ans
def run(out):
    out.mkdir(parents=True,exist_ok=True)
    old=collections.defaultdict(list)
    for r in legacy:old[r['source_id']].append(r['fact_id'])
    fusion=collections.defaultdict(list)
    refs=[]
    for f in sorted(A.glob('*.json')):
        a=json.loads(f.read_text())
        for i,c in enumerate(a['claims']):
            if re.search(topic,str(c),re.I):
                row=dict(f=f.stem,sha=sha(f),index=i,key=c.get('id',''))
                refs.append(row)
                fusion[a['source_id']].append(i)
    save(out,'prior_A.csv',refs)
    rows=[]
    for s,d in docs.items():
        t=d['text']
        assert len(d['sha'])==64
        rows.append(dict(sid=s,kind=d['kind'],thread=d['thread_id'],sha=d['sha'],chars=len(t),units=int(s in sources),
            named_facts='|'.join(sorted(old[s])),m2_claim_indexes='|'.join(map(str,fusion[s])),
            mentions=len(re.findall(topic,t,re.I)),probe=len(re.findall(probe,t,re.I)),
            broad=int(all(re.search(p,t) for p in ['问[^\0]*(项目|科研|竞赛|论文)','面试|考核','入营|预推免|优营']))))
    save(out,'screen.csv',rows)
    w=[]
    for i,sid in enumerate(sources):
        t=docs[sid]['text']
        for a,b in windows(t,topic,40,65) or [[0,min(340,len(t))]]:
            w.append(dict(i=i,sid=sid,start=a,end=b,sha=docs[sid]['sha']))
    save(out,'profile_windows.csv',w)
    print('sources',len(sources),'units',len(units),'events',sum(int(u['n']) for u in units),'A legacy facts',len(legacy),'A fusion',len(refs),'probe/broad',sum(r['broad'] and r['probe']>0 for r in rows),'broad',sum(r['broad'] for r in rows))
if __name__=='__main__':
    run(Path(sys.argv[1]))
