import json,re,sys
from brief import A
src={o['source_id']:o for o in map(json.loads,(A.parents[2]/'data/sources/articles.jsonl').open())}
for code in sys.argv[1:]:
 q,r=code.split(':',1)
 for sid,z in src.items():
  if not sid.startswith(q):continue
  print(sid,z['title'],len(z['text']))
  if r=='*':print(z['text']);continue
  last=0
  for m in re.finditer(r,z['text']):
   if m.end()+30<last:continue
   k=max(0,m.start()-88,last);end=m.end()+100
   print(k,z['text'][k:end])
   last=end
