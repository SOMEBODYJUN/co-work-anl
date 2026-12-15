"""Read-only diagnostic of the supplied study. Run with python -B diagnose.py, no dependencies."""
from pathlib import Path
import json,csv,hashlib,math
from collections import Counter, defaultdict
from itertools import product, combinations
from fractions import Fraction as F
from decimal import Decimal as D
P=Path(__file__).resolve().parent
R=P.parents[1]/'input/repository'
B=R/'research/B/20261213_quant_study'
reads=set()
def rows(s):
    reads.add(s)
    with (B/s).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='|' if s.endswith('psv') else ('\t' if s.endswith('tsv') else ',')))
def obj(s):
    reads.add(s)
    return json.loads((B/s).read_text())
def save(s,d):
    (P/s).write_text(json.dumps(d,ensure_ascii=False,indent=1,default=str)+'\n')
docs={d['source_id']:d for p in ['articles','comments'] for d in map(json.loads,(R/f'data/sources/{p}.jsonl').open())}
assert len(docs)==8488
def match(s,sid,start,end,text):
    cnt=0
    for r in rows(s):
        assert r[text]==docs[r[sid]]['text'][int(r[start]):int(r[end])]
        cnt+=1
    return cnt
res={'matched':{s:match(s,*attrs) for s,*attrs in [
    ['contact/lamda/lamda_spans.csv','source_id','start','stop','substring'],
    ['contact/signals/evidence.csv','source_id','start','end','text'],
    ['final_joint/results/evidence.csv','source_id','start','end','quote'],
    ['final_joint/results/a_evidence.csv','source_id','start','end','quote'],
    ['final_decision/results/anchors.csv','source','start','stop','quote'],
    ['final_conditions/results/anchors.csv','source','start','end','quote']
]}}
def group(rs,k):
    g=defaultdict(list)
    for r in rs:g[r[k]].append(r)
    return g
def mean(v):
    v=list(v)
    return sum(v)/len(v)
def span(v):
    v=list(v)
    return min(v),max(v)
def contacts():
    rs=rows('contact/signals/paths.psv')
    basis={r['unit']:r['basis'] for r in rows('contact/signals/chronology.psv')}
    chosen=[r for r in rs if r['scope']=='exam' and r['signal'] in ('recommend','oral','pledge') and r['timing'] in ('pre','stop')]
    out={}
    for panel,rs in [('dated',[r for r in chosen if basis.get(r['unit']) in ('sequence','months')]),('with_context',[r for r in chosen if r['timing']=='pre']),('plus_stops',chosen)]:
        def states(r):
            def possibilities(x):return (0,1) if x=='?' else [int(x[-1]=='1')]
            return [(a,b) for a,b in product(possibilities(r['entry']),possibilities(r['start'])) if a>=b]
        n=len(rs)
        freq=Counter(r['source_id'] for r in rs)
        ans={}
        for unit,w in [('path',[F(1,n)]*n),('source',[F(1,len(freq)*freq[r['source_id']]) for r in rs])]:
            vals=[]
            for comb in product(*(states(r) for r in rs)):
                a,b=[sum(z*t for z,t in zip(w,c)) for c in zip(*comb)]
                vals.append((a,b,b/a,2*a-b-1))
            ans[unit]=dict(zip(['access','started','B/A','drop_minus_no_access'],map(span,zip(*vals))))
        out[panel]=dict(n=n,sources=len(freq),**ans)
    return out
