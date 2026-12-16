"""Deterministic retrieval for the exploratory review. Uses both source JSONL files."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
import sqlite3
import sys

HERE = Path(__file__).resolve().parent
P = HERE.parent
sys.path.insert(0, str(P / 'gate_joint'))
import run as gj

leads = gj.leads
docs, ids, root = leads.docs, leads.ids, leads.R
prefix = re.compile('面试|复试|面经|面了|夏令营|推免|预推|优营|私面|保研|导师|上岸')
q = re.compile('问|？|讲讲|拷打|介绍了|聊了|考官|让我|被cue')
w = re.compile(r'论文|毕设|课题|项目|竞赛|数模|建模|大创|挑战杯|美赛|国赛|比赛|做的|获奖|国创|代码|实习|课设|创新点|互联网\+|证明|算法|模型|实验|[a-zA-Z]{2,}')
admission = re.compile('保研|选拔|复试|夏令营|入营|推免|预推|直博|优营|九推|面经')
near = re.compile('(?:问|拷打|介绍|承担|讲解).{0,13}(?:论文|科研|项目|数模|课题|比赛|建模|大创|竞赛|实验|实习)|(?:论文|科研|项目|数模|课题|比赛|建模|大创|竞赛|实验|实习).{0,12}(?:问|拷打|介绍|承担|讲解)')
cue = re.compile('每次面试|都提问了|同一.{0,7}项目|另一个项目|两个项目|两项大创|前一天晚上|面试前一|昨天|简历上|正在看|课设|课程设计|建模中|参与的科研|亲自|架构为什么')
target = re.compile('国科叉|美国城市景观')
oldpsv = [P / name for name in (HERE/'prior_inputs.txt').read_text().splitlines()]


def hits(doc):
    text = doc['text']
    both = text + doc['title']
    if prefix.search(both):
        indexes = [m.start() for m in q.finditer(text)]
        grouped = defaultdict(list)
        for m in w.finditer(text):
            if any(abs(m.start() - pos) < 80 for pos in indexes):
                grouped[m[0].lower()].append(m.start())
        repeated = [k for k, v in grouped.items() if v[-1] - v[0] > 200]
        if repeated:
            yield 'repeat', '+'.join(repeated)
    if admission.search(both) or doc['kind'] == 'comment':
        if m := near.search(text):
            yield 'near', m[0]
        if (m := cue.search(text)) and ('面试' in text or '问' in text):
            yield 'cue', m[0]
    if m := target.search(both):
        yield 'follow', m[0]


def records(path, delimiter=','):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def search(output):
    paths = dict(frame=P/'gate_joint/heldout/locked/frame.csv',
                 xh=root/'research/B/20261214_restarted/joint_structure/results/matrix.csv',
                 prior=P/'decision_validation/prior_source_ids.txt',
                 guide=P.parent/'A02/same_work_followup/relation_decisions.jsonl',
                 continuation=P.parent/'A02/same_work_continuation/relation_decisions.jsonl')
    old = {lead for p in oldpsv for lead in re.findall('[A-Z]{2}-[0-9A-F]{10}', p.read_text())}
    frame = {r['source_id']: r for r in records(paths['frame'])}
    joint = {r['source']: r['id'] for r in records(paths['xh'])}
    prior = set(paths['prior'].read_text().splitlines())
    a02 = {s for label in ('guide','continuation') for s in
           re.findall('[A-Z]{2}-[0-9A-F]{10}', paths[label].read_text())}
    with sqlite3.connect((root/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        flagged = {leads.family(s) for s, in c.execute(
            'select doc_id from source_quality where exclude_from_strict_view=1')}
    def family_set(source_ids):
        return {leads.family(s) for s in source_ids}

    oldfam = family_set(old)
    roots = {r['source']: r for r in records(HERE/'reviews.psv', '|')}
    families = {leads.family(s): s for s in roots}
    assert len(families) == len(roots)
    assert not (set(families) & (oldfam | flagged))
    found = []
    for sid, doc in docs.items():
        s = doc['thread_id']
        f = ids[s]['family']
        for query, term in hits(doc):
            found.append(dict(query=query, sid=sid, kind=doc['kind'], thread=s, family=f,
                              match=term, old_B03_source=int(s in old), old_B03_family=int(f in oldfam),
                              old_frame=frame.get(s, {}).get('exclude') or ('indexed' if s in frame else 'outside'),
                              quality_flag=int(f in flagged), selected_root=int(s in roots)))
    assert set(roots) <= {r['sid'] for r in found}
    gj.write(output/'hits.csv',found)
    totals = []
    for name in ('repeat','near','cue','follow','union'):
        for scope in ('all','outside_B03_source','outside_B03_family_and_quality'):
            subset = [r for r in found if (name == 'union' or r['query'] == name)
                      and (scope == 'all' or (not r['old_B03_source'] if scope == 'outside_B03_source'
                           else not (r['old_B03_family'] or r['quality_flag'])))]
            totals.append(dict(query=name, scope=scope,
                               articles=len({r['sid'] for r in subset if r['kind']=='article'}),
                               comments=len({r['sid'] for r in subset if r['kind']=='comment'}),
                               threads=len({r['thread'] for r in subset}),
                               families=len({r['family'] for r in subset}),
                               roots_hit=len({r['sid'] for r in subset if r['sid'] in roots})))
    gj.write(output/'queries.csv', totals)
    members = []
    for sid, doc in docs.items():
        f = leads.family(sid)
        if f in families:
            members.append(dict(root=families[f], family=f, sid=sid, kind=doc['kind'],
                                chars=len(doc['text']), source_sha=doc['sha']))
    gj.write(output/'reviewed.csv',members)
    audits = []
    for s, note in roots.items():
        f = leads.family(s)
        group = Counter(r['kind'] for r in members if r['root'] == s)
        audits.append(dict(**note, family=f, articles=group['article'], comments=group['comment'],
                           old_frame=frame[s]['exclude'] or frame[s]['stratum'] if s in frame else 'outside',
                           old_prior_list=int(s in prior), old_joint=joint.get(s,''),
                           family_in_prior=ids[s]['family_in_prior'], old_A02=int(s in a02),
                           old_B03_psv_family=int(f in oldfam), quality_flag=int(f in flagged)))
    gj.write(output/'audit.csv',audits)
    return [*paths.values(), *oldpsv, P/'leads.py', P/'gate_joint/run.py', P/'gate_joint/DESIGN.md',
            leads.B/'portfolios/v2/readlists.py']
