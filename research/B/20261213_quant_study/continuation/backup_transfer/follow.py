"""Target reports where an author may have actually accepted a notice."""
import argparse
import csv
import json
import re
from pathlib import Path
from new_screen import HERE, OPTIONS, PREVIOUS, TOPIC, OTHER, B, ROOT, corpus, checksum, write, screen
from measure import check_lock

CONFIRM = re.compile('(?:接受|接收|点了|点掉|确认|拒绝|放弃|发了).{0,5}(?:待录取|拟录取|录取通知)|'
                     '(?:待录取|拟录取|录取通知).{0,8}(?:确认|接受|同意|拒绝|点|放弃)')


def follow():
    docs, ids, previous, _, c = screen()
    previous.update(check_lock('C',HERE/'extra_lock',c))
    seen = {r['family'] for r in previous.values()}
    for f in PREVIOUS:
        with (OPTIONS/f).open(newline='',encoding='utf8') as reader:
            seen.update(r['family'] for r in csv.DictReader(reader))
    prior = corpus()[3]
    for rel in OTHER:
        for k in set(re.findall(r'[A-Z]{2}-[0-9A-F]{10}',(B/rel).read_text(encoding='utf8'))) & docs.keys():
            prior[ids[k]['family']].add(rel)
    rows = []
    for k,d in sorted(docs.items()):
        f = ids[k]['family']
        t = d['text']
        if f in seen or d['kind']!='article' or not TOPIC.search(t+d['title']):
            continue
        if '我' not in t or not re.search('offer|优营|保底|候补|接收我',t,re.I) or not CONFIRM.search(t):
            continue
        comments = sum(x['thread_id']==k and x['kind']=='comment' for x in docs.values())
        rows.append(dict(source_id=k,source_sha=d['sha'],family=f,body_chars=len(t),comments=comments,
                         other_B='|'.join(sorted(prior.get(f,())))))
    return docs, ids, previous, rows


def main(out):
    rows = follow()[-1]
    out.mkdir(parents=True,exist_ok=False)
    write(out/'selected.csv',rows)
    deps = ['follow.py','TARGET.md','extra_lock/frame.json']
    record = dict(sha256={k:checksum(HERE/k) for k in deps},outputs={'selected.csv':checksum(out/'selected.csv')})
    (out/'frame.json').write_text(json.dumps(record,indent=2)+'\n')
    print(len(rows))


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
