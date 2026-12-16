"""Run from the repository root. Optionally compare a search replay to the logged queries."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys

here = Path(__file__).resolve().parent
manifest = json.loads((here / "read_manifest.json").read_text())
for name, expected in manifest['files'].items():
    if Path(name).is_file() and sha256(Path(name).read_bytes()).hexdigest() == expected:
        continue
    # The active handoff documents can change. Verify their historical version.
    assert not name.startswith("data/sources/") and not name.endswith(".py"), name
    data = subprocess.check_output(["git", "show", manifest["head_at_entry"] + ":" + name])
    assert sha256(data).hexdigest() == expected, name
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
    [(636,722,'可能不会再考察英语了')],
    [(266,384,'英文文献阅读翻译'),(335,353,'如果有外教在场，需要全程英文作答')],
    [(3123,3154,'没有再去参加线下环节'),(3154,3392,'英文自我介绍、英文提问'),(4706,4786,'英语介绍我的学院'),(5188,5247,'英译中部分')],
    [(1759,1766,'就没太花时间了'),(1789,1840,'准备了两版英文自我介绍'),(1840,2118,'然后回答一个日常英语问题就结束了'),(2118,2143,'候补'),(0,137,'南开学硕候补上了'),(2497,2536,'没有问任何科研和竞赛')]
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
