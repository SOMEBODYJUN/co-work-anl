"""Real stage-level report structure and outcome sensitivity; grouped training only.
Every zero in factor indicators means absence of the coded report, not absence of ability.
"""
import argparse, hashlib, json, platform
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.linalg import subspace_angles
from sklearn.decomposition import FactorAnalysis
from sklearn.linear_model import Ridge, LogisticRegression
from importlib.metadata import version
from threadpoolctl import threadpool_limits

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
M=ROOT/'research/next_stage/B00/scope_retraining/results/model_inputs.csv'
P=ROOT/'research/next_stage/B00/scope_retraining/results/phase_scores.csv'
F=ROOT/'research/next_stage/B00/portfolio_consumption/results/locked_folds.csv'
DOC=ROOT/'data/sources/articles.jsonl'
BASE=['pre','log_n','has_top5','has_cet500','top5_yes','cet500_yes','nine','two','other','unknown']
MASK=['has_paper','has_award','has_activity']
SIGNALS=['manuscript','accepted','prize','activity','operation_report','role_report']
PROFILE=MASK+SIGNALS[:4]
FACTCTRL=MASK+['log_chars','pre','nine','two','other','unknown']
MATH='ZH-1339832528'; ANON='ZH-1CCE99D8F4'
KEY=['sid','phase','person','group','panel']
SCENARIOS=['archive','math_schools','math_programs','anon_subset','both_schools','both_programs']

def save(d,path):
    pd.DataFrame(d).to_csv(path,index=False,float_format='%.12g',lineterminator='\n')

def observations(out):
    docs={x['source_id']:x for x in map(json.loads,DOC.open())}
    records=[]
    for r in pd.read_csv(HERE/'evidence.psv',sep='|').to_dict('records'):
        s=docs[r['sid']]; t=s['text']; q=r['quote']; assert t.count(q)==1, r
        pos=t.index(q)
        records.append({**r,'start':pos,'end':pos+len(q),'source_sha':s['sha'],'text_sha256':hashlib.sha256(t.encode()).hexdigest()})
    save(records,out/'evidence.csv')
    schools=next(r['quote'] for r in records if r['kind']=='summer_list').split('：')[1].rstrip('。').split('、')
    assert len(schools)==19
    save([dict(sid=MATH,phase='summer',name=s,initial_screen=0,unit='school',source='summer_list + summer_result',program_count_sensitivity=2 if s.startswith('华师') else 1) for s in schools],out/'math_named_schools.csv')

def change(d,scenario):
    x=d.copy()
    if scenario in ['math_schools','math_programs','both_schools','both_programs']:
        t=x[(x.sid==MATH)&(x.phase=='pre')]
        assert len(t)==1 and not ((x.sid==MATH)&(x.phase=='summer')).any()
        # 19 school scope, 20 program-type scope only if Huashi genuinely two applications.
        n=20 if scenario.endswith('programs') else 19
        s=t.copy(); s.loc[:,['phase','rank','when','rank_time']]=['summer','7/67','s','stage']
        s.loc[:,['pre','top5','top3','either','top5_yes','ordinal','k','n','rate','log_n']]=[0,0,0,0,0,7,0,n,0,np.log(n)]
        s.loc[:,'note']='新季直接清单与时点；沿原保守整轮背景，不新增个人操作或稿件状态。'
        x=pd.concat([x,s],ignore_index=True)
        # Existing count range is school-level: historical 8/8 is not complete.
        # Treat entire new season and corrected pre school count together; exact stated screen 9/17,
        # plus separate Shandong actual interview yields 10/17 entry in same school scope.
        m=(x.sid==MATH)&(x.phase=='pre'); x.loc[m,['k','n','rate','log_n']]=[10,17,10/17,np.log(17)]
    if scenario in ['anon_subset','both_schools','both_programs']:
        m=(x.sid==ANON)&(x.phase=='summer'); assert m.sum()==1 and (x.loc[m,['k','n']].values==[4,4]).all()
        x.loc[m,['k','n','rate','log_n']]=[4,13,4/13,np.log(13)]
    x['w']=1/x.groupby('person').person.transform('size')
    x['case']=scenario
    assert not x.duplicated(['person','phase']).any()
    assert (x.k<=x.n).all() and np.isfinite(x[BASE+MASK+SIGNALS]).all().all()
    return x

def loss(eta,rate): return np.logaddexp(0,eta)-rate*eta

def ridge_logistic(t,v,cols):
    a=t[cols].to_numpy(float); b=v[cols].to_numpy(float)
    y=np.repeat([1,0],len(t)); weights=np.r_[t.rate*t.w,(1-t.rate)*t.w]
    fit=LogisticRegression(C=1,max_iter=2000,tol=1e-9).fit(np.tile(a,(2,1)),y,sample_weight=weights)
    eta=fit.decision_function(b)
    return fit,eta

