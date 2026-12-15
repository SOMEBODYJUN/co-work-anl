"""Known-material diagnostics. Standard library, no refits or repo writes.
python3 -B check_targets.py /path/to/repository /new/output/directory
"""
from pathlib import Path
import sys,csv,json,hashlib
from collections import Counter,defaultdict
from statistics import mean
from itertools import combinations,product
from fractions import Fraction as F
R=Path(sys.argv[1]); O=Path(sys.argv[2]); B=R/'research/B/20261213_quant_study'
O.mkdir(parents=True,exist_ok=False)
inputs={}
def rec(path):
    inputs[str(path.relative_to(R))]=hashlib.sha256(path.read_bytes()).hexdigest()
    return path
def read(p):
    with rec(p).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def save(name,x): (O/name).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def emit(name,a):
    with (O/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(a[0]),lineterminator='\n')
        w.writeheader();w.writerows(a)
bc='ZH-BC82B0150B'; z5='ZH-5326252E3F'; ax='XH-7A96BDD136'
target={bc,z5,ax,'ZH-5D6B4709C1','ZH-8A724643FF','XH-202B7AFE17','ZH-77855F6FA5','ZH-F000228C4B'}
sources={}; threads=Counter()
for name in ['articles','comments']:
    with rec(R/('data/sources/'+name+'.jsonl')).open(newline='\n') as f:
        for i,t in enumerate(f,1):
            a=json.loads(t)
            if a['thread_id'] in target:
                sources[a['source_id']]=(i,a)
                if name=='comments': threads[a['thread_id']]+=1
anchors=[]
def anchor(src,phrase):
    i,a=sources[src];t=a['text'];assert t.count(phrase)==1, phrase
    j=t.index(phrase);anchors.append(dict(source=src,line=i,sha=a['sha'],start=j,end=j+len(phrase),text=phrase))
    return j
for s,phrase in [('XH-202B7AFE17','北航-人工智能学院-数学'),('ZH-77855F6FA5','复旦大数据学院直博❌️（没入，遂改报下面的计智院）复旦计智院专硕'),('ZH-F000228C4B','中山大学计算机学院计算数学'),(bc,'投学校的时候投了两个方向，应用统计和计算机方向'),(bc,'预推免湖南大学（计算机~海群）南航-计算机河海大学-计算机（未参加）中南财-应统暨南大学-计算机（未参加）重庆大学-应统上海大学-计算机（未交材料）苏州大学-计算机（机试过了，导师推荐制）')]:
    anchor(s,phrase)
ledger=read(B/'joint_followup/structure/transfer/results/ledger.csv')
wide={r['application_id']:r for r in read(R/'data/current/application_analysis_wide.csv')}
dev=[t for t in ledger if t['used']=='True' and t['partition']=='development']
assert all(wide[t['application_id']]['include']=='1' and t['y']==wide[t['application_id']]['activity_entry_value'] for t in dev)
pairtable=[t for t in read(B/'joint_followup/conditional/results/pairs.csv') if t['partition']=='development']
by_pair={(p['positive'],p['negative']):p for p in pairtable}
assert len(pairtable)==len(by_pair)==1502
seed=defaultdict(list)
for r in dev:seed[r['person_id'],r['stage']].append(r)
bc_pre=[t for t in dev if t['doc']==bc and t['stage']=='pre']
assert len(bc_pre)==5 and all(t['y']=='1' and not t['direction'] and not t['contrast'] and t['evidence_level']=='inferred' for t in bc_pre)
plus={t['application_id']:{'计算机':1,'应用统计':-1}[t['program']] for t in bc_pre}
def probe(changes):
    patients=defaultdict(list); comp=[]; all_dis=[]; cross_dis=[]
    for (person,season),rr in seed.items():
        x={}
        for r in rr:
            q=r['application_id'];d=changes.get(q,int(float(r['contrast'] or 0)))
            if d:x[q]=(d,int(r['y']))
        if len({v[0] for v in x.values()})!=2: continue
        n=Counter(a for a,y in x.values()); k=Counter(a for a,y in x.values() if y)
        # Check exact pairs by direct enumeration of unordered pairs.
        signs=[]
        for i,j in combinations(x,2):
            a,y=x[i];b,z=x[j]
            if y!=z:
                pair=by_pair[(i,j) if y else (j,i)]
                all_dis.append(pair)
                if a!=b:cross_dis.append(pair)
            if a!=b:signs.append(a*(y-z))
        delta=F(k[1],n[1])-F(k[-1],n[-1]);assert delta==F(sum(signs),len(signs))
        patients[person].append(delta)
        comp.append(dict(person=person,stage=season,n_cs=n[1],n_math=n[-1],y_cs=k[1],y_math=k[-1],
                     pairs=len(signs),cs_wins=signs.count(1),math_wins=signs.count(-1),ties=signs.count(0),
                     delta=float(delta)))
    personmeans=[mean(v) for v in patients.values()]
    def total(k):return sum(c[k] for c in comp)
    result=dict(people=len(patients),strata=len(comp),events=total('n_cs')+total('n_math'),
             cs=[total('y_cs'),total('n_cs')],math=[total('y_math'),total('n_math')],
             one_side_singleton=sum(min(c['n_cs'],c['n_math'])==1 for c in comp),
             nonmixed=sum(c['cs_wins']+c['math_wins']==0 for c in comp),
             event_delta=float(F(*[total(f+'_cs') for f in ('y','n')])-F(*[total(f+'_math') for f in ('y','n')])),
             person_delta=float(mean(personmeans)),person_season_equal_delta=mean(c['delta'] for c in comp),
             all_discordant=len(all_dis),cross_pairs=total('pairs'),cross_discordant=len(cross_dis),
             cs_only=total('cs_wins'),math_only=total('math_wins'),ties=total('ties'),
             cross_pair_weighted_delta=(total('cs_wins')-total('math_wins'))/total('pairs'),
             max_pairs_by_person_season=max(row['pairs'] for row in comp))
    return result,comp,cross_dis
