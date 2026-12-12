
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logsumexp
from scipy.optimize import minimize
from numpy.polynomial.hermite import hermgauss
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits
root=Path(__file__).resolve().parents[1]
K=pd.read_csv(root/'data/math_interval_features.csv',low_memory=False).dropna(subset=['I'])
R=pd.read_csv(root/'data/all_named_frozen.csv',low_memory=False).dropna(subset=['I'])
folds=pd.read_csv(root/'data/inherited_core_folds.csv')
for d in [K,R]:
 d['school_track']=d.school_key.fillna('unknown')+'|'+d.target_math_stats.fillna('unknown')
 d['source_target']=d.tier.fillna('unknown')+'|'+d.target_group.fillna('unknown')
 d['degree_category']=d.v8_degree.fillna('unknown')
base=['tier','major','target_group','target_math_stats','degree_category','phase','year_band']
interval=['rank_category','cet_category','rank_ordinal_state']
# Use a common design for both pooled and integrated model; distinct penalties implement partial pooling.
def encode(a,b,mode):
 cats=base+['school_key','school_track','source_target']+(interval if mode=='interval' else [])
 enc=OneHotEncoder(handle_unknown='ignore',sparse_output=False)
 xa=enc.fit_transform(a[cats].fillna('unknown').astype(str))
 xb=enc.transform(b[cats].fillna('unknown').astype(str))
 names=['intercept']+list(enc.get_feature_names_out(cats))
 xa=np.c_[np.ones(len(a)),xa];xb=np.c_[np.ones(len(b)),xb]
 penalty=np.array([.25]+[4. if c.startswith('school_key_') else 6. if c.startswith('school_track_') else 3. if c.startswith('source_target_') else 1.5 for c in names[1:]])
 if mode=='proxy':
  for col in ['rank_log','rank_first_stage','cet_pass_stage','cet_score_stage']:
   v=pd.to_numeric(a[col],errors='coerce').to_numpy();t=pd.to_numeric(b[col],errors='coerce').to_numpy()
   ok=np.isfinite(v)
   if a.loc[ok,'person_id'].nunique()<3 or np.nanstd(v)<1e-8:continue
   mu=np.nanmean(v);sd=np.nanstd(v)
   xa=np.c_[xa,np.where(ok,(v-mu)/sd,0),ok]
   xb=np.c_[xb,np.where(np.isfinite(t),(t-mu)/sd,0),np.isfinite(t)]
   names += [col,col+'_observed'];penalty=np.r_[penalty,2,2]
 return xa,xb,penalty,names
# Marginalize normal person intercept; target school and school-track effects regularized MAP.
# Quadrature fixed 21 nodes, sensitivity 41 nodes on whole data.
def fit(a,xa,penalty,integrate,Q=21):
 y=a.I.to_numpy(float);g=pd.factorize(a.person_id)[0];ng=max(g)+1
 nodes,w=hermgauss(Q);nodes=nodes*np.sqrt(2);lw=np.log(w)-.5*np.log(np.pi)
 p=xa.shape[1]
 def loss(t):
  b=t[:p];base0=xa@b
  if not integrate:
   e=expit(base0)-y
   f=np.sum(np.logaddexp(0,base0)-y*base0)+.5*np.dot(penalty,b*b)
   return f,xa.T@e+penalty*b
  sig=np.exp(t[-1]);offset=sig*nodes
  zz=base0[:,None]+offset
  ll=y[:,None]*zz-np.logaddexp(0,zz)
  grouped=np.zeros((ng,Q));np.add.at(grouped,g,ll)
  lp=grouped+lw;norm=logsumexp(lp,axis=1);post=np.exp(lp-norm[:,None])
  e=(expit(zz)-y[:,None])*post[g]
  f=-norm.sum()+.5*np.dot(penalty,b*b)+.5*(t[-1]/1.25)**2
  return f,np.r_[xa.T@e.sum(axis=1)+penalty*b,np.sum(e*offset)+t[-1]/1.25**2]
 x0=np.zeros(p+int(integrate))
 bounds=None if not integrate else [(None,None)]*p+[(-3.,1.4)]
 s=minimize(loss,x0,method='L-BFGS-B',jac=True,bounds=bounds,options={'maxiter':500,'ftol':1e-10,'gtol':1e-5})
 return s,s.x[:p],float(np.exp(s.x[-1])) if integrate else 0.,nodes,lw
def predict(x,b,sig,nodes,lw):
 return expit(x@b[:,None]+sig*nodes)@np.exp(lw)
def update(a,b,xa,xb,coef,sigma,nodes,lw):
 # held-person retrospective phase update: only summer->pre, not exact timestamp.
 base=xb@coef;prior=xa@coef;out=[]
 for j,q in enumerate(b.itertuples()):
  idx=np.where((a.person_id.to_numpy()==q.person_id)&(a.phase.to_numpy()=='summer'))[0] if q.phase=='pre' else []
  if not len(idx):continue
  yy=a.I.to_numpy()[idx];zz=prior[idx,None]+sigma*nodes
  wt=lw+(yy[:,None]*zz-np.logaddexp(0,zz)).sum(0)
  p=expit(base[j]+sigma*nodes)@np.exp(wt-logsumexp(wt))
  out.append([q.event_id,q.person_id,len(idx),yy.sum(),p])
 return out
