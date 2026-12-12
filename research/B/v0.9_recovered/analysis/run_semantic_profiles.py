from pathlib import Path
import pandas as pd
import numpy as np
root=Path(__file__).resolve().parents[1]
pr=pd.read_csv(root/'data/semantic_role_doc_matrix.csv')
fams=[c for c in pr.columns if c not in ['doc_id','role','english']]
preds=[]
for doc in pr.doc_id.unique():
    tr=pr[pr.doc_id.ne(doc)]
    te=pr[pr.doc_id.eq(doc)]
    p0=(tr[fams].sum()+.5)/(len(tr)+1)
    for _,q in te.iterrows():
        sub=tr[tr.role.eq(q.role)]
        for fam in fams:
            y=int(q[fam])
            vals={'pooled':float(p0[fam]),'role_laplace':float((sub[fam].sum()+.5)/(len(sub)+1))}
            for alpha in [2,4,8,16]:
                vals[f'shrink_{alpha}']=float((sub[fam].sum()+alpha*p0[fam])/(len(sub)+alpha))
            for model,p in vals.items():
                preds.append([doc,q.role,fam,y,model,p,-(y*np.log(p)+(1-y)*np.log1p(-p)),(y-p)**2])
rp=pd.DataFrame(preds,columns=['doc_id','role','family','y','model','p','logloss','brier'])
rp.to_csv(root/'analysis/semantic_role_held_document_predictions.csv',index=False)
rp.groupby(['model','doc_id'])[['logloss','brier']].mean().groupby('model').mean().reset_index().to_csv(root/'analysis/semantic_role_held_document_metrics.csv',index=False)
K=pd.read_csv(root/'data/math_core_frozen.csv',low_memory=False)
inv=K[K.I.eq(1)]
gate=[]
for v in ['F_point','A_point']:
    n=len(inv);a=int(inv[v].eq(1).sum());f=int(inv[v].eq(0).sum());u=int(inv[v].isna().sum())
    gate.append([v,n,a,f,u,a/n,(a+u)/n])
both=inv.F_point.eq(1)&inv.A_point.eq(1)
impossible=inv.F_point.eq(0)|inv.A_point.eq(0)
gate.append(['F_and_A',len(inv),int(both.sum()),int(impossible.sum()),int((~both&~impossible).sum()),both.mean(),(~impossible).mean()])
pd.DataFrame(gate,columns=['endpoint','invitations','known_yes','known_no','unknown','lo','hi']).to_csv(root/'analysis/invitation_stage_bounds.csv',index=False)
