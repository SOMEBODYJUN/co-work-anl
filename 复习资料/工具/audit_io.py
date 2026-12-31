"""Serialize explicitly authored independent checks; no automatic verdicts."""
import copy
import fcntl
import json
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def save_records(book,ch,records):
    """Merge distinct task IDs under one file lock for parallel chapter work."""
    path=ROOT/f'研究记录/复核/{book}-{ch:02d}.jsonl'
    path.parent.mkdir(exist_ok=True)
    with path.open('a+',encoding='utf-8') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX)
        stream.seek(0)
        old=[json.loads(line) for line in stream if line.strip()]
        ids={r['id'] for r in old}
        for record in records:
            if record['id'] in ids:raise ValueError('already audited '+record['id'])
            ids.add(record['id']);old.append(record)
        stream.seek(0)
        stream.truncate()
        stream.write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in old))
        stream.flush();os.fsync(stream.fileno())
    print(path.name,len(old))

def save(book,ch,entries):
    source={r['id']:r for r in map(json.loads,(ROOT/f'研究记录/批次/{book}-{ch:02d}.jsonl').read_text().splitlines())}
    records=[]
    for item in entries:
        n,reason,*patch=item;key=f'{book}-{ch:02d}-{n:03d}'
        record=dict(id=key,verdict='confirm',reason=reason)
        if patch:
            replacement=copy.deepcopy(source[key]);replacement.update(patch[0])
            record.update(verdict='revise',replacement=replacement)
        records.append(record)
    save_records(book,ch,records)
