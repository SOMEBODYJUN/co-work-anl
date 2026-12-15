"""Retrieve candidate sources without showing question text. No source changes."""
from pathlib import Path
import json, re, sys, sqlite3
D=Path(__file__).resolve().parent
R=D.parents[2]
B=R/'research/B/20261213_quant_study'
I=D.parent/'B01/behaviour/matrices'
sys.path.insert(0,str(B/'portfolios/v2'))
from readlists import inputs, csvdata, write, checksum
docs,ids,sha=inputs(R)
def read(p):
    sha[str(p.relative_to(R))]=checksum(p)
    return csvdata(p)
def family(s):
    return ids[s]['family']
def retrieve():
    with sqlite3.connect((R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        ai={s for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    blocked={family(d[key]) for file,key in [('base/person_phase','sid'),('base/gates','sid'),('base/language','source')] for d in read(I/(file+'.csv'))}
    for file,key in [('final_joint/results/matrix.csv','source_id'),('continuation/gate_contrast_next/results/paths.csv','source_id')]:
        for d in read(B/file):
            blocked.update(family(v) for v in d.values() if v in ids)
    blocked.add(family('XH-7A96BDD136'))
    result=[]
    for sid,d in docs.items():
        if d['kind']!='article': continue
        t=d['text']
        if not re.search('保研|推免|夏令营|优营|入营|预推|九推',t+d['title']): continue
        work=re.findall(r'简历|科研|论文|项目|比赛|竞赛|大创|PPT|一作|二作|复现|贡献|分工|负责|亲自|解决|设计|实现',t,re.I)
        oral=re.findall('面试|面经|导师面|复试|私面|院面|组面',t)
        ask=re.findall('追问|发问|问我|问了|问的|问到|提问|拷打|没问|没被问|要求我',t)
        rank=re.findall(r'排名|rank|综排|专业第|绩点|[0-9] *[/／] *[0-9][0-9]|[0-9]%',t,re.I)
        cet=re.findall(r'六级|CET[- ]?6',t,re.I)
        reject=re.findall(r'未过|未入|拒|没过|未通过|无缘|被刷|被鸽|没入|挂了|未进|没进|未获|❌|无回复',t)
        if (oral and work and ask) or (rank and cet and reject):
            result.append(dict(sid=sid,family=family(sid),blocked=int(family(sid) in blocked or sid in ai),
                               length=len(t),oral=len(oral),work=len(work),ask=len(ask),rank=len(rank),cet=len(cet),
                               reject=len(reject),gate_score=min(12,len(oral))+min(12,len(ask))+min(12,len(work)) if oral and work and ask else 0,
                               bg_score=min(5,len(rank))+min(3,len(cet))+min(5,len(reject)) if rank and cet and reject else 0,
                               prior=ids[sid]['family_in_prior']))
    return result
if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=False,parents=True)
    leads=retrieve()
    write(out/'candidates.csv',leads)
    sha[str((D/'leads.py').relative_to(R))]=checksum(D/'leads.py')
    (out/'inputs.json').write_text(json.dumps(sha,indent=2,sort_keys=True)+'\n')
    print(len(leads))
    for k in ['gate_score','bg_score']:
        rows=sorted([r for r in leads if r[k] and not r['blocked']],key=lambda r:(-r[k],r['sid']))
        print(k,len(rows))
        for r in rows[:18]: print(r['sid'], r['length'], r[k], r['prior'])
