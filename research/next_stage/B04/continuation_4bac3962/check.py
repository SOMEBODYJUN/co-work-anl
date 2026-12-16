"""Check reported extrema, disjoint units and the hand calculations without importing derive."""
from pathlib import Path
import csv
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check(out):
    if not __debug__:
        raise RuntimeError('Run without -O')
    for name, digest in json.loads((out/'inputs.json').read_text()).items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == digest, name
    rank = read(out/'rank_checks.csv')
    for field, total in [('worlds', 262688), ('groups', 313), ('seats', 781),
                         ('uncertain', 15), ('ambiguous', 1)]:
        assert sum(int(r[field]) for r in rank) == total
    assert [(r['cohort'], r['E_gain_min'], r['E_gain_max']) for r in rank] == [
        ('sw27', '16', '16'), ('sw26', '5', '8'), ('sw25', '1', '2'), ('km22', '0', '12')]
    for r in read(out/'language_condition.csv'):
        assert (int(r['c4_margin']), int(r['c6_margin'])) == (-64, 15)
        assert r['any_of_three'] == max(r['timely_cet6'], r['qualifying_timely_ielts'])
        assert r['september_rule'] == 'unverified'

    recs = read(out/'paths.csv')
    assert len(recs) == 14 and len({r['source_id'] for r in recs}) == 5
    nodes = {r['node']: tuple(int(r[k]) for k in
             ('positive','active_min','active_max','wanted_active_min','wanted_active_max')) for r in recs}
    assert nodes['Q1'] == (2,0,2,0,1) and nodes['Q2'] == (1,1,1,1,1)
    assert nodes['P1'][1:3] == (1,1) and nodes['P2'][1:3] == (0,0)
    assert nodes['P3'][0] == 2 and nodes['P4'][-1] == 0
    assert nodes['X1'][1:3] == (1,1) and nodes['X2'] == (2,1,2,0,2)
    assert nodes['N1'] == (2,0,0,0,0) and nodes['N2'][-1] == 0
    assert nodes['N3'] == (2,1,1,1,1) and nodes['N4'] == (2,0,1,0,1)
    assert nodes['D1'] == (2,0,1,0,1) and nodes['D2'] == (3,0,1,0,1)
    xs = [r for r in read(out/'choice_sets.csv') if r['node'] == 'X2']
    assert len({r['bits'] for r in xs}) == 8
    for r in xs:
        a, b, c = map(int, r['bits'])
        assert len(r['active'].split()) == 1+a
        count = len(r['wanted_active'].split())
        assert count == a*b+c and (count == 2) == a*b*c
    old = read(HERE.parent/'eligibility_overlap/results/moments.csv')
    rev = read(out/'overlap_moments.csv')
    assert len(old) == len(rev) == 5
    changed, = [(a,b) for a,b in zip(old,rev) if a != b]
    a,b = changed
    assert b['source_id'] == 'ZH-E71081325B' and b['moment'] == '9月28日16:54收到拟录取'
    assert dict(a, formal_min='0', acceptable_min='0') == b
    assert b['positive'] == '2' and b['acceptable_max'] == '1'
    assert [r['minutes_from_previous'] for r in read(out/'clock.csv')] == ['', '892', '117']
    clicks = read(out/'click_checks.csv')
    assert [r['named_min'] for r in clicks] == ['0','1','0']
    assert all(r['d_min'] == r['t_min'] == '0' and r['named_max'] == '2' for r in clicks)
    assert [int(r['both_hi']) for r in read(out/'lab_conditions.csv')] == [2,0,2,1,1,0,2]
    inventory = read(out/'inventory.csv')
    print(json.dumps(dict(articles=len(inventory), comments=sum(int(r['comments']) for r in inventory),
                          text_chars=sum(int(r['article_chars'])+int(r['comment_chars']) for r in inventory),
                          anchors=len(read(out/'evidence.csv')), checked_groups=313,
                          first_path_nodes=len(nodes), changed_overlap_nodes=1), indent=2))


if __name__ == '__main__':
    check(Path(sys.argv[1]))
