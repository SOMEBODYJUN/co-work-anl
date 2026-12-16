"""Replay source-fold evaluation over evidence-supported summer selection scopes."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
B00 = HERE.parent
PHASE = B00 / 'phase_endpoint'
spec = importlib.util.spec_from_file_location('phase_endpoint', PHASE / 'run.py')
phase = importlib.util.module_from_spec(spec)
spec.loader.exec_module(phase)
method = phase.method
SID = 'ZH-1526FB067A'
CAMPS = B00 / 'scope_retraining/results/summer_1526.csv'
CASES = HERE / 'routes.psv'
PRE = HERE / 'pre.psv'
LEDGER = B00 / 'derived_vnext/ledger.csv'
MATRIX = phase.PRIOR / 'results/matrix.csv'
CHECK = PHASE / 'results/person_phase.csv'


def routes():
    with method.DOC.open(encoding='utf-8') as stream:
        document = next(row for row in map(json.loads, stream) if row['source_id'] == SID)
    camps = pd.read_csv(CAMPS).rename(columns={'canonical': 'key', 'quote': 'table_anchor'})
    coded = pd.read_csv(CASES, sep='|')
    joined = camps.merge(coded, on='key', validate='1:1')
    assert len(joined) == len(camps) == len(coded) == 15 and joined.entry.sum() == 11
    text = document['text']
    for row in joined.itertuples():
        assert text[row.start:row.end] == row.table_anchor and row.sha == document['sha']
        assert text.count(row.evidence) == 1, (row.key, row.evidence)
    joined['evidence_start'] = joined.evidence.map(text.index)
    joined['evidence_end'] = joined.evidence_start + joined.evidence.str.len()
    summer = joined[['key', 'source', 'entry', 'scope', 'reason', 'sha', 'start', 'end',
                     'table_anchor', 'evidence_start', 'evidence_end', 'evidence']]
    pre = pd.read_csv(PRE, sep='|')
    ledger = pd.read_csv(LEDGER, low_memory=False)
    old_keys = ledger.loc[ledger.phase.eq('pre') & ledger.doc.eq(SID), 'application_id']
    assert len(pre) == 9 and pre.entry.sum() == 5
    assert set(pre.key) - set(old_keys) == {f'{SID}@lamda'} and len(old_keys) == 8
    for quote in pre.evidence:
        assert text.count(quote) == 1, quote
    pre['source'] = SID
    pre['sha'] = document['sha']
    pre['start'] = pre.evidence.map(text.index)
    pre['end'] = pre.start + pre.evidence.str.len()
    pre['in_archive'] = pre.key.isin(old_keys)
    assert pre.loc[pre.in_archive, 'entry'].sum() == 4
    return summer, pre


def scopes(events):
    selected = events[events.scope.eq('assessment')]
    linked = events[events.scope.eq('linked_internship')]
    uncertain = events[events.scope.eq('undetermined')]
    assert len(linked) == linked.entry.sum() == 1
    counts = [dict(scope='archive', k=6, n=10), dict(scope='all_named_activities', k=11, n=15)]
    online = events[events.scope.eq('research_only')]
    assert len(online) == online.entry.sum() == 2
    for internship in (0, 1):
        for new_entries in range(int(uncertain.entry.sum()) + 1):
            for new_rejections in range(int(uncertain.entry.eq(0).sum()) + 1):
                for online_entries in range(len(online) + 1):
                    added = internship + new_entries + online_entries
                    counts.append(dict(
                        scope=f'assessment_{internship}_{new_entries}_{new_rejections}_{online_entries}',
                        k=int(selected.entry.sum()) + added,
                        n=len(selected) + added + new_rejections,
                        linked_internship=internship, uncertain_entries=new_entries,
                        uncertain_rejections=new_rejections, linked_online=online_entries,
                    ))
    return counts


def update_scope(data, region, k, n):
    data.loc[region, ['k', 'n', 'rate', 'log_n']] = k, n, k / n, np.log(n)


def run(output):
    events, pre_events = routes()
    cases = scopes(events)
    cases.extend([dict(scope='pre_group_interview', k=6, n=10, pre_added=1),
                  dict(scope='both_reported', k=11, n=15, pre_added=1)])
    cases = pd.DataFrame(cases).fillna({'pre_added': 0})
    cases['pre_added'] = cases.pre_added.astype(int)
    cases['fit'] = [f'{k}/{n};pre={4+addon}/{8+addon}' for k, n, addon in
                    cases[['k', 'n', 'pre_added']].itertuples(index=False, name=None)]
    source = pd.read_csv(MATRIX)
    base = source[source.case.eq('both_schools')].copy()
    home = base.sid.eq(phase.SID) & base.phase.eq('pre')
    update_scope(base, home, *phase.COUNTS['late_path_separate'])
    focal = base.sid.eq(SID) & base.phase.eq('summer')
    pre = base.sid.eq(SID) & base.phase.eq('pre')
    assert base.loc[focal, ['k', 'n']].values.tolist() == [[6, 10]]
    assert base.loc[pre, ['k', 'n']].values.tolist() == [[4, 8]]
    folds = pd.read_csv(method.F).set_index('group', verify_integrity=True).fold
    archived = pd.read_csv(CHECK).query('base == "both_schools" and variant == "late_path_separate"')
    all_scores = []
    for case in cases.drop_duplicates('fit').itertuples(index=False):
        new = base.copy()
        update_scope(new, focal, case.k, case.n)
        update_scope(new, pre, 4 + case.pre_added, 8 + case.pre_added)
        dev = base.panel.eq('development')
        for fold in [*sorted(folds.unique()), 'transfer']:
            old_group = base.group.map(folds)
            training = dev if fold == 'transfer' else dev & old_group.ne(fold)
            validation = ~dev if fold == 'transfer' else dev & old_group.eq(fold)
            assert not set(base.loc[training, 'group']).intersection(base.loc[validation, 'group'])
            evaluate = new.loc[validation]
            scores = evaluate[method.KEY + ['k', 'n', 'rate']].assign(fit=case.fit, fold=fold)
            for name, columns in phase.FEATURES.items():
                _, eta_fixed = method.ridge_logistic(base.loc[training], evaluate, columns)
                _, eta_refit = method.ridge_logistic(new.loc[training], evaluate, columns)
                scores[f'fixed_loss_{name}'] = method.loss(eta_fixed, evaluate.rate)
                scores[f'loss_{name}'] = method.loss(eta_refit, evaluate.rate)
            scores['fixed_gain'] = scores.fixed_loss_profile - scores.fixed_loss_actions
            scores['gain'] = scores.loss_profile - scores.loss_actions
            scores['training_change'] = scores.gain - scores.fixed_gain
            all_scores.append(scores)
    scores = pd.concat(all_scores, ignore_index=True)
    baseline = scores[scores.fit.eq(cases.loc[cases.scope.eq('archive'), 'fit'].item())]
    baseline = baseline.merge(archived, on=method.KEY + ['fold'], validate='1:1')
    assert len(baseline) == len(archived) == len(base)
    np.testing.assert_allclose(baseline.gain, baseline.g_refit, rtol=0, atol=2e-9)
    focal_scores = scores[scores.sid.eq(SID)].copy()
    np.testing.assert_allclose(focal_scores.training_change, 0, rtol=0, atol=1e-12)
    scores = scores.merge(baseline[method.KEY + ['gain']].rename(columns={'gain': 'archive_gain'}),
                          on=method.KEY, validate='m:1')
    scores['target_and_count_change'] = scores.fixed_gain - scores.archive_gain
    people = scores.assign(panel=scores.panel.where(scores.panel.isin(['development', 'lists']), 'remaining'))
    metrics = ['gain', 'training_change', 'target_and_count_change']
    people = people.groupby(['fit', 'panel', 'person'], as_index=False)[metrics].mean()
    panels = people.groupby(['fit', 'panel'], as_index=False).agg(
        people=('person', 'size'), **{item: (item, 'mean') for item in metrics})
    output.mkdir(parents=True, exist_ok=False)
    method.save(events, output / 'routes.csv')
    method.save(pre_events, output / 'pre.csv')
    method.save(cases, output / 'scopes.csv')
    method.save(scores, output / 'phase_scores.csv')
    method.save(focal_scores, output / 'focal.csv')
    method.save(panels, output / 'panels.csv')
    paths = [CAMPS, CASES, PRE, LEDGER, MATRIX, CHECK, method.F, method.DOC, Path(phase.__file__),
             Path(method.__file__), Path(__file__)]
    hashes = {str(path.relative_to(method.ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in paths}
    (output / 'inputs.json').write_text(json.dumps(hashes, indent=2, sort_keys=True) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    with threadpool_limits(limits=1):
        run(parser.parse_args().output)
