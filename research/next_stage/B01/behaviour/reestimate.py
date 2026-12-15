"""B00-aware B01 grouped ridge re-estimation and denominator feedback.
Run in the same Python environment as research_actions/model.py.
"""
import csv
import inspect
import json
import math
import sys
import warnings
from hashlib import sha256
from importlib.metadata import version
from itertools import product
from pathlib import Path
from statistics import mean

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
A = ROOT/'research/B/20261214_restarted/research_actions'
B00 = HERE.parents[1]/'B00/derived_vnext'
sys.path.insert(0, str(A))
import model  # frozen sklearn implementation and column definitions, read-only SQLite

output = Path(sys.argv[1])
output.mkdir(parents=True,exist_ok=False)
files=[B00/'interaction/units.csv',B00/'structure_transfer/events.csv',HERE/'reestimate.py',
       A/'v2/sklearn_verify.json', A/'v2/profiles.csv', A/'fitted/matrix.csv',
       A/'fitted/predictions.csv', A/'model.py', A/'discover.py', HERE/'matrices/base/cells.csv',
       ROOT/'data/sources/articles.jsonl', ROOT/'data/sources/comments.jsonl',
       ROOT/'research/B/20261213_quant_study/continuation/interaction_next/results/units.csv']
signature=json.loads((A/'v2/sklearn_verify.json').read_text())
for cls in [model.LogisticRegression, model.GroupKFold]:
    assert model.sha(Path(inspect.getsourcefile(cls)))==signature['sha256'][cls.__name__]
assert all(version(pkg)==v for pkg,v in signature['dependencies'].items())
warnings.filterwarnings('error',category=ConvergenceWarning)


def save(name, data):
    pd.DataFrame(data).to_csv(output/(name+'.csv'),index=False,lineterminator='\n',float_format='%.12g')


# All previously reported rows, including zero-variation applications. No stress rows.
old=model.prepare()
names=['sid','phase']
u=pd.read_csv(B00/'interaction/units.csv',keep_default_na=False,dtype=str)
u=u[u.panel.isin(set(old.panel))].set_index(names).loc[old.set_index(names).index].reset_index()
assert len(u)==len(old)==142
for col in ['sid','phase','panel','tag','group','person','top5','cet500','rank','cet']:
    assert old[col].astype(str).equals(u[col]),col
x=old.copy()
for col in ['k','n','ordinal','rank_time','top3','either']:
    x[col]=u[col].astype(int) if col in ['k','n'] else u[col]
assert len(x[x.n!=old.n])==1 and x[x.n!=old.n].sid.item()=='ZH-B8404EDAE7'
assert (old.n.sum(),x.n.sum())==(897,895)
x['rate']=x.k/x.n
x['log_n']=np.log(x.n)
# A reported implementation / analysis signal. Absence is lack of this evidence.
tech={'replicate','build','experiment','simulate','code','analyze','develop','tune','contestcode'}
for data in [x,old]:
    data['implementation']=[int(bool(tech.intersection(v.split('+')))) for v in data.actions]
    data['writing_only']=data.operation_report-data.implementation
    assert set(data.writing_only)<={0,1}
    data['sample']=np.where(data.panel=='development','dev','other')
save('matrix_vnext',x)
deltas=[]
for i,r in x.iterrows():
    for k in ('k','n','top3','either'):
        if old.loc[i,k]!=r[k]:
            deltas.append(dict(sid=r.sid,phase=r.phase,field=k,before=old.loc[i,k],after=r[k]))
save('changed',deltas)

