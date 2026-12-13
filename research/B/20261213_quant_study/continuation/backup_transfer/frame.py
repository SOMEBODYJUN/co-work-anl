"""Select complete threads by formal-notice and choice language, prior to manual review."""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
OPTIONS = B / 'joint_followup/options'
sys.path.insert(0, str(OPTIONS))
from retrieve import ROOT, corpus, checksum, write

TOPIC = re.compile('保研|推免|预推|夏令营|优营|九推')
NOTICE = re.compile('[拟待]录取|接受录取|确认录取|录取通知')
ACTION = re.compile('放弃|只填|推掉|拒了|拒掉|拒绝了|鸽了|鸽掉|婉拒|继续[报面投]|毁约|没[有]?去')
REPLY = re.compile('接受.{0,6}(?:[拟待]录取|录取通知)|[拟待]录取.{0,6}(?:确认|接受|同意)|确认.{0,4}[拟待]录取|'
                   '[拟待]录取通知|[拟待]录取.{0,4}放弃|[拟待]录取.{0,4}(?:拒绝|点)|回复时限')
PREVIOUS = ('results/alternatives.csv', 'results/paths.csv', 'extension/locked/context.csv',
            'extension/locked/review.csv','extension/checks/cases.csv')
OTHER = ('joint_followup/phase/extensions.psv','joint_followup/phase/orders.psv',
         'joint_followup/credentials/observations.psv','joint_followup/eligibility/evidence.tsv',
         'joint_followup/structure/profiles.psv','continuation/comment_evidence/locked/review_ids.csv',
         'continuation/report_retrieval/results/additional_evidence.csv')


def frame():
    docs, ids, hashes, prior = corpus()
    for path in [HERE / 'frame.py', OPTIONS / 'retrieve.py', HERE / 'DESIGN.md']:
        hashes[str(path.relative_to(ROOT))] = checksum(path)
    reviewed = set()
    for rel in PREVIOUS:
        path = OPTIONS / rel
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        with path.open(encoding='utf8',newline='') as f:
            reviewed.update(r['family'] for r in csv.DictReader(f))
    for rel in OTHER:
        path = B / rel
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        for k in set(re.findall(r'[A-Z]{2}-[0-9A-F]{10}',path.read_text(encoding='utf8'))) & docs.keys():
            prior[ids[k]['family']].add(rel)
    comments = Counter(r['thread_id'] for r in docs.values() if r['kind']=='comment')
    rows = []
    for k,d in sorted(docs.items()):
        if d['kind']!='article': continue
        fam = ids[k]['family']
        t = d['text']
        if not TOPIC.search(t+d['title']) or not NOTICE.search(t) or not ACTION.search(t): continue
        gap = min(abs(m.start()-n.start()) for m in NOTICE.finditer(t) for n in ACTION.finditer(t))
        reply = int(bool(REPLY.search(t)))
        rows.append(dict(source_id=k, source_sha=d['sha'], family=fam, body_chars=len(t), comments=comments[k],
                         prior_options=int(fam in reviewed), other_B='|'.join(sorted(prior.get(fam,()))),
                         gap=gap, reply=reply, selected=int(fam not in reviewed and (gap<=200 or reply))))
    selected = [r for r in rows if r['selected']]
    assert not reviewed & {r['family'] for r in selected}
    def summary(rr):
        return dict(threads=len(rr),families=len({r['family'] for r in rr}),body_chars=sum(r['body_chars'] for r in rr),
                    comments=sum(r['comments'] for r in rr))
    counts = dict(documents=len(docs), articles=sum(d['kind']=='article' for d in docs.values()),
                  families=len({v['family'] for v in ids.values()}),previous_option_families=len(reviewed),
                  matched=summary(rows),after_exclusion=summary([r for r in rows if not r['prior_options']]),
                  selected=summary(selected),outside_other_B=summary([r for r in selected if not r['other_B']]))
    return docs,ids,rows,selected,dict(base='3b2066713313e3a1cc2ae57819e14ee75b09c64b',counts=counts,sha256=hashes)


def main(out):
    _,_,rows,selected,info=frame()
    out.mkdir(parents=True,exist_ok=False)
    for k,rr in [('matched',rows),('selected',selected)]:
        write(out / (k+'.csv'),rr)
    info['outputs']={f.name:checksum(f) for f in sorted(out.glob('*.csv'))}
    (out/'frame.json').write_text(json.dumps(info,indent=2)+'\n')
    print(info['counts'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
