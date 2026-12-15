"""Score reported phase coverage with preserved held-out fits and explicit scopes."""
import argparse
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
from scipy.special import expit

HERE = Path(__file__).resolve().parent
B00 = HERE.parents[1] / 'B00'
sys.path.insert(0, str(B00 / 'entry_consumption'))
import replay as entry

roles = entry.roles
OLD_MATRIX = B00 / 'roles/matrix_vnext.csv'
FOLDS = B00 / 'portfolio_consumption/results/locked_folds.csv'
ARCHIVE = B00 / 'portfolio_consumption/results/score_paths.csv'
STRATEGY = 'ZH-0675D3439B'
OMITTED = 'ZH-E4F21CCC89'
ANONYMOUS = 'ZH-B0C771EA17'


def scenarios():
    yield STRATEGY, 'pre', 'named_submitted', 0, 4
    for n in (27, 29, 30):
        for k in (11, 12):
            yield STRATEGY, 'summer', 'approximate_institution_grid', k, n
    for n in (4, 10, 20, 30):
        yield OMITTED, 'summer', 'reported_activity_grid', 3, n
        yield OMITTED, 'summer', 'remove_presentation_grid', 2, n - 1
    for n in (7, 11, 12, 20):
        yield ANONYMOUS, 'summer', 'unlisted_rejections_grid', 3, n


def scored(params, donor, phase, scope, k, n, paper):
    design = donor.copy()
    design[['pre', 'log_n']] = [int(phase == 'pre'), np.log(n)]
    if paper == 'summer_paper_status_unknown':
        design[['has_paper', 'manuscript', 'accepted']] = 0
    by_model = params.set_index('name')
    logits = {}
    for name in ('profile', 'actions'):
        fit = by_model.loc[name].drop(labels=['fold', 'ctrl', 'C', 'gradient']).dropna()
        values = design.loc[fit.index.drop('intercept')].to_numpy(dtype=float)
        logits[name] = fit['intercept'] + values @ fit.drop('intercept').to_numpy(dtype=float)
    eta, mu = (logits[key] for key in ('profile', 'actions'))
    rate = k / n
    gain = np.logaddexp(0, eta) - np.logaddexp(0, mu) - rate * (eta - mu)
    return dict(sid=donor.sid, group=donor.group, phase=phase, scope=scope,
                paper=paper, k=k, n=n, rate=rate,
                fold=params.fold.iloc[0], ctrl=params.ctrl.iloc[0],
                p_profile=expit(eta), p_actions=expit(mu), gain=gain)


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    for path in (Path(__file__), Path(entry.__file__), Path(roles.__file__),
                 Path(roles.model.__file__), roles.ROOT / 'data/sources/articles.jsonl'):
        roles.pin(path)
    evidence = pd.read_csv(roles.pin(HERE / 'evidence.psv'), sep='|')
    anchors = []
    for row in evidence.to_dict('records'):
        doc = roles.model.docs[row['sid']]
        assert doc['text'].count(row['anchor']) == 1, row
        start = doc['text'].index(row['anchor'])
        anchors.append({**row, 'sha': doc['sha'], 'start': start, 'end': start + len(row['anchor'])})
    roles.save(pd.DataFrame(anchors), out / 'evidence.csv')

    matrix = roles.read(OLD_MATRIX)
    for sid, k, n in ((entry.SID, 4, 9), (entry.TRAIN_SID, 6, 7)):
        entry.replace_count(matrix, matrix.sid.eq(sid) & matrix.phase.eq('pre'), k, n)
    with TemporaryDirectory(dir=out.parent) as tmp:
        fitted = Path(tmp) / 'baseline'
        entry.predictions(matrix, fitted)
        params = pd.read_csv(fitted / 'parameters.csv').query('C == 1 and name in ["profile", "actions"]')
    folds = roles.read(FOLDS).set_index('group').fold.to_dict()
    archived = roles.read(ARCHIVE).query('scope == "entity_only"')
    rows = []
    for sid in (STRATEGY, OMITTED, ANONYMOUS):
        source = matrix.loc[matrix.sid.eq(sid)].set_index('phase', drop=False)
        assert source.index.is_unique
        for ctrl in ('usual', 'no_size'):
            fold = folds.get(source.group.iloc[0], 'transfer')
            fit = params.loc[params.fold.eq(fold) & params.ctrl.eq(ctrl)]
            for _, row in source.iterrows():
                result = scored(fit, row, row.phase, 'archive', row.k, row.n, 'reported')
                old = archived.loc[archived.sid.eq(sid) & archived.phase.eq(row.phase) & archived.ctrl.eq(ctrl)]
                assert old.fold.item() == fold
                np.testing.assert_allclose(result['gain'], float(old.gain_ref.item()), atol=5e-9, rtol=0)
                rows.append(result)
            for key, phase, scope, k, n in scenarios():
                if key == sid:
                    donor = source.loc[phase] if phase in source.index else source.iloc[0]
                    papers = ('reported', 'summer_paper_status_unknown') if sid == OMITTED else ('reported',)
                    for paper in papers:
                        rows.append(scored(fit, donor, phase, scope, k, n, paper))
    detail = pd.DataFrame(rows)
    roles.save(detail, out / 'phase_scores.csv')
    summaries = []
    for (sid, ctrl), part in detail.groupby(['sid', 'ctrl']):
        old = part.loc[part.scope.eq('archive')]
        for (scope, paper), changed in part.loc[~part.scope.eq('archive')].groupby(['scope', 'paper']):
            assert changed.phase.nunique() == 1
            kept = old.loc[~old.phase.isin(changed.phase), 'gain']
            mean = (changed.gain + kept.sum()) / (len(kept) + 1)
            summaries.append(dict(sid=sid, ctrl=ctrl, scope=scope, paper=paper, phase=changed.phase.iloc[0],
                                  prior_phases=len(old), new_phases=len(kept) + 1,
                                  old_person_gain=old.gain.mean(), new_gain_lo=mean.min(), new_gain_hi=mean.max()))
        if sid == STRATEGY:
            pre = part.loc[part.scope.eq('named_submitted'), 'gain'].item()
            summer = part.loc[part.scope.eq('approximate_institution_grid'), 'gain']
            both = (summer + pre) / 2
            summaries.append(dict(sid=sid, ctrl=ctrl, scope='both_reconstructed_phases', paper='reported',
                                  phase='both', prior_phases=1, new_phases=2, old_person_gain=old.gain.item(),
                                  new_gain_lo=both.min(), new_gain_hi=both.max()))
    roles.save(pd.DataFrame(summaries), out / 'person_scores.csv')
    (out / 'inputs.json').write_text(json.dumps(roles.inputs, indent=2, sort_keys=True) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
