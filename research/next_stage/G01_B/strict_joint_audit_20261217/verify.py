from pathlib import Path
import csv,json,re
ROOT=Path(__file__).resolve().parents[4]
prior=set((ROOT/'research/next_stage/G01_B/batch_reports/first_gate_window/prior_ids.txt').read_text().split())
for f in ['research/next_stage/G01_B/batch_reports/first_gate_window/candidates.csv','research/next_stage/G01_B/batch_reports/own_work_window/candidates.csv','research/next_stage/G01_B/batch_reports/third_gate_window_20261217/candidates.csv','research/next_stage/G01_B/batch_reports/fourth_gate_window_20261217/candidates.csv']:
 with (ROOT/f).open(encoding='utf-8') as h:prior|={r['source'] for r in csv.DictReader(h)}
ad=re.compile(r'(?:夏令营|预推免|推免|保研|面试|复试|考核)');res=re.compile(r'(?:优营|录取|拟录取|offer|候补|通过|被刷|未通过)')
work=re.compile(r'(?:我的|本人|自己|我做的|做过的|参与的|简历上的).{0,4}(?:项目|论文|实验|模型|代码|算法|科研|课题|作品)|(?:项目|论文|实验|模型|代码|算法|科研|课题|作品).{0,60}(?:我|本人|作者)')
question=re.compile(r'(?:老师|面试官|考官|评委).{0,120}(?:问|追问|提问|要求|介绍)')
rows=[]
for l in (ROOT/'data/sources/articles.jsonl').open(encoding='utf-8'):
 d=json.loads(l);t=d['text']
 if d['source_id'] in prior or not ad.search(t) or not res.search(t):continue
 if work.search(t) and question.search(t):rows.append(d['source_id'])
assert rows==['ZH-FBE2F41AD2'],rows
print({'remaining_articles':2234-len(prior),'strict_candidates':rows,'usable_joint_sources':0})
