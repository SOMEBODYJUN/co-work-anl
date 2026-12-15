"""Recompute the 2515 summer scope and score it in the original source folds."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import roles

training = roles.load_module('stage_training_replay', HERE.parent / 'stage_training/replay.py')
entry, portfolio, stage = training.entry, training.portfolio, training.stage

SID = 'ZH-2515DC369B'


def scope(out):
    wide = roles.read(roles.ROOT / 'data/current/application_analysis_wide.csv')
    data = wide.query('phase == "summer"').loc[wide.source_docs == json.dumps([SID])].copy()
    data['key'] = data.application_id.str.rsplit(':', n=1).str[-1]
    assert data.key.is_unique and len(data) == 13
    rows = data.set_index('key')
    assert rows.loc['A001', 'school'] == '香港中文大学（深圳）'
    alternative = wide.query('phase == "early"').loc[wide.source_docs == json.dumps([SID])]
    assert len(alternative) == 1 and 'MDS' in alternative.application_names.item()
    bnu = rows.query('school == "北京师范大学"')
    assert bnu.activity_entry_value.astype(int).to_dict() == {'A005': 0, 'A006': 0, 'A007': 1}
    old = data[data.include_admission_entry == 1]
    prior = roles.read(entry.EVENTS).query('sid == @SID and phase == "summer" and layer == "admission"')
    assert set(prior.key) == set(old.application_id)
    formal = old[old.key != 'A001']
    summer = data[data.key != 'A001']
    engaged = summer[~summer.key.isin(['A002', 'A008'])]
    paths = [('old', old, False), ('formal_without_early', formal, False),
             ('named_activities', summer, False), ('named_activities_school', summer, True),
             ('without_pure_visits', engaged, False), ('without_pure_visits_school', engaged, True)]
    cases = []
    for label, items, collapse in paths:
        y = items.activity_entry_value.astype(int)
        if collapse:
            y = y.groupby(items.school).max()
        cases.append(dict(scope=label, k=int(y.sum()), n=len(y), unit='school' if collapse else 'listed_object',
                          ids=' '.join(items.key)))
    assert [(r['k'], r['n']) for r in cases] == [(5, 5), (4, 4), (9, 12), (9, 10), (7, 10), (7, 8)]
    roles.save(pd.DataFrame(cases), out / 'scopes.csv')
    roles.save(data[['key', 'application_id', 'school', 'application_names', 'scope_classes',
                     'activity_entry_value', 'include_admission_entry']], out / 'objects.csv')
    notes = pd.read_csv(roles.pin(HERE / 'scope.psv'), sep='|').assign(source_id=SID)
    roles.save(portfolio.locate(notes), out / 'evidence.csv')
    return cases


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    cases = scope(out)
    lock = roles.read(stage.FOLDS).set_index('group', verify_integrity=True)
    scores_out, groups_out = [], []
    with TemporaryDirectory(dir=out.parent) as temp:
        tmp = Path(temp)
        _, base = training.reference(tmp)
        reference_data = training.build(base)
        ref, coef = training.fit(reference_data, tmp / 'ref', lock)
        former = roles.read(HERE.parent / 'stage_training/results/phase_scores.csv')
        former = former.query('sid == @SID and scope == "joint_minimum"')
        check = ref.query('sid == @SID').merge(former, on=['sid', 'phase', 'ctrl'], validate='1:1')
        assert len(check) == 4
        np.testing.assert_allclose(check.gain, check.after, atol=1e-11, rtol=0)
        for case in cases:
            label = case['scope']
            current = reference_data.copy()
            portfolio.revise(current, SID, 'summer', case['k'], case['n'])
            fitted = ref if label == 'old' else training.fit(current, tmp / label, lock)[0]
            identity = ['sid', 'phase', 'ctrl']
            rows = fitted.merge(current, on=['sid', 'group', 'phase', 'person', 'panel', 'k', 'n'], validate='m:1')
            fixed = portfolio.fixed_coefficients(rows, coef).rename(columns={'fixed_fit': 'fixed'})
            old = ref[identity + ['gain']].rename(columns={'gain': 'old_phase_gain'})
            rows = rows.merge(fixed, on=identity, validate='1:1').merge(old, on=identity, validate='1:1')
            rows = rows.rename(columns={'gain': 'after'})
            own = rows.query('sid == @SID')
            assert set(own.fold) == {'fold_4'}
            np.testing.assert_allclose(own.after, own.fixed, atol=1e-11, rtol=0)
            other = rows.sid.ne(SID)
            np.testing.assert_allclose(rows.loc[other, 'fixed'], rows.loc[other, 'old_phase_gain'], atol=1e-11, rtol=0)
            scores_out.append(own.assign(scope=label))
            people = rows.groupby(['person', 'ctrl', 'panel'], as_index=False)[['old_phase_gain', 'fixed', 'after']].mean()
            people = people.rename(columns={'old_phase_gain': 'before'})
            people['training_change'] = people.after - people.fixed
            people['subset'] = np.where(people.person.isin(own.person), '2515', 'other')
            for (subset, ctrl, panel), group in people.groupby(['subset', 'ctrl', 'panel']):
                metrics = group[['before', 'fixed', 'after', 'training_change']].mean().to_dict()
                groups_out.append(dict(scope=label, subset=subset, ctrl=ctrl, panel=panel, people=len(group), **metrics))
    columns = ['scope', 'ctrl', 'phase', 'k', 'n', 'p_profile', 'p_actions', 'old_phase_gain', 'fixed', 'after']
    roles.save(pd.concat(scores_out)[columns], out / 'scores.csv')
    roles.save(pd.DataFrame(groups_out), out / 'groups.csv')
    for path in (entry.EVENTS, Path(__file__), Path(training.__file__), Path(stage.__file__),
                 HERE.parent / 'stage_training/results/phase_scores.csv',
                 roles.ROOT / 'data/current/application_analysis_wide.csv'):
        roles.pin(path)
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, sort_keys=True, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
