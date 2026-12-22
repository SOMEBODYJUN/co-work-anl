"""Read the archived rows only. Standard-library audit, no solver imports."""
from pathlib import Path
from statistics import median as med,mean,geometric_mean as gm
import csv
import math
from collections import defaultdict

here=Path(__file__).resolve().parent
def read(name):
    with open(here/(name+'.csv')) as f:return list(csv.DictReader(f))
def median(g,key):
    return med(float(r[key]) for r in g)
def feasible(g):
    return bool(g) and all(x['status']=='done' and x['gap'] and 0<=float(x['gap'])<=1e-6 for x in g)
def p95(g,key):
    a=sorted(float(r[key]) for r in g)
    k=(len(a)-1)*.95
    return a[int(k)]+(k-int(k))*(a[math.ceil(k)]-a[int(k)])
def matched(name,rows,budget):
    print(name,'pass/total median_us mean_us p95_us natural_p95')
    for mode in dict.fromkeys(x['method'] for x in rows):
        g=[x for x in rows if x['method']==mode and (not budget or x['budget']==budget)]
        print(mode,sum(float(r['natural'])<=1e-5 for r in g),len(g),
          *(round(t,2) for t in [median(g,'us'),mean(float(r['us']) for r in g),p95(g,'us')]),'%.4g'%p95(g,'natural'))

duel=read('race')
panel=read('panel')
d=defaultdict(list)
for row in duel+panel:
    d[row['data'],row['method']].append(row)
print('Paired times, milliseconds. Native MAKS timing includes assembly, no external check.')
print('data n edges tree_kernel tree_check tree_total MAKS MAKS8 eligible_fastest_MAKS ratio shonan_fastest_eligible tree_RSS_MiB')
ratios=[];same=[];native=[];stages=[];allm=[]
for data in dict.fromkeys(x['data'] for x in duel):
    a,b,c=[d[data,k] for k in ('tree','MAKS','MAKS8')]
    assert len(a)==len(b)==len(c)==3
    assert all(sorted(int(x['rep']) for x in rows)==[0,1,2] for rows in [a,b,c])
    if not feasible(a) or not (feasible(b) or feasible(c)):
        print(data,'ineligible');continue
    t=median(a,'total_ms')
    stages.append(a[0]['stage'])
    best=min(median(g,'kernel_ms') for g in (b,c) if feasible(g))
    ratios.append(best/t)
    allm.append(median(b,'kernel_ms')/t)
    same.append(min(median(g,'total_ms') for g in (b,c) if feasible(g))/t)
    sh=[d[data,k] for k in ('jacobi','chol')]
    s=min((median(g,'total_ms') for g in sh if feasible(g)),default=None)
    if s:native.append(s/t)
    for g in (b,c):
        if feasible(g):
            assert abs(median(a,'loss')-median(g,'loss'))<=1e-6+1e-9
    print(data,a[0]['n'],a[0]['m'],*(round(x,3) for x in (
        median(a,'kernel_ms'),median(a,'check_ms'),t,median(b,'kernel_ms'),median(c,'kernel_ms'),best,best/t)),
        'NA' if not s else round(s,2),round(median(a,'python_rss_MiB'),1))
for name,r in [('vs fastest eligible MAKS raw',ratios),('vs default MAKS raw',allm),('both externally verified',same),('vs eligible native Shonan',native)]:
    if r:print(name,'n',len(r),'wins',sum(v>1 for v in r),'geomean',round(gm(r),3),'median',round(med(r),3),'range',round(min(r),3),round(max(r),3))
for m in ['tree','MAKS','MAKS8','chol','jacobi']:
    g=[r for r in duel+panel if r['method']==m]
    print(m,len(g),'gap<=1e-6',sum(bool(x['gap']) and float(x['gap'])<=1e-6 for x in g),
      'max_gap',max(float(x['gap']) for x in g if x['gap']),'max_grad',max(float(x['grad_inf']) for x in g if x['grad_inf']))
print('cheap test',stages.count('scalar'))
assert len(read('../gpu/caps'))==43520 and len(read('../sync/raw'))==728
assert len(read('contacts'))==11232 and len(read('cascade'))==336*24
for frame in ['centered','pinned']:
    g=[r for r in read('anchors') if r['frame']==frame and r['tol']=='1e-06']
    print(frame,len(g),'drop',sum(int(r['strict_drop']) for r in g),'surplus',sum(float(r['surplus_lower'])>0 for r in g),'fixed fails',[r['data'] for r in g if int(r['fixed_fails'])])
for budget in ['20','40']:
    matched('hand '+budget,[x for x in read('contacts') if x['scene'] in ('pen','block','egg')],budget)
matched('fresh hand',read('cascade'),None)
print('PASS')
print('graph tree_ms pardiso_ms MAKS8_ms MAKS8_pass')
backend=read('backend')
assert len(backend)==90
for label in dict.fromkeys(x['data'] for x in backend):
    a,b,c=([r for r in backend if r['method']==m and r['data']==label] for m in ('tree','pardiso','MAKS8'))
    assert feasible(a) and feasible(b) and abs(median(a,'loss')-median(b,'loss'))<1e-6
    print(label,round(median(a,'total_ms'),2),round(median(b,'total_ms'),2),round(median(c,'kernel_ms'),2),int(feasible(c)))
print('fraction method n passed passed_and_below_one_degree median_p95_deg')
recovery=read('recover')
for rate in ['0','0.001','0.01','0.1']:
    for mode in ('raw','MST','IRLS+MST'):
        group=[r for r in recovery if r['rate']==rate and r['method']==mode]
        passed=[r for r in group if r['status']=='numerical_pass']
        print(rate,mode,len(group),len(passed),sum(float(r['vertex_p95_deg'])<1 for r in passed),
              round(median(group,'vertex_p95_deg'),5))
print('PASS backend & stress')
