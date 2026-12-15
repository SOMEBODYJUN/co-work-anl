"""Reconstruct admitted rows and missing stages, then replay fixed group folds."""

import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'entry_consumption'))
import replay as entry

roles = entry.roles
model = roles.model
KEYS = ['sid', 'phase']
MATH = 'ZH-8A724643FF'
CROSS_AI = 'ZH-BE1810BBE8'
PENDING = 'ZH-4602428486'


def read_review(filename):
    return pd.read_csv(roles.pin(HERE / filename), sep='|', keep_default_na=False)


def locate(table):
    located = []
    for row in table.to_dict('records'):
        doc = model.docs[row['source_id']]
        quote = row['anchor']
        assert doc['text'].count(quote) == 1, row
        start = doc['text'].index(quote)
        located.append({**row, 'source_sha': doc['sha'], 'start': start, 'end': start + len(quote)})
    return pd.DataFrame(located)


def mask_for(data, sid, phase):
    return data.sid.eq(sid) & data.phase.eq(phase)


def revise(data, sid, phase, k, n):
    entry.replace_count(data, mask_for(data, sid, phase), int(k), int(n))


def review_entities(data, events, out):
    wide = roles.read(roles.ROOT / 'data/current/application_analysis_wide.csv')
    candidates = wide.loc[wide.activity_entry_value.astype(str).eq('1') & wide.school.eq(''), [
        'application_id', 'person_id', 'phase', 'application_names', 'submission_states',
    ]].rename(columns={'application_id': 'event_id', 'phase': 'wide_phase'})
    assert candidates.event_id.is_unique
    review = locate(read_review('entity_review.psv'))
    classified = candidates.merge(review, on=['event_id', 'wide_phase'], how='left', validate='1:1')
    assert classified.disposition.notna().sum() == len(review)
    same_stage = set(data[['person', 'phase']].itertuples(index=False, name=None))
    dev_people = set(data.person)
    outcomes = []
    for row in classified.itertuples():
        if pd.isna(row.disposition):
            assert (row.person_id, row.wide_phase) not in same_stage, row
            outcomes.append('other_phase_for_modeled_person' if row.person_id in dev_people else
                            'person_outside_current_consumer')
        else:
            matches = events.loc[mask_for(events, row.source_id, row.assessment_phase)
                                 & events.layer.eq('admission')]
            if row.disposition.startswith('already_counted'):
                (found,) = matches.loc[matches.key == row.retained_key].itertuples()
                assert int(found.y) == (0 if row.disposition.endswith('different_gate') else 1)
            elif row.disposition == 'missing_phase':
                assert matches.empty and not mask_for(data, row.source_id, row.assessment_phase).any()
            else:
                assert row.event_id not in set(matches.key)
            outcomes.append(row.disposition)
    classified['disposition'] = outcomes
    roles.save(classified, out / 'entity_census.csv')

    recovered = classified[classified.disposition.str.startswith('recover_distinct')]
    assert len(recovered) == 2
    revised = data.copy()
    for row in recovered.itertuples():
        (original,) = revised.loc[mask_for(revised, row.source_id, row.assessment_phase)].itertuples()
        old = events.loc[mask_for(events, row.source_id, row.assessment_phase)
                         & events.layer.eq('admission')]
        assert original.person == row.person_id and (len(old), old.y.astype(int).sum()) == (original.n, original.k)
        revise(revised, row.source_id, row.assessment_phase, original.k + 1, original.n + 1)
    return revised


def review_stages(events, out):
    summer = locate(read_review('summer_6b.psv').assign(source_id=entry.SID))
    reread = events.loc[mask_for(events, entry.SID, 'summer') & events.layer.eq('reread')]
    found = summer.merge(reread[['key', 'y']], left_on='event_id', right_on='key', validate='1:1')
    assert len(summer) == len(reread) == len(found) == 11 and found.entry.equals(found.y.astype(int))
    roles.save(summer, out / 'summer_6b.csv')
    roles.save(locate(read_review('stage_evidence.psv')), out / 'stage_evidence.csv')
    formal = summer.loc[summer.selection.eq(1)]
    return (summer.entry.sum(), len(summer)), (formal.entry.sum(), len(formal))


