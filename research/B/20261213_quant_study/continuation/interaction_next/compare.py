"""Ridge interactions on grouped reports. Rebuild with a fresh output directory."""
import argparse
import warnings
import inspect
from importlib.metadata import version
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits
from assemble_next import (D,J,S,Path,json,measure,build,save,ruc,PHASE,contrast)
from replay import feature_matrix

GROUPS=['nine','two','other','unknown']
BASE=['pre','log_n','has_r','has_e','r','e']
MODELS={'both':(None,BASE),'product':('both',BASE+['re']),
        'origin':('both',BASE+GROUPS),'origin_product':('origin',BASE+GROUPS+['re']),
        'by_rank':('origin',BASE+GROUPS+['r_'+g for g in GROUPS]),
        'by_rank_product':('by_rank',BASE+GROUPS+['r_'+g for g in GROUPS]+['re']),
        'by_phase':('both',BASE+['summer_re','pre_re'])}
RULES={'old':('top5','cet500'),'three':('either','cet500'),
       'higher':('top5','cet550'),'both_changes':('either','cet550')}
MAIN=['development','lists','transfer','v1','rescue','new']


def code(raw,rule):
    z=raw.copy()
    z['top5'],z['cet500']=(raw[k] for k in RULES[rule])
    z['joint']=z.top5.notna() & z.cet500.notna()
    z['cell']=z.top5.fillna(9).astype(int).astype(str)+z.cet500.fillna(9).astype(int).astype(str)
    z['cell']=z.cell.str.replace('9','?')
    z['common']=raw[['top5','either','cet500','cet550']].notna().all(axis=1)
    return z


def cells(x,rule,out,counts,details):
    for panel,z in x[x.panel.isin(MAIN)].groupby('panel'):
        for subset,q in [('all',z),('joint',z[z.joint]),('joint_tag',z[z.joint&z.tag.ne('unknown')]),('common',z[z.common])]:
            counts.append([panel,rule,subset,q.n.sum(),q.k.sum(),len(q),q.person.nunique(),q.group.nunique()])
        for phase,t in z[z.joint].groupby('phase'):
            for tag in ['pooled',*GROUPS]:
                data=t if tag=='pooled' else t[t.tag==tag]
                result=contrast(data)
                details.append(dict(panel=panel,rule=rule,phase=phase,tag=tag,**result))


def support(train,test):
    def n(cols):
        return test[cols].join(train.groupby(cols).group.nunique().rename('count'),on=cols)['count'].fillna(0).astype(int)
    a=n(['phase','cell'])
    b=n(['phase','cell','tag'])
    a=a.where(test.joint)
    b=b.where(test.joint & test.tag.ne('unknown'))
    return a,b


def fit(train,test,rule,C,fold):
    assert set(train.group).isdisjoint(test.group)
    test=test.reset_index(drop=True)
    z=pd.concat([train,test],ignore_index=True)
    tr=np.arange(len(z))<len(train)
    x=feature_matrix(z,tr)
    for g in GROUPS:
        x[g]=z.tag.eq(g).astype(float)
        x['r_'+g]=x[g]*x.r
    assert x[GROUPS].sum(axis=1).eq(1).all()
    for p in PHASE:
        x[p+'_re']=x.re*z.phase.eq(p)
    w=1/train.groupby('person').person.transform('size').to_numpy()
    share=train.rate.to_numpy()
    weights=np.r_[w*share,w*(1-share)]
    labels=np.repeat([1.,0.],len(train))
    rates=test.rate.to_numpy()
    losses={}
    pred,params=[],[]
    block=test['panel group person sid phase k n tag cell joint common'.split()].copy()
    block['groups_phase_cell'],block['groups_phase_cell_origin']=support(train,test)
    for name,(base,cols) in MODELS.items():
        v=x[cols].to_numpy()
        clf=LogisticRegression(C=C,tol=1e-9,max_iter=2000)
        clf.fit(np.tile(v[tr],(2,1)),labels,sample_weight=weights)
        eta=clf.decision_function(v[~tr])
        p=clf.predict_proba(v[~tr])[:,1]
        coef=dict(zip(cols,clf.coef_[0]))
        resid=w*(clf.predict_proba(v[tr])[:,1]-share)
        error=max(abs(resid.sum()),np.abs(v[tr].T@resid+clf.coef_[0]/C).max())
        assert error<1e-4 and np.all((0<p)&(p<1))
        ll=np.logaddexp(0,eta)-rates*eta
        losses[name]=ll
        # Fixed refitted nuisance terms. This ordered attribution is not causal.
        direct=np.zeros(len(test))
        for col in ('re','summer_re','pre_re'):
            if col in coef: direct+=x.loc[~tr,col].to_numpy()*coef[col]
        net=losses[base]-ll if base else 0.
        product=np.logaddexp(0,eta-direct)-rates*(eta-direct)-ll
        pred.append(block.assign(rule=rule,C=C,model=name,base=base or 'none',p=p,loss=ll,
                                 gain=net,vs_both=losses['both']-ll,re_logit=direct,
                                 gain_re_only=product,gain_other_refit=net-product))
        params.append(dict(fold=fold,rule=rule,C=C,model=name,intercept=clf.intercept_[0],
                           gradient=error,**coef))
    return pd.concat(pred,ignore_index=True),params


