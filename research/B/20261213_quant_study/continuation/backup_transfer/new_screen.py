"""Disjoint additional reading frame. No policy results are used."""
import argparse
import json
import re
import csv
from pathlib import Path
from collections import Counter
from extend import HERE, ROOT, OPTIONS, B, OTHER, PREVIOUS, TOPIC, SIGNAL, frame, corpus, checksum, write, extended
from measure import check_lock

ACTION = re.compile('放弃|没[有]?去|冲突|撞|拒绝|拒了|确认|释放|继续|鸽|不再|选择|推掉|留了|舍弃|接受|接收|改签|退出|只填|取消')


def screen():
    docs, ids, _, a, _ = frame()
    b = extended()[-1]
    previous = check_lock('A', HERE/'locked', a) | check_lock('B', HERE/'expansion', b)
    seen = {r['family'] for r in previous.values()}
    prior = set(corpus()[3])
    for f in PREVIOUS:
        with (OPTIONS/f).open(newline='', encoding='utf8') as reader:
            prior.update(r['family'] for r in csv.DictReader(reader))
    for rel in OTHER:
        for k in set(re.findall(r'[A-Z]{2}-[0-9A-F]{10}', (B/rel).read_text(encoding='utf8'))) & docs.keys():
            prior.add(ids[k]['family'])
    comments = Counter(d['thread_id'] for d in docs.values() if d['kind']=='comment')
    rows = []
    for k, d in sorted(docs.items()):
        f = ids[k]['family']
        t = d['text']
        if d['kind'] != 'article' or f in prior or f in seen or '我' not in t or not TOPIC.search(t+d['title']):
            continue
        hits = list(SIGNAL.finditer(t))
        gaps = [abs(u.start()-v.start()) for u in hits for v in ACTION.finditer(t) if u.start()!=v.start()]
        if not gaps:
            continue
        rows.append(dict(source_id=k, source_sha=d['sha'], family=f, body_chars=len(t), comments=comments[k],
                         other_B='', mentions=len(hits), gap=min(gaps), selected=int(len(hits)>=3 and min(gaps)<=300)))
    selected = [r for r in rows if r['selected']]
    assert not {r['family'] for r in selected} & (prior|seen)
    return docs, ids, previous, rows, selected


def main(out):
    *_, rows, selected = screen()
    out.mkdir(parents=True, exist_ok=False)
    write(out/'matched.csv', rows)
    write(out/'selected.csv', selected)
    dependencies = ('new_screen.py','NEW_SCREEN.md','locked/frame.json','expansion/frame.json','measured/measure.json')
    def summary(pool):
        return dict(threads=len(pool), families=len({r['family'] for r in pool}),
                    chars=sum(r['body_chars'] for r in pool), comments=sum(r['comments'] for r in pool))
    info = dict(counts=dict(matched=summary(rows), selected=summary(selected)),
                sha256={k:checksum(HERE/k) for k in dependencies},
                outputs={f.name:checksum(f) for f in sorted(out.glob('*.csv'))})
    (out/'frame.json').write_text(json.dumps(info,indent=2)+'\n')
    print(info['counts'])


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
