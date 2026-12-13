"""Reconstruct summer reporting layers and finite identification regions. Python 3.10+, stdlib."""
import argparse
import itertools
import json
import re
import sqlite3
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'v2'))
from readlists import inputs, csvdata, checksum, write, STUDY

B9 = Path('research/B/v0.9_recovered/data')
PF = STUDY / 'portfolios'
PAIR = 'ZH-7C2CEE6EF1'
LAYERS = ('summary', 'section', 'all')


def read_inputs(root):
    docs, ids, fp = inputs(root)
    index = defaultdict(set)

    def tag(tag_name, sources):
        for s in sources:
            # Database counts may use doc keys beyond the current source set.
            if s in ids:
                index[ids[s]['family']].add(tag_name)

    db = root / 'data/current/current_fusion.sqlite'
    with sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True) as conn:
        tag('wide', (s for x, in conn.execute('SELECT source_docs FROM application_analysis_wide')
                     for s in json.loads(x)))
        tag('frozen_b9', (s for s, in conn.execute('SELECT doc_id FROM frozen_b9_events')))
        tag('prior_counts', (s for s, in conn.execute(
            'SELECT source_doc FROM reading_portfolio_counts UNION SELECT doc_id FROM counts')))
    for filename, column, name in [
        (B9 / 'all_named_frozen.csv', 'doc_id', 'b9_named'),
        (B9 / 'portfolio_observed_counts.csv', 'doc_id', 'b9_observed'),
        (B9 / 'count_model_bags.csv', 'doc_id', 'b9_bags'),
        (PF / 'v1/evidence.csv', 'source_id', 'v1'),
        (PF / 'v2/lists/slices.csv', 'source_id', 'v2'),
        (PF / 'v2/selection/extra_slices.csv', 'source_id', 'v2_challenge'),
    ]:
        fp[str(filename)] = checksum(root / filename)
        tag(name, (x[column] for x in csvdata(root / filename)))
    for f in [HERE / 'schools.txt', HERE / 'attended.txt', HERE / 'compare.py',
              HERE.parent / 'v2/readlists.py']:
        fp[str(f.relative_to(root))] = checksum(f)
    for s, v in ids.items():
        if v['family_in_prior']:
            assert index.get(v['family']), s
    return docs, ids, fp, index


def lines(name):
    for line in (HERE / name).read_text(encoding='utf8').splitlines():
        if line and not line.startswith('#'):
            yield line.split('|')


