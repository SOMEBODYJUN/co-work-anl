
import pandas as pd,numpy as np
from pathlib import Path
from scipy.special import expit,logit
from scipy.optimize import minimize
from sklearn.model_selection import GroupKFold
from threadpoolctl import threadpool_limits
root=Path(__file__).resolve().parents[1]
D=pd.read_csv(root/'data/document_report_indicator_matrix.csv')
cols=[c for c in D if c not in ['doc_id','group_id','narrative_cluster','genre','platform','body_chars']]
Y=D[cols].to_numpy(float);n,m=Y.shape
X=pd.get_dummies(D[['genre','platform']].fillna('unknown'),dtype=float).to_numpy()
X=np.c_[np.ones(n),X,np.log1p(D.body_chars)]
def scale(x,z):
 a=x.copy();b=z.copy();mu=a[:,-1].mean();sd=max(a[:,-1].std(),1e-8)
 a[:,-1]=(a[:,-1]-mu)/sd;b[:,-1]=(b[:,-1]-mu)/sd
 return a,b
def fit(y,x,k,seed=123,lam=2):
 n,m=y.shape;p=x.shape[1];rng=np.random.default_rng(seed)
 def unpack(t):
  return t[:p*m].reshape(p,m),t[p*m:p*m+n],t[p*m+n:p*m+n+n*k].reshape(n,k),t[p*m+n+n*k:].reshape(m,k)
 v=np.zeros(p*m+n+n*k+m*k);v[:m]=logit((y.sum(axis=0)+.5)/(n+1))
 if k:v[p*m+n:]=rng.normal(0,.15,n*k+m*k)
 def fun(t):
  b,a,u,w=unpack(t);z=x@b+a[:,None]+u@w.T;e=expit(z)-y
  l=np.sum(np.logaddexp(0,z)-y*z)+.5*(np.sum(b[1:]**2)+2*np.sum(a*a)+lam*(np.sum(u*u)+np.sum(w*w)))+.05*np.sum(b[0]**2)
  db=x.T@e;db[1:]+=b[1:];db[0]+=.1*b[0]
  return l,np.r_[db.ravel(),e.sum(axis=1)+2*a,(e@w+lam*u).ravel(),(e.T@u+lam*w).ravel()]
 s=minimize(fun,v,method='L-BFGS-B',jac=True,options={'maxiter':450,'ftol':1e-10})
 return unpack(s.x),s
def infer(y,x,b,w,mask,lam):
 k=w.shape[1];n,m=y.shape;base=x@b
 def fun(t):
  a=t[:n];u=t[n:].reshape(n,k);z=base+a[:,None]+u@w.T;e=(expit(z)-y)*mask
  return np.sum((np.logaddexp(0,z)-y*z)*mask)+np.sum(a*a)+.5*lam*np.sum(u*u),np.r_[e.sum(1)+2*a,(e@w+lam*u).ravel()]
 s=minimize(fun,np.zeros(n+n*k),method='L-BFGS-B',jac=True,options={'maxiter':300,'ftol':1e-10})
 return expit(base+s.x[:n,None]+s.x[n:].reshape(n,k)@w.T),s.success
rows=[];fits=[];load=[]
# common masks across ranks: 12 visible dimensions, 7 held per document.
with threadpool_limits(limits=1):
 for seed in [19,91]:
  rng=np.random.default_rng(seed);M=np.zeros_like(Y,bool)
  for i in range(n):M[i,rng.choice(m,12,replace=False)]=True
  for fold,(tr,te) in enumerate(GroupKFold(5).split(Y,groups=D.group_id.fillna(D.doc_id))):
   a,b=scale(X[tr],X[te])
   for k in [0,1,2,3,4]:
    (beta,aa,u,w),s=fit(Y[tr],a,k,seed+fold,lam=2)
    pred,ok=infer(Y[te],b,beta,w,M[te],2)
    fits.append([seed,fold,k,s.success,ok,s.fun,s.nit,len(tr),len(te)])
    if k:
     _,sv,vt=np.linalg.svd(u@w.T,full_matrices=False)
     for j in range(k):
      v=vt[j];v*=np.sign(v[np.argmax(np.abs(v))])
      for c,q in zip(cols,v):load.append([seed,fold,k,j+1,c,q,sv[j]])
    for ii,i in enumerate(te):
     for j in np.where(~M[i])[0]:
      rows.append([seed,fold,k,D.doc_id[i],D.group_id[i],D.genre[i],cols[j],Y[i,j],pred[ii,j]])
 O=pd.DataFrame(rows,columns=['seed','fold','rank','doc_id','group_id','genre','dimension','y','p'])
 O.to_csv(root/'analysis/factor_holdout_predictions.csv',index=False)
 O['loss']=-(O.y*np.log(np.clip(O.p,1e-10,1))+(1-O.y)*np.log(np.clip(1-O.p,1e-10,1)))
 O['brier']=(O.y-O.p)**2
 M=O.groupby(['seed','rank'])[['loss','brier']].mean().reset_index()
 M.to_csv(root/'analysis/factor_holdout_metrics.csv',index=False)
 O.groupby(['seed','rank','genre'])[['loss','brier']].mean().reset_index().to_csv(root/'analysis/factor_genre_metrics.csv',index=False)
 pd.DataFrame(fits,columns=['seed','fold','rank','fit_converged','infer_converged','objective','iterations','train_n','test_n']).to_csv(root/'analysis/factor_fit_diagnostics.csv',index=False)
 pd.DataFrame(load,columns=['seed','fold','rank','component','dimension','loading','singular_value']).to_csv(root/'analysis/factor_fold_loadings.csv',index=False)
 a,_=scale(X,X)
 for k in [1,2,3,4]:
  (beta,aa,u,w),s=fit(Y,a,k,123,2)
  q,sv,vt=np.linalg.svd(u@w.T,full_matrices=False)
  lo=[];scores=D[['doc_id','group_id','genre']].copy()
  for j in range(k):
   sign=np.sign(vt[j,np.argmax(np.abs(vt[j]))]);scores['factor'+str(j+1)]=q[:,j]*sv[j]*sign
   for c,v in zip(cols,vt[j]*sign):lo.append([j+1,c,v,sv[j]])
  scores.to_csv(root/f'analysis/factor_rank{k}_scores.csv',index=False)
  pd.DataFrame(lo,columns=['component','dimension','loading','singular_value']).to_csv(root/f'analysis/factor_rank{k}_loadings.csv',index=False)
 print(M.round(4).to_string(index=False))
