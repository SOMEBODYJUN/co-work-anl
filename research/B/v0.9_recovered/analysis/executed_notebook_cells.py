# Executed B-v0.9 notebook transcript (historical exploration, including corrected intermediate attempts).
# Standalone final numerical experiments: run_bounds.py, run_count_models.py,
# run_report_factors.py, run_hierarchical.py, run_semantic_profiles.py.
# This transcript preserves extraction and reasoning steps, not a single error-free pipeline.
# %% Cell 35
from pathlib import Path
import zipfile,pandas as pd,numpy as np,json,os
b=Path('/mnt/data')
print([(p.name,p.stat().st_size) for p in b.glob('*.zip')])
p=b/'B-v0.8-method1.zip'
if p.exists():
 z=zipfile.ZipFile(p)
 print(z.namelist())

# %% Cell 36
import io, re, hashlib, shutil
prefix='B-v0.8-method1/'
def read8(n):return pd.read_csv(z.open(prefix+n),low_memory=False)
z7=zipfile.ZipFile(io.BytesIO(z.read(prefix+'inherited/B-v0.7-Afusion.zip')))
p7='B-v0.7-Afusion/'
z6=zipfile.ZipFile(b/'B-v0.6.zip')
p6='B-v0.6/'
def rd7(n):return pd.read_csv(z7.open(p7+n),low_memory=False)
def rd6(n):return pd.read_csv(z6.open(p6+n),low_memory=False)
print('B7', [n for n in z7.namelist() if '/data/' in n or '/inputs/' in n])
print('B6', [n for n in z6.namelist() if ('/data/' in n or '/inputs/' in n) and n.count('/')==2])
R=read8('data/full_invitation_risk_set.csv');K=read8('data/math_invitation_core.csv');B=read8('data/math_invitation_broad.csv')
C=read8('inputs/inherited_portfolio_constraints.csv')
A=read8('analysis/additional_portfolio_constraints.csv')
D={x['thread_id']:x for x in map(json.loads,z7.read(p7+'inputs/union_sources.jsonl').decode().split('\n'))} if False else {x['thread_id']:x for x in [json.loads(s) for s in z7.read(p7+'inputs/union_sources.jsonl').decode().split('\n') if s.strip()]}
print('shapes',R.shape,K.shape,B.shape,C.shape,A.shape,len(D))
print(C[['portfolio_id','doc_id','person_id','phase','Nlo','Nhi','Ilo','Ihi','scope','note','model_inv','model_formal']].to_string(index=False,max_colwidth=90))

# %% Cell 37
for n,fn in [('semantic_method',lambda:rd6('data/semantic_method_matrix.csv')),('typed',lambda:rd6('inputs/typed_semantic_matrix.csv')),('actions',lambda:rd7('inputs/V11/action_knowledge_pairs.csv')),('assess',lambda:rd7('data/assessment_requirement_edges.csv')),('phase',lambda:rd7('data/fused_person_phase_features.csv')),('mentor',lambda:rd7('data/v11_mentor_event_links.csv')),('program',lambda:rd7('inputs/V11/program_joint.csv')),('mechanisms',lambda:rd7('data/new_mechanism_observations.csv')),('obs',lambda:rd7('data/v11_phase_linked_observations.csv'))]:
 t=fn()
 print(n,t.shape,t.columns.tolist()[:55]);print(t.head(1).to_string(index=False,max_colwidth=40)[:1300])

# %% Cell 38
# Inspect exact source counts and semantic units for method selection.
for q in C.itertuples():
 d=R[(R.person_id==q.person_id)&(R.phase==q.phase)]
 print(q.portfolio_id,q.doc_id,q.phase,q.scope,'N',len(d),'I+',int(d.I.sum()),'I-',int(d.I.eq(0).sum()),'unk',int(d.I.isna().sum()),'dirs',d.math_scope.value_counts().to_dict())
S=rd6('data/semantic_method_matrix.csv')
V=rd7('inputs/V11/task_cards.csv')
T=rd7('inputs/V11/task_card_corpus.csv')
E=rd7('inputs/V11/assessment_tasks_all.csv')
print('semantic',S.groupby(['layer','state'],dropna=False).size().to_string())
print('V task',V.shape,V.columns.tolist());print(V.head(2).to_string(index=False,max_colwidth=60)[:2000])
print('T corpus',T.shape,T.columns.tolist())
print('E assess',E.shape,E.columns.tolist());print(E.head(2).to_string(index=False,max_colwidth=60)[:2000])
print('B7 portfolio',rd7('data/fused_portfolio_composition.csv').shape)
print('rank fields', [c for c in rd7('data/fused_person_phase_features.csv').columns if 'rank' in c or 'cet' in c])

# %% Cell 39
# Retrieve candidate explicit denominator reports across the original retained 2,234-document library.
zc=zipfile.ZipFile(b/'college-research-data-20261208.zip')
raw={x['doc_id']:x for x in [json.loads(s) for s in zc.read('source/corpus_v3.jsonl').decode().split('\n') if s.strip()]}
print('full original library',len(raw))
pat=re.compile(r'(?:投(?:递|了|报)?|报名|海投|申(?:请|报)(?:了)?|报了)[^。！；\n]{0,16}?(?:\d{1,3}|[一二三四五六七八九十两]{1,5})(?:\s*[+＋多余左右约]*\s*)?(?:个|所|家|项)')
hits=[]
for did,a in raw.items():
 t=a['body']; title=a['title']
 if not ('数学' in title or '统计' in title or '数统' in title or '数院' in title or '计算数学' in title):continue
 if not re.search('入营|初审|入围|预推免',t):continue
 for m in pat.finditer(t):
  hits.append([did,did in D,title,m.group(),t[max(0,m.start()-30):m.end()+100]])
Q=pd.DataFrame(hits,columns=['doc_id','union','title','hit','snippet'])
print('candidate',Q.doc_id.nunique(),len(Q))
print(Q[~Q.union].head(45).to_string(index=False,max_colwidth=120))
print('union other candidate',Q[Q.union&~Q.doc_id.isin(C.doc_id)].head(30).to_string(index=False,max_colwidth=110))

# %% Cell 40
r=b/'B-v0.9-method2';r.mkdir(exist_ok=True)
for sub in ['inputs','data','analysis','qc','research','inherited']:(r/sub).mkdir(exist_ok=True)
def save(n,t):pd.DataFrame(t).to_csv(r/n,index=False,encoding='utf-8-sig')
def write(n,t):(r/n).write_text(t,encoding='utf-8')
save('qc/full_library_count_retrieval_initial.csv',Q)
# Look at broad count candidates based on both personal application language and numeric result in same paragraph.
patt=re.compile(r'(?:投了|投递了|一共投|总共投|总计投|共投|海投了|报名了|申请了|报了|投递数量|投递总数|入营率|投递学校|入营情况|入围情况|投递情况)[^。！；\n]{0,65}(?:\d{1,3}|[一二三四五六七八九十两]{1,5})\s*(?:[+＋多余左右约]*\s*)?(?:所|个|家|项)')
hh=[]
for did,a in raw.items():
 t=a['body']
 if not re.search('保研|推免|夏令营',a['title']+t[:400]):continue
 for m in patt.finditer(t):
  hh.append([did,did in D,a['title'],m.group(),t[max(0,m.start()-50):m.end()+140]])
Q2=pd.DataFrame(hh,columns=Q.columns);save('qc/full_library_count_retrieval.csv',Q2)
print(len(Q2),Q2.doc_id.nunique(),Q2.union.value_counts().to_dict())
print(Q2[~Q2.union].head(45).to_string(index=False,max_colwidth=110))
print('\nRelevant existing count evidence')
for did in ['ZH-2B67AA1787','ZH-22288D1375','ZH-4807042AA2','ZH-1339832528','XH-5E402C7220','XH-A65F0F8AB9']:
 t=D[did]['body'];q=R[R.doc_id.eq(did)]
 print(did,q.groupby(['person_id','phase']).I.agg(['size','count','sum']).to_string())
 print(Q2[Q2.doc_id.eq(did)].snippet.str.slice(0,200).tolist()[:6])

# %% Cell 41
for d in ['ZH-C2FAAF586E','ZH-1FB52A56B3','ZH-5D6B4709C1','ZH-E014F03301','ZH-BC82B0150B','ZH-0BB66E87E6','ZH-2C3FDBA606']:
 t=raw[d]['body'];print('\n',d,raw[d]['title'],'\n',t[:2200])
print('\n480 summary list:',D['ZH-4807042AA2']['body'][:2000])
print('\nB7 rank rows',rd7('data/rank_mechanism_matrix.csv').columns.tolist())

# %% Cell 42
z2=zipfile.ZipFile(b/'B-v0.2.zip')
print([n for n in z2.namelist() if any(n.endswith('/'+s) for s in ['project.csv','article.csv','career_tasks.csv','credit.csv','assessment.csv','signal_observation_long.csv','skill_evidence_long.csv','project_demand_long.csv'])])
for n in ['inputs/project.csv','inputs/article.csv','data/project_demand_long.csv','data/skill_evidence_long.csv']:
 t=pd.read_csv(z2.open('B-v0.2/'+n),low_memory=False)
 print(n,t.shape,t.columns.tolist());print(t.head(1).to_string(index=False,max_colwidth=40)[:1500])