res['contact']=contacts()
def final_joint():
    data=rows('final_joint/results/matrix.csv')
    j={r['key']:r for r in data}
    def quality(xs):
        keys=['eligibility','opened','did_prepare','advanced']
        return {','.join(keys[:i]):sum(all(r[c]!='?' for c in keys[:i]) for r in xs) for i in (2,3,4)}|{'advanced_known':sum(r['advanced']!='?' for r in xs)}
    def timing(xs):
        x=[r for r in xs if r['eligibility']=='1' and r['did_prepare']=='1']
        out={}
        for label in ['direct','context']:
            def cls(r):return r['timing'] if label=='context' or r['basis']=='direct' else 'unknown'
            c=Counter(map(cls,x)); g=group(x,'family')
            out[label]={'n':len(x),'families':len(g),'after_count':[c['after'],c['after']+c['unknown']],'family_weighted_after':[mean(F(sum(cls(q) in codes for q in v),len(v)) for v in g.values()) for codes in [('after',),('after','unknown')]]}
        return out
    seen={}
    def add(k,*words):
        doc=docs[j[k]['source_id']]
        t=doc['text']
        for word in words:
            assert t.count(word)==1,(k,word)
            s=t.index(word)
            seen.setdefault(k,[]).append((doc['source_id'],s,s+len(word),word))
    add('J05','入营参营优营备注北京中关村学院✅️✅️✅️','在拿到中关村学院优营之后')
    add('J09','南大计算机硕士√x','提前10min交卷黯然离场,也是不出意料的挂了')
    add('J10','我只有一晚上的准备时间','于是就熬夜做了一个简单的PPT','之后就是苦逼的考核环节')
    add('J16','上交计算机学硕（按排名分）软件工程✅（低位候补','好在最后还给了个优营','至此夏令营结束，0 offer铩羽而归','我提到了论文中的缺点，目前还没有解决的问题，老师就顺势问了我如何解决这个问题')
    add('J17','东南计算机学硕计算机0812✅（中位优','夏令营和预推免合二为一','入营后需要按照东南给的模板做ppt，老师还帮我看了PPT，并且先让我讲了一遍，给了我很详细的建议！','最后也是中位优营了。这是我的第一个offer','老师就问这个pre-training是怎么做的','由于之前准备过，我也回答的比较顺利')
    add('J22','应用经济学 直博 入营、参营但未优营','北京大学经济管理学院','北大经济学院夏令营也是属于我顺手报名的意外之喜了')
    add('J25','面试前一天(7月1日)进行的是推免硕士面试','后续：喜提中位数优营','自我介绍中提到了自己感兴趣的方向是数值线性代数','于是接下来两个问题都是关于数值线性代数的')
    out={'original':quality(data),'timing':timing(data),'evidence':seen}
    j['J17'].update(did_prepare='1',timing='after',basis='direct')
    out['adding_J17']=quality(data)
    out['timing_adding_J17']=timing(data)
    out['J17_without_assignment_or_mentor_task']=timing([r for r in data if r['gate'] not in ('assignment','mentor_task')])
    add('J22','等的不耐烦加上笔试考的不理想，我就提前回家了')
    add('J17','我的竞赛项目（也就是互联网+）','这个项目就是互联网+的项目拿过去打的','我看你表上只写了数据结构这一门课，为什么会写数据结构呢？','我就想起了迪杰斯特拉算法','说成了prim算法，赶紧纠正了回来','东南的教务在面试前一天晚上9点才发出面试顺序','老师给了我推荐。推荐需要在系统上双向确认','东南的考核只有面试，没有机考','讲完PPT后，老师首先对我进行了英语提问')
    # Comparison with the same source within three earlier topics, no matching by name alone.
    old44,=[r for r in rows('contact/signals/paths.psv') if r['unit']=='44']
    cred,=[r for r in rows('joint_followup/credentials/observations.psv') if r['id']=='C06']
    event,=[r for r in rows('continuation/structure_transfer/results/events.csv') if r['key']=='ZH-E3D4B25BB8_pre_03']
    old17,=[r for r in rows('final_joint/actions.psv') if r['key']=='J17']
    assert old17['source_id']==old44['source_id']==cred['source']==event['sid']
    for r,f,sep in ((old44,'signal_spans',';'),(old44,'followup_spans',';'),(cred,'result_anchor','~'),(cred,'claim_anchor','~'),(old17,'anchors','~'),(event,'name','~')):
        assert all(x in docs[old17['source_id']]['text'] for x in r[f].split(sep))
    # Correct the gate; retain the measured schedule announcement as a distinct trigger.
    edited=dict(old17,phase='joint',project='计算机学院计算机0812（导师所在实验室 PALM）',degree='academic_master',trigger='获准入营后进行学院面试准备',did_prepare='1',timing='after',basis='direct',advanced='1',anchors='~'.join(dict.fromkeys(old17['anchors'].split('~')+[x[-1] for x in seen['J17']])),measurement='本人入营后按模板做PPT，向老师试讲获反馈，面试后中位优营。夏营与预推合并，作者列于预推。顺序公布到面试的1天不等于入营到面试，当晚是否新增准备未知。')
    for x in edited['anchors'].split('~'):assert docs[old17['source_id']]['text'].count(x)==1
    j['J17'].update(edited)
    out['J17_after_with_gated_result']=quality(data)
    with (P/'J17_action_only.psv').open('w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(edited),delimiter='|',lineterminator='\n');w.writeheader();w.writerow(edited)
    save('J17_relation.json',dict(doc_sha=docs[old17['source_id']]['sha'],evidence=seen['J17'],contact_44=old44,credential_C06=cred,structure_event=event,initial=old17,edited=edited,other_clock=dict(trigger='前晚公布出场顺序',days=1,did_prepare='?',days_from_initial_entry='?')))
    assert j['J09']['advanced']=='?'
    old_a,=[r for r in rows('continuation/gate_contrast_next/sources.psv') if r['key']=='A']
    old_a1,=[r for r in rows('continuation/gate_contrast_next/paths.psv') if r['id']=='A1']
    assert old_a['source']==j['J09']['source_id']
    add('J09',old_a1['action'])
    out['earlier_same_gate']=old_a1
    j['J09']['advanced']='0'
    out['J17_plus_J09_same_gate']=quality(data)
    out['keep_separate']={'J05':'中关村优营，笔试后实训、黑客松及综合面试，未报单项笔试通过阈值','J16':'上交低位候补、称优营仍为0 offer，非独立面试分','J22':'笔试后不等面试即离开，未优营，非笔试拒绝','J25':'中位数优营，作者猜笔试救回，非面试单独通过，首次陈述前一天为硕士面试不能确定本人的学位'}
    out['signal_or_task_days']=sorted((int(r['notice_days_min']),int(r['notice_days_max']),r['key']) for r in data if r['days_kind'] in ('signal','task'))
    return out
res['preparation']=final_joint()
def final_decision():
    data=[r for r in rows('final_decision/results/cases.csv') if r['group']=='main']
    freq=Counter(r['family'] for r in data)
    weight={r['id']:F(1,len(freq)*freq[r['family']]) for r in data}
    out={}
    for key in ['direct','context']:
        def poss(x):
            if x=='?' or x in 'yn' and key=='direct': return [0,1]
            return [int(x in '1y')]
        domains={r['id']:poss(r['opening']) for r in data}
        # Independent additive extrema. Positive gain only where a rule changes from no to yes.
        def bounds(actions,c):
            pieces=[[weight[j]*(y-(1-y)*c) for y in domains[j]] for j in actions]
            return [sum(map(t,pieces)) for t in (min,max)]
        scores={}
        for pol in ('known_time','signal','include_approx','approx_known_time','yes'):
            active=[r['id'] for r in data if pol=='yes' or r[pol]=='1']
            scores[pol]={'active':active,'gain':{c:bounds(active,c) for c in (1,2,5)}}
        sets={r['id']:[s for s in [(0,0,0),(1,0,0),(1,1,0),(1,1,1)] if all(y in poss(r[k]) for y,k in zip(s,['opening','overlap','formal']))] for r in data if r['overlap']!='-'}
        out[key]={'scores':scores,'worlds':math.prod(map(len,domains.values())),'overlap_worlds':math.prod(map(len,sets.values())),'overlap_counts':{z:[sum(ext(s[i] for s in v) for v in sets.values()) for ext in [min,max]] for i,z in enumerate(['opened','overlap','formal'])}}
    return out
res['waiting']=final_decision()
def conditions():
    nk=obj('continuation/home_recommendation/results/nankai.json')
    m=D('0.95')*(D('3.74392')-D('3.76488'))+D('0.002')*10
    n=nk['pools']['数学类']['concordance']
    tau=(n['same']-n['reversed'])/math.sqrt(n['comparable']*(n['comparable']+n['bcd_tie']))
    data=rows('final_conditions/inputs/rank_inputs.csv')
    out={'nankai_margin':m,'nankai_tau':tau,'nankai_min_exclusive':(D('3.76488')-D('3.74392'))*D('.95')/D('.002')}
    for key,xs in group([q for q in data if not q['omitted']],'key').items():
        z=Counter()
        for r in xs:
            s=r['sequence']; k=int(r['listed'])
            def hits(skip):
                pos=got=0
                for letter in s:
                    if letter in skip:continue
                    pos+=1
                    got+=int(letter=='R' and pos<=k)
                return got
            b,e,o,j=map(hits,['','E','CAH','ECAH'])
            z.update(dict(groups=1,k=k,gaps=len(s)-k,no_holes=int(len(s)==k),listed_no_holes=k*int(len(s)==k),E=s.count('E'),groups_E=int('E' in s),groups_E_gain=int(j>o),base=b,E_only=e,other=o,joint=j,inc=j-o,interaction=j-e-o+b))
        out[key]=z
    for key,xs in group(rows('final_conditions/inputs/language_inputs.csv'),'key').items():
        z=Counter()
        for r in xs:
            b,c,n=r['c6'],int(r['c4_550']),int(r['n'])
            z.update(dict(n=n,c4=n*c,add_c4_over_425=n*c*(b=='<425'),add_c4_over_hypothetical_500=n*c*(b in ('<425','425-499')),below_425=n*(b=='<425'),unknown=n*(b=='?')))
        out[key]=z
    return out
res['conditions']=conditions()

def schedule():
    d='continuation/schedule_conflict/'
    slots=group(rows(d+'nodes.tsv'),'episode')
    rel=group(rows(d+'relations.tsv'),'episode')
    tests=rows(d+'episodes.tsv')
    def capacity(labels,edges,move=None):
        # Forbidden pairs directly checked on a bitset; ignore conflicts involving a moved item.
        pairs=[(1<<labels.index(a))|(1<<labels.index(b)) for a,b in edges if move not in (a,b)]
        return max(mask.bit_count() for mask in range(1<<len(labels)) if all(mask & p !=p for p in pairs))
    totals=Counter(); by_ep={}
    for r in tests:
        i=r['id'];names=[s['node'] for s in slots[i]]
        sides=[set(),set(),set(),set()]
        for row in rel[i]:
            p=(row['left'],row['right'])
            for group_id,apply in enumerate([row['evidence_level']=='direct',row['after_recheck']=='direct',row['evidence_level']=='context',row['evidence_level']=='open']):
                if apply:sides[group_id].add(p)
        hard,new,ctx,open_pairs=sides
        es=hard|new|ctx
        branches=[es|set(extra) for m in range(len(open_pairs)+1) for extra in combinations(sorted(open_pairs),m)]
        kept=[s for s in branches if len(s)>=int(r['min_context_edges'])]
        caps=[capacity(names,s) for s in kept]
        totals.update(dict(n=len(names),old=capacity(names,hard),new=capacity(names,hard|new),low=min(caps),high=max(caps),no_floor=capacity(names,es)))
        by_ep[i]=dict(caps=span(caps),gains={a:span(capacity(names,s,a)-n for s,n in zip(kept,caps)) for a in names})
    return {'totals':totals,'episodes':by_ep}
res['schedule']=schedule()
def holdout_stress():
    d='final_decision/'
    cases=[r for r in rows(d+'results/cases.csv') if r['group']=='main']
    old=[r for r in rows(d+'locked/leads.csv') if r['excluded']=='1']
    scenarios=[]; evidence=[]
    def verify(sid,*quotes):
        t=docs[sid]['text']
        for q in quotes:
            assert t.count(q)==1,(q,t.count(q))
            evidence.append((sid,t.index(q),t.index(q)+len(q),q))
    verify('ZH-4807042AA2','南开大学统计与数据科学学院统计学学硕（入营，候补第一）','9月初南开学硕候补上了，直接拒掉了')
    f='ZH-E377375A22';d='ZH-1339832528'
    verify(f,'中科大华为AI infra工程博士，候补第一，未候补到','中科大华为的工程博士我作为候补第一最终并没有候补到','中科大-宁波东方理工直博AI infra，候补放弃','人大苏州智谱工程博士，入营放弃（和中科大华为撞了','同济应数专硕入营，放弃（和中科大华为撞了')
    verify(d,'山大：最早开始面试的学校','候补第三','华科、中山、山大虽然都是候补，但是依然接到了录取电话')
    family={r['source']:r['family'] for r in old if r['source'] in (f,d)}
    assert len(set(family.values()))==2 and not set(family.values())&{r['family'] for r in cases}
    unit=[(r['family'],int(r['signal']),r['opening']) for r in cases]
    a=(family[f],1,'0');b=(family[d],1,'1')
    for name,extra in [('archive',[]),('F_only_rank1',[a]),('F_rank1_D_rank3',[a,b]),('same_plus_D2_F1_without_rank',[a,b,(family[f],0,'?'),(family[d],0,'1'),(family[d],0,'1')])]:
        obs=unit+extra; cnt=Counter(z[0] for z in obs); vals={}
        for cost in [1,2,5]:
            assert all(y in '01' for g,active,y in obs if active)
            vals[cost]=sum(F((1 if y=='1' else -cost),len(cnt)*cnt[g]) for g,active,y in obs if active)
        scenarios.append(dict(test=name,gain_vs_no=vals,n=len(obs),families=len(cnt)))
    return dict(stress_only=scenarios,evidence=evidence)
res['holdout_stress']=holdout_stress()
def phase():
    p='joint_followup/phase/'
    data=rows(p+'results/predictions.csv')
    results={}
    for seed in ['1209','812']:
        r=[z for z in data if z['model']=='hier_full_library' and z['seed']==seed]
        g=group(r,'person')
        def gain(z,key):
            a,b,y=float(z['base']),float(z[key]),int(z['y'])
            return math.log(b/a if y else (1-b)/(1-a))
        active=[z for z in r if int(z['contextual'])]
        contrib={person:mean(gain(z,'include_contextual') for z in block) for person,block in g.items() if sum(int(z['contextual']) for z in block)}
        results[seed]=dict(qualified=sum(int(z['certified']) for z in r),context_signals=sum(int(z['contextual']) for z in r),context_targets=len(active),context_people=len(contrib),context_people_gains=contrib,all_person_gain={k:mean(mean(gain(z,k) for z in xs) for xs in g.values()) for k in ('old','include_contextual','strict')},all_target_gain={k:mean(gain(z,k) for z in r) for k in ('old','include_contextual','strict')})
    rows_w=rows(p+'extension/results/witnesses.csv')
    by_budget=defaultdict(list)
    for w in rows_w:
        if w['mode']=='context' and w['split']=='joint' and w['side']=='min':by_budget[int(w['budget'])].append(w)
    affected={}
    for k,rr in by_budget.items():
        persons=group(rr,'person')
        assert len(persons)==19
        gains=[];unknown=set()
        for person,xs in persons.items():
            keys=[set(r['omitted'].split(','))-{''} for r in xs]
            assert all(a<=b or b<=a for a,b in combinations(keys,2))
            unknown.update(set.union(*keys))
            g=mean(float(z['target_gain']) for z in xs)
            assert math.isclose(g,float(xs[0]['person_gain']),abs_tol=1e-10)
            gains.append(g)
            if k==min(by_budget) and any(keys):affected[person]=[(r['target'],r['omitted']) for r in xs if r['omitted']]
        results['nested_witness_'+str(k)]=dict(missing_at_any_target=len(unknown),gain=mean(gains))
    results['affected_negative_stress']=affected
    return results
res['phase']=phase()

def calibration():
    p='continuation/'
    train=[r for r in rows(p+'naming_transfer/results/matrix.csv') if r['scope'] not in ['early','grouped','lab_only','own_phase','wrong_track'] and '?' not in (r['entry'],r['start'])]
    def margins(block, e, a):
        states={(0,0,0,0)}
        for r in block:
            v=int(r["expanded"]) if 'expanded' in r else int(bool(r['heading']))
            options=[(i,j) for i,j in [(0,0),(1,0),(1,1)] if str(i) in (r[e],) or r[e]=='?']
            options=[(i,j) for i,j in options if r[a] in ('?',str(j))]
            states={(n+i,m+i*v,k+j,x+j*v) for n,m,k,x in states for i,j in options}
        return states
    t={s:next(iter(margins(rs,'entry','start'))) for s,rs in group(train,'slice').items()}
    def dist(n,m,k,w):
        return {l:math.comb(k,l)*math.comb(n-k,m-l)*(w**l) for l in range(max(0,m+k-n),min(m,k)+1)}
    def tune(lam):
        lo=0.;hi=30.
        for _ in range(90):
            z=(lo+hi)/2
            g=-lam*z
            for n,m,k,x in t.values():
                d=dist(n,m,k,math.exp(z))
                g+=x-sum(i*p for i,p in d.items())/sum(d.values())
            if g>0:lo=z
            else: hi=z
        return math.exp(z)
    penalties={lam:tune(lam) for lam in [0.05,0.25,0.5,1,2,5]}
    mid=penalties[0.5]
    out={'training_nmkx':t,'all_x_max':all(x==min(k,m) for n,m,k,x in t.values()),'lambda_to_w':penalties}
    def score(t,w):
        n,m,k,x=t
        if min(k,m)==max(0,m+k-n):return 0.
        if w==1:return (n*x-m*k)/(n*n)
        return math.log(math.comb(n,m)*w**x/sum(dist(n,m,k,w).values()))/n
    def evaluate(b,w):
        def evaluate_side(f):
            return mean(mean(f(score(t,w) for t in states) for states in scope) for scope in b.values())
        return [evaluate_side(f) for f in (min,max)]
    def summary(b):
        return dict(groups=len(b),tables=sum(map(len,b.values())),identifying_any_world=sum(all(min(k,m)>max(0,k+m-n) for n,m,k,x in s) for t in b.values() for s in t),slope=evaluate(b,1),w2=evaluate(b,2),trained=evaluate(b,mid))
    merged=defaultdict(list)
    for name,file in {'prior6':'report_layers/results/matrix.csv','extension':'started_within_entry/extension/measured/formal.csv','fresh':'report_calibration/fresh/measured/formal.csv','repeat':'report_replication/results/matrix.csv','repeat_camp':'report_replication/results/matrix.csv'}.items():
        rs=[r for r in rows(p+file) if r.get('use','formal')=='formal']
        b=defaultdict(list)
        for s,scope in group(rs,'scope').items():
            fam=scope[0].get('dependence_group',scope[0]['family'])
            e,a=('entry','camp_participation' if name=='repeat_camp' else 'start') if name.startswith('repeat') else ('strict_e','strict_a')
            m=margins(scope,e,a)
            b[fam].append(m)
            if name!='repeat_camp':merged[fam].append(m)
        out[name]={**summary(b),'input_rows':len(rs)}
    out['pooled']=summary(merged)
    out['without_ZH_4807042AA2']=summary({f:b for f,b in merged.items() if f!='ZH-4807042AA2'})
    lo=1.;hi=2.
    for _ in range(45):
        midw=(lo+hi)/2
        if evaluate(merged,midw)[0]>0:lo=midw
        else:hi=midw
    out['exploratory_upper_endpoint_w_positive_lower_bound']=[lo,hi]
    out['example1.5']=evaluate(merged,1.5)
    return out
res['calibration']=calibration()
def factor():
    p='continuation/grouped_factor_followup/'
    subsets={'eligible':[r for r in rows(p+'locked/frame.csv') if r['status']=='eligible'],'training':rows(p+'locked/targets.csv'),'ranked':rows(p+'locked/ranked.csv')}
    out={name:{'articles':len({r['doc_id'] for r in rs}),'families':len(group(rs,'family')),'source':Counter(q[:2] for q in group(rs,'doc_id'))} for name,rs in subsets.items()}
    labels={r['doc_id']:r for r in rows(p+'blind.tsv')}
    assert labels.keys()==group(subsets['ranked'],'doc_id').keys()
    for s,m in labels.items():
        for k in ('anchor1','anchor2'):assert docs[s]['text'].count(m[k])==1
    for name,rs in group(subsets['ranked'],'model').items():
        vals={}
        for policy,budget in product(['stop','skip'],[10_000,20_000,100_000]):
            total=0; selected=[]; work=0; maybe=0; first=0
            for r in sorted(rs,key=lambda x:int(x['position'])):
                d=labels[r['doc_id']];c=int(r['chars'])
                if total+c>budget:
                    if policy=='skip':continue
                    break
                selected.append(int(r['position']));total+=c
                work+=d['work']=='1'; maybe+=d['work']=='?';first+=d['firsthand']=='1'
            vals[policy+str(budget)]=dict(positions=selected,nchar=total,work=[work,work+maybe],first=first)
        out[name]=vals
    return out
res['factor']=factor()

def selection():
    d='continuation/'
    data={r['id']:r for r in rows(d+'gate_contrast_next/paths.psv') if r['admit']=='1' and r['stage']=='pre'}
    # Each letter refers to one report (verified in sources.psv). Reuse one latent program requirement per path.
    g=defaultdict(list)
    for label in data:g[label[0]].append(label)
    g={k:xs for k,xs in g.items() if len(xs)>1}
    metrics=[]
    unk=[i for rs in g.values() for i in rs if data[i]['M']=='?']
    for vals in product((0,1),repeat=len(unk)):
        y={i:int(r['M']) for i,r in data.items() if r['M'] in '10'}|dict(zip(unk,vals))
        diff=[sum(y[a]!=y[b] for a,b in combinations(rs,2)) for rs in g.values()]
        metrics.append((sum(diff),sum(z>0 for z in diff),mean(F(z,math.comb(len(group),2)) for group,z in zip(g.values(),diff))))
    out={'gate':dict(targets=g,unknown=unk,contrasts=list(map(span,zip(*metrics))))}
    actions=[r for r in rows(d+'options_joint_next/actions.psv') if r['panel']=='main']
    blocks=defaultdict(Counter)
    for r in actions:
        for field in ('signal','ack'):
            if field=='signal':assert r[field].upper()=='Y'
            else:assert r[field].upper() in ('N','?')
        blocks[(r['source_id'],r['basis'],r['signal'].upper(),r['ack'].upper())].update([r['observed']])
    g=group(actions,'source_id')
    continued=[r for r in actions if r['observed']=='continue']
    out['options']=dict(actions=len(actions),people=len(g),continued=len(continued),lower_disagreements=sum(min(b['release'],b['continue']) for b in blocks.values()),discordant_pairs=sum(b['release']*b['continue'] for b in blocks.values()),family_continue=mean(F(sum(z['observed']=='continue' for z in rs),len(rs)) for rs in g.values()))
    for context in (True,False):
        def ok(v,x):return v=='?' or (not context and v.islower()) or (v.upper()=='Y')==bool(x)
        possibles=[[(p,h,f) for p,h,f in [(0,0,0),(1,0,0),(1,1,0),(1,1,1)] if all(ok(r[q],x) for q,x in zip(('positive','overlap','formal_pair'),(p,h,f)))] for r in continued]
        stats=[]
        for world in product(*possibles):
            ps,hs,fs=map(sum,zip(*world))
            count=lambda banned:sum(k[1] for k,r in zip(world,continued) if r['pledge'] not in banned)
            stats.append([ps,hs,fs,hs-fs,ps-hs]+[count(banned) for banned in [('U25',),('U25','U26'),('U25','U26','P17')]])
        out['context' if context else 'direct']=dict(count=len(stats),bounds=dict(zip(['P','H','F','H-F','P-H','H bind U25','H bind U25+U26','H bind U25+U26+P17'],map(span,zip(*stats)))))
    return out
res['joint_choices']=selection()

save('findings.json',res)
save('reads.json',sorted(reads))