base,comps,cs=probe({})
assert (base['people'],base['strata'],base['events'],base['all_discordant'],base['cross_pairs'],base['cross_discordant'])==(18,23,231,571,336,115)
emit('old_dual.csv',comps)
def mk(changes):return probe(changes)[0]
def score(rows):
    p=defaultdict(list);ps=defaultdict(lambda:defaultdict(list))
    for t in rows:
        d=float(t['conditional_track'])-float(t['prior_project'])
        p[t['person_id']].append(d);ps[t['person_id']][t['stage']].append(d)
    return dict(pairs=len(rows),people=len(p),by_pair=mean(d for row in p.values() for d in row),
        by_person_after_within_person_pairs=mean(mean(row) for row in p.values()),
        by_person_after_within_person_equal_mixed_stages=mean(mean(mean(a) for a in row.values()) for row in ps.values()))
study=dict(mode='retrospective, known examples, old results, no refit',partitions=Counter(x['partition'] for x in ledger),dev_used=len(dev),dev_stages=len(seed),
   dev_with_contrast=sum(bool(r['contrast']) for r in dev),old=base,old_weak_or_strong_track_only=score([p for p in cs if p['track'] in ('weak','strong')]),
   old_pair_support={k:Counter(r[k] for r in cs) for k in ('current','track','detail','department','school')},
   old_full_model_accuracy_delta=score(pairtable),old_cross_direction_accuracy_delta=score(cs),
   matched_bc_pre_ids=plus,plus_BC_only=mk(plus),
   A056_without_AI=mk({'M01-A-v0.2:XH-202B7AFE17:A056':-1}),
   A0265_unassigned=mk({'R01-A0265':0}),A033_faculty=mk({'V5:A033':1}))
emit('bc_scope.csv',[{k:t[k] for k in ['application_id','school','program','direction','phase','include','submitted_value','activity_entry_value','attendance_value','evidence_level','endpoint_reason']} for t in wide.values() if bc in t['source_docs']])
save('direction_check.json',study)
# Count actual group overlap and separate gate measures. Do not cross-join.
j=read(B/'final_joint/results/matrix.csv'); g=read(B/'continuation/gate_contrast_next/results/paths.csv')
def ids(t,k):return {r[k] for r in t if r[k] not in ('?','')}
common=ids(j,'family') & ids(g,'family')
units=read(B/'continuation/interaction_next/results/units.csv')
joint=[a for a in units if a['panel']=='development' and a['top5'] and a['cet500']]
e={'gates':{s:dict(rows=len(t),families=len(ids(t,'family'))) for s,t in [('final_joint',j),('gate_contrast_next',g)]},
   'common_family':sorted(common),'shared_application_ids':sorted(ids(j,'application_id')&ids(g,'application_id')),
   'candidate_family_cross_products':sum(a['family']==b['family'] for a,b in product(j,g)),
   'development_old_joint':dict(rows=sum(int(a['n']) for a in joint),people=len(ids(joint,'person')),groups=len(ids(joint,'group'))),
   'sparse_cells':{s:Counter(a['top5']+a['cet500'] for a in joint if a['phase']==s) for s in ('pre','summer')}}
