"""Freeze new option families before reading outcomes. Python 3.10+."""
from pathlib import Path
import sys
import csv
import json
import re
import argparse
from collections import Counter

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from follow import follow, HERE, OPTIONS, PREVIOUS, OTHER, B, TOPIC, checksum, write, corpus
from measure import check_lock
from extend import SIGNAL

SPECIAL = re.compile('作废|退回|过期|违约|毁约|失效|限时|收回|反悔|被鸽|取消.{0,6}资格|失去.{0,6}资格|不再.{0,8}有效|保留.{0,6}名额|(?:截止|之前|前|时内|限).{0,6}(?:答复|回复|接受|确认)|(?:答复|回复|接受|确认).{0,6}(?:截止|之前|时内|期限)')
GATE = re.compile(SPECIAL.pattern + '|承诺|释放|签了|签署|确认函|留[名位]|录取通知|开系统|系统开|正式录取|拟录取|待录取')


def selection():
    docs, ids, previous, d = follow()
    previous.update(check_lock('D', HERE/'target_lock', d))
    seen = {r['family'] for r in previous.values()}
    for f in PREVIOUS:
        with (OPTIONS/f).open(newline='', encoding='utf8') as reader:
            seen.update(r['family'] for r in csv.DictReader(reader))
    prior = corpus()[3]
    for rel in OTHER:
        for k in set(re.findall(r'[A-Z]{2}-[0-9A-F]{10}', (B/rel).read_text(encoding='utf8'))) & docs.keys():
            prior[ids[k]['family']].add(rel)
    comments = Counter(d['thread_id'] for d in docs.values() if d['kind']=='comment')
    rows = []
    for k,d in sorted(docs.items()):
        f, t = ids[k]['family'], d['text']
        if f in seen or d['kind']!='article' or '我' not in t or not TOPIC.search(t+d['title']):
            continue
        gate = SPECIAL if f in prior else GATE
        gaps = [abs(a.start()-b.start()) for a in gate.finditer(t) for b in SIGNAL.finditer(t) if a.start()!=b.start()]
        if not gaps:
            continue
        rows.append(dict(source_id=k, family=f, source_sha=d['sha'], body_chars=len(t), comments=comments[k],
                         tier='prior_B' if f in prior else 'outside_B_list', other_B='|'.join(sorted(prior.get(f,()))),
                         gap=min(gaps), selected=int(f not in prior or min(gaps)<=12)))
    return docs, ids, seen, rows, [r for r in rows if r['selected']]


def main(out):
    docs, ids, seen, rows, selected = selection()
    out.mkdir(parents=True,exist_ok=False)
    write(out/'matched.csv', rows)
    write(out/'selected.csv', selected)
    count = dict(excluded=len(seen), matched=len(rows))
    for tier in ('prior_B','outside_B_list'):
        group = [r for r in selected if r['tier']==tier]
        count[tier] = dict(threads=len(group), families=len({r['family'] for r in group}),
                           chars=sum(r['body_chars'] for r in group), comments=sum(r['comments'] for r in group))
    files = ['select_timing.py','DESIGN.md','../target_lock/frame.json','../outcomes/run.json']
    info = dict(count=count, sha256={k:checksum(BASE/k) for k in files},
                outputs={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'frame.json').write_text(json.dumps(info,indent=2)+'\n')
    print(count)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    main(parser.parse_args().output)
