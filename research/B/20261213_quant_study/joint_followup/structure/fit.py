"""Retrospective entry contrasts with full source-component isolation."""
from pathlib import Path
import warnings, argparse, itertools
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.exceptions import ConvergenceWarning
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits
from measure import HERE, load_matrix

CATS=['school','stage','direction']
NUM=['log_report_length','log_comments','log_case_n']
BASELINES={'project':None,'report':'project','visibility':'report','rank':'visibility','english':'visibility',
           'both':'visibility','product':'both','directional':'product','raw_both':'project',
           'ordinal':'visibility','flex_visibility':'report','flex_both':'flex_visibility',
           'conservative_visibility':'report','conservative_both':'conservative_visibility',
           'b9_visibility':'report','b9_both':'b9_visibility'}
SEED=2061213
def flags(r,e):
    return np.column_stack([r.notna(),e.notna()]).astype(float)
def values(r,e):
    return np.column_stack([(2*r-1).fillna(0),(2*e-1).fillna(0)]).astype(float)

def matrices(z,n):
    train=z.iloc[:n]
    with warnings.catch_warnings():
        enc=OneHotEncoder(handle_unknown='ignore',sparse_output=False).fit(train[CATS].fillna('unknown'))
        x=enc.transform(z[CATS].fillna('unknown'))
    r=StandardScaler().fit(train[NUM]).transform(z[NUM])
    d=np.column_stack([x,r])
    a,b=z.top5,z.cet500
    v=np.column_stack([d,flags(a,b)])
    u=values(a,b)
    ab=np.column_stack([v,u])
    pair=np.column_stack([ab,u.prod(axis=1)])
    h=z.contrast.fillna(0).to_numpy()[:,None]*u
    # Require an additional visibility term for an ordinal that may lack a denominator.
    ordinal=np.column_stack([v,z.rank1.notna().astype(float),(2*z.rank1-1).fillna(0)])
    out={'project':x,'report':d,'visibility':v,'rank':np.column_stack([v,u[:,0]]),
         'english':np.column_stack([v,u[:,1]]),'both':ab,'product':pair,'directional':np.column_stack([pair,h]),
         'raw_both':np.column_stack([x,flags(a,b),u]),'ordinal':ordinal}
    variants={'flex':(z.top5_approx,b),
              'conservative':(a.where(~z.scope.isin(['recommended','comprehensive','title'])),
                              b.where(~z.cet.eq('<500'))),
              'b9':(z.b9_rank.le(5).where(z.b9_rank.notna()).astype(float),
                    z.b9_cet.ge(500).where(z.b9_cet.notna()).astype(float))}
    for k,(aa,bb) in variants.items():
        out[k+'_visibility']=np.column_stack([d,flags(aa,bb)])
        out[k+'_both']=np.column_stack([out[k+'_visibility'],values(aa,bb)])
    return out

def forecast(x,y,n,weights):
    model=LogisticRegression(C=1,max_iter=2000,tol=1e-8)
    model.fit(x[:n],y,sample_weight=weights)
    return model.predict_proba(x[n:])[:,1].clip(1e-8,1-1e-8),model.coef_[0]

def batches(train):
    # Shuffle whole applicant trajectories within train, conditioning on the ordered
    # stage and observation pattern. Do not shuffle independent variable columns.
    blocks={}
    for pid,t in train.groupby('person_id'):
        keys=[]; indices=[]
        for stage,p in t.groupby('stage'):
            assert p[['top5','cet500']].drop_duplicates().shape[0]==1
            keys.append((stage,p.top5.notna().all(),p.cet500.notna().all()))
            indices.append(p.index.to_numpy())
        blocks.setdefault(tuple(keys),[]).append(indices)
    return [(b,np.array([[k[0] for k in j] for j in b])) for b in blocks.values() if len(b)>1]

