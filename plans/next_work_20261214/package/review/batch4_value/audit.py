"""Fourth check, fixed local inputs only. Paths N P R V B O are supplied via environment."""
from common import *
from collections import Counter,defaultdict
from itertools import product
from statistics import mean
import csv,math,sys
source_files=[]
def rows(p):
    source_files.append(filemeta(p))
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def select(t,**filters):
    return [r for r in t if all(r[k]==v for k,v in filters.items())]
def ids(t): return {r['application_id'] for r in t}
def group(t,*keys):
    out=defaultdict(list)
    for r in t:out[tuple(r[k] for k in keys)].append(r)
    return out
def total(t,k): return sum(int(r[k]) for r in t)
def index(t,k='application_id'):
    d={r[k]:r for r in t}
    assert len(d)==len(t)
    return d
j=B/'joint_followup'
l=rows(j/'structure/transfer/results/ledger.csv')
wid=rows(R/'data/current/application_analysis_wide.csv')
w=index(wid)
dev=select(l,partition='development',used='True')
orig=select(rows(P/'evidence/experiments/direction/probe/direction_strata.csv'),scenario='original')
old_ids={a for r in orig for side in ('math_ids','cs_ids') for a in r[side].split('|')}
bc='ZH-BC82B0150B'
q=select(dev,doc=bc,stage='pre')
bwall=[x for x in wid if bc in x['source_docs'] and x['phase']=='pre_recommendation']
assert len(q)==5 and len(bwall)==8 and not ids(q)&old_ids and all(not x['direction'] for x in q)
pair=select(rows(j/'conditional/results/pairs.csv'),partition='development')
sc=select(rows(j/'conditional/results/scores.csv'),partition='development')
s=index(sc)
assert ids(sc)==ids(dev)
def side(x):return {'CS':1,'AI':1,'math':-1,'stats':-1}.get(x['direction'],0)
sides={a:side(x) for a,x in s.items()}
assert all(sides[r['application_id']]==int(float(r['contrast'] or 0)) for r in dev)
stats={}
def rate(key,overrides):
    labels=sides|overrides
    d=defaultdict(list)
    included=[]; total_pairs=0; matched=0
    for (p,stage),g in group(sc,'person_id','stage').items():
        a,b=[[r for r in g if labels[r['application_id']]==i] for i in (1,-1)]
        if a and b:
            included.extend(a+b)
            d[p].append(total(a,'y')/len(a)-total(b,'y')/len(b))
            total_pairs+=len(a)*len(b)
            matched+=sum(x['y']!=y['y'] for x,y in product(a,b))
    a,b=[[r for r in included if labels[r['application_id']]==i] for i in (1,-1)]
    stats[key]=dict(persons=len(d),strata=sum(map(len,d.values())),events=len(included),cs=[total(a,'y'),len(a)],m=[total(b,'y'),len(b)],person_delta=mean(map(mean,d.values())),event_delta=total(a,'y')/len(a)-total(b,'y')/len(b),cross_pairs=total_pairs,cross_discord=matched)
    return ids(included)
assert rate('old',{})==old_ids
rate('A056_as_math',{'M01-A-v0.2:XH-202B7AFE17:A056':-1})
rate('BC_only',{x['application_id']:{'计算机':1,'应用统计':-1}[x['program']] for x in q})
assert ids(dev)-old_ids
# Reconstruct each held-out pair from positive/negative split scores and check ordering.
full=set()
for k,g in group(sc,'person_id','stage').items():
    full|=set(product(ids(select(g,y='1')),ids(select(g,y='0'))))
assert full==set((x['positive'],x['negative']) for x in pair) and len(full)==len(pair)
for r in pair:
    a,b=s[r['positive']],s[r['negative']]
    assert all(a[k]==b[k]==r[k] for k in ('split','validation_group','person_id','stage','partition'))
    assert a['y']=='1' and b['y']=='0'
    for model in ('conditional_track','prior_project'):
        diff=float(a[model])-float(b[model])
        assert float(r[model])==(.5 if abs(diff)<1e-4 else int(diff>0))
dual=[x for x in pair if {x['positive'],x['negative']}<=old_ids]
cross=[x for x in dual if sides[x['positive']]!=sides[x['negative']]]
# Check train support by explicit graph search without the original model or scipy.
bad={'','?','other_or_unknown','unknown','华师（简称未消歧）','工人所（简称未消歧）','交大（简称未消歧）','中国科学院（某所）','某985（匿名）','本校','本校（匿名）','未具名夏令营','中国科学院数学相关机构','中国石油大学（校区未明）'}
def track(x):
    k=tuple(x[c] for c in ('school','stage','direction'))
    if not bad.intersection(k):return k
def conn(graph,i,j):
    seen=set()
    todo=[i]
    while todo:
        node=todo.pop()
        if node==j:return True
        if node not in seen:
            seen.add(node); todo.extend(graph[node]-seen)
    return False
for (fold,),gg in group(cross,'split').items():
    train=[x for x in sc if x['split']!=fold]; known=set(map(track,train))
    direct=defaultdict(set); undir=defaultdict(set)
    for g in group(train,'person_id','stage').values():
        for left,right in product(select(g,y='1'),select(g,y='0')):
            a,b=track(left),track(right)
            if a and b and a!=b:
                direct[a].add(b); undir[a].add(b); undir[b].add(a)
    for r in gg:
        a,b=track(s[r['positive']]),track(s[r['negative']])
        category='missing' if not a or not b else 'same' if a==b else 'unseen' if not {a,b}<=known else 'strong' if conn(direct,a,b) and conn(direct,b,a) else 'weak' if conn(undir,a,b) else 'disconnected'
        assert r['track']==category