def extract(docs, ids, prior):
    spans, entries, bags, links = [], [], [], []
    observed = {}

    def anchor(s, ref, role, raw):
        text = docs[s]['text']
        for needle in raw.split('~'):
            assert text.count(needle) == 1, (s, ref, needle, text.count(needle))
            start = text.index(needle)
            spans.append(dict(record=ref, source_id=s, source_sha=docs[s]['sha'], field='text',
                              role=role, start=start, end=start + len(needle), quote=needle))

    for row in lines('schools.txt'):
        if row[0].startswith('@'):
            key, s, description, quote, scope = row
            key = key[1:]
            observed[key] = s
            anchor(s, key, 'summary', quote)
            i = 0
            continue
        school, apply, entry, summary, heading, quote, decision = row
        i += 1
        ref = f'{key}{i:02d}'
        assert apply in {'1', '+', '0', '.', '?'} and entry in {'1', '0', '.'}
        assert (entry == '.') == (apply in {'0', '.'})
        anchor(s, ref, 'support', quote)
        if heading != '.':
            anchor(s, ref, 'section', heading)
        entries.append(dict(event=ref, bag=key, family=ids[s]['family'], source_id=s,
                            report=description, scope=scope, phase='summer', target=school,
                            submitted=apply, entry_if_submitted=entry, summary=int(summary),
                            section=int(heading != '.'), decision=decision))

    # One author described the same three visits twice. Count them once.
    assert ids[PAIR]['family'] == ids[observed['P']]['family']
    for needle in ['之前申请了北大物理学院、北师大物理学系和中科院高能所的夏令营（均在2017暑期），都成功得到了入营资格',
                   '被北京大学物理学院理论物理研究所预录取为直博生',
                   '被北京师范大学物理学系理论物理专业预录取为直博生',
                   '被中国科学院高能物理研究所理论物理室拟录取为硕博连读生']:
        anchor(PAIR, 'P', 'overlap', needle)
    anchor(PAIR, 'P', 'overlap', '参加了3个保研夏令营，面试全部都通过了，所以也就被预录取了')
    for key, s, scope, n, named, yes, low, high, quote, note in lines('attended.txt'):
        assert observed.setdefault(key, s) == s
        anchor(s, key, 'attendance', quote)
        n, named, yes, low, high = map(int, (n, named, yes, low, high))
        assert 0 <= yes <= named <= n and 0 <= low <= high <= n - named
        bags.append(dict(bag=key, source_id=s, family=ids[s]['family'], phase='summer', scope=scope,
                         attended=n, named=named, named_favorable=yes, unnamed=n - named,
                         unnamed_low=low, unnamed_high=high, note=note))
    assert len({ids[s]['family'] for s in observed.values()}) == len(observed)
    assert len({r['event'] for r in entries}) == len(entries)
    roles = {s: k for k, s in observed.items()} | {PAIR: 'P_repeat'}
    families = {ids[s]['family'] for s in roles}
    assert families.isdisjoint(prior)
    assert all(ids[s]['lead'] for s in roles)
    for s, d in docs.items():
        if d['kind'] != 'article':
            continue
        family = ids[s]['family']
        if family not in families:
            continue
        links.append(dict(source_id=s, source_sha=d['sha'], family=family, role=roles.get(s, 'isolate_only'),
                          prior='|'.join(sorted(prior.get(family, set()))), title=d['title'],
                          source_year=d['year'], comments=sum(x['thread_id'] == s and x['kind'] == 'comment'
                                                           for x in docs.values())))
    return entries, bags, spans, links, roles


def entry_states(entries, variant):
    choices = {'1': (True,), '+': (True,), '0': (False,), '.': (False,),
               '?': (False, True)}
    for rr in itertools.product(*(choices[r['submitted']] for r in entries)):
        states = defaultdict(list)
        for r, included in zip(entries, rr):
            if not included or (variant == 'skip_open_day' and r['target'] == '中关村学院招生营'):
                continue
            if variant == 'no_promotion' and r['bag'] == 'A':
                continue
            if variant == 'skip_grouped' and r['target'] == '山大':
                continue
            states[r['bag']].append(r)
        yield {k: {j: (sum(int(r['entry_if_submitted']) for r in targets), len(targets))
                    for j in LAYERS if (targets := [r for r in rows if j == 'all' or r[j]])}
               for k, rows in states.items()}


def aggregate(states):
    # Compute paired differences within the same joint completion, not by subtracting
    # separately minimized proportions from unrelated completions.
    grouped = defaultdict(list)
    for state in states:
        subsets = [[k] for k in state] + [list(state)]
        for keys in subsets:
            names = ''.join(keys)
            for layer in LAYERS:
                counts = [state[k][layer] for k in keys]
                y, n = map(sum, zip(*counts))
                share = mean(Fraction(*x) for x in counts)
                full = mean(Fraction(*state[k]['all']) for k in keys)
                grouped[names, layer].append(dict(y=y, n=n, event=Fraction(y, n),
                                                   family=share, gap_to_all=share - full))
    for (keys, layer), values in grouped.items():
        yield dict(bags=keys, layer=layer, **limits(values))


def limits(values):
    return {f'{column}_{name}': round(float(op(r[column] for r in values)), 8)
            for column in values[0] for name, op in [('lo', min), ('hi', max)]}


def hidden_differences(states):
    # At most k extra unreported institutions per family. A binary entry at each.
    # Enumerating corner cases validates sharp attainable extrema without extrapolation.
    state = states[0]
    for layer in LAYERS:
        p, np = state['P'][layer]
        c, nc = state['C'][layer]
        for limit in ([0, 1, 2, 3, 5] if layer == 'all' else [0]):
            diff = [Fraction(c + yc, nc + hc) - Fraction(p + yp, np + hp)
                    for hc in range(limit + 1) for yc in range(hc + 1)
                    for hp in range(limit + 1) for yp in range(hp + 1)]
            assert min(diff) == Fraction(c, nc + limit) - Fraction(p + limit, np + limit)
            assert max(diff) == Fraction(c + limit, nc + limit) - Fraction(p, np + limit)
            yield dict(layer=layer, cap=limit, c_yes=c, c_n=nc, p_yes=p, p_n=np,
                       c_minus_p_lo=round(float(min(diff)), 8), c_minus_p_hi=round(float(max(diff)), 8))


