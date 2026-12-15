"""Restore checked assessment records in the existing grouped action model."""

import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import roles

SID = 'ZH-6B914725D8'
TRAIN_SID = 'ZH-157494CCB5'
TRAIN_EVENT = TRAIN_SID + ':AP003'
CHECKED = roles.B05 / 'submission_status/results'
EVENTS = HERE.parent / 'derived_vnext/structure_transfer/events.csv'
BEIHANG = SID + ':AP019'
HARBIN = SID + ':AP014'


def restore_events(data):
    claims = roles.read(CHECKED / 'state_crosswalk.csv')
    projects = roles.read(CHECKED / 'project_crosswalk.csv').query('source_id == @SID')
    table = projects.merge(claims.rename(columns={'project': 'state_project'}),
                           on='event_id', validate='1:1').sort_values('start')
    assert len(table) == 9 and set(table.role) == {'submitted'}
    assert table.entry.equals(table.assessment_available)
    assert table.wide_entry.equals(table.entry_export) and table.wide_school.equals(table.school_export)
    assert set(table.event_id) == {f'{SID}:AP{i:03}' for i in range(12, 21)}
    text = roles.model.docs[SID]['text']
    for row in table.itertuples():
        assert row.source_sha == roles.model.docs[SID]['sha']
        assert row.quote == text[row.start:row.end]

    events = roles.read(EVENTS).query('sid == @SID and phase == "pre"')
    original = events.query('layer == "admission"').set_index('key')
    reread = events.query('layer == "reread"').set_index('key')
    assert original.index.is_unique and reread.index.is_unique
    table = table.set_index('event_id', verify_integrity=True)
    assert set(table.index) == set(reread.index)
    target = data.query('sid == @SID and phase == "pre"').iloc[0]
    assert set(events.person) == {target.person} and set(events.group) == {target.group}
    assert set(events.part) == {target.panel} == {'transfer'}
    assert (len(original), pd.to_numeric(original.y).sum()) == (target.n, target.k) == (3, 3)
    assert set(original.index) == set(table.index[table.archive_entry != ''])

    table['model_entry'] = table.entry.map({'yes': 1, 'no': 0})
    assert table.model_entry.equals(reread.y.reindex(table.index).astype(int))
    table['model_school'] = table.school_export.replace({'南京大学计算机学院': '南京大学'})
    assert set(table.index[table.model_school == '']) == {BEIHANG, HARBIN}
    table.loc[BEIHANG, 'model_school'] = '北京航空航天大学'
    table.loc[HARBIN, 'model_school'] = '哈尔滨工业大学'
    table['record_unit'] = 'reported_project_row'
    table.loc[HARBIN, 'record_unit'] = 'campuses_listed_together'
    table['consumption'] = np.where(table.index.isin(original.index), 'retained',
                                    np.where(table.model_entry == 1, 'school_restored', 'assessment_negative_restored'))
    table['person'] = target.person
    table['group'] = target.group
    table['phase'] = target.phase
    assert (table.model_entry.sum(), len(table)) == (4, 9)
    return table.reset_index()[[
        'event_id', 'source_id', 'person', 'group', 'phase', 'project', 'record_unit',
        'initial_screen', 'assessment_available', 'archive_entry', 'wide_entry', 'model_entry',
        'wide_school', 'model_school', 'consumption', 'source_sha', 'start', 'end', 'quote',
    ]]


