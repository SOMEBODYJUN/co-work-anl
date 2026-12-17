"""Deterministic fourth-window screen for unused admission/outcome sources."""
import csv,json,re,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4]
prior=set((ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/prior_ids.txt').read_text().split())
for f in ['research/next_stage/G01_B/batch_reports/first_gate_window/candidates.csv','research/next_stage/G01_B/batch_reports/own_work_window/candidates.csv','research/next_stage/G01_B/batch_reports/third_gate_window_20261217/candidates.csv']:
 with (ROOT/f).open(encoding='utf-8') as h:prior|={r['source'] for r in csv.DictReader(h)}
ad=re.compile(r'(?:面试|复试|夏令营|预推免|推免|保研)');res=re.compile(r'(?:优营|入营|录取|offer|候补|通过|被刷|未通过|考核)')
selected={'XH-202B7AFE17','XH-9455D293E6','XH-B4106EAB78','XH-8A1B73838E','XH-629C0BF2F9','XH-AF80612330'};rows=[]
for line in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(line);t=d['text']
 if d['source_id'] in prior or not (ad.search(t) and res.search(t)):continue
 rows.append([d['source_id'],d['sha'],d['thread_id'],d['title'],d['year'],len(t),int(d['source_id'] in selected),ad.search(t).group()])
w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['source','sha','thread_id','title','year','body_chars','selected','first_marker']);w.writerows(sorted(rows))
