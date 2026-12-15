"""Re-estimate grouped report-level ridge with explicit eligibility and missingness."""
from discover import *
import warnings, inspect
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits
from importlib.metadata import version

def write(df,path):
    df.to_csv(path,index=False,float_format='%.12g',lineterminator='\n')

def prepare():
    u=pd.read_csv(D/'v2/profiles.csv',keep_default_na=False)
    assert sorted((r['person'],r['phase'],r['group'],r['sid'],int(r['k']),int(r['n'])) for r in units)==sorted(u[['person','phase','group','sid','k','n']].itertuples(index=False,name=None))
    assert not u.duplicated(['person','phase']).any()
    u['rate']=u.k/u.n
    u['w']=1/u.groupby('person').sid.transform('size')
    u['characters']=[len(docs[s]['text']) for s in u.sid]
    u['pre']=u.phase.eq('pre').astype(int)
    for z in ['top5','cet500']:
        u['has_'+z]=u[z].ne('').astype(int)
        u[z+'_yes']=u[z].eq('1').astype(int)
    for z in ['nine','two','other','unknown']:
        u[z]=u.tag.eq(z).astype(int)
    u['log_n']=np.log(u.n)
    u['log_chars']=np.log(u.characters)
    u['has_paper']=u.paper.isin(['none','prior','sent','accepted']).astype(int)
    u['manuscript']=u.paper.isin(['prior','sent','accepted']).astype(int)
    u['accepted']=u.paper.eq('accepted').astype(int)
    u['has_award']=u.award.ne('?').astype(int)
    u['prize']=u.award.eq('yes').astype(int)
    u['has_activity']=u.research.isin(['yes','no']).astype(int)
    u['activity']=u.research.eq('yes').astype(int)
    operations={'replicate','build','experiment','simulate','code','analyze','develop','tune','write','cowrite','rewrite','revise','contestcode'}
    u['operation_report']=[int(bool(set(z.split('+'))&operations)) for z in u.actions]
    u['role_report']=[int(bool(set(z.split('+'))&{'independent','claim_all','lead','contestlead'})) for z in u.actions]
    u['work_detail']=((u.role_report+u.operation_report)>0).astype(int)
    u['common']=u.has_paper*u.has_activity*u.has_award
    u['paper_work']=u.manuscript*u.work_detail
    u['paper_prize']=u.manuscript*u.prize
    u['activity_prize']=u.activity*u.prize
    return u

baseline=['pre','log_n','has_top5','has_cet500','top5_yes','cet500_yes','nine','two','other','unknown']
signal=['has_paper','manuscript','accepted']
participation=['has_award','prize','has_activity','activity']
models={'base':([],None),'paper':(signal,'base'),'reporting':(['has_paper','has_award','has_activity'],'base'),
        'profile':(signal+participation,'paper'),'actions':(signal+participation+['operation_report','role_report'],'profile'),
        'paper_action':(signal+participation+['operation_report','role_report','paper_work'],'actions'),
        'joint_award':(signal+participation+['paper_prize','activity_prize'],'profile')}

