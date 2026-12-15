"""Link source episodes to the report-level models, holding source folds fixed."""

import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
B00 = HERE.parent
sys.path.insert(0, str(B00))
import roles

volunteer = roles.load_module('volunteer_scope', B00 / 'volunteer_scope/replay.py')
training = volunteer.training
portfolio, entry, stage = training.portfolio, training.entry, training.stage
MDS, SUMMER, JULY = volunteer.SID, 'ZH-1526FB067A', 'ZH-C766575F89'
JULY_KEYS = {'V5:A116', 'V5:A117', 'V5:A123'}
LINKS = ['sid', 'phase', 'ctrl']


def linked_episodes(out):
    raw = pd.read_csv(roles.pin(HERE / 'episode_evidence.psv'), sep='|')
    roles.save(portfolio.locate(raw), out / 'evidence.csv')
    old_events = roles.read(entry.EVENTS).query('layer == "admission"')
    wide = roles.read(roles.ROOT / 'data/current/application_analysis_wide.csv').set_index('application_id', verify_integrity=True)
    summer_notes = roles.read(B00.parent / 'B02/direction_comparison/comparisons/summer_1526.csv')
    summer_notes['canonical'] = summer_notes.application_id.mask(
        summer_notes.application_id.eq(''), summer_notes.source + '@' + summer_notes.start.astype(str))
    for row in summer_notes.itertuples():
        doc = roles.model.docs[row.source]
        assert row.sha == doc['sha'] and row.quote == doc['text'][row.start:row.end]
    summer_old = old_events.loc[portfolio.mask_for(old_events, SUMMER, 'summer')]
    summer_new = summer_notes.loc[~summer_notes.canonical.isin(summer_old.key)]
    assert set(summer_new.canonical) == {f'{SUMMER}@{start}' for start in (3313, 3348, 3408, 3561)} | {'R01-A0134'}
    assert len(summer_notes) == summer_notes.canonical.nunique() == 15 and summer_new.entry.eq(1).all()
    summer_labels = summer_notes.set_index('canonical').entry
    assert summer_old.set_index('key').y.astype(int).to_dict() == summer_labels.loc[summer_old.key].to_dict()
    roles.save(summer_notes, out / 'summer_1526.csv')

    mds_old = f'M01-A-v0.2:{MDS}:A001'
    mds_key = f'{MDS}:AP001'
    alias = wide.loc[[mds_old, mds_key]]
    assert alias.source_docs.eq(json.dumps([MDS])).all() and alias.activity_entry_value.astype(int).eq(1).all()
    assert alias.phase.to_dict() == {mds_old: 'summer', mds_key: 'early'}
    assert mds_old in old_events.loc[portfolio.mask_for(old_events, MDS, 'summer'), 'key'].values
    assert mds_key not in old_events.key.values

    july_raw = wide.loc[sorted(JULY_KEYS)]
    assert july_raw.source_docs.eq(json.dumps([JULY])).all()
    assert july_raw.phase.eq('other_or_unknown').all() and july_raw.activity_entry_value.astype(int).eq(0).all()
    assert july_raw.include_admission_entry.astype(int).eq(1).all()
    assert not JULY_KEYS.intersection(old_events.key)
    july_all = old_events.loc[portfolio.mask_for(old_events, JULY, 'pre')]
    assert july_all.loc[july_all.key.eq('V5:A138'), 'y'].astype(int).item() == 1

    changes = [{'sid': MDS, 'key': mds_old, 'canonical': mds_key, 'old_phase': 'summer', 'phase': 'early',
                'entry': 1, 'consumer': 'removed_from_two_stage', 'treatment': 'same_event_alias'},
               *[{'sid': JULY, 'key': key, 'canonical': key, 'old_phase': 'other_or_unknown', 'phase': 'pre',
                  'entry': 0, 'consumer': 'two_stage_pre', 'treatment': 'confirmed_july_stage'}
                 for key in sorted(JULY_KEYS)],
               *[{'sid': SUMMER, 'key': row.application_id, 'canonical': row.canonical,
                  'old_phase': 'summer' if row.application_id else 'unlinked', 'phase': 'summer',
                  'entry': 1, 'consumer': 'reported_activity_sensitivity', 'treatment': row.notes}
                 for row in summer_new.itertuples()]]
    roles.save(pd.DataFrame(changes), out / 'episode_changes.csv')

    previous = {}
    for sid, phase in [(MDS, 'summer'), (SUMMER, 'summer'), (JULY, 'pre')]:
        old = old_events.loc[portfolio.mask_for(old_events, sid, phase)].set_index('key', verify_integrity=True)
        previous[(sid, phase)] = (int(old.y.astype(int).sum()), len(old))
    scopes = {row['scope']: (row['k'], row['n']) for row in volunteer.scope(out)}
    july = (int(july_all.y.astype(int).sum()), len(july_all) + len(JULY_KEYS))
    summer_report = (int(summer_notes.entry.sum()), len(summer_notes))
    summer_formal = (int(summer_old.y.astype(int).sum()), len(summer_old))
    return previous, {
        'original': {},
        'mds_alone': {(MDS, 'summer'): scopes['formal_without_early']},
        'july_alone': {(JULY, 'pre'): july},
        'summer_report_alone': {(SUMMER, 'summer'): summer_report},
        'repaired_archive': {(MDS, 'summer'): scopes['formal_without_early'], (JULY, 'pre'): july},
        'archive_plus_summer_report': {(MDS, 'summer'): scopes['formal_without_early'], (JULY, 'pre'): july,
                                       (SUMMER, 'summer'): summer_report},
        'activity_scope': {(MDS, 'summer'): scopes['named_activities'], (JULY, 'pre'): july,
                           (SUMMER, 'summer'): summer_report},
        'selection_without_pure_visits': {(MDS, 'summer'): scopes['without_pure_visits'], (JULY, 'pre'): july,
                                          (SUMMER, 'summer'): summer_formal},
        'volunteer_school_scope': {(MDS, 'summer'): scopes['named_activities_school'], (JULY, 'pre'): july},
    }


