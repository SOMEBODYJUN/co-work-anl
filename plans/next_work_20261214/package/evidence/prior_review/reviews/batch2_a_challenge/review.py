from pathlib import Path
import json,re,sys,collections,hashlib
W=Path(__file__).resolve().parents[2]
R=W/'input/repository'
D=Path(__file__).resolve().parent
A=R/'research/A/20261212_language_study'
Q=W/'reviews/batch1_a'; C=W/'reviews/batch1_context'
def read(p): return json.loads(p.read_text())
def write(p,x): (D/p).write_text(json.dumps(x,ensure_ascii=False,indent=2))
mat=read(A/'protocol/materials.json')['materials']
M={(phase,n):row for phase in ('dev1','dev2','holdout') for n,row in enumerate([i for i in mat if i['phase']==phase],start=1)}
def inp(phase,n): return read(A/f'inputs/{M[phase,n]["source_id"]}.json')
def show(phase,a,b):
 for n in range(a,b+1):
  y=inp(phase,n);x=y['article']
  print('\n',phase,n,x['source_id'],x['title'],'\n'+x['text'])
  for j,i in enumerate(y['comments'],1):
   meta=json.loads(i['meta']); sm=meta.get('speaker_metadata',{}); 
   print(f"{j}"+('作者' if sm.get('is_author') else '')+(f"→{meta['parent_comment_id'].split('-')[-1]}" if meta.get('parent_comment_id') else ''),i['text'])
if __name__=='__main__':
 if len(sys.argv)==4: show(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
roles=['primary','independent','m0','m0_extra','m1','m2','reference']
def route(n,r,phase='holdout'):
 s=M[phase,n]['source_id']; return A/f'outputs/{r}/'/ (s+('.first' if r in roles[:2] else '')+'.json')
def verdict(n):
 fold='holdout_eval_v8' if n<=12 else ('main_v8/adjudication' if n<=19 else 'main_v9/adjudication')
 return A/f'analysis/{fold}/{n:02d}-{M["holdout",n]["source_id"]}.json'
def just(t):
 if isinstance(t,dict): return '/'.join(just(z) for z in t.values())
 if isinstance(t,list): return '|'.join(just(z) for z in t)
 return str(t)
def inspect(n,why=True,pairs=('primary','independent','reference'),quotes=True):
 s=M['holdout',n]['source_id']
 print('\n',n,s)
 if why: 
  v=read(verdict(n));print([k[0]+':'+str(y.get('targets')) for k,y in v['coverage'].items() if y]);print(just(v.get('target_check',[])))
 for r in pairs:
  if not route(n,r).exists(): continue
  x=read(route(n,r)); print(r,x['process'])
  for c in x.get('claims',x.get('important_distinctions',[])):
   print(just({k:v for k,v in c.items() if k!='evidence'}), ('#'+' '.join((z['source_id'].split('-')[-1].lstrip('0')+':' if 'comment-' in z.get('source_id','') else '')+z['quote'] for z in c.get('evidence',[]))) if quotes else '')
  print(just({k:v for k,v in x.items() if k in ['research_value','uncertainties','questions','possible_new_inferences','revision_delta','fusion_decisions','origin_key','scope','question_status']}))
