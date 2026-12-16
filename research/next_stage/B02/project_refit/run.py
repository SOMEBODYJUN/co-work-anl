"""B02. Fixed-source refits for retrospectively reported entries to named activities."""
import argparse
import re
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import warnings
from statistics import mean
from collections import defaultdict
import platform

import numpy as np
import pandas as pd
import scipy
from scipy.special import logit
import sklearn
from sklearn.exceptions import ConvergenceWarning
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
NEXT = HERE.parents[1]
B00 = NEXT/'B00'
BASE = B00/'derived_vnext'
PANEL = HERE.parent/'direction_comparison'/'comparisons'
FOLD = BASE/'conditional/scores.csv'
JOINT = ROOT/'research/B/20261213_quant_study/joint_followup'
ADAPTER = ROOT/'plans/next_work_20261214/package/evidence/prior_review/reviews/batch2_measurement'
SRC = JOINT/'conditional/src/entryconditional'
PRIOR = JOINT/'structure'
ARTICLES = ROOT/'data/sources/articles.jsonl'
OLD = PANEL/'direction_review.csv'
SUMMER = B00/'selection_scope_1526/results/routes.csv'
PRE = SUMMER.with_name('pre.csv')
PHASE = B00/'phase_endpoint/results/evidence.csv'
SCOPE = B00/'scope_retraining/results/episode_changes.csv'
SOURCE = 'ZH-1526FB067A'
JULY = 'ZH-C766575F89'
EARLY = 'M01-A-v0.2:ZH-2515DC369B:A001'
CS = SOURCE+'@3561'
ZJU = SOURCE+'@3408'
ICT = SOURCE+'@3313'
HT = SOURCE+'@3348'
LAB = 'R01-A0134'
LAMDA = SOURCE+'@lamda'
JUL = ['V5:A116','V5:A117','V5:A123']
MODELS = ['prior_project','conditional_track']
TOL = 1e-4
# Identical likelihood substitution to B00/rebuild.py, applied only in memory.
sys.path[:0] = list(map(str,[SRC.parent, PRIOR, ADAPTER, NEXT/'B01/projects']))
import fit as project
spec = importlib.util.spec_from_file_location('entryconditional.model',SRC/'model.py')
cond = importlib.util.module_from_spec(spec)
src = (SRC/'model.py').read_text()
before = 'from statsmodels.discrete.conditional_models import ConditionalLogit'
assert src.count(before)==1
exec(compile(src.replace(before,'from review_exact import ReviewConditional as ConditionalLogit'),
             str(SRC/'model.py'),'exec'),cond.__dict__)
spec = importlib.util.spec_from_file_location('rates', NEXT/'B01/projects/measure.py')
rates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rates)

def read(path):
    return pd.read_csv(path,keep_default_na=False)

def fit_fold(train,test):
    assert not set(train.validation_group) & set(test.validation_group)
    z = pd.concat([train,test],ignore_index=True)
    cols = project.CATS
    enc = OneHotEncoder(handle_unknown='ignore',sparse_output=False).fit(train[cols].replace('', 'unknown'))
    x = enc.transform(z[cols].replace('', 'unknown'))
    w = (1/train.groupby('person_id').person_id.transform('size')).to_numpy()
    p,_ = project.forecast(x,train.y.to_numpy(),len(train),w)
    ct,coef,diag = cond.fit(train,test,['school','track'])
    scores = pd.DataFrame({'prior_project':logit(p),'conditional_track':ct},index=test.index)
    return scores,diag,dict(coef)

def archive():
    ledger=read(BASE/'ledger.csv').set_index('application_id')
    old=read(FOLD).set_index('application_id').query("partition=='development'")
    dev=ledger[ledger.used & (ledger.partition=='development')].copy()
    assert set(dev.index)==set(old.index) and len(dev)==682
    dev['split']=old.split
    return dev[COLUMNS]

