"""Replay from repo root using a cache previously built by corpus.py. No raw snippets printed."""
from datetime import datetime, timezone
from pathlib import Path
import json, re, sqlite3, subprocess, sys

cache = Path(sys.argv[1])
tool = 'research/A/20261212_language_study/tools/corpus.py'
db = sqlite3.connect(cache.resolve().as_uri()+'?mode=ro', uri=True)
excluded = set('ZH-B9DCEB9556 TI-70DBCC23E5 ZH-7A765383E4 ZH-0A6F611BD9 ZH-DCD3A8A8A4'.split())
seed = 'ZH-C2FAAF586E'
groups = {}
for sid, grp, txt in db.execute("SELECT source_id,grp,text FROM docs WHERE kind='article'"):
    for key in [('grp',grp),('body',re.sub(r'\s+','',txt))]:
        if key[1]:
            groups.setdefault(key,set()).add(sid)
while True:
    previous = len(excluded)
    for group in groups.values():
        if group & excluded:
            excluded.update(group)
    if len(excluded)==previous:
        break
sizes = dict(db.execute("SELECT thread_id,sum(length(title)+length(text)) FROM docs GROUP BY thread_id"))
years = dict(db.execute("SELECT source_id,year FROM docs WHERE kind='article'"))
terms = [
    '--seed '+seed, '双非 专业第二 入营', '双非 排名第二 入营', '双非 专业第二', '双非 排名第二', '双非 rk2 入营',
    '双非 2/ 入营', '双非 RK2 入营', '双非 第二名 入营', '双非 专业第一 初筛', '双非 第一 系统刷',
    '双非 只要 第一 入营', '双非 必须 第一 夏令营', '双非 非第一 夏令营', '双非 排名要求 夏令营',
    '双非 专业第一 被拒', '双非一本 第二 夏令营', '双非 排名 2/ 夏令营', '双非 专业第2', '双非 前两名 夏令营'
]
terms += [
    '厦大 化院 自费', '厦门大学 化学化工 自费', '厦大 化学 补录', '厦大 第二轮 自费', '厦门大学 自费营员',
    '厦大 自费营员', '厦门大学 化学化工 第一轮', '厦大 化院 优营', '厦门大学 化学化工 优秀营员',
    '双非 2/ 第一轮 入营', '双非 2/ 补录', '双非 专业排名2/', '双非 rank2 夏令营', '双非 排名第2 夏令营'
]
def query(i, q):
    cmd = ['python3','-B',tool,'--db',str(cache),'search',*q.split(),'--mask','none','--origin','reader','--limit','1000']
    if i>=21:
        cmd += ["--parent","Q18"]
    raw = subprocess.check_output(cmd,text=True)
    output = json.loads(raw)
    assert output['total_sources']==len(output['hits'])
    rows = []
    for rank,h in enumerate(output.pop('hits'),1):
        sid=h['thread_id']
        spans=[(s['start'],s['end']) for s in h['evidence'] if s['field']=='text']
        gap=max((abs(i-j) for i,_ in spans for j,_ in spans),default=None)
        rows.append(dict(rank=rank, thread=sid, source=h['source_id'], chars=sizes[sid], excluded=sid in excluded,
                         seed=sid==seed, year=years[sid], first_match_gap=gap))
    return dict(id=f'Q{i:02}', command=cmd, utc=datetime.now(timezone.utc).isoformat(), stats=output, stdout_chars=len(raw), candidates=rows)
for n,q in enumerate(terms[int(sys.argv[2])-1:],int(sys.argv[2])):
    print(json.dumps(query(n,q),ensure_ascii=False))
