from pathlib import Path
import json,sys
A=Path(__file__).resolve().parents[2]/'input/repository/research/A/20261212_language_study'
M=json.loads((A/'protocol/materials.json').read_text())['materials']
ARMS='reference primary independent m0 m0_extra m1 m2'.split()
def show(i,subset,phase='holdout'):
 r=[r for r in M if r['phase']==phase][i-1]
 sid=r['source_id']
 print('---',i,sid,r['title'])
 if 'src' in subset:
  a=json.loads((A/'inputs'/(sid+'.json')).read_text())
  print(a['article']['text'])
  for j,b in enumerate(a['comments']):print('C',j+1,b['text'])
 for arm in ARMS if '*' in subset else [s for s in subset if s in ARMS]:
  f=next((A/'outputs'/arm).glob(sid+'*.json'),None)
  if not f:continue
  o=json.loads(f.read_text())
  print(arm,o.get('process'))
  for c in o.get('claims') or o.get('important_distinctions') or o.get('targets') or []:
   if type(c)==dict:print(c.get('id','?'),c.get('statement',c.get('claim',c.get('text','?'))), c.get('basis_and_limits',c.get('boundary','')) if 'lim' in subset else '')
   else:print(c)
  for k in ['questions','research_value','uncertainties','revision_delta','fusion_decisions','possible_new_inferences']:
   if k in subset or 'all' in subset: print(k,str(o.get(k)))
 if 'eval' in subset:
  f=next(p for p in (A/'analysis').rglob('*'+sid+'.json') if 'holdout_eval' in str(p) or 'adjudication' in str(p))
  d=json.loads(f.read_text())
  for k in ['target_check','corrections','supported','risks','losses','attribution']:
   print(k)
   for s in d[k]:print(s)
if __name__=='__main__':
 for n in sys.argv[2].split(','):show(int(n),sys.argv[3:],sys.argv[1])