def project_support(z,test,train):
    for name,keys in [('school',['school','stage']),('track',['school','stage','direction']),
                      ('named',['school','stage','department','program','direction','degree'])]:
        def build(a):
            t=a[keys]
            ok=t.notna().all(axis=1) & ~t.isin(['','unknown','other_or_unknown']).any(axis=1)
            return [tuple(k) if good else None for good,k in zip(ok,t.to_numpy())]
        seen=build(train)
        by={}
        for key,group in zip(seen,train.validation_group):
            if key is not None: by.setdefault(key,set()).add(group)
        z['support_'+name]=[len(by.get(k,())) if k is not None else np.nan for k in build(test)]

def split_fit(a,b,fold,replicates,seed):
    assert not set(a.validation_group)&set(b.validation_group)
    n=len(a)
    z=pd.concat([a,b],ignore_index=True)
    a=z.iloc[:n]
    weights=(1/a.groupby('person_id').person_id.transform('size')).to_numpy()
    y=a.y.to_numpy()
    x=matrices(z,n)
    ans=b.copy()
    ans['fold']=fold
    project_support(ans,b,a)
    coefs=[]
    for model,mat in x.items():
        ans[model],c=forecast(mat,y,n,weights)
        if model in ['both','product','directional']:
            var=['top5_sign','cet500_sign','product','top5_x_track','cet500_x_track'][:{'both':2,'product':3,'directional':5}[model]]
            coefs += [[fold,model,k,v] for k,v in zip(var,c[-len(var):])]
    rng=np.random.default_rng(seed)
    shuffled=x['both'].copy()
    blocks=batches(a)
    controls=[]
    for _ in range(replicates):
        for block,indices in blocks:
            for dest,src in zip(block,rng.permutation(indices)):
                for idx,base in zip(dest,src): shuffled[idx,-2:]=x['both'][base,-2:]
        moved=a.person_id[(shuffled[:n,-2:]!=x['both'][:n,-2:]).any(axis=1)].nunique()
        pred,_=forecast(shuffled,y,n,weights)
        controls.append(np.r_[moved,pred])
    return ans,np.array(controls),coefs

def loss(y,p):
    return -y*np.log(p)-(1-y)*np.log1p(-p)

def pair_scores(t,p):
    z=t[['person_id','stage','y']].assign(p=p)
    rows=[]
    for (pid,stage),b in z.groupby(['person_id','stage']):
        d=b.p[b.y==1].to_numpy()[:,None]-b.p[b.y==0].to_numpy()
        if d.size: rows.append([pid,d.size,np.where(abs(d)<1e-10,.5,d>0).sum()])
    if not rows: return [0,0,None]
    g=pd.DataFrame(rows,columns=['pid','n','correct']).groupby('pid').sum()
    return [len(g),g.n.sum(),(g.correct/g.n).mean()]

def bootstrap(delta):
    # Paired resampling of fixed OOF scores by connected components. Keep all
    # people inside each group; do not treat applications as independent.
    g=delta.groupby(level=0).agg(['sum','size'])
    rng=np.random.default_rng(SEED)
    sample=rng.integers(len(g),size=(3000,len(g)))
    avg=g['sum'].to_numpy()[sample].sum(1)/g['size'].to_numpy()[sample].sum(1)
    return [*np.quantile(avg,[.025,.975])]