assert [a['sid'] for a in joint if (a['phase'],a['top5'],a['cet500'])==('summer','1','0')]==[z5]
# New coded lower and upper bounds in a single purposively selected story.
# "Explicit question on personal responsibility" is an interview probe, not an applicant ability.
measures=[]
for code,phrase,probe_level,task in [
 ('NUAA','问了比赛中干啥，排序第几',1,'competition responsibility and order'),
 ('HNU','介绍一下项目，负责什么3、介绍一下比赛，负责什么',1,'project and competition responsibility'),
 ('SU','项目经历？是啥？2、讲一讲比赛','?','description, personal task not established'),
 ('CQU','重庆大学-应统群面，两个问题；一个英语一个专业课问题，轮流回答','?','dimensional description only'),
 ('ZUEL','中南财-应统没有问什么专业问题','?','no reported substantive probe, responsibility unresolved')]:
    a,=[r for r in bc_pre if r['application_id'].split(':')[2]==code]
    anchor(bc,phrase)
    measures.append(dict(application_id=a['application_id'],stage='pre',source=bc,program=a['program'],question_about_own_work=probe_level,
       lower=int(probe_level==1),upper=1,task=task,anchor=phrase))
emit('bc_interview.csv',measures)
def bounds(label):
    a=[r for r in measures if r['program']==label];return [sum(r[k] for r in a)/len(a) for k in ('lower','upper')]
c,m=bounds('计算机'),bounds('应用统计')
e['one_author_pre_question_about_own_work']={'cs':c,'stats':m,'difference':[c[0]-m[1],c[1]-m[0]]}
anchor(bc,'哪门课学的比较好（我说计算机网络与数据库，后面专业课问题就是与之相关）')
anchor(z5,'统计学专业排名：1/46');anchor(z5,'六级488无论文及实习')
anchor(z5,'一个老师看着成绩单说了一句：哦你学过偏微分是吧')
anchor(z5,'今年只有远程面试，形式是现场随机抽题')
anchor(ax,'让我讲讲我的工作的outline')
e['same_source_different_gates']=[{k:r[k] for k in ('application_id','school','department','attendance_value')} for r in wide.values() if z5 in r['source_docs'] and r['attendance_value']=='1']
save('measurement_check.json',e)
# The seven-row table includes an additional snapshot. Rebuild the six-scope exact comparison.
folder=B/'continuation/naming_selection/results'
naming=read(folder/'naming_by_scope.csv');scopes={r['bag']:r for r in read(folder/'scoped_totals.csv')}
def scoped(rows):
    return dict(bags=[r['bag'] for r in rows],families=len(ids(rows,'family')),**{k:sum(int(r[k]) for r in rows) for k in ('N','K','named_yes','named_no','unnamed_yes','unnamed_no')})
t=[r for r in naming if scopes[r['bag']]['tier']=='exact']
scope=dict(all_rows=scoped(naming),exact_only=scoped(t),exact_doc_overlap_dual=sorted(ids(t,'source_id') & {r['doc'] for r in dev if (r['person_id'],r['stage']) in {(q['person'],q['stage']) for q in comps}}))
save('scope_check.json',scope)
# Same old deadline, information stages and scenario buffers. No claim of actual extension.
clock=read(B/'continuation/options_joint_next/results/clock.csv')
d='ZH-5D6B4709C1'
anchor(d,'而时间已经到了三点半，四点我的offer学校就截止录取了')
anchor(d,'五点半，我打电话给招生老师，询问她结果')
anchor(d,'六点成绩正式出来')
def minute(s):
    h,m=map(int,s.split(':'));return h*60+m
order={r['key']:minute(r['end'])-minute(r['start']) for r in clock if r['source_id']==d}
assert order['L1']==-30 and order['L2']==90 and order['Lpost']==120
scenarios=[]
for b in (0,5,15):
    for k in ('L1','L2','Lpost'):
        t=order[k]+b
        scenarios.append(dict(action=k,relative_minutes=order[k],buffer=b,extension_inclusive=max(0,t),extension_strict_integer=max(0,t+1)))
emit('clock_check.csv',scenarios)
anchor('ZH-8A724643FF','进了10所（海投了29所学校），参加了9个夏令营')
emit('source_spans.csv',anchors)
save('inputs.json',inputs)
print(json.dumps(dict(direction=study,measurement=e,scope=scope),ensure_ascii=False,indent=2))
