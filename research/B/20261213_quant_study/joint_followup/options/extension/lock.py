"""Lock source-linked observations, leaving the decision comparison for a separate run."""
import csv
import json
import sys
from pathlib import Path

from frame import HERE, ROOT, build, checksum, write
from evaluate import locate


def read(name):
    with (HERE / name).open(encoding='utf8', newline='') as f:
        for row in csv.DictReader(f, delimiter='|'):
            assert None not in row and all(row.values()), row
            yield row


def freeze(out):
    docs, ids, fp, old, hits = build()
    short = {h['source_id']:h for h in hits if h['short']}
    review = list(read('review.psv'))
    assert list(short) == [r['source_id'] for r in review]
    table = [{**short[r['source_id']], **r} for r in review]
    actions, context, spans = [], [], []
    by_key = {}
    for filename, dest, key in [('actions.psv',actions,'key'),('context.psv',context,'item')]:
        for r in read(filename):
            s = r['source_id']
            fam = ids[s]['family']
            d = docs[s]
            assert fam not in old and r[key] not in by_key
            src = dict(source_id=s, thread_id=d['thread_id'], family=fam, kind=d['kind'],
                       thread_year=docs[d['thread_id']]['year'], source_sha=d['sha'])
            spans.extend(locate(docs,src,r[key],r.pop('anchors')))
            if key=='key':
                assert r['signal'] in 'YyNn?' and r['ack'] in 'YyNn?'
                assert r['signal'].upper()!='N' or r['ack'].upper()=='N'
                assert r['ack'].upper()!='Y' or r['signal'].upper()=='Y'
                assert r['link'] in ('linked','list')
                r['tier'] = short[s]['tier']
            elif r['link']!='-':
                assert (fam == by_key[r['link']]) == (r['role']!='parallel')
            by_key[r[key]]=fam
            dest.append({**r,**src})
    assert {r['source_id'] for r in actions} == {r['source_id'] for r in review if r['status']=='index'}
    out.mkdir(parents=True, exist_ok=True)
    for name, data in [('actions',actions),('context',context),('evidence',spans),('review',table)]:
        write(out/(name+'.csv'),data)
    for p in [HERE / n for n in ('DESIGN.md','actions.psv','context.psv','review.psv','lock.py','inputs/frame.csv','inputs/frame.json','../evaluate.py')]:
        fp[str(p.resolve().relative_to(ROOT))]=checksum(p)
    meta = dict(sha256=fp, outputs={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'lock.json').write_text(json.dumps(meta, indent=2)+'\n')
    print(len(actions),len(context),len(spans),len(table))


if __name__=='__main__':
    freeze(Path(sys.argv[1]))