# %% Cell 43
PJ=pd.read_csv(z2.open('B-v0.2/inputs/project.csv'),low_memory=False)
print(PJ.source_type.value_counts().to_dict())
print(PJ[PJ.source_type.str.contains('official',na=False)][['doc_id','school','unit','track','degree','year_value','year_type','feature','value']].head(35).to_string(index=False,max_colwidth=75))
print('skill taxonomy',T.task_kind.value_counts().to_dict(),T.personal_evidence_state.value_counts().to_dict())
from collections import Counter
def arr(s):
 if pd.isna(s):return []
 try:return json.loads(s)
 except:return []
print('knowledge',Counter(x for s in T.knowledge for x in arr(s)))
print('operation',Counter(x for s in T.operations for x in arr(s)))
print('assess purpose',E.purpose.value_counts().to_dict(), 'knowledge',Counter(x for s in E.knowledge for x in arr(s)))
print('source text rows new',[(d,raw[d]['year'],raw[d]['author']) for d in ['ZH-2C3FDBA606','ZH-BC82B0150B','ZH-C2FAAF586E','ZH-E014F03301','ZH-5D6B4709C1','ZH-1FB52A56B3']])

# %% Cell 44
# Freeze source-backed count objects. No individual rows for anonymous applications.
extra=[]
def count_add(d,pid,phase,nlo,nhi,ilo,ihi,scope,quote,basis,include,domain,tier,unit='project_or_activity'):
 t=(D[d] if d in D else raw[d])['body'];s=t.find(quote);assert s>=0,(d,quote)
 extra.append(dict(portfolio_id='V9:C%03d'%(len(extra)+1),doc_id=d,person_id=pid,phase=phase,Nlo=nlo,Nhi=nhi,Ilo=ilo,Ihi=ihi,scope=scope,quote=quote,start=s,end=s+len(quote),basis=basis,include=include,domain=domain,tier=tier,unit=unit))
count_add('ZH-4807042AA2','V8:author:ZH-4807042AA2','summer',8,8,3,3,'closed_latest_named_list','中科大管统统计学学硕（未入营）','8项更新清单，候补入营计入；不含撤回的DSBA，故非完整全部曾提交项目',1,'mixed_math_finance','985')
count_add('ZH-2B67AA1787','B:P01:main','summer',25,35,10,35,'approx_total_scenario','大概报了30个左右，未入营太多就不记录了','25/30/35为分析情景，不是原文区间；十个正例列表仅下界；另做正例完整情景',0,'mixed_math_CS_other','985')
count_add('XH-5E402C7220','M01-A-v0.2:XH-5E402C7220:P001','cycle',23,np.nan,11,11,'positive_list_complete_scenario','简要经历如下，没有入的营更多','条件：列出的11次邀请完整，且更多未入=至少12；开上界；全为0701意向',0,'math_intent','non_211')
count_add('XH-A65F0F8AB9','B:P08:main','summer',2,np.nan,1,1,'open_denominator','最终我只收到了一所211的夏令营入营','N至少2（多所），K=1；方向及具体学校未确认',0,'unknown','non_211','school')
count_add('ZH-C2FAAF586E','V9:author:ZH-C2FAAF586E','summer',7,7,0,0,'exact_count_only','投了七所，全被拒了','第一人称、双非、专业第二；本科主修和目标未明；不当作数学项目',1,'unknown','non_211','school')
count_add('ZH-E014F03301','V9:author:ZH-E014F03301','summer',2,2,2,2,'exact_count_only','今年一共报了两个夏令营，两个都在面试的时候被刷，又都被捞（替补）','两次实际面试蕴含I=1；不能当最终录取，专业未知',1,'unknown','unknown','activity')
count_add('ZH-1FB52A56B3','V9:author:ZH-1FB52A56B3','summer',7,7,4,7,'interval_count_only','投了7所c9，目前已拿到4优营，2个还未开营，1个因为冲突和个人意愿我自己鸽了','K至少4，余三项未明确阶段；进行中快照；不当终局失败',0,'unknown','unknown','school')
count_add('ZH-5D6B4709C1','V9:author:ZH-5D6B4709C1','summer',24,25,4,4,'conflicting_report_scenario','24所学校入了4所，被拒了 21所','24≠4+21；N24或25为替代情景，不当确切总数，语言类',0,'language','non_211','school')
XC=pd.DataFrame(extra);save('inputs/new_count_constraints.csv',XC)
# Inherited scope compatibility: some I values not comparable to actual institutions. Keep all constraints and explicitly select.
CS=C.copy();CS['basis']='inherited_B6_count_constraints';CS['include']=CS.model_inv.eq(1).astype(int)
CS['unit']=np.where(CS.scope.str.startswith('school_total'),'school','project_or_activity')
CS['domain']='mixed_or_unknown';CS['tier']=CS.person_id.map(R.drop_duplicates('person_id').set_index('person_id').tier).fillna('unknown')
CS.loc[CS.portfolio_id.isin(['V5:P002','V5:P004','V5:P015']),'include']=0
CS.loc[CS.portfolio_id.eq('V5:P003'),'include']=0 # approx scenario only
CS.loc[CS.portfolio_id.eq('V5:P014'),'include']=0 # open denominator
CS.loc[CS.portfolio_id.eq('V5:P008'),'include']=1 # interval bound explicitly covers three unknowns, contributes no extra likelihood if all unknown allowed
CS.loc[CS.portfolio_id.eq('V5:P013'),'include']=1
CS=pd.concat([CS,XC],ignore_index=True,sort=False)
# Use all phase counts for portfolio bounds; distinguish full exact and conditional.
rows=[];links=[]
for c in CS.itertuples():
 d=R[R.person_id.eq(c.person_id)].copy()
 if c.phase!='cycle':d=d[d.phase.eq(c.phase)]
 if c.portfolio_id=='V9:C001':d=d[~d.v8_gate_basis.eq('withdrawal_timing_unclear')]
 for q in d.itertuples():
  links.append(dict(portfolio_id=c.portfolio_id,event_id=q.event_id,I=q.I,F=q.F_point,A=q.A_point,math_scope=q.math_scope,v8_dir=q.v8_dir,target_group=q.target_group))
 a=int(d.I.eq(1).sum());f=int(d.I.eq(0).sum());u=int(d.I.isna().sum());n=len(d)
 rows.append(dict(portfolio_id=c.portfolio_id,person_id=c.person_id,doc_id=c.doc_id,phase=c.phase,tier=c.tier,scope=c.scope,unit=c.unit,include=int(c.include),Nlo=c.Nlo,Nhi=c.Nhi,Ilo=c.Ilo,Ihi=c.Ihi,n_named=n,yes=a,no=f,unknown=u,math_named=int(d.math_scope.eq('core').sum()),math_yes=int((d.math_scope.eq('core')&d.I.eq(1)).sum()),math_no=int((d.math_scope.eq('core')&d.I.eq(0)).sum()),math_unknown=int((d.math_scope.eq('core')&d.I.isna()).sum())))
PC=pd.DataFrame(rows);PL=pd.DataFrame(links);save('data/portfolio_constraints.csv',CS);save('data/portfolio_links.csv',PL);save('data/portfolio_observed_counts.csv',PC)
print(PC[['portfolio_id','tier','scope','Nlo','Nhi','Ilo','Ihi','n_named','yes','no','unknown','include']].to_string(index=False))
# preserve full relevant source texts as new increments
write('inputs/new_reviewed_sources.jsonl','\n'.join(json.dumps(raw[d],ensure_ascii=False) for d in ['ZH-C2FAAF586E','ZH-E014F03301','ZH-1FB52A56B3','ZH-5D6B4709C1','ZH-BC82B0150B','ZH-2C3FDBA606','ZH-0BB66E87E6'])+'\n')

# %% Cell 45
boundcode=r'''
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
     if nm:z.append((km/nm,nm,km))
 if not z:return (np.nan,np.nan,0,0,0,0)
 return (min(x[0] for x in z),max(x[0] for x in z),min(x[1] for x in z),max(x[1] for x in z),min(x[2] for x in z),max(x[2] for x in z))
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
'''
save('data/math_core_frozen.csv',K);save('data/all_named_frozen.csv',R)
write('analysis/run_bounds.py',boundcode)
exec(compile(boundcode,str(r/'analysis/run_bounds.py'),'exec'),{'__file__':str(r/'analysis/run_bounds.py')})

