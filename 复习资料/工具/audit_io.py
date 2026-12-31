"""Serialize explicitly authored independent checks; no automatic verdicts."""
import copy,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def save(book,ch,entries):
 source={r['id']:r for r in map(json.loads,(ROOT/f'研究记录/批次/{book}-{ch:02d}.jsonl').read_text().splitlines())}
 f=ROOT/f'研究记录/复核/{book}-{ch:02d}.jsonl';f.parent.mkdir(exist_ok=True)
 old=list(map(json.loads,f.read_text().splitlines())) if f.exists() else []
 for item in entries:
  n,reason,*patch=item;k=f'{book}-{ch:02d}-{n:03d}'
  rec=dict(id=k,verdict='confirm',reason=reason)
  if patch:
   replacement=copy.deepcopy(source[k]);replacement.update(patch[0]);rec.update(verdict='revise',replacement=replacement)
  if any(x['id']==k for x in old):raise ValueError('already audited '+k)
  old.append(rec)
 f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in old))
 print(f.name,len(old))