pred=[];coefrows=[];diag=[];upd=[]
spec=[('pooled_context','context',False,False),('hier_context','context',True,False),('hier_proxy','proxy',True,False),('hier_interval','interval',True,False),('hier_full_library','context',True,True)]
with threadpool_limits(limits=1):
 for seed in sorted(folds.seed.unique()):
  for fold in sorted(folds.fold.unique()):
   f=folds[(folds.seed==seed)&(folds.fold==fold)]
   testgroups=set(f.cvgroup)
   a0=K[~K.cvgroup.isin(testgroups)].copy();b=K[K.event_id.isin(f.event_id)].copy()
   assert len(b)==len(f) and not set(a0.cvgroup)&set(b.cvgroup)
   for model,mode,integ,full in spec:
    a=R[~R.cvgroup.isin(testgroups)].copy() if full else a0
    assert not set(a.cvgroup)&set(b.cvgroup)
    xa,xb,pen,names=encode(a,b,mode)
    s,cc,sd,nodes,lw=fit(a,xa,pen,integ)
    p=predict(xb,cc,sd,nodes,lw)
    diag.append([seed,fold,model,len(a),a.person_id.nunique(),len(b),sd,s.success,s.fun,s.nit,len(names)])
    for c,v,lam in zip(names,cc,pen):coefrows.append([seed,fold,model,c,v,lam])
    for row,pr in zip(b.itertuples(),p):pred.append([seed,fold,model,row.event_id,row.person_id,row.cvgroup,row.tier,row.target_group,row.I,pr])
    if model in ['hier_context','hier_interval','hier_full_library']:
     for e,pid,n,k,pr in update(b,b,xb,xb,cc,sd,nodes,lw):
      upd.append([seed,fold,model,e,pid,n,k,pr])
O=pd.DataFrame(pred,columns=['seed','fold','model','event_id','person_id','cvgroup','tier','target_group','y','p'])
# Paired inherited B8 context and old model results.
O=pd.concat([O,folds.assign(model='B8_context',tier=np.nan,target_group=np.nan)[O.columns]],ignore_index=True)
O.to_csv(root/'analysis/hierarchical_oof_predictions.csv',index=False)
D=pd.DataFrame(diag,columns=['seed','fold','model','train_n','train_people','test_n','sigma_person','converged','objective','iterations','n_coefficients'])
D.to_csv(root/'analysis/hierarchical_fit_diagnostics.csv',index=False)
pd.DataFrame(coefrows,columns=['seed','fold','model','term','coefficient','penalty']).to_csv(root/'analysis/hierarchical_coefficients.csv',index=False)
def metrics(d):
 w=1/d.groupby('person_id').person_id.transform('size')
 p=np.clip(d.p,1e-9,1-1e-9)
 ll=-(d.y*np.log(p)+(1-d.y)*np.log1p(-p))
 au=[roc_auc_score(x.y,x.p) for _,x in d.groupby('person_id') if x.y.nunique()==2]
 return pd.Series(dict(n=len(d),persons=d.person_id.nunique(),person_ll=np.average(ll,weights=w),event_ll=ll.mean(),brier=np.average((d.y-p)**2,weights=w),auc=roc_auc_score(d.y,p,sample_weight=w) if d.y.nunique()==2 else np.nan,within_auc=np.mean(au) if au else np.nan,within_n=len(au)))
M=O.groupby(['seed','model']).apply(metrics,include_groups=False).reset_index()
M.to_csv(root/'analysis/hierarchical_metrics.csv',index=False)
U=pd.DataFrame(upd,columns=['seed','fold','model','event_id','person_id','earlier_named_n','earlier_named_yes','p_updated'])
U=U.merge(O[['seed','fold','model','event_id','y','p','cvgroup']],on=['seed','fold','model','event_id'])
U.to_csv(root/'analysis/phase_update_predictions.csv',index=False)
u=pd.concat([U.assign(method='prior_only'),U.assign(method='earlier_summer_named',p=U.p_updated)])
u.groupby(['seed','model','method']).apply(metrics,include_groups=False).reset_index().to_csv(root/'analysis/phase_update_metrics.csv',index=False)
# Quadrature check on whole data, not OOF score.
Q=[]
with threadpool_limits(limits=1):
 for q in [21,41]:
  x,z,pen,names=encode(K,K,'interval');s,c,sd,n,lw=fit(K,x,pen,True,q)
  Q.append((q,s.fun,sd,s.success))
pd.DataFrame(Q,columns=['nodes','objective','sigma','converged']).to_csv(root/'qc/quadrature_check.csv',index=False)
print(M.round(4).to_string(index=False));print(D.groupby('model').sigma_person.agg(['min','mean','max']).round(3))
print(pd.read_csv(root/'analysis/phase_update_metrics.csv').round(4).to_string(index=False))