# %% Cell 46
# Fix count extrema: include feasible zero-math allocations, conditional proportion undefined there.
# The corner evaluation suffices for ratios but counts need include zero; store explicit zero feasibility.
initial=r/'analysis/portfolio_sharp_bounds.csv'
shutil.copy2(initial,r/'analysis/portfolio_sharp_bounds_initial.csv')
boundcode=boundcode.replace('if nm:z.append((km/nm,nm,km))','z.append((km/nm if nm else np.nan,nm,km))').replace('min(x[0] for x in z),max(x[0] for x in z)','np.nanmin([x[0] for x in z]) if any(np.isfinite(x[0]) for x in z) else np.nan,np.nanmax([x[0] for x in z]) if any(np.isfinite(x[0]) for x in z) else np.nan')
write('analysis/run_bounds.py',boundcode)
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 exec(compile(boundcode,str(r/'analysis/run_bounds.py'),'exec'),{'__file__':str(r/'analysis/run_bounds.py')})
print(pd.read_csv(initial).query("portfolio_id in ['V5:P005','V5:P006','V9:C005','V9:C003']")[['portfolio_id','N_scenario','assume_all_math','math_I_lo','math_I_hi','math_N_lo','math_N_hi']].to_string(index=False))
print(pd.read_csv(r/'analysis/selection_tipping_points.csv').query('rival_selection_ratio==1').to_string(index=False))

# %% Cell 47
# Count model input: fixed-N full-count objects including interval outcomes.
# These are selected complete/partially identified reported portfolios, not population observations.
from scipy.optimize import minimize
from scipy.special import expit,logsumexp,gammaln,betaln,logit
P=PC[PC.include.eq(1)&PC.Nlo.eq(PC.Nhi)&PC.Ilo.notna()&PC.Ihi.notna()].copy()
print('main fixed N bag',len(P),'people',P.person_id.nunique(),'total N',P.Nlo.sum(),'named known',(P.yes+P.no).sum())
print(P[['portfolio_id','person_id','tier','phase','Nlo','Ilo','Ihi','yes','no']].to_string(index=False))
# use all actual 1026 named as an exploratory separate evidence channel, not a duplicate bag likelihood.
# For portfolio-only comparison, fit on same set of person-phase objects; use count-only when available.
save('data/count_model_bags.csv',P)
print('rank source B7')
F7=rd7('data/fused_person_phase_features.csv')
cols=['person_id','phase','rank_pct_lo','rank_pct_hi','a_rank_lo','a_rank_hi','a_rank_proxy','a_rank_grade','a_rank_composite','academic.rank_pct__scope','academic.rank_pct__measurement_status','academic.rank_pct__time_status','cet6_lo','cet6_hi','a_cet_lo','a_cet_hi','a_cet_proxy']
print(F7[F7.person_id.isin(K.person_id)][cols].head(25).to_string(index=False,max_colwidth=20))

# %% Cell 48
countcode=r'''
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
'''
write('analysis/run_count_models.py',countcode)
exec(compile(countcode,str(r/'analysis/run_count_models.py'),'exec'),{'__file__':str(r/'analysis/run_count_models.py')})

# %% Cell 49
ART=pd.read_csv(z2.open('B-v0.2/inputs/article.csv'),low_memory=False)
cols=['application_event','selection_mechanism','assessment_content','mentor_screen_task','mentor_positive','mentor_no_slot','mentor_commitment_change','academic_signal','research_contribution','training_environment','theoretical_content','statistical_computational_content','engineering_implementation','actual_work_task','occupational_skill_requirement','industry_interface','career_event','choice_tradeoff','direction_transition']
print(ART[cols].stack().value_counts(dropna=False))
print(ART.genre_label.value_counts().to_string())
print(ART.genre.value_counts().to_string())
print(ART.narrative_cluster.nunique(),ART.group_id.nunique())
print('task pair states',rd7('inputs/V11/action_knowledge_pairs.csv').groupby(['kind','state']).size().to_string())
print('B6 semantic families',S.groupby(['layer','family']).size().to_string())

# %% Cell 50
# Inspect task contexts, not just vocabulary.
print(E.groupby(['purpose','school','program'],dropna=False).size().sort_values(ascending=False).head(45).to_string())
print(T.groupby(['task_kind','personal_evidence_state','period'],dropna=False).size().to_string())
print(rd7('data/v11_task_person_links.csv').columns.tolist())
print(rd7('data/v11_work_task_evidence.csv').columns.tolist())
print(rd7('data/development_transition_relation.csv').shape, rd7('data/development_transition_relation.csv').columns.tolist())

# %% Cell 51
# Freeze the document-level report matrix, explicitly not a capability matrix.
ART0=ART.sort_values('body_chars',ascending=False).drop_duplicates('narrative_cluster').copy()
AM=ART0[['doc_id','group_id','narrative_cluster','genre','platform','body_chars']].copy()
for c in cols if False else []:pass
dims=['application_event','selection_mechanism','assessment_content','mentor_screen_task','mentor_positive','mentor_no_slot','mentor_commitment_change','academic_signal','research_contribution','training_environment','theoretical_content','statistical_computational_content','engineering_implementation','actual_work_task','occupational_skill_requirement','industry_interface','career_event','choice_tradeoff','direction_transition']
AM[dims]=(ART0[dims]=='reported').astype(int)
save('data/document_report_indicator_matrix.csv',AM)
# Knowledge and operation mapping for all 145 task cards and 275 assessment task reports.
knowledge_map={
 'calculus':'math_foundations','mathematical_analysis':'math_foundations','linear_algebra':'math_foundations','functional_analysis':'math_foundations','mathematics':'math_foundations','geometry':'math_foundations','logic':'math_foundations',
 'probability':'probability_statistics','statistics':'probability_statistics','stat_inference':'probability_statistics','regression':'probability_statistics','causal_design':'probability_statistics','stochastic_process':'probability_statistics','time_series':'probability_statistics','epidemiology':'probability_statistics',
 'ode_pde':'numerical_scientific','stochastic_pde':'numerical_scientific','discretization':'numerical_scientific','linear_solver':'numerical_scientific','numerical_math':'numerical_scientific','sampling_mc':'numerical_scientific','simulation':'numerical_scientific',
 'optimization':'optimization','constrained_optimization':'optimization','gradient':'optimization','policy_opt':'optimization','matrix_factorization':'optimization',
 'ml':'machine_learning','deep_learning':'machine_learning','cv':'machine_learning','gnn':'machine_learning','nlp':'machine_learning','rl':'machine_learning','generation':'machine_learning','llm':'machine_learning','transformer':'machine_learning','segmentation':'machine_learning','semi_supervised':'machine_learning','diffusion':'machine_learning','agent':'machine_learning','generalization':'machine_learning','information_extraction':'machine_learning','retrieval':'machine_learning',
 'programming':'coding_algorithms','data_structures':'coding_algorithms','graph':'coding_algorithms','complexity':'coding_algorithms','computing':'coding_algorithms',
 'software_systems':'engineering_systems','deployment':'engineering_systems','network':'engineering_systems','compiler':'engineering_systems','security':'engineering_systems','robotics':'engineering_systems','circuit':'engineering_systems','digital_circuit':'engineering_systems','layout':'engineering_systems','control':'engineering_systems','signal':'engineering_systems',
 'data_pipeline':'data_workflow','data_method':'data_workflow','validation':'research_validation','experiment_design':'research_validation','research_method':'research_validation',
 'literature':'research_communication','writing':'research_communication','communication':'research_communication',
 'finance':'finance_business','portfolio_risk':'finance_business','market_microstructure':'finance_business','business':'finance_business','biomed':'domain_science','physics':'domain_science'
}
operation_map={}
for fam,ops in {'learn_read':'study read learn_context review','reason_explain':'explain derive prove solve calculate analyze discuss method_reasoning',
'implement_integrate':'implement integrate develop configure debug','model_design':'design model propose select_problem research select',
'evaluate_validate':'experiment evaluate validate compare diagnose test backtest estimate fit simulate predict',
'optimize_tune':'optimize tune train','communicate_write':'write submit elicit general_communication present translate',
'deploy_operate':'deploy monitor','coordination':'lead assist organize','other':'attempt stop compete revise rank'}.items():
 for op in ops.split():operation_map[op]=fam
# retain fine labels and their family mapping; unrecognized explicitly mapped other not deleted
taskrows=[]
for t in T.itertuples():
 taskrows.append(dict(unit_id=t.task_id,source_unit=t.parent_id,doc_id=t.thread_id,person_id=t.person_id,context=t.task_kind,state=t.personal_evidence_state,period=t.period,school=np.nan,program=np.nan,description=t.label,knowledge=t.knowledge,operations=t.operations,evidence=t.evidence_id,origin='V11_task_cards'))
for t in E.itertuples():
 taskrows.append(dict(unit_id=t.task_id,source_unit=t.session_id,doc_id=t.thread_id,person_id=t.person_id,context='assessment_'+str(t.purpose),state='reported_demand_not_response',period=t.batch,school=t.school,program=t.program,description=t.description,knowledge=t.knowledge,operations=t.operations,evidence=t.evidence_ids,origin='V11_exam_tasks'))
