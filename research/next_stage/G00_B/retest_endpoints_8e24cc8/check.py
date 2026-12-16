"""From repo root, pass the output directory from gate_joint/run.py."""
import csv, json, sys
from pathlib import Path

trial = Path(__file__).resolve().parent
out = Path(sys.argv[1])
def get(name):
    with (out/(name+'.csv')).open() as stream:
        return [r for r in csv.DictReader(stream) if r.get('cohort')=='heldout'
                or name=='evidence' and r['gate'] in ('RT01','RT02')]

matrix, cov, comp = map(get, ('matrix', 'coverage', 'comparison'))
assert [(r['gate'],r['outcome']) for r in matrix]==[('RT01','pass'),('RT02','?')]
assert len(cov)==2 and {r['linkage'] for r in cov}=={'exact','supported'}
assert all(r['observed_rows']=='2' and all(r[k]=='0' for k in (
    'linked_gates','typed_gates','typed_with_outcome','pairs')) for r in cov)
assert len(comp)==8 and all(r['groups']==r['gates']=='0' and all(
    r[k]=='' for k in ('observed','covered_all_reported','difference','difference_min','difference_max')) for r in comp)
assert not get('scores') and not get('pairs')
source = next(d for d in map(json.loads,Path('data/sources/articles.jsonl').open())
              if d['source_id']=='XH-C56EFBBF74')
anchors = get('evidence')
assert len(anchors)==7
for row in anchors:
    assert row['source_sha']==source['sha'] and source['text'][int(row['start']):int(row['end'])]==row['quote']
for key in ('matrix','coverage','comparison','evidence'):
    with (trial/(key+'.csv')).open() as stream:
        assert list(csv.DictReader(stream))==get(key)
print('PASS: RT01 pass, RT02 ?, 7 anchors, 2 scopes, 8 empty comparisons, no pairs or scores')