def score(out,df,ctrl,folds):
    def mask(z):
        return {k:z.loc[m] for k,m in {
            'all':np.ones(len(z),bool),'joint':z.joint,'current':z.evidence_level.ne('inherited'),
            'joint_current':z.joint & z.evidence_level.ne('inherited'),
            'summer':z.stage.eq('summer'),'pre':z.stage.eq('pre'),
            'joint_summer':z.joint & z.stage.eq('summer'),'joint_pre':z.joint & z.stage.eq('pre'),
            'joint_cs_ai':z.joint & z.contrast.eq(1),'joint_math_stats':z.joint & z.contrast.eq(-1),
            'joint_both_known_track':z.joint & z.contrast.notna(),
            'joint_supported_track':z.joint & z.support_track.gt(0),
            'joint_supported_named':z.joint & z.support_named.gt(0),
            'joint_5to9':z.joint & z.case_n.between(5,9),'joint_10plus':z.joint & z.case_n.ge(10),
            'joint_no_recut':z.joint & ~z.b9_flip,'joint_anchored':z.stage_pair.eq(True)}.items() if m.any()}
    scores=[]; effects=[]
    for name,z in mask(df).items():
        diffs={}
        for model,base in BASELINES.items():
            ls=loss(z.y,z[model]).groupby([z.validation_group,z.person_id]).mean()
            diffs[model]=ls
            delta=diffs[base]-ls if base else ls*0
            scores.append([name,model,base,len(z),z.validation_group.nunique(),len(ls),ls.mean(),delta.mean(),
                           *bootstrap(delta),int((delta>0).sum()),*pair_scores(z,z[model])])
            if name in ['all','joint']:
                effects.extend([[name,model,g,p,v,delta.at[(g,p)]] for (g,p),v in ls.items()])
    table=pd.DataFrame(scores,columns='subset model compared_to rows groups people log_loss gain low high gain_people pair_people pairs rank_accuracy'.split())
    table.to_csv(out/'scores.csv',index=False,float_format='%.9f')
    pd.DataFrame(effects,columns='subset model group person_id log_loss gain'.split()).to_csv(out/'contribution.csv',index=False,float_format='%.9f')
    loss_values=loss(df.y.to_numpy()[:,None],ctrl)
    neg=pd.DataFrame(loss_values)
    records=[]
    for subset,t in [('all',df),('joint',df[df.joint])]:
        if t.empty:continue
        v=neg.loc[t.index].groupby(t.person_id).mean().mean()
        visible=table.loc[(table.subset==subset)&(table.model=='visibility'),'log_loss'].iloc[0]
        records.extend([[subset,i,folds[i],s,visible-s] for i,s in enumerate(v)])
    pd.DataFrame(records,columns='subset draw mean_people_changed_per_fit loss gain_vs_visibility'.split()).to_csv(out/'donors.csv',index=False,float_format='%.9f')
    print(table[table.subset.isin(['all','joint'])].to_string(index=False))

def run(out,transfer=False,replicates=199):
    tbl=load_matrix(out,HERE/'transfer'/'transfer.psv' if transfer else None)
    dev=tbl[tbl.used & tbl.partition.eq('development')].reset_index(drop=True)
    if transfer:
        parts=[(dev,tbl[tbl.used & tbl.partition.eq('transfer')])]
    else:
        parts=[(dev.iloc[tr],dev.iloc[ts]) for tr,ts in GroupKFold(5).split(dev,groups=dev.validation_group)]
    controls=[]; moved=[]; forecasts=[]; coefs=[]
    with warnings.catch_warnings(),threadpool_limits(limits=1):
        warnings.simplefilter('error',ConvergenceWarning)
        for i,(a,b) in enumerate(parts):
            pred,ctrl,c=split_fit(a,b,i,replicates,SEED+i)
            forecasts.append(pred);moved.append(ctrl[:,0]);controls.append(ctrl[:,1:].T);coefs.extend(c)
    pred=pd.concat(forecasts,ignore_index=True)
    assert pred.application_id.is_unique
    pred[['application_id','person_id','validation_group','fold','y','stage','joint','support_school','support_track','support_named']+list(BASELINES)].to_csv(out/'predictions.csv',index=False,float_format='%.12g')
    pd.DataFrame(coefs,columns=['fold','model','term','coefficient']).to_csv(out/'coefficients.csv',index=False)
    score(out,pred,np.concatenate(controls),np.mean(moved,axis=0))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--transfer',action='store_true')
    args=parser.parse_args()
    run(args.output,args.transfer)
