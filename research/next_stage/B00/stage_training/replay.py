"""Refit the existing report-level action comparison with recovered stages.

One row represents a person's reported entries among rows in scope in one
season. The named, activity, minimum-count and school scenarios are distinct.
"""
import argparse
import contextlib
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
from scipy.special import logit

HERE = Path(__file__).resolve().parent
B00 = HERE.parent
sys.path.insert(0, str(B00))
import roles

portfolio = roles.load_module('portfolio', B00 / 'portfolio_consumption/replay.py')
stage = roles.load_module('stage', roles.B05 / 'stage_coverage/replay.py')
entry = portfolio.entry
S, B, E = FOCAL = (stage.STRATEGY, stage.ANONYMOUS, stage.OMITTED)
KEY = ['sid', 'phase', 'ctrl']
PRIMARY = ['only_pre', 'only_anonymous', 'only_activity', 'joint_minimum']
METRICS = ['before', 'fixed', 'after', 'scope_change', 'training_change', 'loss_profile', 'loss_actions',
           'shared_gain', 'term_gain']


def evidence(out):
    notes = pd.read_csv(roles.pin(HERE / 'observations.psv'), sep='|')
    old = roles.read(stage.HERE / 'results/evidence.csv')
    raw = pd.concat([old[notes.columns], notes], ignore_index=True)
    anchored = portfolio.locate(raw.rename(columns={'sid': 'source_id'}))
    anchored = anchored.rename(columns={'source_id': 'sid', 'source_sha': 'sha'})
    assert set(anchored.sid) == set(FOCAL)
    pd.testing.assert_frame_equal(anchored.head(len(old)), old)
    roles.save(anchored, out / 'evidence.csv')

    wide = roles.read(roles.ROOT / 'data/current/application_analysis_wide.csv')
    wide = wide[wide.source_docs.isin([json.dumps([s]) for s in FOCAL])]
    assert not (wide.source_docs.eq(json.dumps([S])) & wide.phase.eq('pre')).any()
    assert set(wide.loc[wide.phase == 'early', 'application_id']) == {'V5:A095', 'V5:A096', 'V5:A097'}
    summer = wide[(wide.person_id == 'B:P09:main') & (wide.phase == 'summer')].set_index('application_id')
    assert summer.activity_entry_value.astype(int).to_dict() == {
        'B:A030': 1, 'B:A031': 1, 'B:A032': 1, 'B:A033': 0}
    assert summer.include_activity_entry.eq(1).all() and summer.include_admission_entry.eq(0).all()
    roles.save(summer.reset_index()[['application_id', 'person_id', 'phase', 'application_names',
                                     'scope_classes', 'submission_states', 'activity_entry_value',
                                     'include_activity_entry', 'include_admission_entry']], out / 'activity.csv')
    assert len(notes[notes.sid.eq(S) & notes.field.str.startswith('named_negative_')]) == 4
    assert set(old[old.sid.eq(B)].field) == {'anonymous_rejections', 'named_scope', 'entry_count'}


def reference(tmp):
    # Recover the unrounded matrix and check the preceding B00 archive byte for byte.
    original = roles.responsibility(tmp, roles.reestimate(tmp)['x'])
    assert (tmp / 'matrix_vnext.csv').read_bytes() == roles.pin(stage.OLD_MATRIX).read_bytes()
    entry.audit_negatives(tmp, entry.restore_events(original))
    portfolio.revise(original, entry.SID, 'pre', 4, 9)
    portfolio.revise(original, entry.TRAIN_SID, 'pre', 6, 7)
    events = roles.read(entry.EVENTS)
    for sid, phase, k, n in [(S, 'summer', 12, 13), (B, 'summer', 3, 6),
                             (B, 'pre', 2, 5), (E, 'pre', 2, 2)]:
        rows = events[portfolio.mask_for(events, sid, phase) & events.layer.eq('admission')]
        row, = original[portfolio.mask_for(original, sid, phase)].itertuples()
        assert rows.key.is_unique and (len(rows), rows.y.astype(int).sum()) == (row.n, row.k) == (n, k)
        assert set(rows.person) == {row.person} and set(rows.group) == {row.group}
    assert not events[events.sid.eq(E) & events.phase.eq('summer')].layer.eq('admission').any()
    assert original[original.sid.eq(B)].set_index('phase')['rank'].to_dict() == {'summer': '2/102', 'pre': '1/101'}
    return original, portfolio.review_entities(original, events, tmp)