def audit_negatives(out, restored):
    # These candidates already have an assessment label in the semantic layer.
    # Whether that label answers the modelling endpoint is decided at source level.
    db = roles.model.db
    rows = pd.read_sql_query('''
        SELECT DISTINCT w.application_id, w.person_id, w.source_docs, w.phase, w.school,
                        w.activity_entry_value, c.record_id
        FROM application_analysis_wide w JOIN application_state_claims c USING (application_id)
        WHERE c.field = 'assessment_available' AND c.value = 'no' AND c.basis = 'direct:no'
          AND w.activity_entry_value IS NULL
        ORDER BY w.application_id
    ''', db)
    dispositions = dict.fromkeys(restored.query('model_entry == 0').event_id, 'restored_from_source_table')
    dispositions.update({
        TRAIN_EVENT: 'supported_training_sensitivity',
        'ZH-B8404EDAE7:AP001': 'broad_composite_summer_event_with_conflicting_screen_claims',
        'ZH-B8404EDAE7:AP008': 'already_consumed_as_M02-A-v0.1:07-0010',
        'ZH-B8404EDAE7:AP012': 'already_consumed_as_M02-A-v0.1:07-0014',
        'ZH-B8404EDAE7:AP013': 'already_consumed_as_M02-A-v0.1:07-0015',
        'ZH-F97C97A3EA:AP002': 'no_existing_model_phase_and_cross_phase_timing',
        'ZH-F97C97A3EA:AP003': 'no_existing_model_phase_and_cross_phase_timing',
        'ZH-F97C97A3EA:AP004': 'no_existing_model_phase_and_cross_phase_timing',
    })
    assert set(rows.application_id) == set(dispositions) and rows.application_id.is_unique
    rows['disposition'] = rows.application_id.map(dispositions)
    roles.save(rows, out / 'negative_audit.csv')

    (record,) = rows.loc[rows.application_id == TRAIN_EVENT].itertuples(index=False)
    doc = roles.model.docs[TRAIN_SID]
    quotes = ['获得南软老师推荐', '南软没进（貌似因为卡专业）', '但已有清华offer，均明确书面放弃']
    anchors = []
    for quote in quotes:
        assert doc['text'].count(quote) == 1
        start = doc['text'].index(quote)
        anchors.append(dict(application_id=TRAIN_EVENT, person=record.person_id, phase=record.phase,
                            school='南京大学', department='软件学院', model_entry=0,
                            source_id=TRAIN_SID, source_sha=doc['sha'], start=start,
                            end=start+len(quote), quote=quote))
    roles.save(pd.DataFrame(anchors), out / 'training_evidence.csv')
    events = roles.read(EVENTS).query('sid == @TRAIN_SID and phase == "pre" and layer == "admission"')
    assert set(events.person) == {record.person_id} and set(events.group) == {record.person_id}
    assert set(events.y.astype(int)) == {1} and len(events) == 6 and events.key.is_unique
    assert TRAIN_EVENT not in set(events.key) and not events.name.str.contains('南京大学').any()
    return record.person_id


def predictions(data, output):
    model = roles.model
    # Run the existing grouped learner, retaining its original baseline and all controls.
    with patch.object(model, 'prepare', return_value=data), threadpool_limits(limits=1):
        model.run(output)
    models = ['profile', 'actions']
    return pd.read_csv(output / 'predictions.csv').query('C == 1 and name in @models').reset_index(drop=True)


def score(prediction):
    keys = ['sid', 'phase', 'panel', 'group', 'person', 'fold', 'ctrl', 'k', 'n']
    ref = prediction.query('name == "profile"').set_index(keys)
    alt = prediction.query('name == "actions"').set_index(keys)
    assert ref.index.is_unique and ref.index.equals(alt.index)
    np.testing.assert_allclose(ref.loss - alt.loss, alt.gain, atol=2e-11, rtol=0)
    return pd.DataFrame({'p_profile': ref.p, 'p_actions': alt.p, 'gain': alt.gain}).reset_index()


def summary(rows):
    result = []
    for (scope, control, panel), case in rows.groupby(['scope', 'ctrl', 'panel']):
        by_person = case.groupby('person').gain.mean()
        result.append(dict(scope=scope, control=control, panel=panel,
                           people=len(by_person), groups=case.group.nunique(), events=case.n.sum(),
                           person_gain=by_person.mean(), event_gain=np.average(case.gain, weights=case.n),
                           people_better=(by_person > 0).sum(), people_worse=(by_person < 0).sum()))
    return pd.DataFrame(result)