def attended_states(bags):
    # Count anonymous outcomes, never infer target labels or weight by number of assignments.
    for keys in ['PX', 'PXT', 'PXTJ']:
        scoped = [x for x in bags if x['bag'] in keys]
        assert len(scoped) == len(keys)
        bounds = [range(x['unnamed_low'], x['unnamed_high'] + 1) for x in scoped]
        for completion in itertools.product(*bounds):
            outcomes = [x['named_favorable'] + y for x, y in zip(scoped, completion)]
            yes = sum(outcomes)
            n = sum(x['attended'] for x in scoped)
            named_yes = sum(x['named_favorable'] for x in scoped)
            named_n = sum(x['named'] for x in scoped)
            named_rate = Fraction(named_yes, named_n)
            named_families = [x for x in scoped if x['named']]
            full = Fraction(yes, n)
            yield dict(bags=keys, named_families=len(named_families), total_families=len(keys),
                       named_yes=named_yes, named_n=named_n, named_rate=float(named_rate),
                       x_unnamed_yes=completion[keys.index('X')], favorable=yes, attended=n,
                       full_rate=round(float(full), 8), change=round(float(full - named_rate), 8),
                       family_rate=round(float(mean(Fraction(y, x['attended'])
                                                    for y, x in zip(outcomes, scoped))), 8))


def main(root, out):
    docs, ids, fp, prior = read_inputs(root)
    entries, bags, spans, links, roles = extract(docs, ids, prior)
    rates, hidden = [], []
    for variant in ['base', 'skip_open_day', 'skip_grouped', 'no_promotion']:
        states = list(entry_states(entries, variant))
        rates.extend(dict(variant=variant, **r) for r in aggregate(states))
        if variant != 'no_promotion':
            hidden.extend(dict(variant=variant, **r) for r in hidden_differences(states))
    attendance = list(attended_states(bags))
    table = {'events': entries, 'attended': bags, 'spans': spans, 'families': links,
             'entry_shares': rates, 'reversals': hidden, 'outcome_sets': attendance}
    # Exploratory, reconstructed after reading. The two shorter/other leads were added by hand.
    pool = [s for s, d in docs.items() if d['kind'] == 'article' and s.startswith('ZH-')
            and ids[s]['family'] not in prior and ids[s]['lead'] and len(d['text']) >= 1400
            and all(token in d['text'] for token in ('夏令营', '我', '面试', '入营'))]
    # Earlier exploratory sweep actually used to find T and J; it did not require a V1 hit.
    roster = [s for s, d in docs.items() if d['kind'] == 'article' and ids[s]['family'] not in prior
              and re.search('营|推免|保研|预推', d['text']) and
              len(re.findall('拒|寄|放弃|没入|入营|优营|入围|拒绝|没过|过了|未过|初审|名单|面试|复试|✅|❌',
                             d['text'])) >= 4]
    assert set(roles) <= set(roster) | set(pool)
    assert set(roles) - set(pool) == {'ZH-03850799C5', 'ZH-DCD3A8A8A4'}
    table['retrieval'] = [dict(source_id=s, family=ids[s]['family'], source_sha=docs[s]['sha'],
                               title=' '.join(docs[s]['title'].split()), long_filter=int(s in pool), initial_screen=int(s in roster),
                               measured=roles.get(s, '')) for s in sorted(set(pool) | set(roster))]
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in table.items():
        write(out / f'{name}.csv', rows)
    summary = dict(source_records=len(docs), prior_families=len(prior), initial_screen=len(roster),
                   leads_in_pool=len(pool),
                   used_sources=len(roles), used_families=len({ids[s]['family'] for s in roles}),
                   rows={k: len(v) for k, v in table.items()}, inputs=fp)
    (out / 'inputs.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    main(args.root.resolve(), args.out)
