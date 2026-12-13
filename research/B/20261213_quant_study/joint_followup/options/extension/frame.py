"""Enumerate the short-form transfer frame. No labels assigned from regex."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from retrieve import corpus, ROOT, LOOKUP, checksum, write

SIGNAL = r'(?:offer|保底|优营|拟录取|待录取|录取通知)'
DECISION = r'(?:放弃|鸽[掉了]|没去|拒[了绝]|错过|就没|不去|不再报|选择了|接受|没[有]?参加)'
PATTERN = re.compile(f'{SIGNAL}.{{0,40}}{DECISION}|{DECISION}.{{0,40}}{SIGNAL}', re.I)


def build():
    docs, ids, hashes, prior = corpus()
    previous = set()
    for path in [HERE.parent / 'results' / f'{name}.csv' for name in ['alternatives', 'paths']]:
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        with path.open(newline='', encoding='utf8') as f:
            previous.update(r['family'] for r in csv.DictReader(f))
    for path in [HERE.parent / 'retrieve.py', HERE / 'frame.py']:
        hashes[str(path.relative_to(ROOT))] = checksum(path)
    cs = Counter(r['thread_id'] for r in docs.values() if r['kind']=='comment')
    hits = []
    for k, r in docs.items():
        family = ids[k]['family']
        if family in previous:
            continue
        parent = docs[r['thread_id']]
        if not LOOKUP['path'].search(parent['text'] + parent['title'] + r['text']):
            continue
        m = PATTERN.search(r['text'])
        if m:
            hits.append(dict(source_id=k, source_sha=r['sha'], family=family,
                             tier='reused_B' if family in prior else 'outside_B_list',
                             n_chars=len(r['text']), thread=r['thread_id'], kind=r['kind'],
                             thread_comments=cs[r['thread_id']], left=m.start(), right=m.end(),
                             short=int(len(r['text']) <= 1400)))
    assert not {x['family'] for x in hits} & previous
    return docs, ids, hashes, previous, hits


def run(out):
    docs, ids, fp, previous, hits = build()
    out.mkdir(parents=True, exist_ok=True)
    write(out / 'frame.csv', hits)
    n = dict(documents=len(docs), corpus_families=len({r['family'] for r in ids.values()}),
             previous_families=sorted(previous), hits=len(hits))
    for tier in ['short', 'reused_B', 'outside_B_list']:
        subset = [r for r in hits if r['short'] and (tier=='short' or r['tier']==tier)]
        n[tier] = dict(documents=len(subset), comments=sum(r['kind']=='comment' for r in subset),
                       families=len({r['family'] for r in subset}),
                       threads=len({r['thread'] for r in subset}))
    print(n)
    (out / 'frame.json').write_text(json.dumps(dict(counts=n, sha256=fp), indent=2)+'\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