# Reported unit or route, not a claim about the major registered.
NEW = {
    ICT: ('中国科学院计算技术研究所','','春闱计划','CS','U','C'),
    HT: ('深圳河套学院','','深源第一批','unknown','U','O'),
    ZJU: ('浙江大学','AI院','暑期实习','AI','U','C'),
    CS: ('南京大学','cs','线上科研','CS','S','C'),
    LAB: ('上海人工智能实验室','','夏令营','AI','U','C'),
    LAMDA: ('南京大学','LAMDA','','unknown','U','O'),
}

def revised(add=(), drop=()):
    dev=archive()
    ledger=read(BASE/'ledger.csv').set_index('application_id')[COLUMNS[:-1]]
    new=[]
    for i in add:
        if i in JUL:
            t=ledger.loc[i].copy()
            assert t.stage=='other' and not t.y
            t['stage']='pre'
            t['doc']=JULY
            t['split']=dev[dev.doc==JULY].split.unique().item()
        else:
            t=dev.loc['R01-A0121', IDENT].copy()
            t['y']=1
            t['stage']='pre' if i==LAMDA else 'summer'
            t['school'],t['department'],t['program'],t['direction'],_,_=NEW[i]
            t['degree']='unknown'
            t['campus']=''
            t['evidence_level']='inherited' if i==LAB else 'list_self_report'
            t.name=i
        new.append(t)
    return pd.concat([dev.drop(list(drop)),pd.DataFrame(new)]).rename_axis('application_id')

def unpack(x):
    x=x.copy()
    # Separate the 1526 host labels. Model still pools over campuses.
    schools={
        122:('清华大学','统计与数据科学系'),124:('清华大学','人工智能学院'),
        125:('中国科学院大学','数学与系统科学学院'),126:('中国科学院大学','交叉科学学院'),
        130:('北京大学','数学科学学院'),131:('北京大学','深圳研究生院信工'),
        133:('北京大学','人工智能研究院'),135:('上海交通大学','计算机学院'),
        136:('清华大学','深圳国际研究生院'),137:('清华大学','人工智能学院'),
        139:('南京大学','人工智能学院'),140:('南京大学','智能科学与技术学院'),
        141:('复旦大学','计算机学院'),143:('浙江大学','人工智能学院'),
        144:('上海交通大学','计算机学院')}
    for k,(school,dep) in schools.items():
        i=f'R01-A{k:04}'
        if i in x.index:
            assert x.loc[i,'school'].startswith(school+dep)
            x.loc[i,['school','department']]=[school,dep]
    x.loc['R01-A0130','program']='大数据'
    for i in ['R01-A0131','R01-A0136']:
        if i in x.index:
            x.loc[i,'campus']='深圳'
    return x

IDENT = ['person_id','validation_group','family_ids','source_docs','doc','split']
COLUMNS = IDENT[:-1]+['stage','school','campus','department','program','direction','degree','y','evidence_level','split']
POS,NEG = 'V5:A038','V5:A044'
EXT = 'ZH-D0F494F9CA'
OTHER = 'ZH-0675D3439B'
ROUTES = NEXT/'B05/entry_routes/results/projects.csv'
CHECK = NEXT/'B01/projects/matrices/scope_299.csv'
Q1 = r'浙(?:江)?大(?:学)?(?:工(?:程师)?院|工程师学院).{0,12}(?:数据科学|数科)'
Q2 = r'中山(?:大学)?(?:AI|人工智能)'
LABEL = {'CS':'C', 'AI':'C','math':'M','stats':'M'}
FULL = ['archive','joint','normalized','assessment']
DROP = [EARLY,'V5:A142']

