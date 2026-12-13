"""Recompute the locked list predictions using only Python's standard library."""
import csv
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def check(out):
    def rows(name):
        with (out / f'{name}.csv').open() as f:
            return list(csv.DictReader(f))

    units = rows('units')
    dev = [i for i in units if i['part'] == 'development' and i['layer'] == 'admission']
    levels = [math.log1p(int(i['n'])) for i in dev]
    mu, sd = statistics.mean(levels), statistics.pstdev(levels)
    assert len(dev) == 93 and len({r['group'] for r in dev}) == 58
    test = [i for i in units if i['layer'] in ('v2', 'v3') and i['phase'] != 'mixed']
    assert len(test) == 11 and len({i['group'] for i in test}) == 9
    assert not {i['group'] for i in test} & {r['group'] for r in dev}
    events = rows('events')
    t = [i for i in events if i['layer'] in ('v2', 'v3') and i['phase'] != 'mixed']
    assert len([i for i in t if i['y']]) == 131
    assert sum(i['section'] == '1' and i['entry'] == '?' for i in t) == 0
    for r in test:
        e = [i for i in t if i['sid'] == r['sid'] and i['phase'] == r['phase'] and i['y']]
        section = [i for i in e if i['section'] == '1']
        for sample, key in [(e,''), (section,'section_')]:
            assert int(r[key+'n']) == len(sample)
            assert int(r[key+'k']) == sum(int(i['y']) for i in sample)
    saved = rows('scores')
    predictions = {(r['test'], r['C'], r['model'], r['sid'], r['phase']): float(r['p'])
                   for r in rows('predictions') if r['test'].startswith('lists')}
    coefficients = [r for r in rows('parameters') if r['fold'] == 'all_dev']
    errors = []
    for name in ('lists', 'lists_section', 'lists_section_fixed_p'):
        for coef in coefficients:
            losses = defaultdict(list)
            for u in test:
                n = int(u['section_n'] if name == 'lists_section' else u['n'])
                a = 2*float(u['top5']) - 1 if u['top5'] else 0
                b = 2*float(u['cet500']) - 1 if u['cet500'] else 0
                values = [1, u['phase']=='pre', (math.log1p(n)-mu)/sd, abs(a), abs(b), a, b, a*b]
                z = sum(float(coef[i] or 0)*v for i,v in zip('intercept pre log_n has_r has_e r e re'.split(), values))
                p = 1/(1+math.exp(-z))
                errors.append(abs(p-predictions[name, coef['C'], coef['model'], u['sid'], u['phase']]))
                key = '' if name == 'lists' else 'section_'
                k = int(u[key+'k'])
                m = int(u[key+'n'])
                losses[u['person']].append((-k*math.log(p)-(m-k)*math.log(1-p))/m)
            loss = statistics.mean(statistics.mean(v) for v in losses.values())
            score, = [i for i in saved if i['test'] == name and i['C'] == coef['C']
                      and i['model'] == coef['model'] and i['subset'] == 'all']
            assert abs(loss - float(score['loss'])) < 1e-10
    assert len(errors) == 693 and max(errors) < 1e-10
    completions = rows('completions')
    assert len(completions) == 270
    for r in completions:
        if all(r[k] == '0' for k in ['E3_extra_n', 'E3_extra_k', 'accounting_extra_n']):
            for mode, key in [('lists','full'), ('lists_section','section'), ('lists_section_fixed_p','fixed_prediction')]:
                score, = [i for i in saved if i['test'] == mode and i['C'] == r['C']
                          and i['model'] == r['model'] and i['subset'] == 'all']
                assert abs(float(score['gain']) - float(r[key])) < 1e-10
    print(f'Checked {len(errors)} predictions and 63 loss means. Max probability difference {max(errors):.4g}')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
