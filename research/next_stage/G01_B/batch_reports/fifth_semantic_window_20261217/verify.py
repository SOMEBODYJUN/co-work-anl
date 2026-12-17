from pathlib import Path
import csv,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4]
docs={}
for l in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(l);docs[d['source_id']]=d
with (HERE/'evidence.psv').open(encoding='utf-8') as f:
 next(f)
 for line in f:
  gate,sid,role,work,quote,start,end,note=line.rstrip('\n').split('|',7);start,end=int(start),int(end);assert docs[sid]['text'][start:end]==quote,(gate,sid)
with (HERE/'observations.psv').open(encoding='utf-8') as f:obs=list(csv.DictReader(f,delimiter='|'))
assert len(obs)==4 and sum(bool(r['work']) for r in obs)==4
print({'observed_gates':4,'matched_own_works':4,'cross_gate_pairs':0,'independent_review':'not_performed'})
