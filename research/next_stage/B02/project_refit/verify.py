"""Recount saved pairs, scores and access differences without the fitting libraries."""
from collections import defaultdict
from csv import DictReader
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DIR = Path(sys.argv[1]) if sys.argv[1:] else HERE/'results'
meta = json.loads((DIR/'inputs.json').read_text())
for rel,digest in meta['sha256'].items():
    assert sha256((ROOT/rel).read_bytes()).hexdigest()==digest, rel

def rows(name):
    with (DIR/(name+'.csv')).open(encoding='utf8',newline='') as f:
        yield from DictReader(f)

def check(value,expected):
    assert abs(value-float(expected))<1e-9,(value,expected)

def person_mean(obs):
    people=defaultdict(list)
    for (person,stage),v in obs.items():
        people[person].append(mean(v))
    return mean(map(mean,people.values()))

matrix={(r['scenario'],r['application_id']):r for r in rows('matrix')}
assert len(matrix)==2741
pairs=defaultdict(dict)
for r in rows('pairs'):
    for name in r['views'].split('|'):
        pairs[r['scenario'],name][r['positive'],r['negative']]=r
seasons=defaultdict(list)
for r in rows('seasons'):
    seasons[r['scenario'],r['view']].append(r)
ref={(r['scenario'],r['view'],r['model']):r for r in rows('rank')}
targets=0
for d in rows('rates'):
    s,v=d['scenario'],d['view']
    stage_diffs,expected={},{}
    c,m=[],[]
    for r in seasons[s,v]:
        def side(col):
            table={}
            for key in r[col+'_ids'].split('|'):
                z=matrix[s,key]
                assert all(z[a]==r[b] for a,b in [('person_id','person'),('stage','stage'),('validation_group','group')])
                table[key]=int(z['y'])
            return table
        left,right=side('L'),side('R')
        assert not set(left)&set(right)
        c.extend(left.values())
        m.extend(right.values())
        delta=mean(left.values())-mean(right.values())
        check(delta,r['delta'])
        stage_diffs[r['person'],r['stage']]=[delta]
        for i,a in left.items():
            for j,b in right.items():
                if a!=b:
                    expected[(i,j) if a else (j,i)]=(r['person'],r['stage'])
    check(person_mean(stage_diffs),d['person_delta'])
    check(mean(c)-mean(m),d['event_delta'])
    assert set(pairs[s,v])==set(expected) and len(expected)==int(d['discordant'])
    for model in ['prior_project','conditional_track']:
        points=defaultdict(list)
        for (i,j),key in expected.items():
            a,b=matrix[s,i],matrix[s,j]
            p=pairs[s,v][i,j]
            assert a['split']==b['split']==p['split']
            gap=float(a[model])-float(b[model])
            check(gap,p[model+'_gap'])
            score=.5 if abs(gap)<meta['tie_tolerance'] else int(gap>0)
            check(score,p[model])
            points[key].append(score)
        q=ref[s,v,model]
        if points:
            check(person_mean(points),q['person'])
            check(mean(a for t in points.values() for a in t),q['pair'])
        else:
            assert q['person']==q['pair']==''
        targets+=1

focus={r['scenario']:float(r['conditional_track']) for r in rows('focus')}
assert focus['archive']<0<focus['intern_only']
assert focus['without_intern']<0<focus['joint']
assert focus['intern_as_unit']<0 and focus['normalized']<0 and focus['assessment_intern']<0
print(f'{targets} model/view comparisons recounted. Focal controls checked.')
