"""Display original inputs or semantic drafts; log exposure, never score by keywords."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]

def stamp(path):
    raw = path.read_bytes()
    return {'path': str(path.relative_to(BASE)), 'sha256': hashlib.sha256(raw).hexdigest()}

def show(path, value, mode):
    rendered = json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    print(rendered)
    with (HERE / 'reads.jsonl').open('a') as stream:
        stream.write(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            mode=mode, displayed_chars=len(rendered), **stamp(path)), ensure_ascii=False)+'\n')

def clean(obj):
    if isinstance(obj, list):
        return [clean(v) for v in obj]
    if isinstance(obj, dict):
        return {k: ([{'source_id': e.get('source_id'), 'quote': e.get('quote')} for e in v]
                    if k == 'evidence' and isinstance(v, list) else clean(v)) for k, v in obj.items() if k not in {
            'cost', 'reader', 'source_sha', 'source_sha256', 'source_year',
            'article_sha256', 'input_sha256', 'input_file_sha256', 'source_hash', 'evidence',
            'input_first_refs', 'primary_sha256', 'previous_sha256', 'revision_delta'}}
    return obj

mode, sid, *arms = sys.argv[1:]
if mode == 'original':
    path = BASE / 'inputs' / (sid+'.json')
    data = json.loads(path.read_text())
    value = {'article': {k: v for k, v in data['article'].items() if k not in {'meta', 'sha', 'thread_id', 'kind'}},
             'comments': [{k: v for k, v in r.items() if k in {'source_id', 'text', 'year'}} for r in data['comments']],
             'metadata_note': 'Full text and every comment; repeated hash/metadata omitted in this display. Input file fingerprint logged.'}
    show(path, value, mode)
elif mode == 'drafts':
    ref = BASE / 'analysis/dev2_eval_v4' / ('reference_'+sid+'.json')
    old_ref = BASE / 'analysis/dev2_eval_main' / ('reference_'+sid+'.json')
    assert ref.exists() or old_ref.exists(), 'Lock a finite original-source reference first'
    seen = {}
    for arm in arms:
        path = BASE / 'outputs' / arm / (sid+('.first' if arm in {'primary', 'independent'} else '')+'.json')
        if path.exists():
            print('ARM', arm)
            value = clean(json.loads(path.read_text()))
            for key in list(value):
                if key == 'claims':
                    items = []
                    for claim in value[key]:
                        code = json.dumps(claim, ensure_ascii=False, sort_keys=True)
                        if code in seen:
                            items.append({'identical_to': seen[code]})
                        else:
                            items.append(claim)
                            seen[code] = arm+'/'+str(claim.get('id'))
                    value[key] = items
                else:
                    code = json.dumps(value[key], ensure_ascii=False, sort_keys=True)
                    compound = (key, code)
                    if compound in seen:
                        value[key] = {'identical_to': seen[compound]}
                    else:
                        seen[compound] = arm+'/'+key
            show(path, value, 'draft/'+arm)
        else:
            print('MISSING', arm, sid)
else:
    raise ValueError(mode)