def add_phase(data, sid, phase, k, n, **fields):
    old = data.loc[data.sid.eq(sid)]
    assert len(old) == 1 and old.phase.item() != phase
    row = old.assign(phase=phase, pre=int(phase == 'pre'), **fields)
    revise(row, sid, phase, k, n)
    expanded = pd.concat([data, row], ignore_index=True)
    expanded['w'] = 1 / expanded.groupby('person').sid.transform('size')
    assert not expanded.duplicated(['person', 'phase']).any()
    np.testing.assert_allclose(expanded.groupby('person').w.sum(), 1, atol=1e-12)
    return expanded


def fold_lock(data):
    dev = data.loc[data.panel.eq('development')].reset_index(drop=True)
    return [set(dev.iloc[test].group)
            for _, test in model.GroupKFold(n_splits=5).split(dev, groups=dev.group)]


def fitted(data, target, groups_by_fold):
    # Keep the original split even when a second stage adds a row to a person.
    def fixed_split(_, x, y=None, groups=None):
        assert x.group.equals(groups)
        assert set(groups) == set.union(*groups_by_fold)
        for held_out in groups_by_fold:
            test = groups.isin(held_out).to_numpy()
            yield np.flatnonzero(~test), np.flatnonzero(test)

    with patch.object(model.GroupKFold, 'split', fixed_split):
        raw = entry.predictions(data, target)
    return entry.score(raw)


def fixed_coefficients(data, params):
    rows = []
    for (fold, ctrl), part in data.groupby(['fold', 'ctrl']):
        old = params[(params.fold == fold) & (params.ctrl == ctrl)].set_index('name')
        gains = {}
        for name in ('profile', 'actions'):
            coeff = old.loc[name].drop(labels=['fold', 'ctrl', 'C', 'intercept', 'gradient']).dropna()
            eta = old.loc[name, 'intercept'] + part[coeff.index].to_numpy() @ coeff.to_numpy(dtype=float)
            gains[name] = np.logaddexp(0, eta) - part.rate * eta
        rows.append(part[['sid', 'phase', 'ctrl']].assign(fixed_fit=gains['profile'] - gains['actions']))
    return pd.concat(rows, ignore_index=True)


