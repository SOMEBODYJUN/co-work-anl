"""Rebuild both locks, check original anchors, and count independent records and linkage branches."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from lock import BASE, D, checksum, docs, family, ids, json, psv, read, save, write
from extend import supplement


def main(out):
    inputs = [D/n for n in ('profiles.psv','observations.psv','evidence.psv','boundary.psv',
                            'boundary_evidence.psv','reviews.psv','verify.py')]
    members, selection = {}, {}
    with TemporaryDirectory() as temp:
        for name, build in [('locked',save),('added',supplement)]:
            path = D/name
            fresh = Path(temp)/name
            build(fresh)
            for f in fresh.iterdir():
                assert f.read_bytes()==(path/f.name).read_bytes(), f
                inputs.append(path/f.name)
            for r in read(path/'frame.csv'):
                if int(r['selected']):
                    sid = r['source_id']
                    assert r['family']==family(sid) and not ids[sid]['family_in_prior']
                    assert not r['exclude'] and sid not in selection
                    selection[sid]=dict(batch=name,cohort=r['stratum'],snippet=r['snippet'],joint_indexed=r['joint_indexed'])
            for r in read(path/'members.csv'):
                s = r['source_id']
                assert s not in members and docs[s]['sha']==r['source_sha']
                members[s]=r
    article_ids={s for s,r in members.items() if r['kind']=='article'}
    assert len(selection)==len({family(s) for s in selection})==14
    assert len(members)==28 and len(article_ids)==20
    reviews = psv(D/'reviews.psv')
    assert len(reviews)==len(article_ids) and {r['source_id'] for r in reviews}==article_ids
    checks = psv(D/'observations.psv')
    boundaries = psv(D/'boundary.psv')
    index = {r['gate']:r for r in checks+boundaries}
    assert len(index)==len(boundaries)+len(checks)
    profiles = psv(D/'profiles.psv')
    assert {(r['source_id'],r['work']) for r in profiles}=={(r['source_id'],r['work']) for r in checks}
    assert all(r['link']=='exact' and int(r['task_complete']) and r['answer']=='?' for r in checks)
    assert len({r['source_id'] for r in checks})==2 and len(profiles)==3
    spans, coverage = [], []
    def anchor(s,gate,role,q):
        d = docs[s]
        assert d['text'].count(q)==1, (s,q)
        start = d['text'].index(q)
        spans.append(dict(source_id=s,family=family(s),source_sha=d['sha'],gate=gate,role=role,field='text',
                          start=start,end=start+len(q),quote=q))
    for r in reviews:
        s = r['source_id']
        anchor(s,'-',r['type'],r['quote'])
        root = members[s]['root']
        parts = {}
        for key,rows in [('gates',checks),('boundary',boundaries)]:
            actual = [p['gate'] for p in rows if p['source_id']==s]
            assert (' '.join(actual) or '-')==r[key]
            parts[key]=r[key]
        coverage.append(dict(source_id=s,family=family(s),root=root,**selection[root],type=r['type'],
                             n_main=sum(v['source_id']==s for v in checks),**parts))
    for path,records in [(D/'evidence.psv',checks),(D/'boundary_evidence.psv',boundaries)]:
        quotes=psv(path)
        assert {r['gate'] for r in quotes}=={r['gate'] for r in records}
        for r in quotes:
            s,g=r['source_id'], r['gate']
            assert index[g]['source_id']==s
            anchor(s,g,r['role'],r['quote'])
    summary=[]
    for part in ('primary','prior_snippet','prior_shortlist','all'):
        group=[r for r in coverage if part in (r['cohort'],'all')]
        gates=[v for v in checks if v['source_id'] in {r['source_id'] for r in group}]
        n=Counter((v['source_id'],v['work']) for v in gates)
        summary.append(dict(cohort=part,roots=len({r['root'] for r in group}),articles=len(group),
                            measured_sources=len({r['source_id'] for r in gates}),gates=len(gates),
                            different_material_keys=len(n),same_work_two_sessions=sum(k>1 for k in n.values()),
                            pre_known_route=sum(int(v['route_known']) for v in gates),
                            known_exposure=sum(v['exposure']=='1' for v in gates),
                            decided_at_stage=sum(v['outcome'] in ('pass','fail') for v in gates)))
    assert summary[-1]['same_work_two_sessions']==0
    # H04 may be the H02 project. It is never another examination on top of H01.
    # H05 might be H03's internship but occurs during the same exam regardless.
    branches=[]
    for h4_h2,h5_h3 in product((0,1),repeat=2):
        overlap = set(index['H04']['tasks'].split('+')) & set(index['H02']['tasks'].split('+'))
        assert overlap=={'O'} and index['H04']['session']=='H01' and index['H05']['session']=='H03'
        branches.append(dict(assume_H04_is_H02_work=h4_h2,assume_H05_is_H03_work=h5_h3,
                             physical_sessions=len(checks),cross_session_work_pairs=h4_h2,
                             common_reported_classes='O' if h4_h2 else 'NA',
                             explicit_identical_questions=0,H03_experience_tasks='O+I' if h5_h3 else 'O'))
    out.mkdir(parents=True,exist_ok=False)
    for key, rows in [('cohorts',summary),('coverage',coverage),('locations',spans),('linkage',branches)]:
        write(out/(key+'.csv'),rows)
    metadata = dict(base=BASE,inputs={str(p.relative_to(D)):checksum(p) for p in inputs},
                    outputs={p.name:checksum(p) for p in out.glob('*.csv')})
    (out/'run.json').write_text(json.dumps(metadata,indent=2,sort_keys=True)+'\n')
    print(len(spans),summary[-1])


if __name__=='__main__':
    main(Path(sys.argv[1]))