def support(u):
    blocks=[]
    for panel,part in [('train',u[u.panel=='development']),('lists',u[u.panel=='lists']),('other',u[~u.panel.isin(['development','lists'])]),('all',u)]:
        for field,mask in [('work_detail',u.has_paper==1),('prize',(u.has_paper*u.has_award)==1),('activity',(u.has_paper*u.has_activity)==1)]:
            for subset in ['any','rank+english']:
                d=part[part.index.isin(u.index[mask])]
                if subset!='any':d=d[d.has_top5*d.has_cet500==1]
                for a in range(2):
                    for b in range(2):
                        x=d[(d.manuscript==a)&(d[field]==b)]
                        blocks.append(dict(panel=panel,subset=subset,variable=field,manuscript=a,value=b,groups=x.group.nunique(),people=x.person.nunique(),units=len(x),events=x.n.sum(),success=x.k.sum(),mean=x.groupby('person').rate.mean().mean(),ids='|'.join(x.sid.unique())))
    return pd.DataFrame(blocks)

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    sig=json.loads((D/'v2/sklearn_verify.json').read_text())
    for cls in [LogisticRegression,GroupKFold]:
        assert sha(Path(inspect.getsourcefile(cls)))==sig['sha256'][cls.__name__]
    assert all(version(pkg)==v for pkg,v in sig['dependencies'].items())
    warnings.filterwarnings('error',category=ConvergenceWarning)
    u=prepare()
    dev=u[u.panel.eq('development')]
    ext=u[~u.panel.eq('development')]
    assert not set(dev.group)&set(ext.group)
    assert set(u.loc[u.panel.eq('lists'),'group'])==set(pd.read_csv(D/'v2/family_holdout.csv').group)
    assert not set(u.loc[u.panel.eq('lists'),'group'])&set(u.loc[~u.panel.eq('lists'),'group'])
    write(u,out/'matrix.csv');write(support(u),out/'support.csv')
    folds=[(f'fold_{k}',dev.iloc[a],dev.iloc[b]) for k,(a,b) in enumerate(GroupKFold(n_splits=5).split(dev,groups=dev.group))]+[('transfer',dev,ext)]
    preds=[]; params=[]
    for fold,t,v in folds:
        assert not set(t.group)&set(v.group)
        w=np.r_[t.rate*t.w,(1-t.rate)*t.w];y=np.repeat([1,0],len(t))
        for C in [1,.1,10]:
            for ctrl in ['usual','length','no_size']:
                base=baseline+['log_chars'] if ctrl=='length' else [x for x in baseline if not (ctrl=='no_size' and x=='log_n')]
                losses={}
                for name,(fields,ref) in models.items():
                    cols=base+fields
                    X=t[cols].to_numpy(dtype=float);z=v[cols].to_numpy(dtype=float)
                    fit=LogisticRegression(C=C,max_iter=2000,tol=1e-9).fit(np.tile(X,(2,1)),y,sample_weight=w)
                    resid=(fit.predict_proba(X)[:,1]-t.rate)*t.w
                    grad=max(abs(resid.sum()),np.max(abs(X.T@resid+fit.coef_[0]/C)))
                    assert grad<1e-4
                    eta=fit.decision_function(z)
                    p=fit.predict_proba(z)[:,1]
                    loss=np.logaddexp(0,eta)-v.rate*eta
                    losses[name]=loss
                    params.append(dict(fold=fold,ctrl=ctrl,C=C,name=name,intercept=fit.intercept_[0],gradient=grad,**dict(zip(cols,fit.coef_[0]))))
                    preds.append(v['panel sid group person phase n k common has_paper has_activity work_detail'.split()].assign(fold=fold,C=C,ctrl=ctrl,name=name,p=p,loss=loss,ref=ref or 'base',gain=losses[ref or 'base']-loss,
                         paper_gain=losses.get('paper',loss)-loss,base_gain=losses['base']-loss,reporting_gain=losses.get('reporting',loss)-loss))
    pr=pd.concat(preds,ignore_index=True)
    assert not pr.duplicated('sid phase ctrl C name'.split()).any()
    assert len(pr)==len(u)*9*len(models)
    pr.loc[pr.name.eq('base'),'paper_gain']=np.nan
    pr.loc[pr.name.isin(['base','paper']),'reporting_gain']=np.nan
    write(pr,out/'predictions.csv');write(pd.DataFrame(params),out/'parameters.csv')
    scores=[]
    for label,z in [('dev',pr[pr.panel.eq('development')]),('lists',pr[pr.panel.eq('lists')]),('other',pr[~pr.panel.isin(['development','lists'])])]:
        for sample,d in [('all',z),('paper_known',z[z.has_paper==1]),('common',z[z.common==1])]:
            for (C,ctrl,name,ref),part in d.groupby(['C','ctrl','name','ref']):
                g=part.groupby('person')[['loss','gain','base_gain','paper_gain','reporting_gain']].mean()
                drop=(g.gain.sum()-g.gain)/(len(g)-1) if len(g)>1 else pd.Series([np.nan])
                scores.append(dict(panel=label,sample=sample,C=C,ctrl=ctrl,name=name,ref=ref,n=len(part),people=len(g),groups=part.group.nunique(),events=part.n.sum(),**g.mean().to_dict(),better=int((g.gain>0).sum()),worse=int((g.gain<0).sum()),drop_one_min=drop.min(),drop_one_max=drop.max(),best_person=g.gain.idxmax(),worst_person=g.gain.idxmin()))
    write(pd.DataFrame(scores),out/'scores.csv')
    print(pd.DataFrame(scores).query("C==1 & ctrl=='usual' & sample=='all'")[['panel','name','people','loss','gain','paper_gain','reporting_gain','better','worse','drop_one_min','drop_one_max']].to_string(index=False))
if __name__=='__main__':
    with threadpool_limits(limits=1):
        run(Path(sys.argv[1]))