TM=pd.DataFrame(taskrows)
TM['group_unit']=TM.origin+'|'+TM.source_unit.fillna(TM.unit_id)
TM['context_group']=np.select([TM.context.str.startswith('assessment_'),TM.context.eq('assessment'),TM.context.eq('demand'),TM.context.eq('work'),TM.context.eq('training'),TM.context.eq('research')],['exam_demand','assessment_person','job_demand','work','training','research'],default='scope_or_third_party')
kf=sorted(set(knowledge_map.values())|{'unmapped_knowledge'});of=sorted(set(operation_map.values())|{'unmapped_operation'})
for f in kf:TM['K_'+f]=TM.knowledge.map(lambda x:int(f in {knowledge_map.get(j,'unmapped_knowledge') for j in arr(x)}))
for f in of:TM['O_'+f]=TM.operations.map(lambda x:int(f in {operation_map.get(j,'unmapped_operation') for j in arr(x)}))
TM['explicit_execution']=TM.state.eq('execution')
save('data/task_semantic_indicator_matrix.csv',TM)
save('inputs/knowledge_crosswalk.csv',[dict(fine=k,family=v) for k,v in knowledge_map.items()])
save('inputs/operation_crosswalk.csv',[dict(fine=k,family=v) for k,v in operation_map.items()])
print('document matrix',AM.shape,'task matrix',TM.shape)
print('group units',TM.groupby('context_group').agg(tasks=('unit_id','size'),units=('group_unit','nunique'),docs=('doc_id','nunique'),execution=('explicit_execution','sum')).to_string())
print('unmapped knowledge',Counter(j for v in TM.knowledge for j in arr(v) if j not in knowledge_map))
print('unmapped operations',Counter(j for v in TM.operations for j in arr(v) if j not in operation_map))

# %% Cell 52
# Refine operation crosswalk based on uncovered labels; retain replication as distinct operation.
operation_map.update({'technical_communication':'communicate_write','conditions_or_counterexample':'reason_explain','implementation_or_code':'implement_integrate','definition_or_concept':'reason_explain','replicate':'replicate_adapt','calculation':'reason_explain','adapt':'replicate_adapt','proof_or_derivation':'reason_explain','guided_reasoning':'reason_explain'})
of=sorted(set(operation_map.values())|{'unmapped_operation'})
for f in of:TM['O_'+f]=TM.operations.map(lambda x:int(f in {operation_map.get(j,'unmapped_operation') for j in arr(x)}))
save('data/task_semantic_indicator_matrix.csv',TM);save('inputs/operation_crosswalk.csv',[dict(fine=k,family=v) for k,v in operation_map.items()])
# Fit regularized Bernoulli low-rank report model on historical semantic dimensions.
# Test held-out document groups, measuring only the visible subset of semantic cells for each new document.
factorcode=r'''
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
'''
write('analysis/run_report_factors.py',factorcode)
import subprocess,sys
pf=subprocess.Popen([sys.executable,str(r/'analysis/run_report_factors.py')],stdout=open(r/'analysis/report_factor_execution.log','w'),stderr=subprocess.STDOUT)
print('Factor computation launched',pf.pid)

# %% Cell 53
print('factor status',pf.poll())
if pf.poll() is not None: print((r/'analysis/report_factor_execution.log').read_text()[-1000:])
print('B7 task links')
TL=rd7('data/v11_task_person_links.csv')
print(TL[['B_person','task_kind','personal_evidence_state','period','actual_action','own_role','label']].head(12).to_string(index=False,max_colwidth=70))
print('B6 canonical timing',S.groupby(['layer','timing','state']).size().to_string()[:5000])
print('exam links',rd7('data/v3_assessment_event_links.csv').columns.tolist())
print('E sample session IDs',E[['session_id','thread_id','school','program','purpose']].drop_duplicates().head(20).to_string(index=False))
print('B7 assessment relation',rd7('data/assessment_requirement_edges.csv').head(6).to_string(index=False,max_colwidth=70))

# %% Cell 54
# Construct interval-aware phase measurements with source scope/provenance preserved.
F7=rd7('data/fused_person_phase_features.csv')
phcols=['person_id','phase','rank_pct_lo','rank_pct_hi','a_rank_lo','a_rank_hi','academic.rank_pct__scope','academic.rank_pct__measurement_status','academic.rank_pct__time_status','cet6_lo','cet6_hi','a_cet_lo','a_cet_hi','language.CET6.score__time_status']
phcols=[x for x in phcols if x in F7]
q=F7[phcols].drop_duplicates()
# Some duplicated stage records are same-person alternative observations. Use conservative hull, not row order.
def hull(d,lc,hc,minimum,maximum):
 intervals=[]
 for l,h in zip(d[lc],d[hc]):
  if pd.isna(l) and pd.isna(h):continue
  l=minimum if pd.isna(l) else l;h=maximum if pd.isna(h) else h
  if minimum<=l<=h<=maximum:intervals.append((l,h))
 return (min(x[0] for x in intervals),max(x[1] for x in intervals)) if intervals else (np.nan,np.nan)
P9=[]
for (pid,ph),d in q.groupby(['person_id','phase']):
 r0=hull(d,'rank_pct_lo','rank_pct_hi',0,100);r1=hull(d,'a_rank_lo','a_rank_hi',0,100)
 e0=hull(d,'cet6_lo','cet6_hi',0,710);e1=hull(d,'a_cet_lo','a_cet_hi',0,710)
 # union sources as an uncertainty hull, rather than assuming comparable grade/composite ranks.
 def union_bounds(x,y):
  a=[v for v in [x,y] if np.isfinite(v[0])]
  return (min(v[0] for v in a),max(v[1] for v in a)) if a else (np.nan,np.nan)
 lo,hi=union_bounds(r0,r1);elo,ehi=union_bounds(e0,e1)
 sc='|'.join(sorted(set(d['academic.rank_pct__scope'].dropna().astype(str))))
 tm='|'.join(sorted(set(d['academic.rank_pct__time_status'].dropna().astype(str))))
 P9.append(dict(person_id=pid,phase=ph,rank_lo9=lo,rank_hi9=hi,cet_lo9=elo,cet_hi9=ehi,rank_scope9=sc,rank_time9=tm,rank_B_lo=r0[0],rank_B_hi=r0[1],rank_A_lo=r1[0],rank_A_hi=r1[1],cet_B_lo=e0[0],cet_B_hi=e0[1],cet_A_lo=e1[0],cet_A_hi=e1[1],basis='B7_phase_interval_hull'))
P9=pd.DataFrame(P9)
K9=K.merge(P9,on=['person_id','phase'],how='left',validate='many_to_one')
# Reread B8 new direct observations. Bounds: approximate rank retained as proxy only; "前6%" is upper bound.
ST=read8('inputs/math_stage_semantic_increment.csv')
print(ST[['doc_id','phase','field','value','quote']].to_string(index=False,max_colwidth=55))
for a in ST.itertuples():
 sel=K9.doc_id.eq(a.doc_id)&K9.phase.eq(a.phase)&K9.source_id.eq(a.doc_id)
 if a.field=='cet_score':
  K9.loc[sel,['cet_lo9','cet_hi9']]=a.value
 elif a.field=='cet_lower':
  K9.loc[sel,'cet_lo9']=a.value;K9.loc[sel,'cet_hi9']=710
 elif a.field=='rank_pct':
  if '前6%' in a.quote:
   K9.loc[sel,'rank_lo9']=0.;K9.loc[sel,'rank_hi9']=6.
  elif '6/35' in a.quote:
   K9.loc[sel,['rank_lo9','rank_hi9']]=a.value
# New stage profile exact 4/35, explicit first ordinal + CET 550; approximate rank "10%左右" not exact.
np8=read8('inputs/new_source_profiles.csv')
for a in np8.itertuples():
 sel=K9.person_id.eq(a.person_id)&K9.phase.eq('summer')
 if a.period in ['summer_report','summer_approx']:
  if a.doc_id=='ZH-AA1C06B328':K9.loc[sel,['rank_lo9','rank_hi9']]=a.rank_pct
  if pd.notna(a.cet):K9.loc[sel,['cet_lo9','cet_hi9']]=a.cet
  elif pd.notna(a.cet_lo):
   K9.loc[sel,'cet_lo9']=a.cet_lo;K9.loc[sel,'cet_hi9']=710
def rankstate(lo,hi,t,proxy):
 if pd.isna(lo) or pd.isna(hi):return 'proxy_only' if pd.notna(proxy) else 'unmeasured'
 if hi<=t:return 'certain_top'
 if lo>t:return 'certain_below'
 return 'straddles'
def cetstate(lo,hi,t,proxy):
 if pd.isna(lo) or pd.isna(hi):return 'proxy_only' if pd.notna(proxy) else 'unmeasured'
 if lo>=t:return 'certain_pass'
 if hi<t:return 'certain_fail'
 return 'straddles'
for v in [2,5,10,15]:
 K9['rank_band'+str(v)]=[rankstate(l,h,v,p) for l,h,p in zip(K9.rank_lo9,K9.rank_hi9,K9.rank_pct_stage)]
for v in [425,500,550]:
 K9['cet_band'+str(v)]=[cetstate(l,h,v,p) for l,h,p in zip(K9.cet_lo9,K9.cet_hi9,K9.cet_score_stage)]
K9['rank_ordinal_state']=np.where(K9.rank_first_stage.eq(1),'first',np.where(K9.rank_first_stage.eq(0),'not_first','unmeasured'))
K9['rank_interval_width']=K9.rank_hi9-K9.rank_lo9;K9['cet_interval_width']=K9.cet_hi9-K9.cet_lo9
K9['rank_category']=K9.rank_band5+'|'+K9.rank_band15
K9['cet_category']=K9.cet_band425+'|'+K9.cet_band500
save('data/person_phase_interval_sources.csv',P9);save('data/math_interval_features.csv',K9)
print('interval coverage:')
for c in ['rank_band2','rank_band5','rank_band15','cet_band425','cet_band500','cet_band550','rank_ordinal_state']:
 print(c, K9.groupby(c).agg(events=('event_id','size'),people=('person_id','nunique')).to_dict('index'))