def scenarios():
    # Apply the full activity expansion, and bracket the uncertain admission pathway.
    add = JUL+list(NEW)
    mask = read(SUMMER)
    nonexam = [k for k in mask[mask.scope!='assessment'].key if k not in NEW]
    baseline = archive()
    joint = revised(add,DROP)
    minus = joint.drop(ZJU)
    exam = revised(JUL+[LAB],DROP+nonexam)
    single = revised([ZJU])
    isolated = single.copy()
    isolated.loc[ZJU,'school']='浙江大学人工智能学院'
    unknown = single.copy()
    unknown.loc[ZJU,'direction']='unknown'
    # Preserve the baseline as fitted, not a new GroupKFold on a different matrix.
    yield 'archive',baseline
    yield 'july',revised(JUL)
    yield 'stages',revised(JUL,DROP)
    yield 'intern_only',single
    yield 'intern_as_unit',isolated
    yield 'intern_no_track',unknown
    yield 'assessment',exam
    yield 'assessment_intern',revised(JUL+[LAB,ZJU],DROP+nonexam)
    yield 'without_intern',minus
    yield 'joint',joint
    yield 'omit_suspected',joint.drop('V5:A131')
    yield 'normalized_without',unpack(minus)
    yield 'normalized',unpack(joint)
    # Test the same F000 pair under a distinct data science track for these two matched cases.
    for name,source in [('separate_data',baseline),('separate_data_intern',single)]:
        changed=source.copy()
        ids=[POS,'V5:A094']
        assert changed.loc[ids,'direction'].eq('stats').all()
        changed.loc[ids,'direction']='data_science'
        yield name,changed

def save(out, name, rows):
    pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False,float_format='%.11g',lineterminator='\n')

def evidence(out,base):
    records=[]
    docs={}
    hits=[]
    with ARTICLES.open(encoding='utf8',newline='\n') as f:
        for line,a in enumerate(map(json.loads,f),1):
            docs[a['source_id']]=dict(a,line=line)
            if re.search(Q1,a['text']) and re.search(Q2,a['text'],re.I):
                hits.append(a['source_id'])
    assert len(docs)==2234 and set(hits)=={OTHER,EXT,'ZH-F000228C4B'}
    assert not base.source_docs.str.contains(EXT).any()
    routes=read(ROUTES)
    extra=routes[routes.source_id.eq(EXT)]
    families=read(CHECK)
    assert set(families[families.sid==EXT].family)=={EXT}
    assert EXT not in set(base.family_ids.map(json.loads).explode())
    def add(i,sid,q,reason,sha=None,pos=None):
        a=docs[sid]
        start=pos if pos is not None else a['text'].index(q)
        assert a['text'][start:start+len(q)]==q and (not sha or sha==a['sha'])
        records.append(dict(id=i,source=sid,role=reason,article_line=a['line'],source_year=a['year'],
                            start=start,end=start+len(q),quote=q,sha=a['sha']))
    for r in read(SUMMER).itertuples():
        add(r.key,r.source,r.table_anchor,r.scope,r.sha,r.start)
        add(r.key,r.source,r.evidence,r.reason,r.sha,r.evidence_start)
    for r in read(PRE).itertuples():
        add(r.key,r.source,r.evidence,r.route,r.sha,r.start)
    for r in read(PHASE).itertuples():
        add(r.application,r.source_id,r.quote,r.status,r.source_sha,r.start)
    for r in read(PANEL/'anchors.csv').itertuples():
        if r.application_id in [POS,NEG,EARLY,*JUL] and r.role=='review':
            add(r.application_id,r.source,r.quote,r.role,r.sha,r.start)
    add('|'.join(JUL),JULY,'进入七月，我尝试报名了人大的信院、高瓴、统研院的预推免项目，显然是全部没有进的','pre_in_july')
    add('V5:A138',JULY,'人大信院工程博给我发了入营通知','later_batch')
    add(EARLY,'ZH-2515DC369B','提前批分为mini营和夏令营','mini_early')
    add(ZJU,SOURCE,'浙大夏令营cs、ai均为暑期实习','internship')
    add(LAMDA,SOURCE,'两轮面完不久就收到了lamda考核通过的邮件','group_exam')
    add(LAMDA,SOURCE,'问招生办又说AI院和lamda没有关系','author_reports_separate_routes')
    add('V5:A090',OTHER,'第三站：中山人工智能一开始为进中山非常开心','both_entered')
    add('V5:A094',OTHER,'最终去向：浙江大学工程师学院数据科学项目，夏令营面试第五','interview_report')
    add('V5:A094',OTHER,'浙大工程师优营，面试前5','both_entered')
    add(EXT,EXT,'给浙软的招生老师打电话放弃浙软的入营，在浙工截止的最后一天报名成功','switch')
    add(EXT,EXT,'不久后收到了浙工数科项目的入营通知','entry_after_switch')
    add(EXT,EXT,'今年浙大工院数科专硕','degree')
    extra=extra[extra.project.isin(['浙大软件','浙大工院','中山 AI','中山计算机'])]
    assert extra.camp_entry.tolist()==['yes','yes','no','yes']
    for r in extra.itertuples():
        add(f'{EXT}@{r.start}',EXT,r.anchor,r.project,r.source_sha,r.start)
    review=pd.read_csv(HERE/'route_review.psv',sep='|',keep_default_na=False)
    assert review.key.is_unique
    ref=revised(JUL+list(NEW))
    for r in review.itertuples():
        assert any(a['source']==r.source and a['id']==r.key for a in records)
        if r.source!=EXT:
            assert ref.at[r.key,'doc']==r.source and ref.at[r.key,'y']==int(r.entry[0])
            if r.key not in DROP:
                assert ref.at[r.key,'stage']==r.stage
    july=review[review.batch=='July']
    assert set(july.key)==set(JUL) and july.entry.eq('0').all()
    assert july.application_degree.eq('专硕').sum()==2
    save(out,'evidence',records)
    return hits

