"""Run the locked exploratory thread AND comparison against a direct scan."""
import datetime,hashlib,json,sys,time
from pathlib import Path
STUDY=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(STUDY/'tools'))
import corpus,thread_query

def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):
 with p.open('x') as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')

def main():
 db_path=Path(sys.argv[1]);out=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent
 plan=json.loads((Path(__file__).parent/'plan.json').read_text());out.mkdir(exist_ok=True,parents=True)
 with corpus.open_cache(db_path) as db:
  hidden=corpus.masked_threads(db,'future')
  rows=[dict(r) for r in db.execute('SELECT source_id,thread_id,title,text FROM docs') if r['thread_id'] not in hidden]
  probes=[q['terms'] for q in plan['questions']]+[['华师'],['导师'],['保研','失败'],['SQL'],['a','b'],['211','985'],['"'],['行不通','导师'],['不存在的检索长词xyz'],['名额','名额']]
  tests=[]
  for terms in probes:
   terms=list(dict.fromkeys(terms))
   for scope,kind in [('both','both'),('text','comment'),('title','article')]:
    filtered=[r for r in rows if kind=='both' or (':comment-' in r['source_id'])==(kind=='comment')]
    fields=['title','text'] if scope=='both' else [scope]
    expected={}
    original=set()
    for r in filtered:
     present={term for term in terms if any(term in r[field] for field in fields)}
     expected.setdefault(r['thread_id'],set()).update(present)
     if len(present)==len(terms):original.add(r['thread_id'])
    expected={tid for tid,t in expected.items() if t==set(terms)}
    result=thread_query.search(db,terms,mask='future',scope=scope,kind=kind)
    actual={h['thread_id'] for h in result['hits']};single={h['thread_id'] for h in result['hits'] if h['single_source_all_terms']}
    old,_=corpus.literal(db,terms,scope,kind,False);old={h['thread_id'] for h in old if h['thread_id'] not in hidden}
    assert actual==expected,(terms,scope,kind,'thread mismatch')
    assert single==old==original,(terms,scope,kind,'single-source mismatch')
    assert not actual&hidden
    tests.append({'terms':terms,'scope':scope,'kind':kind,'thread_count':len(actual),'single_source_count':len(single),'equal_direct_scan':True})
  write(out/'deterministic_checks.json',{'utc':now(),'scope':'Exact candidate membership, source/span support and frozen masks only. Not semantic correctness.','checks':tests,'queries_checked':len(tests),'versions':{'sqlite':corpus.sqlite3.sqlite_version},'tool_sha256':{p.name:digest(p) for p in (STUDY/'tools/corpus.py',STUDY/'tools/thread_query.py')},'source_files':corpus.INPUTS})
  for question in plan['questions']:
   started=now();t=time.perf_counter();terms=question['terms']
   old,info=corpus.literal(db,terms,'both','both',False);old=[r for r in old if r['thread_id'] not in hidden]
   result=thread_query.search(db,terms,mask='future')
   new=[h for h in result['hits'] if not h['single_source_all_terms']]
   picks=new[:6]
   write(out/(question['id']+'.hits.json'),{'started_utc':started,'completed_utc':now(),'seconds':time.perf_counter()-t,'question':question,'plan_sha256':digest(Path(__file__).parent/'plan.json'),'baseline_info':info,'baseline_source_hits':len(old),'baseline_threads':list(dict.fromkeys(r['thread_id'] for r in old)),**{k:v for k,v in result.items() if k!='hits'},'selected_new_only':picks,'all_new_only_ids':[h['thread_id'] for h in new]})
   print(question['id'],'source AND',len({r['thread_id'] for r in old}),'thread AND',result['total_threads'],'new',len(new),'selected',[h['thread_id'] for h in picks])
 print('direct scan checks',len(tests))
if __name__=='__main__':main()