def factor_features(t,v,dim):
    # Residualize report indicators against reporting masks, length and stage/tier.
    # Training weights used for regression and residual scales; FA on observed phase rows;
    # group folds protect the holdout. Report-only factors are exploratory, not skills.
    rt=Ridge(alpha=1.).fit(t[FACTCTRL],t[SIGNALS],sample_weight=t.w)
    a=t[SIGNALS].to_numpy(float)-rt.predict(t[FACTCTRL]); b=v[SIGNALS].to_numpy(float)-rt.predict(v[FACTCTRL])
    mean=np.average(a,axis=0,weights=t.w); scale=np.sqrt(np.average((a-mean)**2,axis=0,weights=t.w))
    scale=np.where(scale>1e-12,scale,1.)
    a=(a-mean)/scale; b=(b-mean)/scale
    f=FactorAnalysis(n_components=dim,random_state=0,max_iter=1500,tol=1e-4).fit(a)
    # Sign orientation deterministic; 2D axes arbitrary rotations; compare subspaces.
    c=f.components_.copy(); sign=np.where(c[np.arange(dim),np.abs(c).argmax(axis=1)]<0,-1,1)
    ea=f.transform(a)*sign; eb=f.transform(b)*sign; c*=sign[:,None]
    return ea,eb,c,f.noise_variance_,rt.coef_,rt.intercept_,mean,scale,f.n_iter_