def verify(archive,x):
    assert x.index.is_unique and set(x.stage)=={'summer','pre'}
    assert x[COLUMNS].notna().all().all() and set(x.y)=={0,1}
    for k in ['person_id','validation_group','family_ids','source_docs']:
        col = x[k].map(json.loads) if k in ('family_ids','source_docs') else x[k]
        assert x.assign(key=col).explode('key').groupby('key').split.nunique().max()==1
    assert x.person_id.nunique()==59 and x.validation_group.nunique()==58
    assert x.groupby('validation_group').split.first().equals(archive.groupby('validation_group').split.first())
    if len(x)==689:
        assert set(archive.index)-set(x.index)==set(DROP)
        assert set(x.index)-set(archive.index)==set(JUL+list(NEW))
        for frame in [read(SUMMER),read(PRE)]:
            assert set(x[x.doc.eq(SOURCE)&x.stage.eq('summer' if len(frame)==15 else 'pre')].index)==set(frame.key)
            for r in frame.itertuples():
                assert x.loc[r.key,'y']==r.entry
        for r in read(SCOPE).itertuples():
            if r.phase=='early':
                assert r.key not in x.index and r.canonical not in x.index
            else:
                assert (x.loc[r.canonical,'stage'],x.loc[r.canonical,'y'])==(r.phase,r.entry)

def grade_map():
    grade={r.application_id:(r.grade,r.area) for r in read(OLD).itertuples() if r.disposition=='panel'}
    assert len(grade)==213
    for i,v in NEW.items():
        if i!=LAMDA: grade[i]=v[-2:]
    return grade

def targets(x,grade):
    # Keep membership of reviewed stages fixed. C766 is not one of the 12 reviewed sources.
    # A sensitivity changing model inputs must not silently change the old comparison sample.
    coarse=x.direction.map({**LABEL,'data_science':'M'}).fillna('').to_dict()
    yield 'legacy_all',coarse
    # Prevent comparisons with later rounds when all three July RUC entries failed.
    yield 'separate_july',{i:v for i,v in coarse.items() if i not in JUL}
    yield 'legacy',{k:v for k,v in coarse.items() if k in grade}
    for name,g,include_data in [('named','PS',False),('explicit','P',False),('explicit_core','P',False),
                                ('include_data','PS',True),('plus_units','PSU',False),('units_data','PSU',True)]:
        codes={}
        for i,(e,a) in grade.items():
            if i not in x.index or e not in g or (name=='explicit_core' and i=='R01-A0083'):
                continue
            codes[i]='M' if include_data and a=='D' else a if a in ('C','M') else ''
        yield name,codes