# Save inherited fold assignments and exact B8 predictions for paired validation
OP=read8('analysis/model_oof_predictions.csv')
fold=OP[(OP.dataset=='core')&(OP.model=='context')][['seed','fold','event_id','person_id','cvgroup','y','p']].copy()
save('data/inherited_core_folds.csv',fold)

# %% Cell 55
hiercode=r'''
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
'''
write('analysis/run_hierarchical.py',hiercode)
phier=subprocess.Popen([sys.executable,str(r/'analysis/run_hierarchical.py')],stdout=open(r/'analysis/hierarchical_execution.log','w'),stderr=subprocess.STDOUT)
print('Started hierarchical fits',phier.pid)

# %% Cell 56
print('hier status',phier.poll())
if phier.poll() is not None: print((r/'analysis/hierarchical_execution.log').read_text()[-5000:])
fm=pd.read_csv(r/'analysis/factor_holdout_metrics.csv')
load3=pd.read_csv(r/'analysis/factor_rank3_loadings.csv')
print('rank3 loadings')
for c,d in load3.groupby('component'):print(c,d.assign(absload=d.loading.abs()).sort_values('absload',ascending=False)[['dimension','loading']].head(7).round(3).to_string(index=False))
print('factor diag',pd.read_csv(r/'analysis/factor_fit_diagnostics.csv')[['fit_converged','infer_converged']].value_counts())
# Compare paired held cell losses within document and bootstrap by doc group, fixed predictions.
fp=pd.read_csv(r/'analysis/factor_holdout_predictions.csv')
fpa=fp.assign(loss=-(fp.y*np.log(fp.p.clip(1e-9,1-1e-9))+(1-fp.y)*np.log((1-fp.p).clip(1e-9,1-1e-9))))
fpa=fpa.pivot(index=['seed','doc_id','group_id','dimension'],columns='rank',values='loss').reset_index()
bs=[];rng=np.random.default_rng(826)
for seed,d in fpa.groupby('seed'):
 for k in [1,2,3,4]:
  t=d.assign(gain=d[0]-d[k]).groupby('group_id').gain.agg(['sum','count']).to_numpy()
  ix=rng.integers(len(t),size=(2000,len(t)));v=t[ix].sum(1);s=v[:,0]/v[:,1]
  bs.append([seed,k,(d[0]-d[k]).mean(),*np.quantile(s,[.025,.975])])
save('analysis/factor_paired_group_bootstrap.csv',pd.DataFrame(bs,columns=['seed','rank','gain','lo','hi']))
print(pd.DataFrame(bs,columns=['seed','rank','gain','lo','hi']).round(4).to_string(index=False))
# Subspace alignment (rank-3 projection invariant to rotation).
foldload=pd.read_csv(r/'analysis/factor_fold_loadings.csv')
M=load3.pivot(index='dimension',columns='component',values='loading').to_numpy()
align=[]
for (seed,fold),x in foldload[foldload['rank'].eq(3)].groupby(['seed','fold']):
 v=x.pivot(index='dimension',columns='component',values='loading').to_numpy()
 s=np.linalg.svd(M.T@v,compute_uv=False)
 align.append([seed,fold,*s])
save('analysis/factor_subspace_alignment.csv',pd.DataFrame(align,columns=['seed','fold','cos1','cos2','cos3']))
print('rank3 principal-angle cosines',np.round(np.array(align)[:,2:].min(0),3),np.round(np.array(align)[:,2:].mean(0),3))

# %% Cell 57
# Quantitative diagnostics: paired grouped losses, numeric quadrature and report-factor stability.
HM=pd.read_csv(r/'analysis/hierarchical_metrics.csv');HD=pd.read_csv(r/'analysis/hierarchical_fit_diagnostics.csv')
HP=pd.read_csv(r/'analysis/hierarchical_oof_predictions.csv')
print('quadrature',pd.read_csv(r/'qc/quadrature_check.csv').to_string(index=False))
print('fits',HD.groupby('model').agg(n=('model','size'),converged=('converged','sum'),train_n_min=('train_n','min'),train_n_max=('train_n','max'),sigma_mean=('sigma_person','mean')).round(4).to_string())
pv=HP.pivot(index=['seed','event_id','person_id','cvgroup','y'],columns='model',values='p').reset_index()
rng=np.random.default_rng(920)
bs=[]
for seed,d in pv.groupby('seed'):
 for a,c in [('B8_context','hier_context'),('B8_context','hier_interval'),('B8_context','hier_full_library'),('pooled_context','hier_context'),('hier_context','hier_interval'),('hier_proxy','hier_interval'),('hier_context','hier_full_library')]:
  def ll(p):return -(d.y*np.log(p.clip(1e-8,1-1e-8))+(1-d.y)*np.log((1-p).clip(1e-8,1-1e-8)))
  x=d[['person_id','cvgroup']].assign(diff=ll(d[a])-ll(d[c])).groupby(['cvgroup','person_id']).diff.mean().reset_index()
  t=x.groupby('cvgroup')['diff'].agg(['sum','count']).to_numpy();ix=rng.integers(len(t),size=(2000,len(t)));s=t[ix].sum(1);v=s[:,0]/s[:,1]
  bs.append([seed,a,c,x['diff'].mean(),*np.quantile(v,[.025,.975])])
HB=pd.DataFrame(bs,columns=['seed','baseline','challenger','gain','lo','hi']);save('analysis/hierarchical_paired_bootstrap.csv',HB)
print(HB.round(4).to_string(index=False))
M7=rd7('data/new_mechanism_observations.csv'); ML=rd7('data/mechanism_event_links.csv')
print('mechanism links',ML.shape,ML.columns.tolist())
print(ML[['doc_id','mechanism','action','target','evidence_kind']].to_string(index=False,max_colwidth=55))
print('stage', K[K.I.eq(1)][['F_point','A_point','E_point','offer']].agg(['count','sum']).to_string())

# %% Cell 58
exec(In[57].replace(".groupby(['cvgroup','person_id']).diff.mean()",".groupby(['cvgroup','person_id'])['diff'].mean()"))

# %% Cell 59
print(ML[['doc_id','mechanism','action','target','prior_kind','I','F','A']].to_string(index=False,max_colwidth=60))
print('stage', K[K.I.eq(1)][['F_point','A_point','E_point','offer']].agg(['count','sum']).to_string())
print('gate contradictions',K[(K.I.eq(0))&(K.A_point.eq(1)|K.F_point.eq(1))][['doc_id','event_id','school','I','F_point','A_point']].to_string(index=False))
print('program demand known directions',rd7('data/assessment_requirement_edges.csv').merge(K[['event_id','track','target_math_stats','school_key','doc_id']],on='event_id',suffixes=('','_r')).groupby('track').size().to_dict())

# %% Cell 60
# Map the actual semantic demand reports to named programs, without treating an exam prompt as ability.
AE=rd7('data/assessment_requirement_edges.csv')
AE=AE.merge(R[['event_id','school_key','target_math_stats','math_scope','track','phase','source_year','person_id','I','A_point','F_point']],on='event_id',how='left',validate='many_to_one')
print('mapped exam edges',AE.event_id.nunique(),AE.person_id.nunique(),AE.groupby(['math_scope','target_math_stats'],dropna=False).size().to_dict())
print('work task labels')
print(T[T.task_kind.eq('work')][['thread_id','label','knowledge','operations','personal_evidence_state']].to_string(index=False,max_colwidth=75))
print('prior demand B2',PJ[PJ.feature_group.eq('assessment')].track.value_counts().to_dict())
DP=pd.read_csv(z2.open('B-v0.2/data/project_demand_long.csv'),low_memory=False)
print(DP.skill.value_counts().to_dict(),DP.track.value_counts().to_dict())
print('TL pre',TL[(TL.period.eq('before_summer'))&TL.actual_action.eq(True)][['B_person','task_id','task_kind','label','own_role','personal_evidence_state','knowledge']].to_string(index=False,max_colwidth=70))
typed=rd6('inputs/typed_semantic_matrix.csv')
print('typed pre',typed[typed.timing.isin(['pre_cycle_context','before_pre_context'])][['person_id','layer','family','operation','state','own_performed','quote']].to_string(index=False,max_colwidth=80))

# %% Cell 61
# Continue from the frozen B-v0.9 semantic inputs: separate demand, executed action, and observation scope.
print("Available", len(R),len(K),len(TM),len(AE),len(TL))
print("AE fields",list(AE.columns))
print("TM fields",list(TM.columns))
print("pair cols",rd7('inputs/V11/action_knowledge_pairs.csv').columns.tolist())
print("R direction",R.v8_dir.value_counts(dropna=False).to_dict())
print("ML",ML.columns.tolist())
print("working",r, len(list(r.rglob('*'))))

