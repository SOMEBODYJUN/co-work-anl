"""Retrospective entry comparison, with common group-held-out folds.

Forecasts are diagnostics on reported activity entries. Project details are
as reported, with no guarantee that they were observable at application time.
"""
import argparse
from collections import defaultdict
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[2]
WIDE = ROOT / 'data/current/application_analysis_wide.csv'

MODES = {
    'school_stage': (['school','stage'], []),
    'fine': (['school','stage','department','program','direction'], []),
    'partially_pooled': (['school','stage','department','program','direction','school_direction','direction_stage'], []),
    'report_metadata': (['stage','has_department','has_program','has_direction','has_multiple_sources'], ['log_report_length']),
    'pooled_plus_reporting': (['school','stage','department','program','direction','school_direction','direction_stage',
                               'has_department','has_program','has_direction','has_multiple_sources'], ['log_report_length']),
}


def study_sources():
    spec = importlib.util.spec_from_file_location('report_structure', BASE/'reporting/report_structure.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.load_inputs()[1]


def features(data):
    result = data.copy()
    for col in ('school','stage','department','program','direction'):
        result[col] = result[col].fillna('unknown').replace('', 'unknown')
    for col in ('department','program','direction'):
        result[f'has_{col}'] = result[col].ne('unknown').astype(str)
    # Keep shared school/stage and direction effects as well as differently
    # shrunk interactions. Missing project detail does not create a new school.
    result['school_direction'] = result.school + '|' + result.direction
    result['direction_stage'] = result.direction + '|' + result.stage
    return result


def load_inputs():
    corpus = study_sources().set_index('doc_id')
    data = pd.read_csv(WIDE, low_memory=False).query('include == 1').copy().reset_index(drop=True)
    data['y'] = data.activity_entry_value.astype(int)
    data['stage'] = data.phase.fillna('').map(lambda phase: 'summer' if phase.startswith('summer') else 'pre'
                                             if phase.startswith('pre') else 'other')
    data['docs'] = data.source_docs.map(json.loads)
    data['has_multiple_sources'] = data.docs.map(lambda docs: str(len(docs)>1))
    data['log_report_length'] = data.docs.map(lambda docs: np.log1p(max((corpus.loc[doc, 'corpus_chars'] for doc in docs if doc in corpus.index), default=0)))
    data['families'] = data.docs.map(lambda docs: {corpus.loc[doc,'family'] for doc in docs if doc in corpus.index})
    family_to_people = defaultdict(set)
    group = {pid: pid for pid in data.person_id}

    def representative(pid):
        while group[pid] != pid:
            group[pid] = group[group[pid]]
            pid = group[pid]
        return pid

    for row in data.itertuples(index=False):
        for family in row.families:
            for prev in family_to_people[family]:
                first, second = sorted((representative(row.person_id), representative(prev)))
                group[second] = first
            family_to_people[family].add(row.person_id)
    data['validation_group'] = data.person_id.map(representative)
    data['family_ids'] = data.families.map(lambda x: json.dumps(sorted(x), ensure_ascii=False))
    return features(data.drop(columns=['docs','families'])), corpus


def model(name):
    from sklearn.pipeline import make_pipeline
    cats, nums = MODES[name]
    main = [field for field in cats if field not in {'school_direction','direction_stage'}]
    interactive = [field for field in cats if field not in main]
    encoder = ColumnTransformer([
        ('main', OneHotEncoder(handle_unknown='ignore'), main),
        ('interaction', OneHotEncoder(handle_unknown='ignore'), interactive),
        ('numeric', StandardScaler(), nums),
    ], transformer_weights={'interaction': 0.5})
    return make_pipeline(encoder, LogisticRegression(C=0.5, max_iter=1000))


def metric(data):
    if data.empty:
        return None
    per_row = -(data.y * np.log(data.p) + (1-data.y) * np.log1p(-data.p))
    per_person = per_row.groupby(data.person_id).mean()
    pairs = []
    for (pid, phase), part in data.groupby(['person_id','stage']):
        if phase not in ('pre','summer'):
            continue
        yes = part.loc[part.y.eq(1), 'p'].to_numpy()
        no = part.loc[part.y.eq(0), 'p'].to_numpy()
        diff = yes[:,None] - no
        if diff.size:
            # Equal scores from identical model features earn half credit.
            correct = np.where(np.abs(diff)<1e-12, 0.5, diff>0).sum()
            pairs.append((pid, phase, diff.size, float(correct)))
    pair_table = pd.DataFrame(pairs, columns=['person_id','stage','pairs','correct'])
    person_pair_rate = (pair_table.groupby('person_id').correct.sum() / pair_table.groupby('person_id').pairs.sum()).mean()
    n = int(pair_table.pairs.sum())
    both = data.y.nunique() == 2
    return {'rows': len(data), 'positives': int(data.y.sum()), 'person_groups': data.person_id.nunique(),
            'validation_groups': data.validation_group.nunique(), 'person_equal_log_loss': float(per_person.mean()),
            'average_precision': float(average_precision_score(data.y,data.p)) if both else None,
            'auc': float(roc_auc_score(data.y,data.p)) if both else None,
            'within_person_stage': float(pair_table.correct.sum()/n) if n else None,
            'within_person_equal': float(person_pair_rate) if n else None, 'pairs': n,
            'ranking_person_groups': pair_table.person_id.nunique()}


def predictions(data):
    cols = ['application_id','person_id','validation_group','stage','evidence_level','frozen_302_member','y']
    pieces = []
    with threadpool_limits(limits=1):
        for fold, (train, test) in enumerate(GroupKFold(5).split(data, groups=data.validation_group)):
            a, b = data.iloc[train], data.iloc[test]
            assert not set(a.validation_group) & set(b.validation_group)
            pieces.append(b[cols].assign(model='intercept', p=(a.y.sum()+0.5)/(len(a)+1), fold=fold))
            for name in MODES:
                fitted = model(name).fit(a, a.y)
                p = fitted.predict_proba(b)[:,1].clip(1e-8,1-1e-8)
                pieces.append(b[cols].assign(model=name, p=p, fold=fold))
    return pd.concat(pieces, ignore_index=True)


def outcome_contribution(pred, baseline='school_stage', specific='partially_pooled'):
    common = pred[pred.model.isin([baseline,specific])]
    rowloss = -(common.y * np.log(common.p) + (1-common.y) * np.log1p(-common.p))
    per_person = common.assign(loss=rowloss).groupby(['person_id','model']).loss.mean().unstack()
    return per_person.assign(improvement=per_person[baseline]-per_person[specific]).sort_values('improvement', ascending=False)


def run(output):
    output.mkdir(parents=True, exist_ok=True)
    data, _ = load_inputs()
    pred = predictions(data)
    slices = {'all': pred, '20261211_current_direct_or_inferred': pred[pred.evidence_level.isin(['observed','inferred'])],
              'nonfrozen': pred[pred.frozen_302_member.eq(0)], 'frozen_membership': pred[pred.frozen_302_member.eq(1)],
              'summer': pred[pred.stage.eq('summer')], 'pre': pred[pred.stage.eq('pre')]}
    score = {label: {name: metric(chunk) for name,chunk in part.groupby('model')} for label,part in slices.items()}
    outcols = ['application_id','person_id','validation_group','source_docs','family_ids','frozen_302_member','evidence_level','stage','school',
               'department','program','direction','has_department','has_program','has_direction','has_multiple_sources','log_report_length','y']
    data[outcols].to_csv(output/'matrix.csv', index=False)
    pred.to_csv(output/'predictions.csv', index=False)
    outcome_contribution(pred).to_csv(output/'person_deltas.csv')
    (output/'score.json').write_text(json.dumps(score, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps(score['all'], indent=2, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