def margin(v):
    return .5 if abs(v)<TOL else float(v>0)

def pair_rows(x,scores,grade,anchors):
    meta=x.to_dict('index')
    values=scores.to_dict('index')
    views={}
    pair_details={}
    for view,sides in targets(x,grade):
        events=rates.dual({k:dict(source=meta[k]['doc'],group=meta[k]['validation_group'],stage=meta[k]['stage'],
                                  person=meta[k]['person_id'],y=meta[k]['y'],side=v) for k,v in sides.items()})
        seasons,pairs=[],[]
        desc=rates.summarize(view,events,'C',seasons,pairs)
        chosen={}
        for r in pairs:
            i,j=r['L_id'],r['R_id']
            assert all(meta[i][k]==meta[j][k] for k in ['stage','person_id','split','validation_group'])
            if not r['dy']:
                continue
            a,b=(i,j) if r['dy']==1 else (j,i)
            if (a,b) not in pair_details:
                row=dict(source=meta[a]['doc'],person=r['person'],stage=r['stage'],group=r['group'],
                         split=meta[a]['split'],positive=a,negative=b,
                         support='/'.join(''.join(grade.get(k,('-','-'))) for k in (a,b)),
                         evidence='/'.join(meta[k]['evidence_level'] for k in (a,b)),
                         archived_degrees='/'.join(meta[k]['degree'] or '?' for k in (a,b)))
                for model in MODELS:
                    d=values[a][model]-values[b][model]
                    row[model+'_gap']=d
                    row[model]=margin(d)
                if anchors:
                    graph,keys=anchors[row['split']]
                    for level,g in graph.items():
                        u,v=keys[level][a],keys[level][b]
                        row[level]=g.relation(u,v)
                        if level=='track':
                            row['direct_for']=len(g.edges.get((u,v),()))
                            row['direct_against']=len(g.edges.get((v,u),()))
                pair_details[a,b]=row
            chosen[a,b]=pair_details[a,b]
        assert len(chosen)==desc['discordant']
        views[view]=desc,seasons,chosen
    return views,pair_details

def rank(rows,model):
    per=defaultdict(list)
    for r in rows:
        per[r['person'],r['stage']].append(r[model])
    people=defaultdict(list)
    for (person,stage),z in per.items():
        people[person].append(mean(z))
    return dict(n=len(rows),n_people=len(people),n_seasons=len(per),
                ties=sum(r[model]==.5 for r in rows),wins=sum(r[model]==1 for r in rows),
                pair=mean(r[model] for r in rows) if rows else '',
                person=mean(map(mean,people.values())) if rows else '')

def zju_result(name,dev,coef,scores):
    a,b=dev.loc[POS],dev.loc[NEG]
    assert (a.split,b.split)==('dev-0','dev-0')
    # Decompose on the additive scale; unobserved vocabularies contribute zero.
    def term(r):
        school=(r.school,r.stage)
        return coef.get(school,0.),coef.get(school+(r.direction,),0.)
    z0,z1=term(a)
    s0,s1=term(b)
    gap=scores.loc[POS]-scores.loc[NEG]
    assert abs(gap.conditional_track-((z0-s0)+(z1-s1)))<1e-10
    train=dev.loc[~dev.split.eq('dev-0') & dev.stage.eq('summer')]
    counts=[]
    for t in (a,b):
        same=train.loc[train.school.eq(t.school) & train.direction.eq(t.direction)]
        counts.append('|'.join(same.index))
    return dict(scenario=name,split=a.split,positive=POS,negative=NEG,train_pos_key=counts[0],
                train_neg_key=counts[1],zju_host=z0,sysu_host=s0,host_gap=z0-s0,
                zju_track=z1,sysu_track=s1,track_gap=z1-s1,**gap.to_dict())

