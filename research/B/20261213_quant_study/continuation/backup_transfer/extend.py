"""Second, disjoint look for first-person actions after reviewing the outside-B formal screen."""
import argparse
import json
from frame import HERE, ROOT, OPTIONS, B, OTHER, PREVIOUS, TOPIC, frame, corpus, checksum, write, re, csv, Counter

SIGNAL = re.compile('offer|保底|优营|待录取|拟录取|预录取|接收我',re.I)
OPERATE = re.compile('鸽了|鸽掉|放弃了|拒绝了|拒了|拒掉|婉拒|推掉|只填|没[有]?去|不再[投报]|继续[投报]|选择了')


def extended():
    docs,ids,_,selected,info=frame()
    assert info['sha256']==json.loads((HERE/'locked/frame.json').read_text())['sha256']
    seen={r['family'] for r in selected}
    for f in PREVIOUS:
        with (OPTIONS/f).open(newline='',encoding='utf8') as reader:
            seen.update(r['family'] for r in csv.DictReader(reader))
    prior=corpus()[3]
    for rel in OTHER:
        for k in set(re.findall(r'[A-Z]{2}-[0-9A-F]{10}',(B / rel).read_text(encoding='utf8'))) & docs.keys():
            prior[ids[k]['family']].add(rel)
    comments=Counter(r['thread_id'] for r in docs.values() if r['kind']=='comment')
    rows=[]
    for k,d in sorted(docs.items()):
        f=ids[k]['family']
        if f in prior or f in seen or d['kind']!='article' or not TOPIC.search(d['text']+d['title']): continue
        t=d['text']
        if '我' not in t or not SIGNAL.search(t) or not OPERATE.search(t): continue
        gap=min(abs(m.start()-n.start()) for m in SIGNAL.finditer(t) for n in OPERATE.finditer(t))
        rows.append(dict(source_id=k,source_sha=d['sha'],family=f,body_chars=len(t),comments=comments[k],
                         other_B='',gap=gap,selected=int(gap<=1000)))
    return docs,ids,rows,[r for r in rows if r['selected']]


def main(out):
    _,_,rows,selected=extended()
    out.mkdir(parents=True,exist_ok=False)
    write(out/'matched.csv',rows)
    write(out/'selected.csv',selected)
    def summary(rr):
        return dict(threads=len(rr),families=len({r['family'] for r in rr}),body_chars=sum(r['body_chars'] for r in rr),
                    comments=sum(r['comments'] for r in rr))
    n=dict(matched=summary(rows),selected=summary(selected))
    print(n)
    info=dict(counts=n,sha256={k:checksum(HERE/k) for k in ('locked/frame.json','extend.py','EXTENSION.md')},
              outputs={f.name:checksum(f) for f in sorted(out.glob('*.csv'))})
    (out/'frame.json').write_text(json.dumps(info,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=type(HERE))
    main(p.parse_args().output)
