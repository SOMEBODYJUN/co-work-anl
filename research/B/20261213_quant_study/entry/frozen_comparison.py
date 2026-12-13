"""Replay new retrospective project features on the inherited B9 frozen folds."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

from entry_model import ROOT, WIDE, features, metric, model, study_sources

LEGACY = ROOT / 'research/B/v0.9_recovered'
PROJECT_MODELS = ['school_stage', 'fine', 'partially_pooled']
EXISTING_MODELS = ['B8_context', 'hier_interval', 'hier_full_library']
IDENTITY = ['seed', 'fold', 'application_id', 'person_id', 'validation_group', 'stage', 'y']


def load():
    current = pd.read_csv(WIDE, low_memory=False)
    eligibility = current.set_index('application_id').include
    core_file = LEGACY / 'data/math_core_frozen.csv'
    cols = ['event_id', 'person_id', 'doc_id', 'cvgroup', 'school', 'department', 'program', 'direction',
            'I', 'phase']
    core = pd.read_csv(core_file, usecols=cols).dropna(subset='I')
    core = core.rename(columns={'event_id': 'application_id', 'I': 'y', 'cvgroup': 'validation_group',
                               'phase': 'stage'})
    core['stage'] = core.stage.where(core.stage.isin(['summer', 'pre']), 'other')
    core['current_admission_include'] = core.application_id.map(eligibility)
    core['source_family'] = core.doc_id.map(study_sources().set_index('doc_id').family)
    fold_file = LEGACY / 'data/inherited_core_folds.csv'
    folds = pd.read_csv(fold_file).rename(columns={'event_id': 'application_id'})
    old_file = LEGACY / 'analysis/hierarchical_oof_predictions.csv'
    old = pd.read_csv(old_file).query('model in @EXISTING_MODELS')
    old = old.rename(columns={'event_id': 'application_id', 'cvgroup': 'validation_group'})
    sources = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
               for p in (WIDE, core_file, fold_file, old_file)}
    assert len(core) == 302 and core.current_admission_include.notna().all()
    return features(core), folds, old, sources


def replay(core, folds, old):
    results = []
    overlap_rows = []
    shared_ids = set()
    with threadpool_limits(limits=1):
        for (seed, fold), current in folds.groupby(['seed', 'fold']):
            part = core[core.application_id.isin(current.application_id)].assign(seed=seed, fold=fold)
            train = core[~core.validation_group.isin(part.validation_group)]
            # Leave all older source grouping intact and document any collisions
            # from the newer source-family linkage.
            overlap = set(part.source_family.dropna()) & set(train.source_family.dropna())
            shared_ids.update((seed, app) for app in part.loc[
                part.source_family.isin(overlap), 'application_id'
            ])
            overlap_rows.append({'seed': int(seed), 'fold': int(fold), 'shared_source_families': len(overlap),
                                 'test_rows_with_shared_family': int(part.source_family.isin(overlap).sum())})
            expected = current.set_index('application_id').loc[part.application_id, 'y'].to_numpy()
            assert np.array_equal(part.y, expected)
            for name in PROJECT_MODELS:
                result = model(name).fit(train, train.y).predict_proba(part)[:, 1].clip(1e-8, 1-1e-8)
                results.append(part[IDENTITY].assign(model=name, p=result))
    old = old.merge(core[['application_id', 'stage']], on='application_id', validate='m:1')
    result = pd.concat([old[IDENTITY + ['model', 'p']], *results], ignore_index=True)
    assert not result.duplicated(['seed', 'application_id', 'model']).any()
    result['shared_family_in_frozen_core_train'] = [
        (seed, app) in shared_ids for seed, app in zip(result.seed, result.application_id, strict=True)
    ]
    return result, overlap_rows


def top_pick(data):
    # Ties are randomized uniformly: expected success among the top-scored
    # observed projects, restricted to portfolios with both labels.
    values = []
    for (_, stage), group in data.groupby(['person_id', 'stage']):
        if stage not in ('summer', 'pre') or group.y.nunique() < 2:
            continue
        maximum = group.p.max()
        values.append(group.loc[group.p.ge(maximum - 1e-12), 'y'].mean())
    return {'comparable_person_stages': len(values), 'top_pick_success': float(np.mean(values))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data, folds, old, sources = load()
    predictions, overlap = replay(data, folds, old)
    def score(rows):
        evaluation = {}
        for (seed, model_name), part in rows.groupby(['seed', 'model']):
            evaluation.setdefault(str(seed), {})[model_name] = metric(part) | top_pick(part)
        return evaluation

    evaluation = score(predictions)
    args.output.mkdir(parents=True, exist_ok=True)
    predictions.to_csv(args.output / 'predictions.csv', index=False)
    payload = {'input_sha256': sources, 'rows': len(data),
               'rows_included_in_current_admission_entry': int(data.current_admission_include.sum()),
               'groups': data.validation_group.nunique(), 'source_overlap_audit': overlap,
               'observed_score_same_frozen_rows': evaluation,
               'excluding_known_shared_family_from_scoring': score(
                   predictions[~predictions.shared_family_in_frozen_core_train]
               )}
    (args.output / 'results.json').write_text(json.dumps(payload, indent=2, ensure_ascii=False)+'\n')
    for seed, entries in evaluation.items():
        print(seed, {name: [round(result[key], 5) for key in
              ('person_equal_log_loss', 'within_person_equal', 'top_pick_success')]
              for name, result in entries.items()})


if __name__ == '__main__':
    main()
