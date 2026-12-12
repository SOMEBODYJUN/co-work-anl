
from pathlib import Path
import pandas as pd,numpy as np
from scipy.special import expit,logit
root=Path(__file__).resolve().parents[1]
P=pd.read_csv(root/'data/portfolio_observed_counts.csv')
L=pd.read_csv(root/'data/portfolio_links.csv')
C=pd.read_csv(root/'data/portfolio_constraints.csv')
# For fixed N,K, distribute unknown outcomes among named definite math, definite nonmath,
# and unresolved direction (including anonymous). Do not allocate identities.
def fixed_bounds(d,N,k,allmath=False):
 d=d.copy()
 typ=np.where(d.math_scope.eq('core'),'M',np.where(d.v8_dir.isin(['unknown','math_intent','math_interdisciplinary'])|d.v8_dir.isna(),'U','O'))
 if allmath:typ=np.repeat('M',len(d))
 # Unlisted counted items have unknown target. All-math scenario sets their type to M.
 vals={}
 for t in ['M','O','U']:
  q=d[typ==t];vals[t]=(int(q.I.eq(1).sum()),int(q.I.eq(0).sum()),int(q.I.isna().sum()))
 a,f,u=vals['M'];b,g,v=vals['O'];c,h,w=vals['U'];anon=N-len(d)
 if anon<0:return None
 if allmath:u+=anon
 else:w+=anon
 rem=k-a-b-c
 if rem<0 or rem>u+v+w:return None
 z=[]
 for x in range(u+1):
  for y in range(v+1):
   j=rem-x-y
   if not 0<=j<=w:continue
   sM=a+x;fM=f+u-x;sU=c+j;fU=h+w-j
   # corners suffice for extrema, preserving feasible empty-math category
   for s in {0,sU}:
    for t in {0,fU}:
     nm=sM+fM+s+t;km=sM+s
     z.append((km/nm if nm else np.nan,nm,km))
 if not z:return (np.nan,np.nan,0,0,0,0)
 return (np.nanmin([x[0] for x in z]) if any(np.isfinite(x[0]) for x in z) else np.nan,np.nanmax([x[0] for x in z]) if any(np.isfinite(x[0]) for x in z) else np.nan,min(x[1] for x in z),max(x[1] for x in z),min(x[2] for x in z),max(x[2] for x in z))
out=[];states=[]
for q in P.itertuples():
 d=L[L.portfolio_id.eq(q.portfolio_id)]
 nlo=max(int(q.Nlo),int(q.n_named))
 # Open N upper: retain unbounded analytic infimum for total proportion; finite sensitivity caps for target composition.
 caps=[('finite_source_or_scenario',int(q.Nhi))] if pd.notna(q.Nhi) else [('open_min',nlo),('open_plus25pct',int(np.ceil(nlo*1.25))),('open_double',2*nlo)]
 for label,nhi in caps:
  for allmath in ([False,True] if q.portfolio_id in ['V5:P005','V5:P006','V9:C003'] else [False]):
   cur=[]
   for n in range(nlo,nhi+1):
    klo=max(q.yes,int(q.Ilo) if pd.notna(q.Ilo) else 0)
    khi=min(n-q.no,int(q.Ihi) if pd.notna(q.Ihi) else n)
    for k in range(klo,khi+1):
     a=fixed_bounds(d,n,k,allmath)
     if a is not None:
      cur.append([n,k,k/n,*a])
      states.append([q.portfolio_id,label,allmath,n,k,*a])
   ar=np.array(cur,float)
   if len(ar):
    row=[q.portfolio_id,q.doc_id,q.scope,q.include,label,allmath,len(ar),ar[:,2].min(),ar[:,2].max(),np.nanmin(ar[:,3]) if np.isfinite(ar[:,3]).any() else np.nan,np.nanmax(ar[:,4]) if np.isfinite(ar[:,4]).any() else np.nan,np.min(ar[:,5]),np.max(ar[:,6]),np.min(ar[:,7]),np.max(ar[:,8])]
   else:row=[q.portfolio_id,q.doc_id,q.scope,q.include,label,allmath,0,*([np.nan]*8)]
   out.append(row)
cols=['portfolio_id','doc_id','scope','main_compatible','N_scenario','assume_all_math','feasible_NK','all_I_lo','all_I_hi','math_I_lo','math_I_hi','math_N_lo','math_N_hi','math_K_lo','math_K_hi']
O=pd.DataFrame(out,columns=cols)
O.to_csv(root/'analysis/portfolio_sharp_bounds.csv',index=False)
pd.DataFrame(states,columns=['portfolio_id','N_scenario','assume_all_math','N','K','math_I_lo','math_I_hi','math_N_lo','math_N_hi','math_K_lo','math_K_hi']).to_csv(root/'analysis/portfolio_feasible_states.csv',index=False)
# Report observed missingness and differential selection sensitivity, not population correction.
K=pd.read_csv(root/'data/math_core_frozen.csv')
g=K.groupby('tier').I.agg(['size','count','sum']).reset_index()
g['no']=g['count']-g['sum'];g['unknown']=g['size']-g['count'];g['named_lo']=g['sum']/g['size'];g['named_hi']=(g['sum']+g['unknown'])/g['size'];g['named_rate']=g['sum']/g['count']
g.to_csv(root/'analysis/named_only_manski_bounds.csv',index=False)
sens=[]
for row in g.itertuples():
 q=row.named_rate
 for lam in [1,2,3,5,7,10,20]:
  sens.append([row.tier,lam,q,expit(logit(q)-np.log(lam))])
pd.DataFrame(sens,columns=['tier','report_success_over_failure_ratio','observed_q','conditional_p']).to_csv(root/'analysis/selection_ratio_sensitivity.csv',index=False)
a=g.set_index('tier')
cross=[]
for t in ['211','985']:
 for l in [1,2,3,5,10]:
  o=(a.loc['non_211','sum']/a.loc['non_211','no'])/(a.loc[t,'sum']/a.loc[t,'no'])
  cross.append([t,l,o*l,o])
pd.DataFrame(cross,columns=['comparison','rival_selection_ratio','non211_ratio_at_equal_p','relative_ratio_at_equal_p']).to_csv(root/'analysis/selection_tipping_points.csv',index=False)
print(O[['portfolio_id','N_scenario','assume_all_math','all_I_lo','all_I_hi','math_I_lo','math_I_hi','feasible_NK']].round(3).to_string(index=False))
print(g.round(4).to_string(index=False))