def build(base, *, pre=True, anonymous=7, activity=4, summer=None, paper_unknown=True, mask_scores=False):
    data = base.copy()
    if pre:
        # Prior manuscript is reported in the summer interview. Status in September is unknown.
        data = portfolio.add_phase(data, S, 'pre', 0, 4, when='p', paper='prior',
                                   note='已报告夏营稿件，预推状态不明。竞赛分工与其他背景按整轮自述。')
    if summer:
        portfolio.revise(data, S, 'summer', *summer)
    portfolio.revise(data, B, 'summer', 3, anonymous)
    if activity:
        k = 2 if activity == 3 else 3
        fields = dict(when='s', note='夏营活动。成绩、英语及奖项按整轮回顾。')
        if paper_unknown:
            fields.update(paper='?', has_paper=0, manuscript=0, accepted=0, paper_work=0, paper_prize=0, common=0)
        else:
            fields.update(note='只为敏感性，向前套用全篇在投报告，逐项投递时点未知。')
        data = portfolio.add_phase(data, E, 'summer', k, activity, **fields)
    if mask_scores:
        added = portfolio.mask_for(data, S, 'pre') | portfolio.mask_for(data, E, 'summer')
        data.loc[added, ['rank', 'cet', 'rank_time']] = ['?', '?', 'unknown']
        data.loc[added, ['ordinal', 'top5', 'top3', 'either', 'cet500', 'cet550']] = ''
        data.loc[added, ['has_top5', 'top5_yes', 'has_cet500', 'cet500_yes']] = 0
        data.loc[added, 'note'] += ' 新增季屏蔽整轮排名及六级。'
    return data


def cases(base):
    yield 'only_pre', build(base, anonymous=6, activity=0)
    yield 'only_anonymous', build(base, pre=False, activity=0)
    yield 'only_activity', build(base, pre=False, anonymous=6)
    yield 'joint_minimum', build(base)
    yield 'remove_presentation', build(base, activity=3)
    yield 'summer_paper_reported', build(base, paper_unknown=False)
    yield 'new_rank_cet_unknown', build(base, mask_scores=True)
    yield 'exclude_paper_screen_as_entry', build(base, summer=(11, 13))
    for k in (11, 12):
        for n in (27, 29, 30):
            yield f'schools_{k}_of_{n}', build(base, summer=(k, n))
    for n in (11, 12, 20):
        yield f'anonymous_total_{n}', build(base, anonymous=n)


def fit(data, tmp, lock):
    assert not data.duplicated(['person', 'phase']).any() and data.person.nunique() == 98
    assert data.groupby('person').group.nunique().max() == 1
    np.testing.assert_allclose(data.w, 1 / data.groupby('person').sid.transform('size'), rtol=0, atol=1e-12)
    np.testing.assert_allclose(data.groupby('person').w.sum(), 1, rtol=0, atol=1e-12)
    np.testing.assert_allclose(data.log_n, np.log(data.n), rtol=0, atol=1e-12)
    np.testing.assert_allclose(data.rate, data.k / data.n, rtol=0, atol=1e-12)
    assert data.pre.eq(data.phase.eq('pre')).all()
    assert data.common.eq(data.has_paper * data.has_activity * data.has_award).all()
    assert data.paper_prize.eq(data.manuscript * data.prize).all()
    assert data.paper_work.eq(data.manuscript * data.work_detail).all()
    groups = [set(lock.index[lock.fold == f'fold_{i}']) for i in range(5)]
    with open(os.devnull, 'w') as sink, contextlib.redirect_stdout(sink):
        scores = portfolio.fitted(data, tmp, groups)
    assert scores.fold.equals(scores.group.map(lock.fold).fillna('transfer'))
    assert len(scores) == 3 * len(data)
    params = pd.read_csv(tmp / 'parameters.csv')
    keep = 'ctrl in ["usual", "no_size"]'
    return scores.query(keep).copy(), params.query(keep + ' and C == 1 and name in ["profile", "actions"]').copy()


def check_history(data, params, scores):
    # Compare the historical frozen-parameter path separately from the later entity repairs.
    old = roles.read(stage.HERE / 'results/phase_scores.csv')
    for r in old.itertuples():
        source = data[data.sid.eq(r.sid)].set_index('phase', drop=False)
        donor = source.loc[r.phase] if r.phase in source.index else source.iloc[0]
        assert r.group == donor.group
        sub = params[params.fold.eq(r.fold) & params.ctrl.eq(r.ctrl)]
        calc = stage.scored(sub, donor, r.phase, r.scope, r.k, r.n, r.paper)
        np.testing.assert_allclose([calc['p_profile'], calc['p_actions'], calc['gain']],
                                   [r.p_profile, r.p_actions, r.gain], rtol=0, atol=5e-9)
    saved = roles.read(stage.ARCHIVE).query('scope == "entity_only" and ctrl in ["usual","no_size"]')
    join = scores.merge(saved, on=KEY + ['fold', 'group', 'person', 'k', 'n'], validate='1:1')
    assert len(join) == len(saved) == len(scores)
    np.testing.assert_allclose(join.gain_x, join.gain_y, atol=1e-11, rtol=0)


