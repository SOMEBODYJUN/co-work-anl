"""Replay signal timing, source spans and partial identification. Python >=3.9, stdlib."""
import csv
import hashlib
import itertools
import json
import re
import sqlite3
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parents[4] / 'data/current/current_fusion.sqlite'
SHA = '0b3ead20613cc42e033e792a9e94895492c8c1429d7352b86af691fd9b1c3f50'
QUERY = re.compile(r'推荐入营|口头\s*offer|同意推荐|给了我?推荐|入面推荐|内推电话|拿到(?:了)?(?:导师)?推荐(?!信)|推荐我入营|给我推荐到了夏令营|获得.{1,5}老师推荐|推荐上去的', re.I)
SIGNALS = {'recommend', 'pledge', 'oral'}


def read(name):
    with (HERE / name).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter='|'))


def write(name, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def trace(paths):
    assert hashlib.sha256(DB.read_bytes()).hexdigest() == SHA
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as db:
        db.row_factory = sqlite3.Row
        docs = {r['source_id']: r for r in db.execute('select * from source_documents')}
        wide = {r['application_id']: r for r in db.execute('select * from application_analysis_wide')}
    assert Counter(d['kind'] for d in docs.values()) == {'article': 2234, 'comment': 6254}
    found = {k: len(QUERY.findall(r['text'])) for k, r in docs.items() if QUERY.search(r['text'])}
    screened = read('screening.psv')
    counts = Counter(r['source_id'] for r in paths)
    removed = {r['source_id']: r['reason'] for r in screened}
    assert not counts.keys() & removed.keys() and counts.keys() | removed.keys() == found.keys()
    assert len(set(r['unit'] for r in paths)) == len(paths)
    spans, screening = [], []
    for k in sorted(found):
        doc = docs[k]
        apps = [a for a in wide.values() if k in a['source_docs']]
        screening.append(dict(source_id=k, hits=found[k], paths=counts[k],
            reason=removed.get(k, ''), document_year=doc['year'],
            publisher_key=json.loads(doc['meta']).get('author_key_hash'),
            wide_document=int(bool(apps)), frozen302_document=int(any(a['frozen_302_member'] for a in apps))))
    for r in paths + screened:
        k = r['source_id']
        t = docs[k]['text']
        if r.get('application_id', '?') != '?':
            assert k in wide[r['application_id']]['source_docs']
        for field in ('signal_spans', 'followup_spans', 'span'):
            if field not in r:
                continue
            for a in r[field].split(';'):
                assert a and t.count(a) == 1, (r.get('unit'), a, t.count(a))
                start = t.index(a)
                spans.append(dict(unit=r.get('unit','-'), source_id=k, role=field, start=start,
                    end=start+len(a), text=a, source_sha=docs[k]['sha'],
                    text_sha256=hashlib.sha256(t.encode()).hexdigest()))
    write('hits.csv', screening)
    write('evidence.csv', spans)
    print('documents / matches / with paths / outside wide / path rows / spans',
          len(found), sum(found.values()), len(counts),
          sum(x['paths'] > 0 and not x['wide_document'] for x in screening), len(paths), len(spans))
    return {x['source_id']: x for x in screening}


def possibilities(row, relax=False):
    # A = actual opportunity to access this route, B = started this route.
    # If A=0, B must be zero on this route. 'x' is structural, not a refusal.
    def bits(x):
        if x == '?' or (relax and x.startswith('i')):
            return {0, 1}
        return {'x': {0}, '0': {0}, '1': {1}, 'i0': {0}, 'i1': {1}}[x]
    states = {(a,b) for a,b in itertools.product(bits(row['entry']), bits(row['start'])) if b <= a}
    assert states and (row['entry'] == '0') == (row['start'] == 'x')
    return states


def bounds(rows, relax=False):
    # Integer support of the joint counts. Ratios are extremized on feasible pairs only.
    joint = {(0,0)}
    for r in rows:
        pairs = possibilities(r, relax)
        joint = {(i+a, j+b) for i,j in joint for a,b in pairs}
    def interval(values):
        return '..'.join(map(str, (min(values), max(values))))
    result = dict(paths=len(rows), sources=len({r['source_id'] for r in rows}),
        access=interval([i for i,j in joint]), started=interval([j for i,j in joint]),
        access_not_started=interval([i-j for i,j in joint]),
        not_accessed=interval([len(rows)-i for i,j in joint]),
        drop_minus_no_access=interval([2*i-j-len(rows) for i,j in joint]),
        start_given_access=interval([Fraction(j,i) for i,j in joint if i]) if any(i for i,j in joint) else 'NA',
        local_among_documented_starts=dict(Counter(r['local'] for r in rows if r['start']=='1')),
        units=' '.join(r['unit'] for r in rows))
    return result


def check():
    probe = [{'unit':str(k), 'entry':e, 'start':s, 'local':'?', 'source_id':'x'}
             for k,(e,s) in enumerate([('1','1'),('?','0'),('0','x'),('?','?')])]
    r = bounds(probe)
    assert (r['access'],r['started'],r['start_given_access']) == ('1..3','1..2','1/3..1')
    assert possibilities({'entry':'i1','start':'1'},True) == {(1,1)}


def main():
    check()
    paths = read('paths.psv')
    hit = trace(paths)
    exam = [r for r in paths if r['scope']=='exam' and r['signal'] in SIGNALS]
    pre = [r for r in exam if r['timing']=='pre']
    assert len({hit[r['source_id']]['publisher_key'] for r in pre}) == len({r['source_id'] for r in pre})
    order = {r['unit']:r['basis'] for r in read('chronology.psv')}
    assert set(order) == {r['unit'] for r in pre}
    groups = {'known_before_gate':pre,
              'without_context_only':[r for r in pre if order[r['unit']]!='context'],
              'before_or_stop': [r for r in exam if r['timing'] in {'pre','stop'}],
              'retrospective_all':exam,
              'known_relax_inferences':pre,
              'known_explicit_stage': [r for r in pre if r['stage'] != '?'],
              'known_pre_round': [r for r in pre if r['stage']=='pre'],
              'known_summer':[r for r in pre if r['stage']=='summer'],
              'known_outside_wide':[r for r in pre if not hit[r['source_id']]['wide_document']]}
    for signal in sorted(SIGNALS):
        groups['known_'+signal] = [r for r in pre if r['signal']==signal]
    by_source = defaultdict(list)
    for r in pre:
        by_source[r['source_id']].append(r)
    for k,v in by_source.items():
        if len(v)>1:
            groups['source_'+k] = v
        groups['omit_'+k] = [r for r in pre if r['source_id']!=k]
    result = {name: bounds(rows,name=='known_relax_inferences') for name,rows in groups.items()}
    # Independent Cartesian check for the principal analysis and relaxed uncertainty.
    for relaxed in (False,True):
        group = result['known_relax_inferences' if relaxed else 'known_before_gate']
        ratios = [Fraction(sum(b),sum(a)) for cfg in itertools.product(
            *(possibilities(r,relaxed) for r in pre)) for a,b in [zip(*cfg)] if sum(a)]
        assert group['start_given_access']==f'{min(ratios)}..{max(ratios)}'
    (HERE/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    for name,row in result.items():
        if not name.startswith('omit_'):
            print(name, *list(row.values())[:-1])


if __name__ == '__main__':
    main()
