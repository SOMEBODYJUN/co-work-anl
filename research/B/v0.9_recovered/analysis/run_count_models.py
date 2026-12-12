
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,betaln,gammaln,logsumexp,logit
from scipy.optimize import minimize
root=Path(__file__).resolve().parents[1]
P=pd.read_csv(root/'data/count_model_bags.csv')
mathids=['V5:P005','V5:P006','V5:P007','V5:P008','V5:P009','V5:P010','V5:P011','V9:C001']
# Simple weakly regularized count regression; beta-binomial allows bag-level extra-binomial variation.
def design(d,features):
 if not features:return np.ones((len(d),1))
 return np.c_[np.ones(len(d)),d.tier.eq('non_211'),d.tier.eq('985'),d.tier.eq('unknown'),d.phase.eq('pre')].astype(float)
def logpmf(n,k,p,rho):
 p=np.clip(p,1e-8,1-1e-8)
 comb=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
 if rho==0:return comb+k*np.log(p)+(n-k)*np.log1p(-p)
 conc=(1-rho)/rho
 return comb+betaln(k+p*conc,n-k+(1-p)*conc)-betaln(p*conc,(1-p)*conc)
def mass(n,l,h,p,rho):
 return logsumexp(logpmf(n,np.arange(l,h+1),p,rho))
def train(d,mode,feat,rho):
 d=d.copy()
 if mode=='named':
  d['n']=d.yes+d.no;d['l']=d.yes;d['h']=d.yes;d=d[d.n.gt(0)]
 else:
  d['n']=d.Nlo;d['l']=d.Ilo;d['h']=d.Ihi
 x=design(d,feat); w=1/d.groupby('person_id').person_id.transform('size').to_numpy()
 # Person-equal bag weighting, log probability (not weighted binomial pseudo-trials).
 def loss(b):
  ps=expit(x@b)
  ls=[mass(int(n),int(l),int(h),p,rho) for n,l,h,p in zip(d.n,d.l,d.h,ps)]
  return -np.dot(w,ls)+0.5*np.dot(b[1:],b[1:])+0.125*b[0]**2
 sol=minimize(loss,np.zeros(x.shape[1]),method='BFGS',options={'maxiter':200,'gtol':1e-6})
 return sol
rows=[];co=[]
for subset,d in [('all_reported_portfolios',P),('math_oriented_portfolios',P[P.portfolio_id.isin(mathids)])]:
 for pid in d.person_id.unique():
  a=d[d.person_id.ne(pid)];t=d[d.person_id.eq(pid)]
  for mode in ['named','total_interval']:
   for feat in [False,True]:
    for rho in [0.,.10,.25]:
     sol=train(a,mode,feat,rho)
     for q,p in zip(t.itertuples(),expit(design(t,feat)@sol.x)):
      n,l,h=int(q.Nlo),int(q.Ilo),int(q.Ihi)
      rows.append([subset,pid,q.portfolio_id,mode,feat,rho,n,l,h,p,-mass(n,l,h,p,rho),max(l/n-p,p-h/n,0),sol.success])
     for j,v in enumerate(sol.x):co.append([subset,pid,mode,feat,rho,j,v,sol.fun,sol.success])
O=pd.DataFrame(rows,columns=['scope','person_id','portfolio_id','training','tier_phase','rho','N','Klo','Khi','p','count_nll','interval_distance','converged'])
O.to_csv(root/'analysis/count_model_loo_predictions.csv',index=False)
pd.DataFrame(co,columns=['scope','held_person','training','tier_phase','rho','parameter','estimate','objective','converged']).to_csv(root/'analysis/count_model_coefficients.csv',index=False)
M=O.groupby(['scope','training','tier_phase','rho','person_id'])[['count_nll','interval_distance']].mean().groupby(level=[0,1,2,3]).mean().reset_index()
M.to_csv(root/'analysis/count_model_metrics.csv',index=False)
print(M.round(4).to_string(index=False))