def compare(base, scores, data, params, old_params):
    # With the reference coefficients, first score each new row exactly as reconstructed.
    joined = scores.merge(data, on=['sid', 'group', 'phase', 'person', 'panel', 'k', 'n'], validate='m:1')
    rows = joined.merge(portfolio.fixed_coefficients(joined, old_params), on=KEY, validate='1:1')
    assert len(rows) == len(scores)
    rows.rename(columns={'fixed_fit': 'fixed', 'gain': 'after'}, inplace=True)
    old_phases = base[KEY + ['gain']].rename(columns={'gain': 'old_phase_gain'})
    rows = rows.merge(old_phases, how='left', on=KEY, validate='1:1')
    unchanged = ~rows.sid.isin(FOCAL)
    np.testing.assert_allclose(rows.loc[unchanged, 'fixed'], rows.loc[unchanged, 'old_phase_gain'],
                               rtol=0, atol=2e-11)

    # Hold the refitted shared coefficients fixed, then activate the two action columns.
    coeff = params[params.name.eq('actions')][['ctrl', 'fold', 'operation_report', 'role_report']]
    rows = rows.merge(coeff, on=['ctrl', 'fold'], suffixes=('', '_coef'), validate='m:1')
    increment = rows.operation_report * rows.operation_report_coef + rows.role_report * rows.role_report_coef
    def loss(eta):
        return np.logaddexp(0, eta) - rows.rate * eta
    rows['loss_profile'] = loss(logit(rows.p_profile))
    rows['loss_actions'] = loss(logit(rows.p_actions))
    middle = loss(logit(rows.p_actions) - increment)
    rows['shared_gain'] = rows.loss_profile - middle
    rows['term_gain'] = middle - rows.loss_actions
    np.testing.assert_allclose(rows.after, rows.shared_gain + rows.term_gain, atol=1e-9, rtol=0)
    rows['panel'] = rows.panel.where(rows.panel.isin(['development', 'lists']), 'remaining')

    # Person averages use the current number of seasons, including added ones.
    by = ['ctrl', 'panel', 'person', 'group', 'fold']
    fields = ['fixed', 'after', 'loss_profile', 'loss_actions', 'shared_gain', 'term_gain']
    persons = rows.groupby(by)[fields].mean().reset_index()
    prior = base.groupby(['person', 'ctrl']).gain.mean().rename('before').reset_index()
    persons = persons.merge(prior, on=['person', 'ctrl'], validate='1:1')
    persons['scope_change'] = persons.fixed - persons.before
    persons['training_change'] = persons.after - persons.fixed
    persons['other'] = ~persons.person.isin(rows[rows.sid.isin(FOCAL)].person)
    assert persons.other.sum() == 2 * 95
    np.testing.assert_allclose(persons.loc[persons.other, 'scope_change'], 0, atol=2e-11, rtol=0)
    return rows, persons


def summaries(people):
    for label, subset in [('all', people), ('other_95', people[people.other])]:
        for (ctrl, panel), block in subset.groupby(['ctrl', 'panel']):
            yield dict(ctrl=ctrl, panel=panel, subset=label, people=len(block), groups=block.group.nunique(),
                       **block[METRICS].mean().to_dict(), train_up=(block.training_change > 1e-10).sum(),
                       train_down=(block.training_change < -1e-10).sum(),
                       better=(block.after > 0).sum(), worse=(block.after < 0).sum())