def run(out):
    out.mkdir(parents=True,exist_ok=False)
    observations(out)
    u=pd.read_csv(M).query('case=="repaired_archive"').copy(); assert len(u)==144 and u.person.nunique()==98
    lock=pd.read_csv(F).set_index('group').fold
    assert u[u.panel.eq('development')].group.nunique()==58
    preds=[]; inputs=[]; params=[]; loads=[]; exposures=[]; angles=[]; transforms=[]; support=[]
    for scenario in SCENARIOS:
        x=change(u,scenario); inputs.append(x)
        d=x[x.panel.eq('development')]; e=x[~x.panel.eq('development')]
        folds=[(i,d[d.group.map(lock)!=i],d[d.group.map(lock)==i]) for i in sorted(lock.unique())]+[('transfer',d,e)]
        store={}
        for fold,t0,v0 in folds:
            assert not set(t0.group)&set(v0.group)
            t=t0.copy(); v=v0.copy()
            for dim in [1,2]:
                ea,eb,c,noise,rc,ri,mu,sd,it=factor_features(t,v,dim); store[(fold,dim)]=c
                names=[f'F{dim}_{j+1}' for j in range(dim)]
                t[names]=ea; v[names]=eb
                for j in range(dim):
                    for k,s in enumerate(SIGNALS): loads.append(dict(case=scenario,fold=fold,dimension=dim,axis=j+1,indicator=s,loading=c[j,k],noise=noise[k],iterations=it))
                for k,s in enumerate(SIGNALS):
                    transforms.append(dict(case=scenario,fold=fold,dimension=dim,indicator=s,intercept=ri[k],residual_mean=mu[k],residual_scale=sd[k],**dict(zip(FACTCTRL,rc[k]))))
                exposures.append(v[KEY+names].assign(case=scenario,fold=fold,dimension=dim))
            for ctrl in ['usual','no_size','length']:
                base=[z for z in BASE if not(ctrl=='no_size' and z=='log_n')]+(['log_chars'] if ctrl=='length' else [])
                forms={'base':base,'report_mask':base+MASK,'profile':base+PROFILE,
                       'operation':base+PROFILE+['operation_report'],'role':base+PROFILE+['role_report'],
                       'actions':base+PROFILE+SIGNALS[4:],
                       'factor_1':base+MASK+['F1_1'],'factor_2':base+MASK+['F2_1','F2_2'],
                       'profile_factor_1':base+PROFILE+['F1_1'],'profile_factor_2':base+PROFILE+['F2_1','F2_2'],
                       'rank_cet_interaction':base+PROFILE+['rank_cet_combo']}
                t['rank_cet_combo']=t.top5_yes*t.cet500_yes; v['rank_cet_combo']=v.top5_yes*v.cet500_yes
                for name,cols in forms.items():
                    fit,eta=ridge_logistic(t,v,cols)
                    preds.append(v[KEY+['k','n','w']].assign(case=scenario,fold=fold,ctrl=ctrl,name=name,p=1/(1+np.exp(-eta)),loss=loss(eta,v.rate)))
                    params.append(dict(case=scenario,fold=fold,ctrl=ctrl,name=name,intercept=fit.intercept_[0],**dict(zip(cols,fit.coef_[0]))))
        for dim in [1,2]:
            for a in sorted(lock.unique()):
                for b in sorted(lock.unique()):
                    if a<b: angles.append(dict(case=scenario,dimension=dim,fold_a=a,fold_b=b,max_angle_deg=float(np.degrees(subspace_angles(store[(a,dim)].T,store[(b,dim)].T)).max())))
        for panel,z in x.groupby('panel'):
            for r in [0,1]:
                for c in [0,1]:
                    q=z[(z.has_top5==1)&(z.has_cet500==1)&(z.top5_yes==r)&(z.cet500_yes==c)]
                    support.append(dict(case=scenario,panel=panel,rank_top5=r,cet500=c,groups=q.group.nunique(),people=q.person.nunique(),rows=len(q),n=q.n.sum(),k=q.k.sum(),person_mean=q.groupby('person').rate.mean().mean()))
    pr=pd.concat(preds,ignore_index=True); ds=pd.concat(inputs,ignore_index=True)
    # Verify our same-model baseline on frozen corrected inputs using archived coefficients/predictions.
    ar=pd.read_csv(P).query('case=="repaired_archive" and ctrl in ["usual","no_size"]')
    for model in ['profile','actions']:
        chk=pr.query('case=="archive" and name==@model and ctrl in ["usual","no_size"]').merge(ar,on=['sid','phase','person','group','fold','panel','ctrl','k','n'],validate='1:1')
        assert len(chk)==len(ar),len(chk)
        np.testing.assert_allclose(chk.p,chk['p_'+model],rtol=0,atol=2e-7)
    # Panel loss: retain actual subpanels as well as grouped `remaining`.
    base=pr[pr.name.eq('profile')][KEY+['case','ctrl','loss']].rename(columns={'loss':'profile_loss'})
    pr=pr.merge(base,on=KEY+['case','ctrl'],validate='m:1'); pr['gain']=pr.profile_loss-pr.loss
    pr['panel2']=pr.panel.where(pr.panel.isin(['development','lists']),'remaining')
    metrics=[]; person=[]
    for (scenario,ctrl,name,panel),z in pr.groupby(['case','ctrl','name','panel2']):
        g=z.groupby('person')[['loss','gain']].mean()
        person.append(g.reset_index().assign(case=scenario,ctrl=ctrl,name=name,panel=panel))
        metrics.append(dict(case=scenario,ctrl=ctrl,name=name,panel=panel,people=len(g),groups=z.group.nunique(),rows=len(z),events=z.n.sum(),loss_person=g.loss.mean(),gain_person=g.gain.mean(),gain_event=np.average(z.gain,weights=z.n),better=(g.gain>1e-10).sum(),worse=(g.gain<-1e-10).sum(),drop_one_min=((g.gain.sum()-g.gain)/(len(g)-1)).min(),drop_one_max=((g.gain.sum()-g.gain)/(len(g)-1)).max()))
    for name,frame in [('matrix',ds),('predictions',pr),('person_scores',pd.concat(person)),('scores',metrics),('loadings',loads),('exposures',pd.concat(exposures)),('angles',angles),('coefficients',params),('residual_transforms',transforms),('rank_cet_support',support)]: save(frame,out/f'{name}.csv')
    # Fixed old same-model coefficient vs refit on added seasons/known scope; all affected and other sources.
    cf=pd.DataFrame(params); old=cf[(cf.case=='archive')&cf.name.isin(['profile','actions'])]
    attribution=[]
    for r in pr[pr.name.isin(['profile','actions'])].itertuples():
        src=ds[(ds.case==r.case)&(ds.sid==r.sid)&(ds.phase==r.phase)].iloc[0]
        co=old[(old.fold==r.fold)&(old.ctrl==r.ctrl)&(old.name==r.name)].iloc[0]
        cols=[z for z in BASE if not(r.ctrl=='no_size' and z=='log_n')]+(['log_chars'] if r.ctrl=='length' else [])+PROFILE+(SIGNALS[4:] if r.name=='actions' else [])
        eta=co.intercept+float(np.dot(co[cols].astype(float),src[cols].astype(float)))
        attribution.append(dict(case=r.case,sid=r.sid,phase=r.phase,person=r.person,group=r.group,panel=r.panel,fold=r.fold,ctrl=r.ctrl,name=r.name,k=r.k,n=r.n,fixed_loss=loss(eta,r.k/r.n),refit_loss=r.loss))
    a=pd.DataFrame(attribution); wide=a.pivot(index=['case','sid','phase','person','group','panel','fold','ctrl','k','n'],columns='name',values=['fixed_loss','refit_loss']).reset_index(); wide.columns=['_'.join(z).rstrip('_') if isinstance(z,tuple) else z for z in wide.columns]; wide['fixed_gain']=wide.fixed_loss_profile-wide.fixed_loss_actions; wide['refit_gain']=wide.refit_loss_profile-wide.refit_loss_actions; wide['training_change']=wide.refit_gain-wide.fixed_gain
    save(wide,out/'scope_attribution.csv')
    (out/'input_manifest.json').write_text(json.dumps({'files':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [M,P,F,DOC,HERE/'evidence.psv',HERE/'PRIOR.md',Path(__file__)]},'python':platform.python_version(),'packages':{n:version(n) for n in ['numpy','pandas','scipy','scikit-learn','threadpoolctl']},'input_rows':len(u),'scenarios':SCENARIOS},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('out',type=Path)
    with threadpool_limits(limits=1): run(p.parse_args().out)
