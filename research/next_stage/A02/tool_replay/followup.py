"""Widen wording after the first 15 searches. Keep the scan tails."""
from pathlib import Path
from collections import Counter
import json
import re
import sqlite3
import sys
import guided

guided.QUERIES = ['建模 面试 问','面试 问 论文','问 项目 面试','科研 问 面试',
                  '问 大创','课题 问 面试','问 毕设','比赛 问 面试','科研 介绍 夏令营',
                  '项目 私面','研究经历 问','介绍 复试 论文','面试 工作 贡献']
guided.WINDOW=2234
out=Path(sys.argv[2])
db=Path(sys.argv[1])
guided.run(db,Path(sys.argv[3]).resolve(),out)
first = set(r['source_id'] for r in map(json.loads,open(sys.argv[4])))
query_rows = [json.loads(x) for x in (out/'guided_queries.jsonl').read_text().splitlines()]
old = set()
new = []
with sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True) as c:
    for x in map(json.loads,open(out/'candidate_order.jsonl')):
        sid=x['source_id']
        if sid in first or len(x['works_near_questions'])<2:
            continue
        s=c.execute('select text from docs where source_id=?',(sid,)).fetchone()[0]
        if not re.search('夏令营|预推|保研|直博|优营|入营|九推|推免|预报',x['title']+s):
            continue
        new.append(x)
    print('Supplement',len(new))
    for r in new[:36]:
        print(r['source_id'],r['length'],len(r['works_near_questions']),r['old_B_frame'],r['title'])
(out/'tail_selection.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in new))