def perf(t):
    g=group(t,'person_id')
    def diff(r):return float(r['conditional_track'])-float(r['prior_project'])
    return dict(pairs=len(t),persons=len(g),by_person=mean(mean(map(diff,v)) for v in g.values()),by_pair=mean(map(diff,t)))
assert [len(pair),len(dual),len(cross),len(select(cross,track='weak'))]==[1502,571,115,26]
obj=dict(wide=len(wid),ledger=len(l),old_dev=len(dev),coded=sum(map(bool,sides.values())),original_ids=len(old_ids),dev_not_in_original=len(ids(dev)-old_ids),extra_in_old_dual_strata=len([r for r in dev if (r['person_id'],r['stage']) in group(orig,'person','stage') and not r['contrast']]),bc_dropped=sorted(ids(q)-old_ids),bc_other=sorted(ids(bwall)-ids(q)),rate=stats,rank=dict(all=perf(pair),dual=perf(dual),cross=perf(cross),weak=perf(select(cross,track='weak')),track=Counter(r['track'] for r in cross),detail=Counter(r['detail'] for r in cross),both_current=sum(all(w[r[k]]['include_current_supported_inference']=='1' for k in ('positive','negative')) for r in cross)))
a=rows(B/'final_joint/results/matrix.csv')
g=rows(B/'continuation/gate_contrast_next/results/paths.csv')
u=select(rows(B/'continuation/interaction_next/results/units.csv'),panel='development')
c=[r for r in u if r['top5'] and r['cet500']]
z={k:Counter(r['top5']+r['cet500'] for r in c if r['phase']==k) for k in ('pre','summer')}
fg=set(r['family'] for r in g)&set(r['family'] for r in a)
co=dict(background=[total(c,'n'),len(group(c,'person')),len(group(c,'group'))],cells=z,gate_rows=[len(a),len(g)],families=[len(group(a,'family')),len(group(g,'family'))],shared=sorted(fg),pair_candidates=sum(r['family']==s['family'] for r,s in product(a,g)),usable_ids=sorted((ids(a)&ids(g))-{'','?'}))
k=select(rows(B/'final_conditions/inputs/rank_inputs.csv'),key='sw27',omitted='')
edges=Counter()
for row in k:
    seq=row['sequence']; seats=int(row['listed']); assert seats==seq.count('R')
    without_cet=sum(t=='R' for t in ''.join(t for t in seq if t not in 'CAH')[:seats])
    combined=sum(t=='R' for t in ''.join(t for t in seq if t not in 'ECAH')[:seats])
    edges.update(dict(groups=1,seats=seats,cet=seq.count('E'),other=without_cet,joint=combined,added=combined-without_cet))
clock=select(rows(B/'continuation/options_joint_next/results/clock.csv'),source_id='ZH-5D6B4709C1')
def minutes(t):
    h,m=map(int,t.split(':'));return h*60+m
time={r['key']:minutes(r['end'])-minutes(r['start']) for r in clock}
rules=dict(institution=edges,individual_offset_mins=time)
naming=B/'continuation/naming_selection/results'
ns=rows(naming/'naming_by_scope.csv')
d=index(rows(naming/'scoped_totals.csv'),'bag')
exact=[r for r in ns if d[r['bag']]['tier']=='exact']
def scope(t):
    return dict(bags=len(t),families=len(group(t,'family')),named=[total(t,'named_yes'),total(t,'named_no')],total=[total(t,'K'),total(t,'N')],units=Counter(r['unit'] for r in t))
prev='ZH-8A724643FF'
pred=select(rows(B/'continuation/interaction_next/results/predictions.csv'),sid=prev,panel='development',phase='summer',rule='old')
probs={r['model']:float(r['p']) for r in pred if float(r['C'])==1 and r['model'] in ('origin','both')}
def gain(share):
    a,b=probs['both'],probs['origin']
    return share*math.log(b/a)+(1-share)*math.log((1-b)/(1-a))
named={r['target'] for r in select(rows(naming/'name_evidence.csv'),bag='B')}
chosen=select(dev,doc=prev)
legacy={r['school'] for r in chosen}
assert len(legacy)==9 and len(named)==10 and legacy<=named
report=dict(all=scope(ns),exact=scope(exact),overlap=sorted(set(r['source_id'] for r in exact)&{r['doc'] for r in dev if r['application_id'] in old_ids}),included_nine_but_absent=[r['school'] for r in chosen if w[r['application_id']]['attendance_value']=='0'],named_not_in_nine=sorted(named-legacy),p=probs,gain={k:gain(v) for k,v in [('9/9',1),('10/10',1),('10/29',10/29)]})
metrics=rows(P/'evidence/experiments/retrieval/measured/metrics.csv')
search={n:{k:total(select(metrics,method=n),k) for k in ('n_targets','top8_target','stop_target','skip_target','top8_chars','stop_chars','skip_chars')} for n in ('first','rr_literal','rrf_literal','round_robin','rrf')}
out=dict(scope='Known snapshot, no refit. Anchors read directly. Rank re-scored, support checked with independent graph search.',B02=obj,B03=co,B04=rules,B05=report,search=search)
save('checked.json',out)
save('inputs.json',source_files)
print(json.dumps(out,ensure_ascii=False,indent=2))
