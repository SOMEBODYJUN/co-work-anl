"""Deterministic source screen plus explicit purposive title choices. No question snippets emitted."""
import csv
import json
from pathlib import Path
import re
import sqlite3
import sys
from collections import Counter

D = Path(__file__).resolve().parent
P = D.parents[1]
sys.path.insert(0,str(P))
from leads import docs, ids, sha, family, retrieve, read, write, checksum, B, R

BASE = '99077ad8e3189088e2b202abab7822b19215b05c'
J = B.parent/'20261214_restarted/joint_structure'
F = B/'final_joint'


def hashed(path):
    sha[str(path.relative_to(R))] = checksum(path)
    return path


def psv(path):
    with hashed(path).open(encoding='utf8',newline='') as s:
        return list(csv.DictReader(s,delimiter='|'))


def frame():
    for p in [D/'lock.py', P/'leads.py', B/'portfolios/v2/readlists.py']:
        hashed(p)
    prior = {family(r['sid']) for p in [P/'prior.psv',P/'followup/prior.psv',P/'verification/prior.psv',
                                       P/'validation_followup/prior.psv'] for r in psv(p)}
    seen = {family(r['sid']) for r in read(P/'verification/seen.csv')}
    seen |= {family(r['sid']) for r in map(json.loads,hashed(P/'validation_followup/shown.jsonl').open())}
    joint = read(J/'locked/sources.csv')
    indexed = {r['family'] for r in joint}
    measured = {r['family'] for r in joint if r['frame'] or r['blocked_family']=='1'}
    measured |= {r['family'] for p in [F/'results/matrix.csv', J/'results/matrix.csv'] for r in read(p)}
    shortlisted = {r['family'] for p in [F/'locked/candidates.csv',F/'follow_locked/candidates.csv'] for r in read(p)}
    with sqlite3.connect((R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        ai = {family(s) for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    old = {r['sid']:r for r in retrieve()}
    blocked = {r['family'] for r in old.values() if r['blocked']}
    expanded = ['面试|复试|答辩|面经|导师面|老师问|抽题|考官|拷打|面完',
                '文章|大创|科研|项目|论文|竞赛|毕设|复现|课题|研究方向|数学建模|比赛|负责',
                '我|本人|笔者|楼主|咱|lz|鼠鼠|主包',
                '问我|问了|问的|追问|拷打|问.*课题|问.*项目|项目.*问|问.*科研|科研.*问']
    picks = {r['source_id']:r for r in psv(D/'picks.psv')}
    rows,roots = [],{}
    for sid,d in sorted(docs.items()):
        if d['kind']!='article':
            continue
        f,t = family(sid), d['text']
        gate_score = old.get(sid,{}).get('gate_score',0)
        hit = bool(re.search('保研|推免|夏令营|预推|九推|优营|入营',d['title']+t)
                   and all(re.search(q,t) for q in expanded))
        if not gate_score and not hit:
            continue
        reason = ('family_in_prior' if ids[sid]['family_in_prior'] else 'quality' if f in ai else
                  'preparation' if f in prior else 'joint' if f in measured else
                  'leads_blocked' if f in blocked else '')
        stratum = ('excluded' if reason else 'prior_shortlist' if f in shortlisted else
                   'prior_snippet' if f in seen else 'primary')
        selected = sid in picks
        rows.append(dict(source_id=sid,family=f,source_sha=d['sha'],gate_score=gate_score,
                         expanded=int(hit),chars=len(t),exclude=reason,stratum=stratum,
                         joint_indexed=int(f in indexed),snippet=int(f in seen),selected=int(selected)))
        if selected:
            assert picks[sid]['stratum']==stratum and not reason and f not in roots, sid
            roots[f] = sid
    assert set(roots.values())==picks.keys()
    members = [dict(root=roots[family(s)],source_id=s,family=family(s),kind=d['kind'],thread=d['thread_id'],
                    chars=len(d['text']),source_sha=d['sha']) for s,d in sorted(docs.items()) if family(s) in roots]
    return dict(frame=rows, members=members)


def save(out):
    tables = frame()
    out.mkdir(parents=True,exist_ok=False)
    for k,rows in tables.items():
        write(out/(k+'.csv'),rows)
    counts = Counter(r['exclude'] or r['stratum'] for r in tables['frame'])
    meta = dict(base=BASE,sha256=sha,output_sha256={p.name:checksum(p) for p in out.glob('*.csv')},counts=counts)
    (out/'lock.json').write_text(json.dumps(meta,sort_keys=True,indent=2)+'\n')
    print(counts,len(tables['members']))


if __name__=='__main__':
    save(Path(sys.argv[1]))