def narrow_role(data, out):
    # Exploratory after reviewing coefficient shifts, not a second independent test.
    notes = portfolio.locate(pd.read_csv(roles.pin(HERE / 'role_evidence.psv'), sep='|'))
    bases = notes.query('basis != "scope_warning"').groupby('source_id').basis.agg(set).to_dict()
    assert set(data[data.role_report.eq(1)].sid) == set(bases)
    tags = data.actions.map(lambda a: set(a.split('+')) & {'lead', 'claim_all', 'independent', 'contestlead'})
    assert all(bases.get(s, set()) == tag for s, tag in zip(data.sid, tags, strict=True))
    narrower = data.copy()
    narrower['role_report'] = tags.map(lambda t: int(bool(t - {'contestlead'})))
    assert set(data.loc[narrower.role_report.ne(data.role_report), 'sid']) == {S}
    narrower['work_detail'] = narrower.operation_report | narrower.role_report
    narrower['paper_work'] = narrower.manuscript * narrower.work_detail
    if out:
        people = data.loc[data.role_report.eq(1), ['sid', 'panel', 'person', 'group', 'actions']].copy()
        people['narrow_trigger'] = narrower.loc[people.index, 'role_report']
        people = people.drop_duplicates().rename(columns={'sid': 'source_id'})
        assert len(people) == 11
        roles.save(notes.merge(people, on='source_id', validate='m:1'), out / 'role_evidence.csv')
    return narrower


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    for f in [Path(__file__).resolve(), Path(entry.__file__), Path(roles.__file__),
              roles.ROOT / 'data/current/current_fusion.sqlite', roles.A / 'v2/family_holdout.csv']:
        roles.pin(f)
    evidence(out)
    lock = roles.read(stage.FOLDS).set_index('group', verify_integrity=True)
    panels, phases, people, changes, parameters = [], [], [], [], []
    with TemporaryDirectory(dir=out.parent) as work:
        tmp = Path(work)
        original, base = reference(tmp)
        _, old = fit(original, tmp / 'previous', lock)
        ref, coef = fit(base, tmp / 'entity_only', lock)
        check_history(original, old, ref)
        parameters.append(coef.assign(scope='entity_only'))
        checks = {}
        for scope, data in [('entity_only', base), *cases(base),
                            ('narrow_base', narrow_role(base, out)),
                            ('narrow_joint', narrow_role(build(base), None))]:
            scores, params = (ref, coef) if scope == 'entity_only' else fit(data, tmp / scope, lock)
            if scope in ('entity_only', 'joint_minimum'):
                checks[scope] = (scores, params)
            if scope.startswith('narrow_'):
                broad, broad_params = checks['entity_only' if scope == 'narrow_base' else 'joint_minimum']
                pd.testing.assert_series_equal(scores.p_profile, broad.p_profile, check_exact=True)
                # The only changed trigger belongs to one group. Its own held-out fit cannot move.
                own = scores.loc[scores.sid.eq(S), 'fold'].unique().item()
                pd.testing.assert_frame_equal(params[params.fold.eq(own)], broad_params[broad_params.fold.eq(own)],
                                              check_exact=True)
                if scope == 'narrow_base':
                    ref, coef = scores, params
                parameters.append(params.assign(scope=scope))
            rows, per = compare(ref, scores, data, params, coef)
            if scope in ('only_pre', 'only_anonymous', 'only_activity'):
                sid = dict(only_pre=S, only_anonymous=B, only_activity=E)[scope]
                own = ref[ref.sid.eq(sid)].fold.unique().item()
                test = params.fold.eq(own) if sid != E else np.ones(len(params), dtype=bool)
                pd.testing.assert_frame_equal(coef[test], params[test], check_exact=True)
                same = per if sid == E else per[per.fold.eq(own)]
                np.testing.assert_allclose(same.training_change, 0, atol=2e-11, rtol=0)
            if scope == 'joint_minimum':
                roles.save(data.assign(fold=data.group.map(lock.fold).fillna('transfer')), out / 'matrix_minimum.csv')
                parameters.append(params.assign(scope=scope))
            panels.extend(dict(scope=scope, **rec) for rec in summaries(per))
            if scope in PRIMARY or scope == 'narrow_joint':
                people.append(per.assign(scope=scope))
            keep = rows if scope in checks or scope.startswith('narrow_') else rows[rows.sid.isin(FOCAL)]
            phases.append(keep.assign(scope=scope))
            changes.append(data[data.sid.isin(FOCAL)].assign(scope=scope))
    cols = ['scope', 'ctrl', 'panel', 'person', 'group', 'fold', 'sid', 'phase', 'w', 'k', 'n',
            'p_profile', 'p_actions', 'old_phase_gain', 'fixed', 'after', 'loss_profile', 'loss_actions',
            'shared_gain', 'term_gain']
    roles.save(pd.concat(phases)[cols], out / 'phase_scores.csv')
    roles.save(pd.concat(people)[['scope', 'ctrl', 'panel', 'person', 'group', 'fold', 'other'] + METRICS],
               out / 'person_scores.csv')
    roles.save(pd.DataFrame(panels), out / 'panels.csv')
    roles.save(pd.concat(changes), out / 'focal_design.csv')
    roles.save(pd.concat(parameters), out / 'coefficients.csv')
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, indent=2, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