# Old and revised thresholds. Absolute rank is never interpreted as rank percent.
sign={'11':1,'10':-1,'01':-1,'00':1}
layers=[]
cells=[]
def contrast(t, label, crit, panel, phase, tag):
    g=t[(t.phase==phase)&(t.tag==tag)&(t['sample']==panel)&(t[crit]!='')&(t.cet500!='')].copy()
    assert not g.person.duplicated().any()
    r=dict(scenario=label,criterion=crit,panel=panel,phase=phase,tag=tag,people=g.person.nunique(),
           groups=g.group.nunique(),events=g.n.sum(),empty='')
    parts=[]
    for key in sign:
        q=g[g[crit]+g.cet500==key]
        parts.append(dict(scenario=label,criterion=crit,panel=panel,phase=phase,tag=tag,
                          cell=key,people=q.person.nunique(),groups=q.group.nunique(),
                          sources='|'.join(q.sid),events=q.n.sum(),k=q.k.sum(),
                          person=q.rate.mean(),event=q.k.sum()/q.n.sum() if len(q) else None))
    cells.extend(parts)
    r['empty']='|'.join(p['cell'] for p in parts if not p['people'])
    for axis in ['person','event']:
        point=sum(sign[p['cell']]*p[axis] for p in parts if p['people'])
        for endpoint, fn in [('lo',min),('hi',max)]:
            r[axis+'_'+endpoint]=point+sum(fn(0,sign[p['cell']]) for p in parts if not p['people'])
    layers.append(r)

for (label,df),crit,sample,phase,tag in product([('frozen',old),('B00',x)],['top5','either'],
                                               ['dev','other'],['summer','pre'],['nine','two','other']):
    contrast(df,label,crit,sample,phase,tag)
# Anonymous rejections are a joint constraint. Do not append pseudo-applications to x.
focal='ZH-2B67AA1787'
second='ZH-5326252E3F'
third='ZH-E815385590'
events=pd.read_csv(B00/'structure_transfer/events.csv',keep_default_na=False)
target=events[events.sid.isin([focal,second,third])&events.layer.isin(['admission','v2'])]
for (sid,phase),g in target.groupby(names):
    compared=x[(x.sid==sid)&(x.phase==phase)].iloc[0]
    assert (g.y!='').sum()==compared.n and (g.y=='1').sum()==compared.k
save('trace',target)
anchors={
    focal:['夏令营申请排名：9%','426，报班','大概报了30个左右，未入营太多就不记录了',
           '大三下学期考试周期间八连拒','夏令营入营情况：声学所(放弃)','预推免个人信息：        排名：5%'],
    second:['专业排名：1/46','六级488','初审未通过： 1.中国人民大学统计学院应用统计专硕',
            '未通过原因：英语六级不到500','统计与大数据研究院应用统计专硕未通过原因：本科院校不是target school',
            '初审通过但未参加','参营且通过','预推免的话，当时躺尸太久水平下滑严重，就没报了'],
    third:['第一次投稿会议最后差了一点没有中，之后继续修改转投期刊','四月初投完了论文',
           'AI Lab、创智❌ 未入','USTC 计算机候补 导师成功双选',
           '每天做项目、改东西、讨论，然后继续改','真正需要纠结的已经只剩三个选择']
}
evidence=[]
for sid, quotes in anchors.items():
    d=model.docs[sid]
    for q in quotes:
        pos=d['text'].index(q)
        assert d['text'].count(q)==1
        evidence.append(dict(sid=sid,sha=d['sha'],start=pos,end=pos+len(q),quote=q))
save('evidence',evidence)
for name,success,n in [('visible_plus_eight_failures',10,18),('if_30_all_extra_fail',10,30),
                       ('if_30_only_eight_fail',22,30)]:
    t=x.copy()
    i=(t.sid==focal)&(t.phase=='summer')
    assert t.loc[i,'n'].item()==t.loc[i,'k'].item()==10
    t.loc[i,['k','n','rate']]=[success,n,success/n]
    contrast(t,name,'top5','dev','summer','nine')
save('cells',cells)
save('strata',layers)

# Same group split and likelihood as model.py. Compare refitting common coefficients,
# then activating only the new columns at the new fitted weights. Gains are old - new.
base=model.baseline+model.signal+model.participation
forms={'profile':[], 'actions':['operation_report','role_report'],
       'specific':['implementation','role_report'],
       'split':['implementation','role_report','writing_only']}
