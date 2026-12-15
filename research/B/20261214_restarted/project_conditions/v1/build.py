"""Project measurements. No application labels inferred by string search."""
import csv
from collections import defaultdict

from pathlib import Path
from scan import BASE as TOP, PRIOR, read, save, sources

BASE = Path(__file__).resolve().parent


def psv(file):
    with (BASE/file).open(encoding='utf-8') as stream:
        yield from list(csv.reader(stream, delimiter='|'))[1:]


def build():
    docs = sources()
    index = read(TOP/'candidates.csv')
    people = {}
    data, evidence, missing = [], [], []
    bridge = defaultdict(list)
    for r in read(PRIOR/'continuation/interaction_next/results/units.csv'):
        bridge[r['sid'], r['phase']].append(r['person'])
    for i, year, major, work, algo, aim, scope, note in psv('persons.psv'):
        source = index[int(i)]
        assert i not in people and major in 'MC?' and work in 'YN?' and algo in 'YN?'
        d = source['sid']
        s = docs[d]['text']
        people[i] = dict(sid=d, family=source['family'], panel=source['panel'], cohort=year,
                         major=major, ai_work=work, algo=algo, aim=aim, note=note)
        for piece in scope.split(','):
            a, b = map(int, piece.split('-'))
            b = min(len(s), b)
            assert 0 <= a < b, i
            evidence.append(dict(idx=i, sid=d, sha=source['sha'], title=source['title'],
                                 start=a, end=b, chars=b-a, prefix=s[a:a+20], suffix=s[b-20:b]))
    for i, phase, floor, *items in psv('routes.psv'):
        person = people[i]
        d = person['sid']
        s = docs[d]['text']
        ids = set(bridge[d, phase])
        for item in items:
            school, code, q = item.split(' ', 2)
            group, y, degree = code[:3]
            flags = code[3:]
            assert group in 'AGU' and y in '+-?' and degree in 'DM?' and set(flags) <= set('hTabvlrqfi'), item
            a = s.find(q, int(floor))
            if a < 0:
                missing.append((i, q))
                continue
            b = a + len(q)
            if sum(1 for ev in evidence if ev['idx']==i and ev['start']<=a and ev['end']>=b)==0:
                missing.append((i, 'out_of_range', q))
            k = d + '-' + str(a) + '-' + str(b)
            data.append(dict(route=k, **person, phase=phase, person=next(iter(ids)) if len(ids)==1 else '',
                             host=school, unit=group, entry={'+':1,'-':0,'?':''}[y], degree=degree, flags=flags,
                             start=a, end=b, quote=q, sha=docs[d]['sha']))
    if missing:
        raise ValueError(missing)
    assert len({x['route'] for x in data})==len(data)
    out = BASE/'results'
    out.mkdir(exist_ok=True)
    save(out/'readings.csv', evidence)
    save(out/'matrix.csv', data)
    print(len(people), len(data), len(set(x['family'] for x in data)), 'items linked',sum(bool(x['person']) for x in data))


if __name__ == '__main__':
    build()
