"""Re-estimate the original source folds after separating a late home path."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / 'B05/closure_20261215'
spec = importlib.util.spec_from_file_location('report_factors', PRIOR / 'run.py')
method = importlib.util.module_from_spec(spec)
spec.loader.exec_module(method)
SID = 'ZH-C766575F89'
FEATURES = {
    'profile': method.BASE + method.PROFILE,
    'actions': method.BASE + method.PROFILE + method.SIGNALS[4:],
}
COUNTS = {'baseline': (3, 12), 'late_path_separate': (2, 11), 'confirmed_pre_only': (2, 10)}


def evidence():
    with method.DOC.open(encoding='utf-8') as articles:
        doc = next(r for r in map(json.loads, articles) if r['source_id'] == SID)
    rows = pd.read_csv(HERE / 'evidence.psv', sep='|').to_dict('records')
    for row in rows:
        quote = row['quote']
        assert doc['text'].count(quote) == 1
        start = doc['text'].index(quote)
        row.update(source_id=SID, source_sha=doc['sha'], start=start, end=start + len(quote))
    return rows


def run(out):
    upstream = pd.read_csv(PRIOR / 'results/matrix.csv')
    recorded_scores = pd.read_csv(PRIOR / 'results/predictions.csv')
    locked = pd.read_csv(method.F).set_index('group').fold
    saved = []
    for base in ('archive', 'both_schools'):
        x = upstream[upstream.case.eq(base)].copy()
        who = x.sid.eq(SID) & x.phase.eq('pre')
        assert list(x.loc[who, ['k', 'n']].itertuples(index=False, name=None)) == [(3, 12)]
        for case, (k, n) in COUNTS.items():
            corrected = x.copy()
            corrected.loc[who, ['k', 'n', 'rate', 'log_n']] = k, n, k/n, np.log(n)
            dev = x[x.panel.eq('development')]
            changed_dev = corrected[corrected.panel.eq('development')]
            for fold in [*sorted(locked.unique()), 'transfer']:
                if fold == 'transfer':
                    train, new_train = dev, changed_dev
                    evaluate = corrected[~corrected.panel.eq('development')]
                else:
                    train = dev[dev.group.map(locked).ne(fold)]
                    new_train = changed_dev[changed_dev.group.map(locked).ne(fold)]
                    evaluate = changed_dev[changed_dev.group.map(locked).eq(fold)]
                assert not (set(new_train.group) & set(evaluate.group))
                result = evaluate[method.KEY + ['k', 'n', 'rate', 'w']].assign(base=base, variant=case, fold=fold)
                for name, columns in FEATURES.items():
                    _, eta_fixed = method.ridge_logistic(train, evaluate, columns)
                    _, eta_refit = method.ridge_logistic(new_train, evaluate, columns)
                    result[f'fixed_loss_{name}'] = method.loss(eta_fixed, evaluate.rate)
                    result[f'loss_{name}'] = method.loss(eta_refit, evaluate.rate)
                    if case == 'baseline':
                        frozen = recorded_scores[(recorded_scores.case == base) &
                                                  (recorded_scores.fold.astype(str) == str(fold)) &
                                                  (recorded_scores.ctrl == 'usual') &
                                                  (recorded_scores.name == name)]
                        check = result.merge(frozen, on=method.KEY, validate='1:1')
                        assert len(check) == len(result)
                        # The upstream input CSV serializes to 12 significant digits.
                        np.testing.assert_allclose(check[f'loss_{name}'], check.loss, rtol=0, atol=2e-7)
                saved.append(result)
    decisions = pd.concat(saved, ignore_index=True)
    decisions['g_fixed'] = decisions.fixed_loss_profile - decisions.fixed_loss_actions
    decisions['g_refit'] = decisions.loss_profile - decisions.loss_actions
    decisions['training_delta'] = decisions.g_refit - decisions.g_fixed
    panels = decisions.assign(panel=decisions.panel.where(decisions.panel.isin(['development', 'lists']), 'remaining'))
    person = panels.groupby(['base', 'variant', 'panel', 'person'], as_index=False)[
        ['g_fixed', 'g_refit', 'training_delta']
    ].mean()
    summary = person.groupby(['base', 'variant', 'panel'], as_index=False).agg(
        people=('person', 'size'), g_fixed=('g_fixed', 'mean'), g_refit=('g_refit', 'mean'),
        training_delta=('training_delta', 'mean'),
    )
    anchors = evidence()
    out.mkdir(parents=True, exist_ok=False)
    method.save(anchors, out / 'evidence.csv')
    method.save(decisions, out / 'person_phase.csv')
    method.save(summary, out / 'panels.csv')
    method.save([
        dict(application='V5:A142', phase='sept24', endpoint='reported_in_home_track', entered=1,
             in_original_pre=1, used_in_revised_pre=0),
        dict(application='V5:A131', phase='pre', endpoint='ambiguously_reported_negative', entered='?',
             in_original_pre=1, used_in_revised_pre='sensitivity_only'),
    ], out / 'changed_keys.csv')
    method.save(decisions[decisions.sid.eq(SID) & decisions.phase.eq('pre')], out / 'c766.csv')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    with threadpool_limits(limits=1):
        run(parser.parse_args().output)
