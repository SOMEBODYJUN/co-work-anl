"""Post-fit source selection audit using only the standard library."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from collections import defaultdict
from statistics import mean

tables, destination = map(Path,sys.argv[1:])
root = Path(__file__).resolve().parents[5]
for path, sha in json.loads((tables/'inputs.json').read_text()).items():
    assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha
data = defaultdict(lambda:defaultdict(list))
for row in csv.DictReader((tables/'predictions.csv').open()):
    if row['rule']=='old' and float(row['C'])==1:
        data[row['panel'],row['model']][row['sid']].append(row)

def average(rows,key):
    return mean(float(r[key]) for r in rows)

def person(panel,model,key):
    return {s:average(g,key) for s,g in data[panel,model].items()}

def loss(p,r):
    return -(r*math.log(p)+(1-r)*math.log1p(-p))
def expit(z):
    return 1/(1+math.exp(-z))

old=data['lists','product']
direct=[]
for s,units in old.items():
    for r in units:
        p=float(r['p'])
        share=int(r['k'])/int(r['n'])
        q=expit(math.log(p/(1-p))-float(r['re_logit']))
        assert abs(loss(q,share)-loss(p,share)-float(r['gain_re_only']))<1e-10
    direct.append(average(units,'gain_re_only'))
vs=person('lists','by_rank','vs_both')
outliers=sorted(vs,key=vs.get,reverse=True)[:2]
origins=data['development','origin']
group=defaultdict(list)
for sid,rows in origins.items():
    group[rows[0]['tag']].append(average(rows,'gain'))
assert len(origins)==59 and len(old)==9
refs={'ZH-8A724643FF':['进了10所（海投了29所学校）','预推免入营情况：0所（投了9所学校，石沉大海）'],
      'ZH-0675D3439B':['很庆幸自己海投了快30个院校'],
      'ZH-92A93057D8':['就把我进去的全记录下来吧']}
anchors=[]
for d in map(json.loads,(root/'data/sources/articles.jsonl').open()):
    for quote in refs.get(d['source_id'],[]):
        i=d['text'].index(quote)
        anchors.append(dict(sid=d['source_id'],sha=d['sha'],start=i,end=i+len(quote),quote=quote))
assert len(anchors)==4
sid='ZH-8A724643FF'
p0,p1=[float(data['development',m][sid][0]['p']) for m in ['both','origin']]
assert origins[sid][0]['n']==origins[sid][0]['k']=='9'
report=dict(exploratory_after_fit=True, fixed_p=[p0,p1],
            old_named_gain=loss(p0,1)-loss(p1,1),
            school_scope_gain=loss(p0,10/29)-loss(p1,10/29),
            source_contributions={k:dict(n=len(v),gain_sum=sum(v)) for k,v in group.items()},
            lists_direct_ordered=mean(direct),lists_source_and_rank_gain=vs,
            largest_two=outliers,remaining_mean=mean(v for s,v in vs.items() if s not in outliers),
            anchors=anchors)
with destination.open('x') as f:
    f.write(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