saved=pd.read_csv(A/'fitted/predictions.csv')
saved=saved[(saved.C==1)&(saved.ctrl=='usual')].set_index(['sid','phase','name'])
parameters=[]
outputs=[]
def fit_and_score(data, scenario):
    dev=data[data.panel.eq('development')]
    ext=data[~data.panel.eq('development')]
    folds=[(f'fold_{k}',dev.iloc[a],dev.iloc[b]) for k,(a,b) in enumerate(
           model.GroupKFold(n_splits=5).split(dev,groups=dev.group))]+[('transfer',dev,ext)]
    for fold,t,v in folds:
        assert not set(t.group)&set(v.group)
        weights=np.r_[t.rate*t.w,(1-t.rate)*t.w]
        y=np.repeat([1,0],len(t))
        for name, extras in forms.items():
            if scenario=='frozen' and name not in ('profile','actions'):
                continue
            columns=base+extras
            X=t[columns].to_numpy(dtype=float)
            z=v[columns].to_numpy(dtype=float)
            fit=model.LogisticRegression(C=1,max_iter=2000,tol=1e-9).fit(np.tile(X,(2,1)),y,sample_weight=weights)
            err=(fit.predict_proba(X)[:,1]-t.rate)*t.w
            grad=max(abs(err.sum()),np.max(abs(X.T@err+fit.coef_[0])))
            assert grad < 1e-4
            parameters.append(dict(scenario=scenario,fold=fold,name=name,grad=grad,
                                   intercept=fit.intercept_[0],**dict(zip(columns,fit.coef_[0]))))
            def losses(eta):
                return np.logaddexp(0,eta)-v.rate.to_numpy()*eta
            eta=fit.decision_function(z)
            after=losses(eta)
            if name=='profile':
                before=after
                continue
            delta=z[:,len(base):]@fit.coef_[0,len(base):]
            mid=losses(eta-delta)
            for k,r in enumerate(v.itertuples()):
                oldrow=saved.loc[(r.sid,r.phase,'actions')]
                assert oldrow.fold==fold
                if scenario=='frozen':
                    assert abs(oldrow.loss-after[k])<1e-8
                    assert abs(saved.loc[(r.sid,r.phase,'profile')].loss-before[k])<1e-8
                outputs.append(dict(scenario=scenario,name=name,fold=fold,sid=r.sid,phase=r.phase,person=r.person,
                                    group=r.group,panel=r.panel if r.panel in ['lists','development'] else 'remaining',
                                    k=r.k,n=r.n,increment=delta[k],before=before[k],mid=mid[k],after=after[k],
                                    refit=before[k]-mid[k],terms=mid[k]-after[k],total=before[k]-after[k]))
with threadpool_limits(limits=1):
    fit_and_score(old,'frozen')
    fit_and_score(x,'B00')
save('parameters',parameters)
save('per_phase',outputs)
scores=[]
for (scenario,name,panel),part in pd.DataFrame(outputs).groupby(['scenario','name','panel']):
    drops=[None]+(list(part.group.unique()) if panel=='lists' else [])
    for drop in drops:
        sub=part if drop is None else part[part.group!=drop]
        cols=['before','mid','after','refit','terms','total']
        people=sub.groupby('person')[cols].mean()
        for weighting,avg in [('person',people.mean()), ('event',sub[cols].multiply(sub.n,axis=0).sum()/sub.n.sum())]:
            scores.append(dict(scenario=scenario,panel=panel,name=name,weight=weighting,drop=drop or '',
                               people=len(people),groups=sub.group.nunique(),events=sub.n.sum(),
                               with_term=(people.terms!=0).sum(),**avg.to_dict()))
save('attribution',scores)
(output/'inputs.json').write_text(json.dumps({str(f.relative_to(ROOT)):sha256(f.read_bytes()).hexdigest()
                                             for f in files},sort_keys=True,indent=2)+'\n')
