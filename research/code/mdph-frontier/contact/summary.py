"""Report success counts and penalized failure budgets separately."""
import csv
from statistics import median

for file in ('results.csv','common.csv'):
    with open(file) as stream:
        rows=list(csv.DictReader(stream))
    print(file, '  by scene: successes/24, median it, median usec (including failures)')
    print('method          grasp           stack           jam             slip')
    for name in dict.fromkeys(r['method'] for r in rows):
        data=[r for r in rows if r['method']==name]
        print(f'{name:<15}',end='')
        for scene in ('grasp','stack','jam','slip'):
            d=[r for r in data if r['scene']==scene]
            good=sum(int(r['ok']) for r in d)
            print(f"{good:2} {median(int(r['it']) for r in d):4.0f} {median(float(r['us']) for r in d):6.1f}  ",end='')
        print(sum(int(r['ok']) for r in data))
    for scene in ('grasp','stack','jam','slip'):
        d=[r for r in rows if r['scene']==scene and r['method']=='Safe']
        print(scene,'high,restart,sliding>0,open>0',sum(int(r['high']) for r in d),sum(int(r['restart']) for r in d),sum(int(r['sliding'])>0 for r in d),sum(int(r['open'])>0 for r in d))
        print('budget success counts',*[sum(float(r[k])<=1e-5 for r in d) for k in ['r50','r200','r1000','natural']])
    d=[r for r in rows if r['method']=='Safe' and int(r['ok'])]
    print('Successful max physical errors',*[max(float(r[k]) for r in d) for k in ['natural','penetration','complementarity','dissipation','cone']])
with open('batch.csv') as stream:
    batch=list(csv.DictReader(stream))
for name in ('AA5','IAA5','Safe'):
    print('Batch',name,*[median(float(r['ms']) for r in batch if r['method']==name and int(r['threads'])==n) for n in [1,4]])

# Paired ratios use successful runs on both sides; all comparisons below
# are on all 24 test scenes per group. Bootstrap scenes, not timing repetitions.
import random
from math import log, exp
rng=random.Random(314)
with open('results.csv') as stream:
    d={(r['method'],r['scene'],int(r['seed'])):r for r in csv.DictReader(stream)}
def estimate(x):
    return exp(sum(x)/len(x))
for scene in ('grasp','stack','jam','slip'):
    for name in ('AA5','IAA5','PIAA1','PIAA18','PIAA22','PIAA2'):
        values=[]
        for i in range(6,30):
            a,b=d[name,scene,i],d['Safe',scene,i]
            if a['ok']==b['ok']=='1':
                values.append(log(float(a['us'])/float(b['us'])))
        if not values:
            continue
        bootstrap=sorted(estimate(rng.choices(values,k=len(values))) for _ in range(3000))
        print(f'{scene:6} {name:7}/Safe  n={len(values)}  {estimate(values):.3f} [{bootstrap[75]:.3f}, {bootstrap[2924]:.3f}]')
