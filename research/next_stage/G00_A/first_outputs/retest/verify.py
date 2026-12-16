"""Run from the repository root. Optionally compare a search replay to the logged queries."""
from hashlib import sha256
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
manifest = json.loads((here / "read_manifest.json").read_text())
for name, expected in manifest['files'].items():
    assert sha256(Path(name).read_bytes()).hexdigest()==expected, name
assert sha256((here / "first.md").read_bytes()).hexdigest() == (here / "first.sha256").read_text().split()[0]
threads = manifest['threads']
ids = [s['thread'] for s in threads]
source = {}
for fn in ('articles', 'comments'):
    with Path(f'data/sources/{fn}.jsonl').open() as rows:
        for d in map(json.loads, rows):
            if d['thread_id'] in ids:
                source[d['source_id']] = d
for s in threads:
    sid = s['thread']
    docs = [d for d in source.values() if d['thread_id']==sid]
    assert s['all_documents']==[dict(source_id=d['source_id'], sha=d['sha'],title_chars=len(d['title']),text_chars=len(d['text'])) for d in docs]
    assert s['thread_chars']==sum(len(d['title']) + len(d['text']) for d in docs)
assert len(threads[1:])<=3 and sum(s['thread_chars'] for s in threads[1:])<=10000
for name,n in manifest['output_chars'].items():
    assert len((here / name).read_text())==n
checks = [
    [(598,644,'投了七所，全被拒了'),(700,784,'第二名直接被系统刷掉了'),(700,784,'一点点琢磨出来的')],
    [(242,403,'两个学期总排名也升到了专业第二'),(483,561,'专业课成绩挤进了专业第一'),(561,708,'最后没去'),(561,708,'拿到了优营'),(708,867,'山东大学数学学院')],
    [(0,73,'本科双非新能源专业，专业排名2/67'),(45,73,'第一轮落选，补录入选最终取得优秀营员资格'),(515,627,'第二轮自费营员资格申请'),(515,627,'最后确认入学厦大可报销旅费')],
    [(196,281,'中上211'),(867,990,'只入了吉大的'),(1189,1328,'对211、双非十分友好'),(1439,1494,'基本只要2的专业第一'),(3410,3507,'对于211非前3'),(2088,2236,'只让我介绍')]
]
for sid,spans in zip(ids,checks,strict=True):
    for start,end,quote in spans:
        assert quote in source[sid]['text'][start:end],(sid,start,end)
def normalized(log):
    for row in map(json.loads, log.read_text().splitlines()):
        row['stats'].pop('seconds')
        yield row['id'],row['stats'],row['candidates']
logs = list(normalized(here/'search.jsonl'))
for s in threads:
    assert s['ranks']=={qid:h['rank'] for qid,_,rows in logs for h in rows if h['thread']==s['thread'] and not h['excluded']}
if len(sys.argv)>1:
    assert logs==list(normalized(Path(sys.argv[1])))
print(f"OK: {len(threads)} threads, {len(source)} documents, {sum(map(len,checks))} spans, {len(logs)} queries. Replay checked: {len(sys.argv)>1}")
