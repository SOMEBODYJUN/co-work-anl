"""Independent grouped-binomial Newton diagnostic and SQL-based fact check."""
from pathlib import Path
import sys,sqlite3,ast,json,csv
from collections import defaultdict,Counter
from statistics import mean
from fractions import Fraction
import numpy as np
from adjudications import F, B8, BB, REPEAT, EXACT, ordinal, passing
W=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve()
B=R/'research/B/20261213_quant_study'
db=sqlite3.connect((R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True)
db.row_factory=sqlite3.Row
def read(file,sep=','):
    with file.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def write(f,rows):
    with (W/f).open('w',encoding='utf-8',newline='') as io:
        w=csv.DictWriter(io,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def dump(f,t):
    (W/f).write_text(json.dumps(t,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
docs={d['source_id']:d for f in ['articles','comments'] for d in map(json.loads,(R/('data/sources/'+f+'.jsonl')).open())}
def anchor(sid,quote):
    assert quote in docs[sid]['text']
    i=docs[sid]['text'].index(quote)
    return dict(sid=sid,sha=docs[sid]['sha'],start=i,end=i+len(quote),quote=quote)
# Stage and endpoint values in the article's own list. Keep events across versions by evidence.
inv={r['application_id']:dict(r) for r in db.execute("""SELECT * FROM application_analysis_wide WHERE include=1 and activity_entry_value=1 and (phase like 'summer%' or phase like 'pre%')""")}
def lookup(f):return {r['application_id']:r for r in read(B/f)}
d=lookup('attendance/targeted/recalibrated.csv')
f=lookup('attendance/followup/matrix.csv')
z=lookup('joint_followup/structure/transfer/results/ledger.csv')
assert len(inv)==491 and inv.keys()==d.keys()==f.keys()
eligible={k for k,v in f.items() if v['expanded']=='0.0' and not v['requiring_negative_evidence']}
event_anchors=['同济大学计算数学（直博）','中山大学珠海数学这是我第一个参加的夏令营','武汉大学应用数学这里','华中科技大学计算数学假如','西安交通大学计算数学西交这个老师','我是代数组第一个面试的','我第一时间就投递了山东大学数学学院','中国科学院大学自动化研究所硕士✅offer','浙江大学计算机学院专硕✅没去复试']
e=[]
for (n,o),q in zip(REPEAT.items(),event_anchors):
    assert inv[n]['source_docs']==inv[o]['source_docs'] and z[n]['validation_group']==z[o]['validation_group'] and z[n]['stage']==z[o]['stage']
    sid=json.loads(inv[n]['source_docs'])[0]
    e.append(dict(new_id=n,old_id=o,**anchor(sid,q),stage=z[n]['stage'],new_label=z[n]['person_id'],old_label=z[o]['person_id'],
             new_ledger_used=z[n]['used'],old_ledger_used=z[o]['used'],new_attend=d[n]['adjudicated_attendance'],old_attend=d[o]['adjudicated_attendance']))
write('pair_sources.csv',e)
aa=read(B/'continuation/report_layers/results/matrix.csv')
ap=[a for a in aa if a['source_id']==B8 and a['scope']=='AP']
assert len(ap)==9
manual=[]
for i,r in enumerate(ap,8):
    p=BB+str(i).zfill(4)
    assert docs[B8]['text'][int(r['table_start']):int(r['table_end'])]==r['anchor']
    assert int(r['strict_e'])==int(z[p]['y'])==int(r['table_e'])
    manual.append({**anchor(B8,r['anchor']), 'old':p,'new':f'{B8}:AP{i-2:03}', 'old_school':z[p]['school'], 'old_unit':z[p]['department'],'entry':z[p]['y'],'strict_start':r['strict_a'],'context_start':r['context_a'],'old_adjudicated':d[p]['adjudicated_attendance'] if p in d else '-'})
write('b8404.csv',manual)
# Rank candidates using exactly the unreviewed-old-zeros entry criterion. Holding already-read labels
# fixed is not an estimate of outcomes that would have been seen under a different sampling design.
def attendance(mode):
    status={k:v['adjudicated_attendance'] for k,v in d.items() if mode=='archive' or k not in REPEAT}
    target=set(status)&eligible
    if mode=='retain_AP_no':
        status[BB+'0013']='0.0';target.remove(BB+'0013')
    if mode in ('later_strict','later_context'):
        for r in manual:
            if r['entry']=='1':
                k=r['old'];a=r['strict_start' if mode=='later_strict' else 'context_start']
                status[k]='' if a=='?' else str(float(a))
                target.discard(k) # The five already received a later reading.
    units=defaultdict(list)
    for k in status:units[d[k]['person_id'],d[k]['stage']].append(k)
    paired={pid for pid,s in units if (pid,'pre') in units and (pid,'summer') in units}
    weights=Counter()
    events=Counter()
    def lohi(row):
        return [Fraction(sum(status[k]=='1.0' for k in row),len(row)),1-Fraction(sum(status[k]=='0.0' for k in row),len(row))]
    diffs=[]
    for pid in sorted(paired):
        for s in ('pre','summer'):
            row=units[pid,s]
            for k in row:
                docs=json.loads(inv[k]['source_docs'])
                if k in target and len(docs)==1:
                    weights[docs[0]]+=Fraction(1,len(row)*len(paired))
                    events[docs[0]]+=1
        sl,su=lohi(units[pid,'summer']);pl,pu=lohi(units[pid,'pre'])
        diffs.append((sl-pu,su-pl))
    ordered=sorted(weights,key=lambda s:(-weights[s],s))
    top=[{'sid':s,'n':events[s],'maximum_pp':float(100*weights[s])} for s in ordered[:8]]
    return dict(events=len(status),pairs=len(paired),left_pp=float(mean(i[0] for i in diffs)*100),right_pp=float(mean(i[1] for i in diffs)*100),top=top,
       top6_events=sum(events[s] for s in ordered[:6]),top6_max_pp=float(100*sum(weights[s] for s in ordered[:6])),
       pre_B8404_known=Counter(status[k] for k in status if d[k]['person_id']=='M02-A-v0.1:01-0001' and d[k]['stage']=='pre'))
aud={mode:attendance(mode) for mode in ['archive','keep_old','retain_AP_no','later_strict','later_context']}
assert [x['sid'] for x in aud['archive']['top']]==[a['thread_id'] for a in read(B/'attendance/targeted/ranked_threads.csv')[:8]]
assert aud['keep_old']['top'][5]['sid']==B8 and aud['archive']['top'][7]['sid']==B8
dump('selection.json',aud)
# Independent exact comparisons by SQL with unchanged quality restrictions
families=ast.literal_eval(next(node.value for node in ast.parse((B/'semantic/scan.py').read_text()).body if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='FAMILY'))
assert len(families)==14
new_r='research_experience_count research_experience research_experience_group research_role research_participation research_join'
new_p='publication_status publication paper_output'
def sqlstr(v): return ','.join("'"+k+"'" for k in v.split())
results=[]
for additional in (False,True):
    r_keys=families['research']+(' '+new_r if additional else '')
    p_keys=families['paper']+(' '+new_p if additional else '')
    query="""with q as (select fact_id,person_id,application_id,object_id,doc_id,feature,phase,value from facts where actor_kind='P' and mode='self_report' and person_id is not null and source_quality='reported_source_not_independently_verified'),
        r as (select * from q where feature in ("""+sqlstr(r_keys)+""")),
        p as (select * from q where feature in ("""+sqlstr(p_keys)+"""))
        select r.person_id, r.doc_id r_doc, p.doc_id p_doc,r.fact_id r_fact,p.fact_id p_fact,r.feature r_key,p.feature p_key, r.phase r_phase,p.phase p_phase, r.object_id r_object,p.object_id p_object,
               (r.phase=p.phase and r.phase not in ('','unknown','other_or_unknown')) same_phase,
               (r.application_id=p.application_id and r.application_id is not null) same_app,
               (r.object_id=p.object_id and r.object_id is not null) same_object,
               exists(select 1 from application_analysis_wide a where a.person_id=r.person_id and a.include=1 and a.activity_entry_value=1) entry_pos
        from r join p on r.person_id=p.person_id order by r.fact_id,p.fact_id"""
    pairs=[dict(d) for d in db.execute(query)]
    for pos in (False,True):
        uu=[a for a in pairs if not pos or a['entry_pos']]
        results.append(dict(extended=int(additional),entry_positive_required=int(pos),persons=len({a['person_id'] for a in uu}),source_docs=len({a[k] for a in uu for k in ['r_doc','p_doc']}),
            **{k:len({a['person_id'] for a in uu if a[k]}) for k in ('same_phase','same_app','same_object')}))
write('pair_counts.csv',results);write('joint_fact_candidates.csv',pairs)
keys={a[k] for a in pairs for k in ('r_fact','p_fact')}
selected=keys|{s+':R'+str(i).zfill(4) for s,nums in [('XH-7A96BDD136',[9,11,12,21,23]),('ZH-157494CCB5',[28,33,58,59,60,62,63]),('ZH-79D99E2864',[17,18,45]),('XH-9455D293E6',[3,4])] for i in nums}
ev=[]
for rec in db.execute("""select f.fact_id,f.feature,f.person_id,f.phase,f.value,f.application_id,f.object_id,f.mode,e.evidence_id,e.source_id,e.field,e.quote,e.start,e.end from facts f join evidence e on e.owner_id=f.fact_id and e.owner_type='fact' order by f.fact_id,e.start"""):
    if rec['fact_id'] in selected:
        a=dict(rec); doc=docs[a['source_id']]
        assert doc[a['field']][a['start']:a['end']]==a['quote']
        ev.append({**a,'source_sha':doc['sha']})
write('work_evidence.csv',ev)
x='XH-7A96BDD136'
w=[a for a in ev if a['source_id']==x]
assert {u['object_id'] for u in w}=={x+':AP001',x+':RE001'}
assert len({u['person_id'] for u in w})==1
seg=docs[x]['text'][515:622]
assert '他看到我在arxiv上挂了' in seg and '让我讲讲我的工作的outline' in seg
bridges=[anchor(x,seg),anchor('ZH-79D99E2864','②你的论文和你的科研项目方向不太一致，说明一下各自的背景。③在这篇论文当中，你的贡献是什么，体现在指标上的提升是什么？④审稿人的意见是什么？'),anchor('ZH-157494CCB5','本人被问到的问题： 英文问题:不同项目之间的correlation。 1.论文投稿结果的怎么样？ 2.论文主要是解决什么问题・_・? 3.你是数学的，计算机基础课相关的数学课主要有哪些课程？ 4.你的科研实习是线上还是线下？ 5.这个科研项目你主要承担的什么工作，contribution.')]
write('bridge_spans.csv',bridges)
# Independent direct Newton solution for the nine-person comparison, keyed to source-valid rank facts
profiles=read(B/'joint_followup/structure/profiles.psv','|')
exact={}
rankmap=[]
for p in profiles:
    if p['rank_anchor'] in EXACT and p['ix']!='59':
        a=anchor(p['doc'],p['rank_anchor'])
        for ph in p['cycle_or_stage']:
            phase={'s':'summer','p':'pre'}[ph]
            exact[p['doc'],phase]=(ordinal(p['rank'],p['rank_anchor']),p['rank_time'])
            rankmap.append(dict(**a,profile=p['ix'],stage=phase,scope=p['scope'],rank_time=p['rank_time'],rank_text=p['rank'],cet=p['cet'],ordinal=exact[p['doc'],phase][0]))
write('ordinal_source.csv',rankmap)
assert passing(None,1)==1 and passing(None,3)==1 and passing(0,None) is None and passing(0,4)==0 and passing(1,None)==1 and passing(None,4) is None
data=[a for a in read(B/'continuation/interaction_next/results/units.csv') if a['panel'] in ('development','lists')]
rows=[]
def newton(x,y,w):
    beta=np.zeros(x.shape[1])
    P=np.eye(len(beta));P[0,0]=0
    for j in range(50):
        mu=1./(1.+np.exp(-x@beta))
        g=x.T@(w*(mu-y))+P@beta
        if abs(g).max()<1e-12:break
        beta-=np.linalg.solve((x.T*(w*mu*(1-mu)))@x+P,g)
    assert abs(g).max()<1e-10
    return beta
for mode in ('original','stage_or_both','all_review','dedup_only','dedup_and_rank','plus_22288_scenario'):
 for rule,rr,ee in [('old','top5','cet500'),('three','either','cet500'),('both_changes','either','cet550')]:
    blocks=[]
    for panel in ('development','lists'):
        a=[dict(r) for r in data if r['panel']==panel]
        counts=Counter(t['person'] for t in a)
        joint=set();reports=0
        for t in a:
            k=t['sid'],t['phase']
            if mode.startswith(('dedup','plus')) and k==(B8,'pre'):t['k'],t['n']='5','9'
            if rr=='either' and mode not in ('original','dedup_only') and k in exact:
                num,qual=exact[k]
                if qual!='cycle' or mode!='stage_or_both':t[rr]=str(passing(int(t['top5']) if t['top5'] else None,num))
            if mode=='plus_22288_scenario' and rr=='either' and t['sid']=='ZH-22288D1375':
                t[rr]='1' if t['phase']=='summer' else '0'
            if t[rr] and t[ee]:joint.add(t['group']);reports+=int(t['n'])
        n=np.array([np.log1p(int(t['n'])) for t in a])
        if panel=='development':avg=n.mean();std=n.std();coverage=(reports,len(joint))
        rs,es=[np.array([float(t[field])*2-1 if t[field] else 0. for t in a]) for field in [rr,ee]]
        x=np.column_stack((np.ones(len(a)),[t['phase']=='pre' for t in a],(n-avg)/std,rs!=0,es!=0,rs,es,rs*es))
        y=np.array([int(t['k'])/int(t['n']) for t in a])
        w=np.array([1/counts[t['person']] for t in a])
        blocks.append((x,y,w))
    (x,y,w),(v,u,q)=blocks
    losses=[]
    for cols in (7,8):
        b=newton(x[:,:cols],y,w)
        h=v[:,:cols]@b;losses.append(np.average(np.logaddexp(0,h)-u*h,weights=q))
    rows.append(dict(mode=mode,rule=rule,joint_items=coverage[0],joint_groups=coverage[1],both=losses[0],product=losses[1],gain=losses[0]-losses[1]))
write('newton.csv',rows)
for record in read(W/'interact.csv'):
    if record['panel']!='lists' or record['subset']!='all' or record['model']!='product' or record['rule']=='higher':continue
    nm={'original':'original','diagnostic':'dedup_and_rank'}[record['version']]
    hit=next(r for r in rows if r['rule']==record['rule'] and r['mode']==nm)
    assert abs(hit['gain']-float(record['gain']))<1e-6
print('Verified evidence spans, stored scores, endpoint and phase controls.')
