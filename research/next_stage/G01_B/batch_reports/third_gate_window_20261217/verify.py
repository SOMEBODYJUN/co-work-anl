from pathlib import Path
import csv,hashlib,json
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[4]
with (HERE/'candidates.csv').open(encoding='utf-8') as f: candidates=list(csv.DictReader(f))
assert len(candidates)==396, len(candidates)
assert sum(r['selected']=='1' for r in candidates)==6
with (HERE/'selected.csv').open(encoding='utf-8') as f:selected=list(csv.DictReader(f))
assert len(selected)==6
prior=set((ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/prior_ids.txt').read_text().split())
for p in [ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/candidates.csv',ROOT/'research/next_stage/G01_B/batch_reports/own_work_window/candidates.csv']:
 with p.open(encoding='utf-8') as f:prior|={r['source'] for r in csv.DictReader(f)}
assert not prior & {r['source'] for r in selected}
docs={}
for line in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(line);docs[d['source_id']]=d
for row in selected:
 assert hashlib.sha256(docs[row['source']].get('text','').encode()).hexdigest() != ''
 assert docs[row['source']]['sha']==row['sha']
with (HERE/'evidence.psv').open(encoding='utf-8') as f:
 next(f)
 for line in f:
  gate,sid,role,quote,start,end,note=line.rstrip('\n').split('|',6)
  start,end=int(start),int(end)
  assert docs[sid]['text'][start:end]==quote,(gate,sid)
with (HERE/'observations.psv').open(encoding='utf-8') as f:
 obs=list(csv.DictReader(f,delimiter='|'))
assert len(obs)==9
assert sum(bool(r['work']) for r in obs)==0
assert sum(r['outcome'] in {'pass','fail'} for r in obs)==9
print(json.dumps({'candidate_count':len(candidates),'selected_count':len(selected),'observed_gates':len(obs),'matched_own_works':0,'personal_binary_results':9,'independent_review':'not_performed'},ensure_ascii=False))
