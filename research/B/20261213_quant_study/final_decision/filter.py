"""Freeze the search frame without inspecting text or assigning labels."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import json
import re
import sys

HERE = Path(__file__).resolve().parent
B = HERE.parent
sys.path.insert(0,str(B/'joint_followup/options'))
from retrieve import corpus, checksum, write, ROOT

# Each row references an article, the parent of a comment, or a prior family key.
OLD = ['joint_followup/options/' + name for name in (
    'results/alternatives.csv', 'results/paths.csv', 'extension/locked/context.csv',
    'extension/locked/review.csv', 'extension/checks/cases.csv'
)] + ['continuation/backup_transfer/'+s+'/selected.csv' for s in (
    'locked','expansion','extra_lock','target_lock')]
OTHER = [
    'continuation/backup_transfer/timing/locked/selected.csv',
    'continuation/backup_transfer/measured/threads.csv',
    'continuation/backup_transfer/results/extra_threads.csv',
    'continuation/backup_transfer/outcomes/evidence.csv',
    'continuation/options_joint_next/results/inventory.csv',
    'continuation/schedule_conflict/locked/candidates.csv',
    'continuation/schedule_conflict/results/sources_reviewed.csv',
    'continuation/gate_requirements/results/evidence.csv',
    'continuation/gate_transfer/anchors.psv',
    'continuation/gate_transfer/challenge.csv',
    'continuation/gate_contrast_next/results/sources.csv',
    'continuation/joint_decision/results/matrix.csv',
    'joint_followup/eligibility/evidence.tsv', 'joint_followup/credentials/observations.psv',
]
TOPIC = re.compile('保研|推免|入营|夏令营|优营|九推|预推')
WAIT = re.compile(r'候补|递补|补录|补到|补上|补进|(?<![a-z])wl(?![a-z])|waiting|备取|替补|候选|排名外',re.I)


def dataset():
    docs, ids, hashes, prior = corpus()
    marked = defaultdict(set)
    for n,path in enumerate(OLD+OTHER):
        source = B/path
        hashes[str(source.relative_to(ROOT))] = checksum(source)
        with source.open(encoding='utf-8-sig',newline='') as fh:
            if n < len(OLD):
                fam = {r['family'] for r in csv.DictReader(fh)}
            else:
                fam = {ids[s]['family'] for s in set(re.findall(r'[A-Z]{2}-[A-F0-9]{10}',fh.read())) & docs.keys()}
        assert fam
        for f in fam:
            marked[f].add(path)
        if n+1==len(OLD):
            assert len(marked)==144
    return docs,ids,hashes,prior,marked


def screen(out):
    docs,ids,hashes,prior,marked = dataset()
    out.mkdir(exist_ok=False,parents=True)
    leads=[]
    anchors={}
    for s,d in sorted(docs.items()):
        t=docs[d['thread_id']]
        if not TOPIC.search(t['text'] + t['title']):
            continue
        matches=list(WAIT.finditer(d['text']))
        if matches:
            f=ids[s]['family']
            leads.append(dict(source=s,thread=d['thread_id'],family=f,source_sha=d['sha'],
                              hits=len(matches),excluded=int(f in marked)))
            if f not in marked:
                anchors[d['thread_id']]=1
    inventory=[]
    for s,d in sorted(docs.items()):
        if d['thread_id'] in anchors:
            f=ids[s]['family']
            inventory.append(dict(thread=d['thread_id'],source=s,kind=d['kind'],family=f,source_sha=d['sha'],
                                  length=len(d['text']),in_other_B=int(f in prior)))
    write(out/'excluded.csv',[dict(family=f,paths=' '.join(sorted(v))) for f,v in sorted(marked.items())])
    write(out/'leads.csv',leads)
    write(out/'selected.csv',inventory)
    fresh=[r for r in leads if not r['excluded']]
    counts=dict(corpus=len(docs),families=len({r['family'] for r in ids.values()}),
                excluded_families=len(marked),matches=len(leads),held_sources=len(fresh),
                threads=len(anchors),comments=len(inventory)-len(anchors),
                held_families=len({r['family'] for r in fresh}),
                outside_other_B=len({r['family'] for r in fresh if r['family'] not in prior}),
                characters=sum(r['length'] for r in inventory))
    for p in (HERE/'filter.py', HERE/'DESIGN.md', B/'joint_followup/options/retrieve.py'):
        hashes[str(p.relative_to(ROOT))]=checksum(p)
    record=dict(counts=counts,sha256=hashes)
    (out/'frame.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
    return counts


if __name__ == '__main__':
    print(screen(Path(sys.argv[1])))
