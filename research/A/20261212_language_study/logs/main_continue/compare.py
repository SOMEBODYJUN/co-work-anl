"""Render semantic content without repeated provenance fields; record actual reads.

Run from repository root. This is a display aid, not semantic evaluation.
"""
import datetime
import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
LOG = Path(__file__).with_name('reads.jsonl')

def stamp(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(BASE)), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw))

def clean(value):
    if isinstance(value, list):
        return [clean(x) for x in value]
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()
                if k not in {'source_sha', 'source_year', 'source_sha256', 'reader', 'read_sources', 'cost', 'input_first_refs', 'source_hash', 'first_cost', 'article_sha256', 'input_sha256', 'input_file_sha256', 'primary_sha256'}}
    return value

for sid in sys.argv[1:]:
    assert (BASE/'analysis/dev1_eval_main'/('reference_'+sid+'.json')).exists()
    seen = {}
    for arm in ('primary', 'independent', 'm0', 'm1', 'm2'):
        path=BASE/'outputs'/arm/(sid+('.first' if arm in ('primary','independent') else '')+'.json')
        if not path.exists():
            print(sid, arm, 'MISSING; not evaluated')
            continue
        obj=json.loads(path.read_text())
        lines = []
        for k, v in clean(obj).items():
            if k == 'claims':
                for c in v:
                    cid = c.pop('id')
                    content = json.dumps(c,ensure_ascii=False,separators=(',',':'))
                    lines.append(cid+' '+('IDENTICAL '+seen[content] if content in seen else content))
                    seen.setdefault(content,arm+'/'+cid)
            else:
                content = json.dumps(v,ensure_ascii=False,separators=(',',':'))
                lines.append(k+' '+('IDENTICAL '+seen[(k,content)] if (k,content) in seen else content))
                seen.setdefault((k,content),arm+'/'+k)
        text='\n'.join(lines)
        print(arm, text)
        with LOG.open('a') as f:
            f.write(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                op='semantic_view', rendered_chars=len(text), **stamp(path)), ensure_ascii=False)+'\n')