# %% Cell 62
print(AE[['source','actual_participation','A_point','F_point']].value_counts(dropna=False).head(22))
print(TM.groupby(['context_group','explicit_execution']).size())
pairs=rd7('inputs/V11/action_knowledge_pairs.csv')
print(pairs[['kind','state']].value_counts())
print(pairs.head(5).to_string(index=False))
print(TL[['period','actual_action','own_role','B_person']].head(15).to_string(index=False))
print("stage",K.I.value_counts(dropna=False).to_dict())
print("mechanism",ML[['mechanism','action','prior_kind','I','F','A']].to_string(index=False,max_rows=25))

# %% Cell 63
# A second semantic representation: report-unit skill indicators, and separately attested action–knowledge pairs.
# Preserve group and source identities; never equate a requirement or discussion with personal mastery.
print("knowledge_map",knowledge_map)
print("op map",operation_map)
print("arr",arr(AE.knowledge.dropna().iloc[0]))
print("year",R.source_year.value_counts(dropna=False).head(10))
print("TL cols",TL.columns.tolist())

# %% Cell 64
print(AE[['knowledge','operations','description','english']].sample(8,random_state=5).to_string(index=False))
print(TL[TL.period.eq('before_summer') & TL.actual_action][['task_id','B_person','label','personal_evidence_state','knowledge','operations','own_role']].to_string(index=False))
print("rank factors examples")
fs=pd.read_csv(r/'analysis/factor_rank3_scores.csv'); print(fs.columns.tolist())
print(fs.head(2).to_string(index=False))

# %% Cell 65
# Auditable semantic profile inputs: same document/role counted once, no multiplication by task rows.
rf=R[['event_id','v8_dir','v8_effect']].drop_duplicates('event_id')
a=AE.merge(rf,on='event_id',how='left')
a=a[a.A_point.eq(1)&a.F_point.eq(1)&~a.actual_participation.eq(False)].copy()
a['domain']=a.v8_dir.map({'math':'math','stats':'stats','biostatistics':'stats','CS':'CS_AI','AI':'CS_AI','CS_AI':'CS_AI'})
a=a[a.domain.notna()].copy()
basefamilies=sorted(set(knowledge_map.values()))
def fams(s):
    return {knowledge_map[x] for x in arr(s) if x in knowledge_map}
drows=[]
for (doc,school,dom),x in a.groupby(['doc_id','school_key','domain']):
    ks=set().union(*(fams(v) for v in x.knowledge))
    if x.theory.eq(1).any(): # generic theory is not necessarily a specific math subject
        pass
    if x.coding.eq(1).any(): ks.add('coding_algorithms')
    if x.research.eq(1).any(): ks.add('research_validation')
    if x.english.eq(1).any(): ks.add('english')
    drows.append(dict(doc_id=doc,report_unit=doc+'|'+str(school)+'|'+dom,role='exam_'+dom,school_key=school,source_year=x.source_year.min(),event_ids=';'.join(sorted(set(x.event_id))),n_rows=len(x),**{k:int(k in ks) for k in basefamilies+['english']}))
demand=pd.DataFrame(drows)
srows=[]
for (doc,role),x in TM[TM.context_group.isin(['training','research','work','job_demand']) & (TM.explicit_execution | TM.context_group.eq('job_demand'))].groupby(['doc_id','context_group']):
    ks={k[2:] for k in TM.columns if k.startswith('K_') and x[k].eq(1).any()}
    srows.append(dict(doc_id=doc,report_unit=doc+'|'+role,role=role,school_key='',source_year=np.nan,event_ids='',n_rows=len(x),**{k:int(k in ks) for k in basefamilies+['english']}))
profile=pd.concat([demand,pd.DataFrame(srows)],ignore_index=True)
save('data/semantic_role_report_units.csv',profile)
save('data/linked_exam_demand_rows.csv',a)
# Pooled document x role to avoid multiple program reports within a long post receiving more weight.
fams0=basefamilies # English separated: not comparable to knowledge families in action coding
pr=profile.groupby(['doc_id','role'],as_index=False)[fams0+['english']].max()
save('data/semantic_role_doc_matrix.csv',pr)
print("profile units and distinct docs")
print(profile.groupby('role').agg(units=('report_unit','size'),docs=('doc_id','nunique')).to_string())
print(pr.groupby('role')[fams0].agg('sum').T.to_string())
# Pair analysis uses only explicitly selected pairs, not Cartesian product.
pa=pairs[pairs.state.eq('execution')].copy()
pa['knowledge_family']=pa.knowledge.map(knowledge_map).fillna('unmapped')
pa['operation_family']=pa.operation.map(operation_map).fillna('unmapped')
save('data/attested_action_pairs.csv',pa)
pair_count=pa.drop_duplicates(['thread_id','kind','knowledge_family','operation_family']).groupby(['kind','knowledge_family','operation_family']).size().reset_index(name='documents')
save('analysis/action_pair_document_counts.csv',pair_count)
print("top pairs")
print(pair_count.sort_values(['kind','documents'],ascending=[True,False]).groupby('kind').head(5).to_string(index=False))
# Link pre-summer executed activity to separately reported earlier same-school same-domain demand.
pre=TL[TL.period.eq('before_summer') & TL.actual_action & TL.personal_evidence_state.eq('execution')].copy()
prepa=pa.merge(pre[['task_id','B_person','own_role','validated','period']],on='task_id',how='inner')
save('data/pre_summer_attested_pairs.csv',prepa)
sup=prepa.groupby('B_person').knowledge_family.agg(set).to_dict()
links=[]
for x in K.itertuples():
    dom={'math':'math','stats':'stats','biostatistics':'stats'}.get(x.v8_dir)
    if dom is None or pd.isna(x.source_year):continue
    old=demand[(demand.school_key.eq(x.school_key)) & demand.role.eq('exam_'+dom)&demand.source_year.le(x.source_year-2)&~demand.doc_id.eq(x.doc_id)]
    if old.empty:continue
    req={k for k in fams0 if old[k].eq(1).any()}
    ss=sup.get(x.person_id,set())
    links.append(dict(event_id=x.event_id,person_id=x.person_id,school_key=x.school_key,phase=x.phase,source_year=x.source_year,source_docs=';'.join(sorted(set(old.doc_id))),n_prior_docs=old.doc_id.nunique(),required_families=';'.join(sorted(req)),supply_observed=int(bool(ss)),prior_executed_families=';'.join(sorted(ss)),overlap_families=';'.join(sorted(req&ss)),n_overlap=len(req&ss)))
match=pd.DataFrame(links)
save('analysis/prior_demand_action_overlap.csv',match)
print("overlap",len(match),match.person_id.nunique(),match.supply_observed.sum(),match.loc[match.supply_observed.eq(1),'person_id'].nunique(),match.n_overlap.sum())
print(match[match.n_overlap.gt(0)].to_string(index=False))

# %% Cell 66
# Audit generic legacy indicators: retain as separate flags, not infer specific validation knowledge.
# Rebuild linked demand profiles from explicit knowledge + coding-only legacy requirement.
drows=[]
for (doc,school,dom),x in a.groupby(['doc_id','school_key','domain']):
    ks=set().union(*(fams(v) for v in x.knowledge))
    if x.coding.eq(1).any(): ks.add('coding_algorithms')
    if x.english.eq(1).any(): ks.add('english')
    drows.append(dict(doc_id=doc,report_unit=doc+'|'+str(school)+'|'+dom,role='exam_'+dom,school_key=school,source_year=x.source_year.min(),event_ids=';'.join(sorted(set(x.event_id))),n_rows=len(x),generic_theory=int(x.theory.eq(1).any()),generic_research=int(x.research.eq(1).any()),**{k:int(k in ks) for k in basefamilies+['english']}))
demand=pd.DataFrame(drows)
profile=pd.concat([demand,pd.DataFrame(srows)],ignore_index=True)
pr=profile.groupby(['doc_id','role'],as_index=False)[fams0+['english']].max()
save('data/semantic_role_report_units.csv',profile)
save('data/semantic_role_doc_matrix.csv',pr)
# Recompute previous-demand joins after semantic correction. Blank is unmeasured, not mismatch.
for i,x in match.iterrows():
    old=demand[(demand.school_key.eq(x.school_key)) & demand.role.eq('exam_'+{'math':'math','stats':'stats','biostatistics':'stats'}[K.loc[K.event_id.eq(x.event_id),'v8_dir'].iloc[0]]) & demand.source_year.le(x.source_year-2)]
    old=old[old.doc_id.isin(x.source_docs.split(';'))]
    req={k for k in fams0 if old[k].eq(1).any()}
    ss=sup.get(x.person_id,set())
    match.loc[i,['required_families','overlap_families','n_overlap']]=[';'.join(sorted(req)),';'.join(sorted(req&ss)),len(req&ss)]