def attributions(reference, actual, matrix, params):
    aligned = actual.merge(reference[KEYS + ['ctrl', 'gain', 'p_profile', 'p_actions']],
                           on=KEYS + ['ctrl'], how='left', suffixes=('', '_ref'), validate='1:1')
    evaluated = aligned.merge(matrix, on=KEYS + ['k', 'n', 'group', 'panel', 'person'], validate='m:1')
    fixed = fixed_coefficients(evaluated, params)
    joined = evaluated.merge(fixed, on=KEYS + ['ctrl'], validate='1:1')
    r = joined.rate
    p = joined.p_profile_ref
    q = joined.p_actions_ref
    target_only = r * (np.log(q) - np.log(p)) + (1 - r) * (np.log1p(-q) - np.log1p(-p))
    joined['target_change'] = target_only - joined.gain_ref
    joined['input_change'] = joined.fixed_fit - target_only
    joined['fit_change'] = joined.gain - joined.fixed_fit
    known = joined.gain_ref.notna()
    np.testing.assert_allclose(joined.loc[known, 'gain'] - joined.loc[known, 'gain_ref'],
                               joined.loc[known, ['target_change', 'input_change', 'fit_change']].sum(axis=1),
                               atol=1e-11, rtol=0)
    assert joined.loc[known & joined.ctrl.eq('no_size'), 'input_change'].abs().max() < 1e-10
    return joined[KEYS + ['ctrl', 'panel', 'person', 'group', 'fold', 'n', 'k', 'gain_ref', 'gain',
                          'target_change', 'input_change', 'fit_change', 'fixed_fit']]


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    for path in (Path(__file__), Path(entry.__file__), Path(roles.__file__),
                 roles.ROOT / 'data/current/current_fusion.sqlite'):
        roles.pin(path)
    events = roles.read(entry.EVENTS)
    with TemporaryDirectory(dir=out.parent) as scratch:
        temp = Path(scratch)
        design = roles.reestimate(temp)['x']
        reference = temp / 'responsibility'
        reference.mkdir()
        original = roles.responsibility(reference, design)
        groups = fold_lock(original)
        baseline = original.copy()
        restored = entry.restore_events(baseline)
        entry.audit_negatives(reference, restored)
        revise(baseline, entry.SID, 'pre', 4, 9)
        revise(baseline, entry.TRAIN_SID, 'pre', 6, 7)
        base = fitted(baseline, temp / 'baseline', groups)
        base_panels = base.assign(scope='both')
        base_panels.loc[~base_panels.panel.isin(['development', 'lists']), 'panel'] = 'remaining'
        archived = roles.read(entry.HERE / 'results/panel_scores.csv').query('scope == "both"')
        pd.testing.assert_frame_equal(entry.summary(base_panels), archived.reset_index(drop=True),
                                      atol=1e-11, rtol=0, check_dtype=False)

        entities = review_entities(baseline, events, out)
        all_summer, formal_summer = review_stages(events, out)
        broad = entities.copy()
        be = roles.read(roles.B05 / 'entry_routes/results/projects.csv').query('source_id == @CROSS_AI')
        be_entry = be.camp_entry.eq('yes') | be.alternate.ne('')
        assert (be_entry.sum(), len(be)) == (8, 29)
        revise(broad, CROSS_AI, 'summer', be_entry.sum(), len(be))
        pending = roles.read(roles.B05 / 'submission_status/results/project_crosswalk.csv')
        pending = pending.loc[pending.source_id.eq(PENDING) & pending.role.eq('submitted')]
        assert (pending.entry.eq('yes').sum(), pending.entry.eq('pending').sum(), len(pending)) == (4, 1, 12)

        pending_no = broad.copy()
        revise(pending_no, PENDING, 'pre', 4, len(pending))
        pending_yes = broad.copy()
        revise(pending_yes, PENDING, 'pre', 5, len(pending))

        summer_features = dict(rank='10', top5='0', top3='', either='', rank_time='term5',
                               has_top5=1, top5_yes=0, when='s',
                               note='当季前五学期10%；英语、竞赛和科研叙述按整轮口径')
        math = broad.copy()
        revise(math, MATH, 'summer', 10, 29)
        math_full = add_phase(math, MATH, 'pre', 0, 9, when='p',
                              note='只按作者早期和晚期所报院校总数；无逐项目身份')
        scenarios = {
            'entity_only': entities,
            'reported_projects': broad,
            'pending_not_invited': pending_no,
            'pending_invited': pending_yes,
            'restore_summer_activities': add_phase(broad, entry.SID, 'summer', *all_summer, **summer_features),
            'restore_summer_selection': add_phase(broad, entry.SID, 'summer', *formal_summer, **summer_features),
            'institution_summer_only': math,
            'institution_both_stages': math_full,
        }
        params = pd.read_csv(temp / 'baseline/parameters.csv').query('C == 1')
        scores = [base.assign(scope='replay_643b7fe')]
        effects = []
        changes = []
        reference_rows = baseline.set_index(KEYS)
        for scope, matrix in scenarios.items():
            actual = fitted(matrix, temp / scope, groups)
            new = actual.merge(base[KEYS + ['ctrl', 'fold']], on=KEYS + ['ctrl'], suffixes=('', '_old'))
            assert len(new) == len(base) and new.fold.equals(new.fold_old)
            if scope == 'reported_projects':
                project_scores = actual
            if scope.startswith('restore_summer'):
                unchanged = ~actual.sid.eq(entry.SID)
                pd.testing.assert_frame_equal(actual.loc[unchanged].reset_index(drop=True),
                                              project_scores.loc[lambda x: x.sid.ne(entry.SID)].reset_index(drop=True))
            scores.append(actual.assign(scope=scope))
            effects.append(attributions(base, actual, matrix, params).assign(scope=scope))
            changed = matrix.set_index(KEYS)[['k', 'n', 'w']].join(
                reference_rows[['k', 'n', 'w']], rsuffix='_old', validate='1:1')
            differs = changed[['k', 'n', 'w']].to_numpy() != changed[['k_old', 'n_old', 'w_old']].to_numpy()
            changes.append(changed.loc[differs.any(axis=1)].reset_index().assign(scope=scope))
        results = pd.concat(scores, ignore_index=True)
        results.loc[~results.panel.isin(['development', 'lists']), 'panel'] = 'remaining'
        roles.save(entry.summary(results), out / 'panel_scores.csv')
        roles.save(pd.concat(effects, ignore_index=True), out / 'score_paths.csv')
        roles.save(pd.concat(changes, ignore_index=True), out / 'matrix_changes.csv')
        roles.save(pd.DataFrame([{'group': group, 'fold': f'fold_{i}'}
                                 for i, mapping in enumerate(groups) for group in sorted(mapping)]),
                   out / 'locked_folds.csv')
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, indent=2, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
