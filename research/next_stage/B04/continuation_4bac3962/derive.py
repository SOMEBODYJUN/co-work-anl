"""Run from any directory with a new output path. No Git history or network required."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import hashlib
from itertools import product
import json
from pathlib import Path
import re
import sys

from followup import clicks, lab

HERE = Path(__file__).resolve().parent
B04 = HERE.parent
ROOT = HERE.parents[3]
HISTORY = ROOT / 'research/B/20261213_quant_study'
INST = HISTORY / 'final_conditions'
BASE = B04 / 'eligibility_overlap'
WINDOW = B04 / 'window_decisions'
FIRST = HERE / 'first'
FILES = set()
# Match the old consumer directly, but never replace its frozen input.
sys.path.insert(0, str(B04 / 'evidence_budget'))
from option_budget import decision, measure, summaries
from replay import write_csv


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    FILES.add(path)
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='|' if path.suffix == '.psv' else ','))


def load_evidence(out):
    lock = FIRST / 'LOCK.sha256'
    assert digest(lock) == '461802b652150ad59dbc4878708728687b19c5de14f16e8d0d9e317699fb5f33'
    FILES.add(lock)
    for line in lock.read_text().splitlines():
        expected, name = line.split()
        assert digest(FIRST / name) == expected
        FILES.add(FIRST / name)
    original = json.loads((FIRST / 'inputs.json').read_text())
    for name, expected in original['read_only'].items():
        assert digest(ROOT / name) == expected, name
        FILES.add(ROOT / name)
    docs = {}
    for name in ('articles', 'comments'):
        with (ROOT / f'data/sources/{name}.jsonl').open() as f:
            for doc in map(json.loads, f):
                docs[doc['source_id']] = doc
    sources = {k: r['thread'] for k, r in original['sources'].items()}
    for code, ident in sources.items():
        observed = [dict(source=d['source_id'], source_sha=d['sha'],
                         text_sha=hashlib.sha256(d['text'].encode()).hexdigest(), chars=len(d['text']))
                    for d in docs.values() if d['thread_id'] == ident]
        assert observed == original['sources'][code]['docs']
    evidence = {}
    for row in rows(HERE / 'anchors.psv'):
        doc = docs[row['source_id']]
        body = doc[row['field']]
        assert body.count(row['anchor']) == 1 and row['key'] not in evidence
        start = body.index(row['anchor'])
        evidence[row['key']] = dict(**row, sha=doc['sha'], start=start, end=start+len(row['anchor']))
    write_csv(out / 'evidence.csv', list(evidence.values()))
    chosen = {docs[r['source_id']]['thread_id'] for r in evidence.values()}
    peers = set(original['sources']['N']['author_candidates']) - chosen
    inventory = []
    for thread in sorted(chosen | peers):
        doc = docs[thread]
        comments = [r for r in docs.values() if r['thread_id'] == thread and r['kind'] == 'comment']
        inventory.append(dict(thread=thread, title=doc['title'], year=doc['year'],
                              use='same_key_only' if thread in peers else 'targeted_read',
                              article_chars=len(doc['text']), comments=len(comments),
                              comment_chars=sum(len(r['text']) for r in comments), sha=doc['sha']))
    write_csv(out / 'inventory.csv', inventory)
    return sources, evidence


def rank_scores(seq):
    """Scan one rank list once. Count feasible histories of the same prefix state."""
    seats = seq.count('R')
    assert seats and set(seq) <= set('RECAHGU?') and len(re.findall('G+', seq)) <= 1
    # States are filled positions, observed matches, skips among unknowns, any G skipped.
    states = Counter({(0, 0, 0, False): 1})
    for letter in seq:
        nxt = Counter()
        for (filled, hits, skipped, has_g), n in states.items():
            if letter not in 'ECAH':
                take = int(filled < seats)
                nxt[filled + take, hits + take*(letter == 'R'), skipped, has_g] += n
            if letter != 'R':
                nxt[filled, hits, skipped + int(letter in '?UG'), has_g or letter == 'G'] += n
        states = nxt
    support = Counter()
    for (filled, hits, skipped, has_g), n in states.items():
        assert filled == seats
        if 'G' not in seq or has_g:
            support[skipped, hits] += n
    return support


def institution(out, evidence):
    prior = {(r['key'], r['first']): r for r in rows(INST / 'results/rank_groups.csv')}
    marginal = {(r['cohort'], r['first'], int(r['counts'])): (int(r['gain_min']), int(r['gain_max']))
                for r in rows(B04 / 'count_queries/results/responses.csv') if r['question'] == 'group_total'}
    cohort = defaultdict(Counter)
    for item in rows(INST / 'inputs/rank_inputs.csv'):
        if item['omitted']:
            continue
        key, first, seq = item['key'], item['first'], item['sequence']
        old = prior.pop((key, first))
        n = int(item['listed'])
        assert n == seq.count('R')
        scores = {}
        for label, flags in [('base', ''), ('only_E', 'E'), ('other', 'ACH'), ('joint', 'EACH')]:
            selected = seq.translate(str.maketrans('', '', flags))[:n]
            scores[label] = selected.count('R')
        table = rank_scores(seq)
        gains = [h - scores['other'] for _, h in table]
        scores.update(E_gain_min=min(gains), E_gain_max=max(gains),
                      interaction=scores['joint']-scores['other']-scores['only_E']+scores['base'])
        assert all(int(old[k]) == v for k, v in scores.items()), (key, first)
        ambiguous = 0
        if min(gains) != max(gains):
            for t in {t for t, _ in table}:
                values = [h - scores['other'] for c, h in table if c == t]
                assert marginal.pop((key, first, t)) == (min(values), max(values))
                ambiguous |= int(len(set(values)) > 1)
        cohort[key].update(dict(**scores, groups=1, seats=n, worlds=sum(table.values()),
                                uncertain=int(min(gains) != max(gains)), ambiguous=ambiguous))
    assert not prior and not marginal
    write_csv(out / 'rank_checks.csv', [dict(cohort=k, **v) for k, v in cohort.items()])

    # Same programme/year, but only a conditional score test. No inference of application channel.
    rule, = [r for r in rows(INST / 'rules.psv') if r['key'] == 'nk27cc']
    ref, = [r for r in rows(INST / 'inputs/public_sha.csv') if r['key'] == rule['key']]
    assert ref['cycle'] in evidence['n_cohort']['anchor']
    assert '密码与网络安全学院' in evidence['n_dept']['anchor'] and '预报名' in rule['stage']
    scores = [int(x) for x in re.findall(r'（(\d+)）', evidence['n_score']['anchor'])]
    c4, c6 = scores
    threshold6, threshold4, threshold_a, date_anchor = rule['anchors'].split('~')
    assert '雅思' in threshold_a or 'IELTS' in threshold_a
    margins = (c4-int(re.search(r'四级成绩(\d+)', threshold4)[1]),
               c6-int(re.search(r'六级成绩(\d+)', threshold6)[1]))
    tests = []
    for timely6, valid_ielts in product((0, 1), repeat=2):
        cet = margins[0] >= 0 or (timely6 and margins[1] >= 0)
        tests.append(dict(rule=rule['key'], cycle=ref['cycle'], stage=rule['stage'],
                          date_anchor=date_anchor, c4_margin=margins[0], c6_margin=margins[1],
                          timely_cet6=timely6, qualifying_timely_ielts=valid_ielts,
                          any_of_three=int(cet or valid_ielts), september_rule='unverified'))
    write_csv(out / 'language_condition.csv', tests)


def bounds(worlds):
    low, high, both_low, both_high = summaries(worlds)
    return dict(active_min=low, active_max=high, wanted_active_min=both_low, wanted_active_max=both_high,
                at_least_two=decision([v for _, _, v in worlds], 2))


def paths(out, sources, evidence):
    segments = defaultdict(list)
    for r in rows(HERE / 'paths.psv'):
        assert all(evidence[e]['source_id'] == sources[r['node'][0]] for e in r['evidence'].split())
        segments[r['node']].append(r)
    # Assign names once over each complete path. Distinct dated facts use distinct names.
    by_source = defaultdict(set)
    for node, group in segments.items():
        for row in group:
            by_source[node[0]].update({row['active'], row['willing']} - {'0', '1'})
    joint = {}
    for source, names in by_source.items():
        joint[source] = [dict(zip(sorted(names), bits)) for bits in product((0, 1), repeat=len(names))]
    moments, answers, choices = [], [], []
    for node, group in segments.items():
        context = dict(node=node, source_id=sources[node[0]], moment=group[0]['moment'], gate=group[0]['gate'])
        assert all(r['moment'] == context['moment'] and r['gate'] == context['gate'] for r in group)
        assert len({r['option'] for r in group}) == len(group)
        variables, reference = measure([dict(r, formal=r['active']) for r in group])
        feasible = {tuple(w[x] for x in variables) for w in joint[node[0]]}
        worlds = []
        for bits in sorted(feasible):
            state = dict(zip(variables, bits), **{'0': 0, '1': 1})
            available = [r for r in group if state[r['active']]]
            usable = [r['option'] for r in available if state[r['willing']]]
            worlds.append((bits, len(available), len(usable)))
            choices.append(dict(node=node, variables=' '.join(variables), bits=''.join(map(str, bits)),
                                active=' '.join(r['option'] for r in available), wanted_active=' '.join(usable)))
        assert worlds == reference, node
        moments.append(dict(**context, positive=sum(int(r['positive']) for r in group), **bounds(worlds)))
        for i, var in enumerate(variables):
            for value in (0, 1):
                answers.append(dict(node=node, key=var, value=value,
                                    **bounds([w for w in worlds if w[0][i] == value])))
    write_csv(out / 'paths.csv', moments)
    write_csv(out / 'conditional.csv', answers)
    write_csv(out / 'choice_sets.csv', choices)


def correction(out, evidence):
    old = {(r['source_id'], r['moment']): r for r in rows(BASE / 'results/moments.csv')}
    updated = rows(BASE / 'states.psv')
    target = evidence['e_letter']
    lines = defaultdict(list)
    stamp = re.search(r'\d+月\d+日\d{2}:\d{2}', target['anchor'])[0]
    for row in updated:
        if (row['source_id'] == target['source_id'] and row['moment'].startswith(stamp)
                and row['option'] == '清华自动化'):
            assert row['formal'] == row['willing'] == '1'
            row['formal'] = 'thu_open_1654'
        lines[row['source_id'], row['moment']].append(row)
    differences, answers, moments = [], [], []
    for identity, group in lines.items():
        previous = old.pop(identity)
        variables, worlds = measure(group)
        data = bounds(worlds)
        revised = dict(source_id=identity[0], moment=identity[1], positive=sum(int(r['positive']) for r in group),
                       formal_min=data['active_min'], formal_max=data['active_max'],
                       acceptable_min=data['wanted_active_min'], acceptable_max=data['wanted_active_max'],
                       at_least_two=data['at_least_two'])
        moments.append(revised)
        for field in revised:
            if previous[field] != str(revised[field]):
                differences.append(dict(source_id=identity[0], moment=identity[1], field=field,
                                        before=previous[field], after=revised[field]))
        for i, key in enumerate(variables):
            for answer in (0, 1):
                answers.append(dict(source_id=identity[0], moment=identity[1], key=key, answer=answer,
                                    **bounds([w for w in worlds if w[0][i] == answer])))
    assert not old and [d['field'] for d in differences] == ['formal_min', 'acceptable_min']
    write_csv(out / 'overlap_states.csv', updated)
    write_csv(out / 'overlap_moments.csv', moments)
    write_csv(out / 'overlap_changes.csv', differences)
    write_csv(out / 'overlap_answers.csv', answers)
    clocks = []
    for key in ('e_file', 'e_exam', 'e_letter'):
        r = evidence[key]
        stamp = re.search(r'\d+月\d+日\d{2}:\d{2}', r['anchor'])[0]
        # Only same-day time differences, never import a national opening hour from another cohort.
        now = datetime.strptime(stamp[-5:], '%H:%M')
        if clocks:
            assert stamp[:-5] == clocks[-1]['stamp'][:-5] and now > prev
        clocks.append(dict(evidence=key, stamp=stamp, minutes_from_previous='' if not clocks else
                           int((now-prev).total_seconds()/60)))
        prev = now
    write_csv(out / 'clock.csv', clocks)


def main(out):
    if not __debug__:
        raise RuntimeError('Checks require Python without -O')
    out.mkdir(parents=True, exist_ok=False)
    sources, evidence = load_evidence(out)
    institution(out, evidence)
    paths(out, sources, evidence)
    correction(out, evidence)
    write_csv(out / 'click_checks.csv', clicks(rows, WINDOW))
    write_csv(out / 'lab_conditions.csv', lab(rows, WINDOW))
    FILES.update([HERE / 'followup.py', Path(__file__).resolve(), B04 / 'replay.py',
                  B04 / 'evidence_budget/option_budget.py', BASE / 'evidence.psv', WINDOW / 'rules.psv'])
    manifest = {str(p.relative_to(ROOT)): digest(p) for p in sorted(FILES)}
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('new_output', type=Path)
    main(parser.parse_args().new_output)