def replace_count(data, mask, k, n):
    assert mask.sum() == 1 and 0 <= k <= n
    data.loc[mask, ['k', 'n', 'rate', 'log_n']] = [k, n, k / n, np.log(n)]


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    roles.pin(Path(__file__).resolve())
    roles.pin(HERE.parent / 'roles.py')
    roles.pin(roles.ROOT / 'data/current/current_fusion.sqlite')
    roles.pin(roles.A / 'v2/family_holdout.csv')
    roles.pin(roles.model.U)
    with TemporaryDirectory(dir=out.parent) as temp_name:
        temp = Path(temp_name)
        design = roles.reestimate(temp)['x']
        reference = temp / 'responsibility'
        reference.mkdir()
        data = roles.responsibility(reference, design)
        assert (reference / 'matrix_vnext.csv').read_bytes() == roles.pin(
            HERE.parent / 'roles/matrix_vnext.csv').read_bytes()
        restored = restore_events(data)
        roles.save(restored, out / 'events.csv')
        training_person = audit_negatives(out, restored)

        focal = data.sid.eq(SID) & data.phase.eq('pre')
        assert focal.sum() == 1 and data.loc[focal, 'panel'].item() == 'transfer'
        training = data.sid.eq(TRAIN_SID) & data.phase.eq('pre')
        assert tuple(data.loc[training, ['person', 'panel', 'k', 'n']].iloc[0]) == (
            training_person, 'development', 6, 6,
        )
        archive = predictions(data, temp / 'archive')
        saved = roles.read(HERE.parent / 'roles/per_phase.csv')
        keys = ['sid', 'phase', 'group', 'person', 'panel', 'fold', 'name', 'n', 'k']
        check = archive.query('ctrl == "usual"').merge(saved, on=keys, validate='1:1')
        assert len(check) == 2 * len(data)
        np.testing.assert_allclose(check.p, check.p_new, atol=1e-11, rtol=0)
        np.testing.assert_allclose(check.gain, check.gain_new, atol=1e-11, rtol=0)

        complete = restored.model_entry
        positive_only = restored.query('model_entry == 1').model_entry
        scenarios = [('archive', archive)]
        revisions = [('positive_only', positive_only, False), ('source_table', complete, False),
                     ('training_negative', None, True), ('both', complete, True)]
        model_keys = ['sid', 'phase', 'group', 'person', 'panel', 'fold', 'ctrl', 'name']
        for name, outcomes, change_train in revisions:
            revised = data.copy()
            if outcomes is not None:
                replace_count(revised, focal, outcomes.sum(), len(outcomes))
            if change_train:
                replace_count(revised, training, 6, 7)
            compared = predictions(revised, temp / name)
            pd.testing.assert_frame_equal(archive[model_keys], compared[model_keys])
            if change_train:
                own_fold = archive.loc[archive.sid.eq(TRAIN_SID), 'fold'].unique()
                assert len(own_fold) == 1
                same_fold = archive.fold.eq(own_fold[0])
                # The person's held-out inputs change, but the fit on that fold
                # cannot use their new outcome or change other held-out predictions.
                same_features = ~((archive.sid == TRAIN_SID) & (archive.phase == 'pre')
                                  & (archive.ctrl != 'no_size'))
                check = same_fold & same_features
                np.testing.assert_array_equal(archive.loc[check, 'p'], compared.loc[check, 'p'])
                before_fit = pd.read_csv(temp / 'archive/parameters.csv').query('fold in @own_fold')
                after_fit = pd.read_csv(temp / name / 'parameters.csv').query('fold in @own_fold')
                pd.testing.assert_frame_equal(before_fit, after_fit)
                assert (archive.loc[~same_fold, 'p'] != compared.loc[~same_fold, 'p']).any()
            else:
                other = ~(archive.sid.eq(SID) & archive.phase.eq('pre'))
                pd.testing.assert_frame_equal(archive[other], compared[other])
            scenarios.append((name, compared))

        # Fixed-prediction B05 arithmetic should equal a replay with only this
        # held-out person updated, apart from the saved coefficient rounding.
        b05 = roles.read(CHECKED / 'scores.csv')
        case = b05.query('source_id == @SID and model_version == "work_lead_revision" and case == "submitted_known"').iloc[0]
        rows = pd.concat([score(pred).assign(scope=name) for name, pred in scenarios], ignore_index=True)
        focus = rows.query('sid in [@SID, @TRAIN_SID] and phase == "pre"')
        new = focus.query('sid == @SID and scope == "source_table" and ctrl == "usual"').iloc[0]
        assert (new.k, new.n) == (case.k, case.n)
        np.testing.assert_allclose([new.p_profile, new.p_actions, new.gain],
                                   [case.p_profile_updated_n, case.p_actions_updated_n, case.gain_updated_n],
                                   atol=1e-10, rtol=0)
        roles.save(focus, out / 'focal_scores.csv')
        rows.loc[~rows.panel.isin(['development', 'lists']), 'panel'] = 'remaining'
        roles.save(summary(rows), out / 'panel_scores.csv')

        # For the B01 rank/English transfer cell, no other case provides a
        # comparison within this two-school-tier prescreen stratum.
        cell = data.query('panel != "development" and phase == "pre" and tag == "two"'
                          ' and either != "" and cet500 != ""')
        assert len(cell) == 1 and cell.sid.item() == SID and cell.either.item() == cell.cet500.item() == '1'
        ranks = focus.query('sid == @SID and ctrl == "usual"')[['scope', 'sid', 'phase', 'person', 'k', 'n']].copy()
        ranks['both_thresholds_rate'] = ranks.k / ranks.n
        ranks['observed_cells'] = '11'
        ranks['missing_cells'] = '10|01|00'
        roles.save(ranks, out / 'threshold_cell.csv')
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, indent=2, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