def row_score(data, scores, initial, params, case):
    rows = scores.merge(data, on=['sid', 'group', 'phase', 'person', 'panel', 'k', 'n'], validate='m:1')
    fixed = portfolio.fixed_coefficients(rows, params).rename(columns={'fixed_fit': 'fixed'})
    original = initial[LINKS + ['gain']].rename(columns={'gain': 'original'})
    rows = rows.merge(fixed, on=LINKS, validate='1:1').merge(original, on=LINKS, validate='1:1')
    return rows.rename(columns={'gain': 'retrained'}).assign(case=case)


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    previous, cases = linked_episodes(out)
    lock = roles.read(stage.FOLDS).set_index('group', verify_integrity=True)
    rows = []
    matrices = []
    coefficients = []
    with TemporaryDirectory(dir=out.parent) as tmpdir:
        work = Path(tmpdir)
        _, base = training.reference(work)
        reference_data = training.build(base)
        for (sid, phase), counts in previous.items():
            row, = reference_data.loc[portfolio.mask_for(reference_data, sid, phase)].itertuples()
            assert (row.k, row.n) == counts
        initial, params = training.fit(reference_data, work / 'original', lock)
        archived = roles.read(B00 / 'stage_training/results/phase_scores.csv').query('scope == "joint_minimum"')
        shared = archived.merge(initial, on=LINKS, validate='1:1')
        assert len(shared) == len(archived) == len(initial)
        np.testing.assert_allclose(shared['after'], shared.gain, rtol=0, atol=1e-11)

        for label, replacements in cases.items():
            data = reference_data.copy()
            for (sid, phase), (k, n) in replacements.items():
                portfolio.revise(data, sid, phase, k, n)
            fit, coefs = (initial, params) if label == 'original' else training.fit(data, work / label, lock)
            coefficients.append(coefs.assign(case=label))
            matrices.append(data.assign(case=label))
            scored = row_score(data, fit, initial, params, label)
            other_samples = [key not in replacements for key in scored[['sid', 'phase']].itertuples(index=False, name=None)]
            np.testing.assert_allclose(scored.loc[other_samples, 'fixed'], scored.loc[other_samples, 'original'], rtol=0, atol=1e-11)
            if len(replacements) == 1:
                affected = next(iter(replacements))[0]
                single_group = scored.group.eq(scored.loc[scored.sid.eq(affected), 'group'].unique().item())
                np.testing.assert_allclose(scored.loc[single_group, 'fixed'], scored.loc[single_group, 'retrained'], rtol=0, atol=1e-11)
            rows.append(scored)

    score = pd.concat(rows, ignore_index=True)
    score['scope_change'] = score.fixed - score.original
    score['training_change'] = score.retrained - score.fixed
    cols = ['case', *LINKS, 'panel', 'person', 'group', 'fold', 'k', 'n', 'p_profile', 'p_actions',
            'original', 'fixed', 'retrained', 'scope_change', 'training_change']
    roles.save(score[cols], out / 'phase_scores.csv')
    roles.save(pd.concat(coefficients, ignore_index=True), out / 'coefficients.csv')
    roles.save(pd.concat(matrices, ignore_index=True), out / 'model_inputs.csv')
    affected_sids = [MDS, SUMMER, JULY]
    affected_groups = score.loc[score.sid.isin(affected_sids), 'group'].unique()
    score['subset'] = np.select([score.sid.isin(affected_sids), score.group.isin(affected_groups)],
                                [score.sid, 'same_group'], default='rest')
    metrics = ['original', 'fixed', 'retrained', 'scope_change', 'training_change']
    people = score.groupby(['case', 'ctrl', 'panel', 'subset', 'person'], as_index=False)[metrics].mean()
    totals = people.assign(subset='all')
    panels = pd.concat([people, totals]).groupby(['case', 'ctrl', 'panel', 'subset'])
    summary = panels[metrics].mean().join(panels.size().rename('people')).reset_index()
    roles.save(summary, out / 'panel_scores.csv')
    roles.pin(Path(__file__))
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, sort_keys=True, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    run(parser.parse_args().out)