save('analysis/prior_demand_action_overlap.csv',match)
# Shrinkage by context: held whole document, context frequency shrunk toward pooled other-document frequency.
# Compare against global and context-only Laplace on same coded-report target.
preds=[]
for doc in pr.doc_id.unique():
    tr=pr[pr.doc_id.ne(doc)]
    te=pr[pr.doc_id.eq(doc)]
    p0=(tr[fams0].sum()+.5)/(len(tr)+1)
    for _,q in te.iterrows():
        sub=tr[tr.role.eq(q.role)]
        for fam in fams0:
            y=int(q[fam])
            vals={'pooled':float(p0[fam]),'role_laplace':float((sub[fam].sum()+.5)/(len(sub)+1))}
            for alpha in [2,4,8,16]:
                vals[f'shrink_{alpha}']=float((sub[fam].sum()+alpha*p0[fam])/(len(sub)+alpha))
            for model,p in vals.items():
                preds.append([doc,q.role,fam,y,model,p,-(y*np.log(p)+(1-y)*np.log1p(-p)),(y-p)**2])
rp=pd.DataFrame(preds,columns=['doc_id','role','family','y','model','p','logloss','brier'])
save('analysis/semantic_role_held_document_predictions.csv',rp)
role_metrics=rp.groupby(['model','doc_id'])[['logloss','brier']].mean().groupby('model').mean().reset_index()
save('analysis/semantic_role_held_document_metrics.csv',role_metrics)
rates=pr.groupby('role')[fams0].agg(['sum','count']).stack(level=0,future_stack=True).reset_index().rename(columns={'level_1':'family','sum':'positive_documents','count':'documents'})
rates['rate']=rates.positive_documents/rates.documents
save('analysis/semantic_role_family_rates.csv',rates)
print("doc-role rows",len(pr),"unique docs",pr.doc_id.nunique(),"families",len(fams0))
print(role_metrics.to_string(index=False))
print("explicit requirement profile",pr.groupby('role')[fams0].sum().T.to_string())
print("gate status")
inv=K[K.I.eq(1)]
gate=[]
for v in ['F_point','A_point']:
    n=len(inv);a0=int(inv[v].eq(1).sum());f0=int(inv[v].eq(0).sum());u0=int(inv[v].isna().sum())
    gate.append([v,n,a0,f0,u0,a0/n,(a0+u0)/n])
both=(inv.F_point.eq(1)&inv.A_point.eq(1));impossible=(inv.F_point.eq(0)|inv.A_point.eq(0))
gate.append(['F_and_A',len(inv),int(both.sum()),int(impossible.sum()),int((~both&~impossible).sum()),both.mean(),(~impossible).mean()])
gb=pd.DataFrame(gate,columns=['endpoint','invitations','known_yes','known_no','unknown','lo','hi'])
save('analysis/invitation_stage_bounds.csv',gb)
print(gb.to_string(index=False))
print("prior offer mapped decline",ML[(ML.mechanism=='prior_offer') & ML.A.eq(0)].event_id.nunique(),"core",ML[(ML.mechanism=='prior_offer') & ML.A.eq(0)&ML.event_id.isin(K.event_id)].event_id.nunique())

# %% Cell 67
for i in range(1,4):
    col='factor'+str(i)
    for x in pd.concat([fs.nlargest(2,col),fs.nsmallest(2,col)]).itertuples():
        d=D.get(x.doc_id,raw.get(x.doc_id,{}))
        print(i,round(getattr(x,col),2),x.doc_id,d.get('title',''),str(d.get('body',''))[:370].replace('\n',' '))
print("source excerpts new docs")
for d in ['ZH-2C3FDBA606','ZH-BC82B0150B','ZH-0BB66E87E6','XH-5E402C7220','ZH-1339832528']:
    o=D.get(d,raw.get(d,{}))
    print('\n',d,o.get('title'),str(o.get('body',''))[:1650])

# %% Cell 68
# Review extremes against the original source; include counterexample rather than force factor labels.
review_spec=[
(1,'ZH-F9B2CC49A1','admissions trajectory / background reporting','西电广、电科计算机、电科深DIG','consistent with positive pole'),
(1,'ZH-9EF0A37BE7','work/industry discussion; not actual job execution','在小红书上说数学只是理工科英语的人','consistent with negative pole; opinion only'),
(2,'XH-AEA8226739','explicit math examination content','数学分析40分、高等代数40分、常微分方程20分','consistent with positive pole'),
(2,'ZH-2A2304604D','general tier/resource advice; no common applicant outcome','第一，院校藏着看不见的三重碾压','consistent with negative pole; claims not verified'),
(3,'ZH-C890A82958','training environment/social network claims','读研究生最重要的是人脉圈子','one possible meaning; advisory post'),
(3,'ZH-E99AC9A0CB','general high-math course discourse','高数能把学生逼成诗人','positive pole counterexample to a single training-factor interpretation'),
(3,'XH-B45CE6E970','direction mismatch story in promotional post','他做的是偏应用方向，但投的全是偏理论的组','negative pole; illustrative not verified causal case'),
]
reviews=[]
for fac,d,meaning,anchor,judg in review_spec:
    text=D.get(d,raw.get(d,{}))['body']; st=text.find(anchor);assert st>=0,(d,anchor)
    reviews.append(dict(doc_id=d,factor=fac,score=fs.set_index('doc_id').loc[d,'factor'+str(fac)],source_start=st,source_end=st+len(anchor),quote=anchor,interpretation=meaning,judgment=judg))
save('qc/factor_semantic_review.csv',reviews)
mechanism_specs=[
('XH-5E402C7220','exam_utility','没有招生效力，纯参观交流','invitation_not_effective'),
('XH-5E402C7220','time_conflict','和国科大数院预推免考核时间冲突','skip_other_exam'),
('XH-5E402C7220','prior_offer','第二批补录入营，当时已有国科大offer','skip_after_offer'),
('XH-5E402C7220','prior_offer_cost','已有国科大offer且不包食宿，故放弃','skip_after_offer_cost'),
('XH-5E402C7220','distance_cost','太远了，而且是入营400+的大海营','skip_reported_distance_competition'),
('ZH-1339832528','program_cancellation','天大在九月下旬发邮件说不组织复试了','J_not_F'),
('ZH-1339832528','time_conflict','由于和华师的笔试时间完全撞上了，遂放弃复试','two_programs_not_attended'),
('ZH-BC82B0150B','knowledge_gap','笔试考5门，而我只学过概率论','withdrawal_report; gate unresolved'),
('ZH-BC82B0150B','application_cost','要写小论文没时间','withdrawal_report; gate unresolved'),
('ZH-0BB66E87E6','prior_commitment','所以把之后所有的预推免都推掉了','skip_based_on_mentor_promise'),
('ZH-0BB66E87E6','commitment_revoked','第二天，我就收到了老师和我说他要了别人','reported_mentor_switch'),
('ZH-2C3FDBA606','exam_content','笔试数分高代，一定要刷题。面试会英文提问，专业课问我概率，还问了我应用回归分析','actual_exam_self_report')]
mrows=[]
for d,k,q,act in mechanism_specs:
    t=D.get(d,raw.get(d,{}))['body']; i=t.find(q);assert i>=0,(d,q)
    mrows.append(dict(doc_id=d,mechanism=k,action=act,quote=q,start=i,end=i+len(q),source_scope='self_report'))
save('inputs/mechanism_increment.csv',mrows)
# New evidence from unreviewed corpus, distinct from frozen comparison cohort.
new_specs=[
('ZH-2C3FDBA606','复旦大学','概率统计','summer',1,1,'就这样入营了','985; 年级15%; 六级581; 竞赛约等于没有 (not zero)'),
('ZH-BC82B0150B','重庆大学','应统','pre',1,1,'重庆大学-应统群面，两个问题；一个英语一个专业课问题，轮流回答','actual participation implies gate, outcome unknown'),
('ZH-BC82B0150B','中南财经政法大学','应统','pre',1,1,'中南财-应统没有问什么专业问题，可能是跨了一点专业','actual participation inferred from account, outcome unknown'),
('ZH-BC82B0150B','苏州大学','统计学','summer',np.nan,0,'苏州大学（统计学 放弃～笔试考5门，而我只学过概率论）','withdrawal, invitation not explicit'),
('ZH-BC82B0150B','西南交通大学','应用统计','summer',np.nan,0,'西南交通大学（应用统计学 放弃～要写小论文没时间。','withdrawal, invitation not explicit'),
]
newrows=[]
for d,school,track,ph,i,a0,q,note in new_specs:
    t=raw[d]['body']; st=t.find(q);assert st>=0
    newrows.append(dict(doc_id=d,school=school,track=track,phase=ph,I=i,A=a0,quote=q,start=st,end=st+len(q),note=note,comparison_cohort='excluded_new_evidence'))
save('inputs/new_program_evidence.csv',newrows)
print("file names",[(p.name, p.stat().st_size) for p in sorted((r/'analysis').glob('*'))])

# %% Cell 69
print("Start cells",[(i,s[:100]) for i,s in enumerate(In) if "p=b/'B-v0.8-method1.zip'" in s][:5])
print("count convergence",pd.read_csv(r/'analysis/count_model_loo_predictions.csv').columns.tolist())
print(pd.read_csv(r/'analysis/count_model_loo_predictions.csv').head(2).to_string(index=False))
print("models",pd.read_csv(r/'analysis/hierarchical_metrics.csv').to_string(index=False))
print("rank columns",pd.read_csv(r/'analysis/factor_fit_diagnostics.csv').columns.tolist())
print("input files",sorted(p.name for p in (r/'data').glob('*')))
print("inherit files",[(p.name,p.stat().st_size) for p in b.glob('*.zip')])