def extension(name,x):
    # A retrospective query, kept out of both the fitting data and the original group folds.
    rows=[]
    for host,unit,direction,degree in [
        ('浙江大学','工程师学院数据科学','stats','professional_master'),
        ('中山大学','AI','AI','academic_master'),
        ('中山大学','计算机','CS','academic_master'),
        ('浙江大学','工程师学院数据科学','unknown','professional_master')]:
        rows.append(dict(school=host,department=unit,direction=direction,degree=degree,
                         validation_group=EXT,stage='summer'))
    t=pd.DataFrame(rows)
    s,d,_=fit_fold(x,t)
    results=[]
    for i,j,match in [(0,1,'data_as_stats_vs_AI'),(3,1,'data_unassigned_vs_AI'),
                      (2,1,'CS_vs_AI_same_school_degree')]:
        delta=s.loc[i]-s.loc[j]
        results.append(dict(scenario=name,source=EXT,contrast=match,
                            positive=t.loc[i,'department'],negative=t.loc[j,'department'],
                            degree_match=t.loc[i,'degree']==t.loc[j,'degree'],**delta.to_dict()))
    return results,d

def train_all(name,x,diag,focus):
    scores=[]
    anchors={}
    for key,test in x.groupby('split'):
        train=x[x.split!=key]
        s,d,c=fit_fold(train,test)
        diag.append(dict(scenario=name,split=key,n_train=len(train),n_test=len(test),**d))
        if key=='dev-0':
            focus.append(zju_result(name,x,c,s))
        if name in FULL:
            graphs={k:cond.Support(train,k) for k in cond.LEVELS}
            keys={k:cond.keys(test,k).to_dict() for k in cond.LEVELS}
            anchors[key]=(graphs,keys)
        scores.append(s)
    return pd.concat(scores).loc[x.index],anchors

def check_archive(s,views):
    ref=read(FOLD).set_index('application_id').loc[s.index,MODELS]
    err=(s-ref).abs().max().to_dict()
    assert max(err.values())<1e-8
    prev=read(PANEL/'comparisons.csv').set_index('view')
    oldpairs=read(BASE/'conditional/pairs.csv').set_index(['positive','negative'])
    for v,(desc,_,rows) in views.items():
        if v not in prev.index: continue
        for k in ['people','groups','events','stages','discordant','pairs','event_delta','person_delta']:
            assert abs(desc[k]-float(prev.at[v,k]))<1e-11
        for pair,r in rows.items():
            for k in MODELS+list(cond.LEVELS):
                assert oldpairs.at[pair,k]==r[k]
    return err

