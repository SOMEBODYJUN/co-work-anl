"""Deterministic third-window screen for unused admission sources."""
import csv,json,re,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4]
prior=set((ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/prior_ids.txt').read_text().split())
for path in [ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/candidates.csv',ROOT/'research/next_stage/G01_B/batch_reports/own_work_window/candidates.csv']:
 with path.open(encoding='utf-8') as f:prior|={r['source'] for r in csv.DictReader(f)}
patterns=[re.compile(r'(?:面试|复试|夏令营|预推免|推免|保研)'),re.compile(r'(?:优营|入营|录取|offer|候补|通过|被刷|未通过|考核)'),re.compile(r'(?:问|追问|提问|笔试|面试|考核)')]
writer=csv.writer(sys.stdout,lineterminator='\n');writer.writerow(['source','sha','thread_id','title','year','body_chars','selected','first_marker'])
rows=[];selected={'ZH-FCE8D4B6AC','XH-C8D63BA9F6','ZH-5326252E3F','XH-5E402C7220','ZH-35419A14E2','ZH-5C6735B389'}
for line in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(line);t=d['text']
 if d['source_id'] in prior or not all(p.search(t) for p in patterns):continue
 m=patterns[2].search(t);rows.append([d['source_id'],d['sha'],d['thread_id'],d['title'],d['year'],len(t),int(d['source_id'] in selected),m.group()])
for row in sorted(rows):writer.writerow(row)