def summarize(tbl):
    rows=[]
    for (rule,C,panel,model,base),d in tbl.groupby(['rule','C','panel','model','base']):
        for subset,t in [('all',d),('joint',d[d.joint]),('common',d[d.common]),
                         ('same_tag_cell',d[d.groups_phase_cell_origin.gt(0)]),
                         ('no_tag_cell',d[d.groups_phase_cell_origin.eq(0)])]:
            if t.empty:continue
            u=t.groupby(['group','person'])[['loss','gain','vs_both','gain_re_only','gain_other_refit']].mean().reset_index()
            a=u.groupby('group').gain.agg(['sum','count'])
            omitted=(u.gain.sum()-a['sum'])/(len(u)-a['count'])
            rows.append(dict(rule=rule,C=C,panel=panel,subset=subset,model=model,base=base,
                             reports=t.n.sum(),people=len(u),groups=len(a),stages=len(t),
                             loss=u.loss.mean(),gain=u.gain.mean(),vs_both=u.vs_both.mean(),
                             gain_re=u.gain_re_only.mean(),gain_refit=u.gain_other_refit.mean(),
                             improve=int((u.gain>1e-12).sum()),worse=int((u.gain< -1e-12).sum()),
                             omit_min=omitted.min(),omit_max=omitted.max()))
    return pd.DataFrame(rows)


def training_variants(train,test):
    # First two change the observed training list. Four more remove a complete family.
    alt=train.copy()
    alt.loc[alt.sid=='ZH-FCEC5165F4','n']+=1
    alt['rate']=alt.k/alt.n
    yield 'count_berkeley',alt
    alt=alt.copy()
    alt.loc[alt.sid=='ZH-701715D033','n']+=1
    alt['rate']=alt.k/alt.n
    yield 'also_assume_casia_failed',alt
    for sid in ('ZH-701715D033','ZH-FCEC5165F4','ZH-5326252E3F','ZH-729109FDD8'):
        yield 'drop_'+sid,train[train.group!=train.loc[train.sid==sid,'group'].iloc[0]]
    alt=train.copy()
    mask=alt.sid.eq('ZH-729109FDD8')&alt.phase.eq('pre')
    assert mask.sum()==1
    alt.loc[mask,['n','k','rate']]=[50,12,12/50]
    yield 'assume_12_of_50',alt


def verify_legacy(table):
    keys=['panel','person','phase','C','model']
    old=pd.read_csv(S/'results/predictions.csv')
    old=old[old.test.isin(['development_logo','sparse','lists']) & old.model.isin(['both','product'])].copy()
    old['panel']=old.test.replace({'development_logo':'development','sparse':'transfer'})
    new=table[table.rule.eq('old')&table.panel.isin(old.panel)&table.model.isin(old.model)]
    matches=new.merge(old,on=keys,validate='1:1')
    assert len(new)==len(old)==len(matches)
    d=(matches.p_x-matches.p_y).abs().max()
    assert d<1e-8,d
    return dict(common_predictions=len(new),max_p_error=d)


def run(out):
    out.mkdir(exist_ok=False,parents=True)
    meta=json.loads((J/'upstream.json').read_text())
    assert (D/'upstream.json').read_bytes()==(J/'upstream.json').read_bytes()
    for package,pin in meta['dependencies'].items():
        assert version(package)==pin
    assert measure.sha(Path(inspect.getsourcefile(LogisticRegression)))==meta['sha256']['LogisticRegression']
    raw=build(out)
    save(raw,out,'units')
    ruc(out)
    predictions,params,coverage,details,shifts=[],[],[],[],[]
    for rule in RULES:
        x=code(raw,rule)
        cells(x,rule,out,coverage,details)
        train=x[x.panel=='development']
        external=x[x.panel!='development']
        for C in [0.1,1,10]:
            t,p=fit(train,external,rule,C,'all_dev')
            predictions.append(t)
            params.extend(p)
        for g,test in train.groupby('group'):
            t,p=fit(train[train.group!=g],test,rule,1,g)
            predictions.append(t)
            params.extend(p)
        if rule=='old':
            lists=x[x.panel=='lists']
            for label,alt in training_variants(train,lists):
                t,p=fit(alt,lists,rule,1,label)
                shifts.append(t.assign(panel=label))
                params.extend(p)
    table=pd.concat(predictions,ignore_index=True)
    checks=verify_legacy(table)
    checks.update(fits=len(params),max_gradient=max(r['gradient'] for r in params))
    print(json.dumps(checks))
    (out/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
    save(pd.DataFrame(coverage,columns='panel rule subset reports successes stages people groups'.split()),out,'coverage')
    save(pd.DataFrame(details),out,'cells')
    save(table,out,'predictions')
    save(pd.DataFrame(params),out,'parameters')
    save(summarize(table),out,'scores')
    changed=pd.concat(shifts,ignore_index=True)
    save(changed,out,'training_shift')
    save(summarize(changed),out,'training_scores')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    with threadpool_limits(limits=1),warnings.catch_warnings():
        warnings.simplefilter('error',ConvergenceWarning)
        run(parser.parse_args().output)