# %% Cell 70
# Save an independent replay script for the document-role shrinkage and stage bounds.
write('analysis/run_semantic_profiles.py', '''from pathlib import Path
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
''')
# Literature reading log, including sources examined but unsuitable for direct replication.
lit=[
('L01','Gentzkow, Kelly, Taddy (2019)','Text as Data','https://doi.org/10.1257/jel.20181020','abstract and selected full-text pages','text-to-measurement mapping, validate representation','19 document indicators; separate report from skill','does not make coded text causal'),
('L02','Grimmer, Stewart (2013)','Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts','https://doi.org/10.1093/pan/mps028','abstract and methodological summary','task-specific validation and close reading','holdout document groups + seven extreme examples','not independent human coding validation'),
('L03','Deming, Kahn (2018)','Skill Requirements across Firms and Labor Markets: Evidence from Job Postings for Professionals','https://doi.org/10.1086/694106','abstract and working paper description','group skill requirements and study combinations across contexts','12 families, executed task pairs, context shrinkage','job advertisements and self-reports different; no wage regressions'),
('L04','Manski (2005)','Partial identification with missing data: concepts and findings','https://doi.org/10.1016/j.ijar.2004.10.006','abstract and identification method summary','identify feasible set before adding restrictions','integer counts and bounds by direction and stage','finite reported frame not population'),
('L05','Horowitz, Manski (1998; 2006)','Censoring of outcomes and regressors due to survey nonresponse; Identification and estimation of statistical functionals using incomplete data','https://www.nber.org/papers/t0204','search result/abstract on related partial identification methods','distinguish observed and unobserved, model assumptions separately','missing-label bounds, scenario enumeration','bibliographic related works; no full replication'),
('L06','Higgins, White, Wood (2008)','Imputation methods for missing outcome data in meta-analysis of clinical trials','https://doi.org/10.1177/1740774508091600','abstract/description','vary assumptions about informative missingness','selection probability ratio tipping points (different parameter from IMOR)','not estimating selection mechanism; not applying clinical trial imputation'),
('L07','Hoxby, Avery (2013)','The Missing One-Offs: The Hidden Supply of High-Achieving, Low-Income Students','https://www.brookings.edu/articles/the-missing-one-offs-the-hidden-supply-of-high-achieving-low-income-students/','abstract / research design summary','distinguish applicant choice and opportunity set','separate observed application, invite, effective exam, attendance','no household/sampling frame or counterfactual applications'),
('L08','Knight, Schiff (2022)','Reducing Frictions in College Admissions: Evidence from the Common Application','https://doi.org/10.1257/pol.20190694','abstract and working-paper description','application frictions affect applicant pool and yield','time conflicts, costs, prior offer and mentor-promise coding','no CA-style policy treatment, no causal effect'),
('L09','Udell, Horn, Zadeh, Boyd (2016)','Generalized Low Rank Models','https://web.stanford.edu/~boyd/papers/glrm.html','author page, selected paper pages incl logistic loss and cross-validation, public Julia/Spark implementation links','typed loss, regularized factorization, holdout entries','Bernoulli GLRM with genre/platform/length and row intercept','own Python implementation; no public implementation copied'),
('L10','Josse, Husson (2016)','missMDA: A Package for Handling Missing Values in Multivariate Data Analysis','https://doi.org/10.18637/jss.v070.i01','abstract and software description','assess dimensions with masked entries','missing cell validation design','NR is not arbitrary missing, do not impute personal ability'),
('L11','Kim, Choi, Emery (2013)','Logistic Regression with Multiple Random Effects: A Simulation Study of Estimation Methods and Statistical Packages','https://pmc.ncbi.nlm.nih.gov/articles/PMC3839969/','full-text relevant methods sections','integrate person random effects using Gauss-Hermite quadrature','regularized marginal logistic, 21 vs 41 nodes; school coefficients shrinkage','one random intercept plus penalized program effects, not full multilevel causal model'),
('L12','SciPy','betabinom and discrete distribution API','https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.betabinom.html','distribution specification / mathematical formula','count probability, sum over admissible interval','regularized count likelihood','fixed sensitivity rho, not estimated overdispersion'),
('L13','Learning from Label Proportions','EasyLLP (related bag-level supervision)','https://arxiv.org/search/?query=EasyLLP&searchtype=all','method description only','bag-level outcomes','considered but rejected individual-label recovery','bags selected by reporting, no i.i.d. grouping or individual covariates for anonymous outcomes')]
# Avoid unverified precise DOI on related papers by retaining search links when not certain.
lit[4]=(*lit[4][:3],'https://scholar.google.com/scholar?q=Horowitz+Manski+1998+censoring+outcomes+regressors+survey+nonresponse+2006+incomplete+data',*lit[4][4:])
lit[5]=(*lit[5][:3],'https://pubmed.ncbi.nlm.nih.gov/?term=Higgins+White+Wood+2008+imputation+missing+outcome+data',*lit[5][4:])
save('research/literature_method_registry.csv',pd.DataFrame(lit,columns=['id','author_year','title','url','accessed_scope','mathematical_or_design_learning','actual_use','limitation']))
# QC checks
checks=[]
def ck(label,x,detail=''):
    checks.append([label,bool(x),str(detail)])
hpred=pd.read_csv(r/'analysis/hierarchical_oof_predictions.csv')
fdiag=pd.read_csv(r/'analysis/factor_fit_diagnostics.csv')
fpred=pd.read_csv(r/'analysis/factor_holdout_predictions.csv')
cpred=pd.read_csv(r/'analysis/count_model_loo_predictions.csv')
hdiag=pd.read_csv(r/'analysis/hierarchical_fit_diagnostics.csv')
ck('frozen_core',len(K)==314 and K.I.notna().sum()==302,(len(K),K.I.notna().sum()))
ck('frozen_all_named',len(R)==1026,len(R))
ck('count_constraints',len(pd.read_csv(r/'data/portfolio_constraints.csv'))==23)
ck('role_profiles',len(pr)==54 and pr.doc_id.nunique()==44)
ck('factor_fits',len(fdiag)==50 and fdiag.fit_converged.all() and fdiag.infer_converged.all(),len(fdiag))
ck('factor_predictions',len(fpred)==23380,len(fpred))
ck('hierarchical_predictions',len(hpred)==3624,len(hpred))
ck('hierarchical_fits',len(hdiag)==50 and hdiag.converged.all(),len(hdiag))
ck('count_finite',np.isfinite(cpred.count_nll).all(),f'{len(cpred)}; converged {cpred.converged.sum()}')
ck('role_predictions',len(rp)==54*12*6,len(rp))
for name,rr in [('mechanism',mrows),('new_program',newrows)]:
    ok=all(D.get(d['doc_id'],raw.get(d['doc_id'],{}))['body'][d['start']:d['end']]==d['quote'] for d in rr)
    ck(name+'_anchors',ok,len(rr))
ck('factor_anchors',all(D.get(d['doc_id'],raw.get(d['doc_id'],{}))['body'][d['source_start']:d['source_end']]==d['quote'] for d in reviews),len(reviews))
save('qc/final_checks.csv',pd.DataFrame(checks,columns=['check','passed','detail']))
print(pd.DataFrame(checks,columns=['check','passed','detail']).to_string(index=False))
print('B7 parent nested paths',[n for n in z7.namelist() if n.endswith('.zip')])
print('scripts paths',[(p.name,p.read_text()[:200]) for p in sorted((r/'analysis').glob('run*.py'))])

# %% Cell 71
print(pd.read_csv(r/'analysis/portfolio_sharp_bounds.csv').head(5).to_string(index=False))
print(pd.read_csv(r/'analysis/phase_update_metrics.csv').to_string(index=False))
print(pd.read_csv(r/'analysis/hierarchical_paired_bootstrap.csv').to_string(index=False))
print("PJ official",PJ[PJ.doc_id.astype(str).str.startswith('W')][['doc_id','school']].head(23).to_string(index=False) if 'school' in PJ.columns else PJ.columns.tolist())
print("asset sizes",sum(p.stat().st_size for p in r.rglob('*') if p.is_file()))

# %% Cell 72
# Extract actual B8 school evidence used for application interpretation, without inventing new probabilities.
print([n for n in z.namelist() if ('school' in n.lower() or 'program' in n.lower() or 'report' in n.lower()) and not n.endswith('.zip')][-25:])
print("official archive cols",PJ.columns.tolist())
print("B8 211 case sample fields", K[['person_id','source_tier','school_key','v8_dir','I']].head() if 'source_tier' in K else [c for c in K.columns if 'tier' in c])
print("action profiles coverage",prepa.B_person.nunique(),len(prepa))
print("D role raw",len(D),len(raw))

# %% Cell 73
print((r/'analysis/run_hierarchical.py').read_text()[-4600:])
print(PJ[PJ.doc_id.astype(str).str.startswith('W')][['doc_id','school','track','feature','value','year_value']].to_string(index=False,max_colwidth=100))