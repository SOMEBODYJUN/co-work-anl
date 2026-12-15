"""Independent calculations for the supplied snapshot. Run with python -B audit.py /absolute/path/to/repository."""
import sys, csv, json, hashlib, sqlite3, math
from pathlib import Path
from collections import Counter
import numpy as np
import pandas as pd
import scipy.optimize as so
from scipy.special import expit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits
ROOT=Path(sys.argv[1]).resolve()
B=ROOT/'research/B/20261213_quant_study'
D=Path(__file__).resolve().parent
def read(path): return pd.read_csv(B/path,low_memory=False)
def dump(obj,fn):
    (D/f'{fn}.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.item() if hasattr(x,'item') else str(x))+'\n')
def records(d): return json.loads(d.to_json(orient='records',force_ascii=False,double_precision=14))
def ll(y,p): return -(y*np.log(p)+(1-y)*np.log1p(-p))
dupe={f'ZH-F000228C4B:AP{i:03}':f'V5:A{a:03}' for i,a in [(1,29),(2,30),(3,31),(4,32),(6,34)]}
dupe.update({'XH-7A96BDD136:AP001':'V8:E0036','XH-A65F0F8AB9:AP002':'B:A029','ZH-B8404EDAE7:AP009':'M02-A-v0.1:07-0011','ZH-B8404EDAE7:AP011':'M02-A-v0.1:07-0013'})
def entry():
    w=pd.read_csv(ROOT/'data/current/application_analysis_wide.csv',low_memory=False).query('include==1')
    m=read('entry/initial/matrix.csv')
    saved=read('entry/initial/predictions.csv')
    assert (saved.groupby('application_id').size()==6).all()
    pred=saved.pivot(index='application_id', columns='model',values='p')
    assert m.application_id.is_unique
    assert saved.groupby('validation_group').fold.nunique().max()==1
    m=m.merge(w[['application_id','submission_evidence_level','include_current_supported_inference','include_observed_only','activity_entry_value']],on='application_id',validate='1:1',how='left')
    assert np.array_equal(m.y,m.activity_entry_value)
    sel=m.query('include_current_supported_inference==1')
    m=m.set_index('application_id')
    m['fold']=saved.groupby('application_id').fold.first()
    m['school_direction']=m.school+'|'+m.direction
    m['direction_stage']=m.direction+'|'+m.stage
    out={'overall':[len(m),m.y.sum(),m.person_id.nunique(),m.validation_group.nunique()]}
    out['by_evidence']=records(m.groupby(['evidence_level','submission_evidence_level','include_current_supported_inference','include_observed_only']).y.agg(['count','sum']).reset_index())
    old=m[m.frozen_302_member==1]
    out['not_flagged_by_302_membership']=records(m[m.frozen_302_member==0].groupby(m.validation_group.isin(old.validation_group).rename('same_validation_group_as_flagged')).y.agg(['count','sum']).reset_index())
    out['current_140']=dict(rows=len(sel),n_pos=sel.y.sum(),all_direct=len(sel[sel.include_observed_only.eq(1)]),direct_pos=sel[sel.include_observed_only.eq(1)].y.sum(),inferred_some=len(sel[sel.include_observed_only.eq(0)]),inferred_some_pos=sel[sel.include_observed_only.eq(0)].y.sum())
    ledger=read('joint_followup/structure/transfer/results/ledger.csv').dropna(subset=['repeated_as'])
    assert len(ledger)==5 and not ledger.used.any()
    dd=m.index.isin(ledger.application_id)
    out['duplicates_F000']=records(ledger[['application_id','person_id','validation_group','school','repeated_as','y','used']])
    out['F000_summer']=records(m[(m.validation_group=='R02P00038')&(m.stage=='summer')].groupby(['person_id','evidence_level']).y.agg(['count','sum']).reset_index())
    def metrics(t,p):
        a=pd.DataFrame({'person':t.person_id,'stage':t.stage,'group':t.validation_group,'y':t.y,'p':p})
        a['nll']=ll(a.y,a.p)
        a['brier']=(a.y-a.p)**2
        r=[]
        for (person,s),u in a.query("stage in ['pre','summer']").groupby(['person','stage']):
            d=u.p[u.y.eq(1)].to_numpy()[:,None]-u.p[u.y.eq(0)].to_numpy()
            if d.size: r.append((person,d.size,np.where(abs(d)<1e-12,.5,d>0).sum()))
        st=pd.DataFrame(r,columns=['person','pairs','hit']).groupby('person').sum()
        v=a.groupby('person')[['nll','brier']].mean().mean()
        return dict(rows=len(a),positives=a.y.sum(),persons=a.person.nunique(),groups=a.group.nunique(),row_logloss=a.nll.mean(),person_logloss=v.nll,row_brier=a.brier.mean(),person_brier=v.brier,pair_n=st.pairs.sum(),pair_persons=len(st),within_person=(st.hit/st.pairs).mean() if len(st) else None)
    out['fixed_predictions']={}
    masks={'all':np.ones(len(m),bool),'no_F000_repeats':~dd,'no_nine_repeats':~m.index.isin(dupe),'supported':m.include_current_supported_inference.eq(1),'dual_direct':m.include_observed_only.eq(1),'inherited':m.evidence_level.eq('inherited'),'other_validation_groups':~m.validation_group.isin(old.validation_group)}
    for k,mask in masks.items():
        t=m[mask]
        out['fixed_predictions'][k]={name:metrics(t,pred[name].loc[t.index]) for name in pred}
    out['refit_same_folds']={}
    for key,mask in list(masks.items())[:3]:
        t=m.loc[mask]
        models={}
        for label,cols,interact in [('school_stage',['school','stage'],[]),('partially_pooled',['school','stage','department','program','direction'],['school_direction','direction_stage'])]:
            est=pd.Series(index=t.index,dtype=float)
            for fold in range(5):
                a,b=t[t.fold!=fold],t[t.fold==fold]
                enc=OneHotEncoder(handle_unknown='ignore',sparse_output=False).fit(a[cols+interact])
                X,Y=enc.transform(a[cols+interact]),enc.transform(b[cols+interact])
                if interact:
                    n=sum(map(len,enc.categories_[-len(interact):]))
                    X[:,-n:]*=.5
                    Y[:,-n:]*=.5
                lr=LogisticRegression(C=.5,max_iter=1000).fit(X,a.y)
                est.loc[b.index]=lr.predict_proba(Y)[:,1]
            models[label]=dict(max_gap_saved_5fold=(est-pred[label].loc[t.index]).abs().max(),**metrics(t,est))
            if key=='all': assert models[label]['max_gap_saved_5fold']<1e-8
        out['refit_same_folds'][key]=models
    dump(out,'entry')

def factor():
    raw=read('reporting/initial/predictions.csv')
    m=read('reporting/initial/matrix.csv')
    t=raw.pivot(index=['family','doc_id','mask_seed','indicator','reported'],columns='model',values='probability').reset_index()
    assert len(t)==4676 and t.family.nunique()==292
    t['gain']=ll(t.reported,t.metadata)-ll(t.reported,t.fa1)
    t['weight']=1/t.groupby('family').gain.transform('size')/t.family.nunique()
    t['contrib']=t.gain*t.weight
    top=['occupational_skill_requirement','industry_interface']
    four=top+['engineering_implementation','statistical_computational_content']
    out=dict(overall=t.contrib.sum(),families_improved=(t.groupby('family').gain.mean()>0).sum(),primary_correlation=m[top].corr().iloc[0,1],primary_agree=(m[top[0]]==m[top[1]]).sum(),primary_counts=records(m.groupby(top).size().rename('n').reset_index()))
    out['indicators']=records(t.groupby('indicator').agg(n=('gain','size'),gain=('gain','mean'),contribution=('contrib','sum')).sort_values('contribution',ascending=False).reset_index())
    out['partition']={}
    for fields in [top,four]:
        hit=t.indicator.isin(fields)
        out['partition'][len(fields)]=dict(share=t[hit].contrib.sum()/t.contrib.sum(),other_gain_balanced=t[~hit].groupby('family').gain.mean().mean(),other_count=len(t[~hit]))
    a=t[t.indicator.isin(top)].copy()
    a['paired_hidden']=a.duplicated(['doc_id','mask_seed'],keep=False)
    out['paired_visibility']=records(a.groupby('paired_hidden').agg(n=('gain','size'),gain=('gain','mean'),contribution=('contrib','sum')).reset_index())
    out['full_pair_hidden_gain']=a[a.paired_hidden].groupby('family').gain.mean().mean()
    q=read('reporting/retrieval/locked/scores.csv')
    if 'fa1' in q:
        z=m[['doc_id','family']+top].merge(q[['doc_id','family','fa1','metadata']],validate='1:1')
        mean=z[top].mean(axis=1)
        gain=ll(mean,z.metadata)-ll(mean,z.fa1)
        out['block_mask_334_articles']=dict(n=len(z),gain=gain.groupby(z.family).mean().mean(),improved=(gain.groupby(z.family).mean()>0).sum())
    dump(out,'factor')

def interaction():
    d=read('continuation/interaction_next/results/units.csv')
    pr=read('continuation/interaction_next/results/predictions.csv')
    saved=pr.query("panel == 'lists' and C==1 and model in ['both','product']")
    j=read('joint_followup/structure/transfer/results/ledger.csv')
    a=d[d.panel=='development'].copy()
    b=d[d.panel=='lists'].copy()
    z=a.merge(j[j.used].groupby(['doc','stage']).rank1.first().reset_index(),left_on=['sid','phase'],right_on=['doc','stage'])
    out={'known_rank1_missing_top3':records(z[z.rank1.eq(1)&z.top3.isna()][['sid','phase','n','rank','rank1','top3','either','cet500']])}
    # Only use cases already supported by explicitly linked source quotes in profiles.psv.
    xyz={('ZH-F000228C4B','summer'):1,('ZH-F000228C4B','pre'):1,('ZH-F9B2CC49A1','summer'):1,('ZH-F9B2CC49A1','pre'):1,('ZH-2A7835FD64','summer'):1,('ZH-2A7835FD64','pre'):1,('ZH-DA4AFAA711','summer'):1}
    same={('ZH-2515DC369B','summer'):1,('ZH-2515DC369B','pre'):1,('ZH-2EF2CACD17','summer'):1,('ZH-2EF2CACD17','pre'):1}
    extra={('ZH-22288D1375','summer'):1,('ZH-22288D1375','pre'):0}
    variants={'original':{},'F000_only':{k:v for k,v in xyz.items() if k[0]=='ZH-F000228C4B'},'direct_saved_ordinals':xyz|same,'sensitivity_rank2_rank4':xyz|same|extra}
    scale=np.log1p(a.n)
    def fit(t,col,eng):
        x=t[col].to_numpy()
        e=t[eng].to_numpy()
        return np.column_stack([np.ones(len(t)),(t.phase=='pre').astype(int),(np.log1p(t.n)-scale.mean())/scale.std(ddof=0),~np.isnan(x),~np.isnan(e),np.nan_to_num(2*x-1),np.nan_to_num(2*e-1)])
    scan=[]
    for key,changes in variants.items():
        t=a.copy()
        for (sid,phase),v in changes.items():
            sel=(t.sid==sid)&(t.phase==phase)
            assert sel.sum()==1 and t.loc[sel,'top3'].isna().all()
            t.loc[sel,'top3']=v
            t.loc[sel,'either']=v
        if key=='original': continue
        changed=t[t.either.fillna(-1)!=a.either.fillna(-1)]
        out[key]=dict(changed_stages=len(changed),changed_projects=changed.n.sum(),positions=records(changed[['sid','phase','n','rank','either','cet500']]))
    variants.update({'dedup_B8404':{},'dedup_plus_direct_saved_ordinals':xyz|same})
    for key,changes in variants.items():
        t=a.copy()
        if key.startswith('dedup'):
            mask=(t.sid=='ZH-B8404EDAE7') & (t.phase=='pre')
            assert mask.sum()==1 and tuple(t.loc[mask,['k','n']].iloc[0])==(7,11)
            t.loc[mask,['k','n']]=[5,9]
        scale=np.log1p(t.n)
        for (sid,phase),v in changes.items():
            t.loc[(t.sid==sid)&(t.phase==phase),['top3','either']]=v
        for rule,col,eng in [('old','top5','cet500'),('three','either','cet500'),('both_changes','either','cet550')]:
            if rule=='old' and key not in ['original','dedup_B8404']:continue
            tr=fit(t,col,eng)
            te=fit(b,col,eng)
            weights=1/t.groupby('person').person.transform('size').to_numpy()
            y=(t.k/t.n).to_numpy()
            ll_scores={}
            maxdiff=0
            for name in ['both','product']:
                aa=tr.copy()
                bb=te.copy()
                if name=='product':
                    aa=np.c_[aa,aa[:,-1]*aa[:,-2]]
                    bb=np.c_[bb,bb[:,-1]*bb[:,-2]]
                def obj(coef):
                    eta=aa@coef
                    penalty=coef.copy()
                    penalty[0]=0
                    return np.dot(weights,np.logaddexp(0,eta)-y*eta)+np.dot(penalty,penalty)/2,aa.T@(weights*(expit(eta)-y))+penalty
                opt=so.minimize(obj,np.zeros(aa.shape[1]),jac=True,method='BFGS',tol=1e-10)
                assert abs(opt.jac).max()<1e-6
                p=expit(bb@opt.x)
                ll_scores[name]=ll(b.k/b.n,p)
                if key=='original':
                    orig=saved[(saved.rule==rule)&(saved.model==name)].set_index(['sid','phase']).p.reindex(pd.MultiIndex.from_frame(b[['sid','phase']]))
                    maxdiff=max(maxdiff,max(abs(p-orig.to_numpy())))
                    assert maxdiff<1e-5
            gain=ll_scores['both']-ll_scores['product']
            person=gain.groupby(b.person).mean()
            rr=t[t[col].notna()&t[eng].notna()]
            scan.append(dict(variant=key,rule=rule,train_n=rr.n.sum(),train_groups=rr.group.nunique(),gain=person.mean(),gain_after_excl_vehicle=person.drop('ZH-8B75F9CD9C').mean(),people_improving=(person>0).sum(),max_gap_orig_p=maxdiff if key=='original' else None,gradient_check='all_inf_norm_lt_1e-6'))
    out['refits']=scan
    dump(out,'interaction')
if __name__=='__main__':
    with threadpool_limits(1):
        from supplement import claims
        claims(ROOT,B,D,read,dump,records,dupe)
        entry()
        factor()
        interaction()
