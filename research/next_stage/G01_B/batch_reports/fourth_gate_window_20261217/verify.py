from pathlib import Path
import csv,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4]
with (HERE/'candidates.csv').open(encoding='utf-8') as f:candidates=list(csv.DictReader(f))
assert sum(r['selected']=='1' for r in candidates)==6
with (HERE/'selected.csv').open(encoding='utf-8') as f:selected=list(csv.DictReader(f));assert len(selected)==6
prior=set((ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/prior_ids.txt').read_text().split())
for f in ['research/next_stage/G01_B/batch_reports/first_gate_window/candidates.csv','research/next_stage/G01_B/batch_reports/own_work_window/candidates.csv','research/next_stage/G01_B/batch_reports/third_gate_window_20261217/candidates.csv']:
 with (ROOT/f).open(encoding='utf-8') as h:prior|={r['source'] for r in csv.DictReader(h)}
assert not prior & {r['source'] for r in selected}
docs={}
for l in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(l);docs[d['source_id']]=d
with (HERE/'evidence.psv').open(encoding='utf-8') as f:
 next(f)
 for line in f:
  rid,sid,role,quote,start,end,note=line.rstrip('\n').split('|',6);start,end=int(start),int(end);assert docs[sid]['text'][start:end]==quote,(rid,sid)
with (HERE/'observations.psv').open(encoding='utf-8') as f:obs=list(csv.DictReader(f));assert len(obs)==0
print(json.dumps({'candidate_count':len(candidates),'selected_count':len(selected),'observed_gates':0,'matched_own_works':0,'boundary_only':True,'independent_review':'not_performed'},ensure_ascii=False))
