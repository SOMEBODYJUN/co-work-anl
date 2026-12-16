"""Replay from repo root using a cache previously built by corpus.py. No raw snippets printed."""
from datetime import datetime, timezone
from pathlib import Path
import json, re, sqlite3, subprocess, sys

cache = Path(sys.argv[1])
tool = 'research/A/20261212_language_study/tools/corpus.py'
db = sqlite3.connect(cache.resolve().as_uri()+'?mode=ro', uri=True)
excluded = set('ZH-B9DCEB9556 TI-70DBCC23E5 ZH-7A765383E4 ZH-0A6F611BD9 ZH-C2FAAF586E'.split())
seed = 'ZH-DCD3A8A8A4'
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
topics = {sid for sid, title in db.execute("SELECT source_id,title FROM docs WHERE kind='article'") if re.search(r'数|统|概',title)}
terms = ['--seed '+seed,'英文自我介绍 翻译','英语自我介绍 翻译','英文自我介绍 英文提问','英语自我介绍 英语提问',
         '英文自我介绍 英文问题','英语自我介绍 英语问题','英文自我介绍 不再','英文自我介绍 就没','英语自我介绍 只有',
         '英文自我介绍 只考','英语自我介绍 只考','英文自我介绍 英语问题','英语自我介绍 英文问题','英文自我介绍 英语提问','英语自我介绍 英文提问']
terms += ['英文自我介绍 要求','英语自我介绍 要求','英文自我介绍 通知','英语自我介绍 通知','准备英文自我介绍','准备英语自我介绍','英文自我介绍 没有再','英语自我介绍 没有再','只有英文自我介绍','只有英语自我介绍','英文自我介绍 只问','英语自我介绍 只问','英文自我介绍 没有问','英语自我介绍 没有问']
def query(i, q):
    cmd = ['python3','-B',tool,'--db',str(cache),'search',*q.split(),'--mask','none','--origin','reader','--limit','1000']
    raw = subprocess.check_output(cmd,text=True)
    output = json.loads(raw)
    assert output['total_sources']==len(output['hits'])
    rows = []
    for rank,h in enumerate(output.pop('hits'),1):
        sid=h['thread_id']
        spans=[(s['start'],s['end']) for s in h['evidence'] if s['field']=='text']
        gap=max((abs(i-j) for i,_ in spans for j,_ in spans),default=None)
        rows.append(dict(rank=rank, thread=sid, source=h['source_id'], chars=sizes[sid], excluded=sid in excluded,
                         seed=sid==seed, title_topic=sid in topics, year=years[sid], first_match_gap=gap))
    return dict(id=f'Q{i:02}', command=cmd, utc=datetime.now(timezone.utc).isoformat(), stats=output, stdout_chars=len(raw), candidates=rows)
for n,q in enumerate(terms[int(sys.argv[2])-1:],int(sys.argv[2])):
    print(json.dumps(query(n,q),ensure_ascii=False))
