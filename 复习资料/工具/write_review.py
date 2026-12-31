"""Serialize deliberately authored per-problem judgments; no mathematical classification."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def write_chapter(book,chapter,entries,append=False):
    source={r['id']:r for r in map(json.loads,(ROOT/f'研究记录/题面分章/{book}-{chapter:02d}.jsonl').read_text().splitlines())}
    target=ROOT/f'研究记录/批次/{book}-{chapter:02d}.jsonl'
    records=[]
    for n,method,outline,comparison,decisions in entries:
        key=f'{book}-{chapter:02d}-{n:03d}'
        r=source[key]
        ds=decisions
        if isinstance(ds,str):
            ds=[(p['id'],'keep',ds,None) for p in r['parts']]
        parts=[dict(part=p,status=s,reason=why,representative=ref) for p,s,why,ref in ds]
        if {x['part'] for x in parts}!={x['id'] for x in r['parts']}:
            raise ValueError((key,'part mismatch'))
        records.append(dict(id=key,method=method,solution_outline=outline,comparison=comparison,parts=parts,subparts=[]))
    previous=[]
    if append and target.exists():previous=[json.loads(s) for s in target.read_text().splitlines()]
    merged=previous+records
    if len({x['id'] for x in merged})!=len(merged):raise ValueError('duplicate record')
    target.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in merged))
    print(target.name,len(merged),'/',len(source))