def main(out):
    out.mkdir(parents=True,exist_ok=False)
    base=archive()
    grade=grade_map()
    hits=evidence(out,base)
    versions,diagnostics,focus,extension_rows=[],[],[],[]
    season_rows,panels,breakdown,changes,details,summary=[],[],[],[],[],[]
    oldviews=None
    for name,x in scenarios():
        verify(base,x)
        print(name,len(x),flush=True)
        scores,anchors=train_all(name,x,diagnostics,focus)
        views,pairs=pair_rows(x,scores,grade,anchors)
        if name=='archive':
            oldviews=views
            oldscores=scores
            err=check_archive(scores,views)
        if name=='joint':
            p=views['legacy_all'][2]
            assert len(p)==121 and set(oldviews['legacy_all'][2])<=set(p)
            assert [k for k,v in oldviews['legacy_all'][2].items()
                    if v[MODELS[1]]!=p[k][MODELS[1]]]==[(POS,NEG)]
            assert len(views['named'][2])==11 and (POS,NEG) not in views['named'][2]
        if name=='intern_only':
            same=x.index.intersection(base.index[x.reindex(base.index).split.eq('dev-3')])
            np.testing.assert_allclose(oldscores.loc[same],scores.loc[same],atol=1e-12,rtol=0)
        if name in FULL:
            tab=x.join(scores).assign(scenario=name)
            tab['grade_area']=[''.join(grade.get(i,())) for i in tab.index]
            versions.append(tab.reset_index())
            for k,r in pairs.items():
                details.append(dict(scenario=name,views='|'.join(v for v,a in views.items() if k in a[2]),**r))
            extra,diag=extension(name,x)
            extension_rows.extend(extra)
            diagnostics.append(dict(scenario=name,split='external',n_train=len(x),n_test=4,**diag))
        for v,(desc,seasons,sel) in views.items():
            if name in FULL:
                panels.append(dict(scenario=name,**desc))
                season_rows.extend(dict(scenario=name,**r) for r in seasons)
            before=oldviews[v][2]
            for m in MODELS:
                keys=sorted(sel.keys()&before.keys())
                added=sorted(sel.keys()-before.keys())
                removed=sorted(before.keys()-sel.keys())
                summary.append(dict(scenario=name,view=v,model=m,**rank(list(sel.values()),m),
                                    retained=len(keys),added=len(added),removed=len(removed),
                                    retained_old_pair=rank([before[k] for k in keys],m)['pair'],
                                    retained_new_pair=rank([sel[k] for k in keys],m)['pair'],
                                    retained_old_person=rank([before[k] for k in keys],m)['person'],
                                    retained_new_person=rank([sel[k] for k in keys],m)['person'],
                                    changed=sum(before[k][m]!=sel[k][m] for k in keys)))
                if name in FULL:
                    for key in keys+added+removed:
                        a,b=before.get(key,{}),sel.get(key,{})
                        if a.get(m)!=b.get(m):
                            changes.append(dict(scenario=name,view=v,model=m,source=(a or b)['source'],
                                                positive=key[0],negative=key[1],
                                                kind='reordered' if a and b else 'joined' if b else 'left',
                                                old=a.get(m,''),new=b.get(m,''),
                                                old_gap=a.get(m+'_gap',''),new_gap=b.get(m+'_gap','')))
                    for attr in ['source','support','evidence','school','track','department','detail']:
                        for value in sorted({r[attr] for r in sel.values()}):
                            t=[r for r in sel.values() if r[attr]==value]
                            breakdown.append(dict(scenario=name,view=v,model=m,attribute=attr,
                                                  value=value,**rank(t,m)))
        if name in ('archive','intern_only'):
            # The only source covering both focal keys is deleted as a whole from training.
            test=x[x.split=='dev-0']
            train=x[(x.split!='dev-0') & x.validation_group.ne(x.at['V5:A090','validation_group'])]
            s,d,c=fit_fold(train,test)
            case=name+'_omit0675'
            diagnostics.append(dict(scenario=case,split='dev-0',n_train=len(train),n_test=len(test),**d))
            focus.append(zju_result(case,x.drop(x.index[x.validation_group.eq(x.at['V5:A090','validation_group'])]),c,s))
    save(out,'matrix',pd.concat(versions))
    for file,rows in [('seasons',season_rows),('rates',panels),('pairs',details),('pair_change',changes),
                      ('rank',summary),('strata',breakdown),('focus',focus),('fits',diagnostics),
                      ('external',extension_rows)]:
        save(out,file,rows)
    inputs=[Path(__file__).resolve(),HERE/'route_review.psv',BASE/'ledger.csv',FOLD,BASE/'conditional/pairs.csv',ARTICLES,OLD,
            PANEL/'anchors.csv',PANEL/'comparisons.csv',SUMMER,PRE,PHASE,SCOPE,ROUTES,CHECK,
            SRC/'model.py',SRC/'data.py',PRIOR/'measure.py',PRIOR/'fit.py',ADAPTER/'review_exact.py',
            NEXT/'B01/projects/measure.py']
    manifest=dict(base='a21ce8cab4d90bfb5cd08d02138442211f8b2b58',tie_tolerance=TOL,
                  old_max_error=err,queries=[Q1,Q2],body_joint_hits=hits,
                  versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                                sklearn=sklearn.__version__,pandas=pd.__version__),
                  sha256={str(f.relative_to(ROOT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in inputs})
    (out/'inputs.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    with threadpool_limits(limits=1), warnings.catch_warnings():
        warnings.simplefilter('error',ConvergenceWarning)
        main(parser.parse_args().output)
