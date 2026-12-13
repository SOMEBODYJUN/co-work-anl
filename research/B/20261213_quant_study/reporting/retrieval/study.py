"""Validate the blind read, run the original evaluator, and stress-test retrieval.

Usage: OPENBLAS_NUM_THREADS=1 python -B study.py NEW_DIRECTORY
The ranking, frozen judgments and old labels are inputs and are never overwritten.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import FactorAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits

from evaluate import HERE, LOCKED, read
from rank import K, MODELS, TARGETS
from report_structure import DB, fit_baseline, load_inputs, project, update_probability

ROOT = HERE.parents[4]
TASK = 'actual_work_task'
CAREER = 'career_event'
SCOPE = ('main', 'without_education', 'exclude_borderline_yes', 'episode')


def verify_inputs():
    """Match *whole bodies*, not just anchors. SQLite sha is not the text-only hash."""
    checks = json.loads((LOCKED / 'inputs.json').read_text())
    assert tuple(checks['targets']) == TARGETS and checks['k'] == K == 12
    for name, sha in checks['sha256'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == sha
    for line in (HERE / 'BLIND.sha256').read_text().splitlines():
        sha, name = line.split('  ', 1)
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == sha
    reviews = read(HERE / 'blind_judgments.csv')
    ids = [r['doc_id'] for r in reviews]
    assert ids == [r['doc_id'] for r in read(LOCKED / 'blind_ids.csv')]
    assert len(set(ids)) == len(ids) == 21
    with (ROOT / 'data/sources/articles.jsonl').open(encoding='utf8') as source:
        hits = [doc for doc in map(json.loads, source) if doc['source_id'] in ids]
    docs = {doc['source_id']: doc for doc in hits}
    assert len(hits) == len(docs) == len(ids)
    psv = io.StringIO()
    writer = csv.writer(psv, delimiter='|', lineterminator='\n')
    writer.writerow(['doc_id', 'label', 'source', 'anchors', 'reason'])
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as db:
        for row in reviews:
            key = row['doc_id']
            text, sha = db.execute(
                "SELECT text,sha FROM source_documents WHERE kind='article' AND source_id=?",
                (key,)).fetchone()
            assert docs[key]['text'] == text and docs[key]['sha'] == sha
            assert len(text) == int(row['chars'])
            assert hashlib.sha256(text.encode()).hexdigest() == row['text_sha256']
            quotes = [row['quote1'], row['quote2']]
            for seq, quote in enumerate(quotes, 1):
                assert text.count(quote) == 1 and text.index(quote) == int(row[f'start{seq}'])
                assert '~' not in quote
            writer.writerow([key, row['label'], row['source'], '~'.join(quotes), row['reason']])
    assert psv.getvalue().encode() == (HERE / 'review.psv').read_bytes()
    return {r['doc_id']: r for r in reviews}


def diagnostic_scores():
    """Rebuild FA1. Also fit direct logit and mask near-proxy labels at query time."""
    _, _, matrix, features = load_inputs()
    y = matrix[features].to_numpy(float)
    ids = matrix.doc_id
    groups = matrix.family.to_numpy()
    hidden = [features.index(s) for s in TARGETS]
    available = [s for s in features if s not in TARGETS]
    tests = {'fa1': (), 'mask_task': (TASK,), 'mask_task_career': (TASK, CAREER)}
    masks = {k: np.array([features.index(s) for s in available if s not in exclude])
             for k, exclude in tests.items()}
    output = pd.DataFrame(index=ids, columns=['fold', 'metadata', 'logit', *masks], dtype=float)
    with threadpool_limits(limits=1):
        for fold, (train, test) in enumerate(GroupKFold(5).split(y, groups=groups)):
            assert set(groups[train]).isdisjoint(groups[test])
            idx = ids.iloc[test]
            output.loc[idx, 'fold'] = fold
            base = fit_baseline(matrix, y, train, test)
            output.loc[idx, 'metadata'] = base[:, hidden].mean(axis=1)
            residuals = np.empty_like(y[train])
            for tr, val in GroupKFold(4).split(y[train], groups=groups[train]):
                residuals[val] = y[train[val]] - fit_baseline(matrix, y, train[tr], train[val])
            factor = FactorAnalysis(n_components=1, svd_method='lapack',
                                    max_iter=1500, tol=0.001).fit(residuals)
            assert factor.n_iter_ < factor.max_iter
            for name, visible in masks.items():
                for i, j in enumerate(test):
                    query = np.full(len(features), np.nan)
                    query[visible] = y[j, visible] - base[i, visible]
                    _, delta = project(factor, query, visible)
                    output.loc[ids.iloc[j], name] = update_probability(
                        base[i, hidden], delta[hidden]).mean()
            # Fit directly on exactly the metadata and 17 legacy bits available to FA.
            transform = ColumnTransformer([
                ('category', OneHotEncoder(handle_unknown='ignore', sparse_output=False),
                 ['genre', 'platform']),
                ('scale', StandardScaler(), ['log_length', 'log_comments']),
                ('indicators', 'passthrough', available),
            ])
            x_train = transform.fit_transform(matrix.iloc[train])
            x_test = transform.transform(matrix.iloc[test])
            estimates = []
            for j in hidden:
                fit = LogisticRegression(C=1, max_iter=500).fit(x_train, y[train, j])
                assert fit.n_iter_.max() < fit.max_iter
                estimates.append(fit.predict_proba(x_test)[:, 1])
            output.loc[idx, 'logit'] = np.mean(estimates, axis=0)
    scores = pd.read_csv(LOCKED / 'scores.csv').set_index('doc_id')
    assert scores.index.is_unique and len(scores) == len(ids) == 334
    assert not output.isna().any().any() and scores.family.nunique() == 292
    for field in ('fold', 'metadata', 'fa1'):
        np.testing.assert_allclose(output.loc[scores.index, field], scores[field], atol=1e-11, rtol=0)
    legacy = matrix.set_index('doc_id').loc[scores.index]
    assert legacy.family.equals(scores.family) and (legacy.corpus_chars == scores.chars).all()
    return scores[['family', 'fold', 'chars', *MODELS]].join(
        output[['logit', 'mask_task', 'mask_task_career']]).join(legacy[[TASK, CAREER]])


def rank_lists(scores):
    rankings = {}
    locked = read(LOCKED / 'ranks.csv')
    assert len(locked) == K * len(MODELS)
    for model in (*MODELS, 'task_first', 'logit', 'mask_task', 'mask_task_career'):
        cols = [TASK, 'metadata'] if model == 'task_first' else [model]
        ordered = scores.sort_values(cols + ['doc_id'], ascending=[False] * len(cols) + [True])
        ids = ordered.drop_duplicates('family').head(K).index.tolist()
        assert len(ids) == len(set(scores.loc[ids, 'family'])) == K
        rankings[model] = ids
        if model in MODELS:
            rows = [r for r in locked if r['model'] == model]
            assert [(int(r['order']), r['doc_id'], r['family']) for r in rows] == [
                (i, x, scores.at[x, 'family']) for i, x in enumerate(ids, 1)]
    return rankings


def interval(x, reviews, scope):
    if x not in reviews:
        return 0, 1
    r = reviews[x]
    if scope == 'episode':
        return (int(r['episode']),) * 2
    if r['label'] == 'unknown':
        return 0, 1
    hit = r['label'] == 'yes'
    if scope == 'without_education':
        hit &= r['education_service'] == '0'
    if scope == 'exclude_borderline_yes':
        hit &= r['borderline'] == '0'
    return (int(hit),) * 2


def contrast(a, b, reviews, scope='main'):
    """Difference bounds, accounting for common missing outcomes exactly once."""
    add, lost = set(a) - set(b), set(b) - set(a)
    return tuple(sum(interval(x, reviews, scope)[i] for x in add)
                 - sum(interval(x, reviews, scope)[1-i] for x in lost) for i in (0, 1))


def compare(scores, rankings, reviews, out):
    prefixes, rows, deleted = [], [], []
    metrics = json.loads((out / 'metrics.json').read_text())
    assert set(reviews) == set().union(*(rankings[m] for m in MODELS))
    for model, ids in rankings.items():
        for k, x in enumerate(ids, 1):
            selected = ids[:k]
            base = rankings['metadata'][:k]
            rows.append(dict(model=model, order=k, doc_id=x, family=scores.at[x, 'family'],
                             fold=scores.at[x, 'fold'], chars=scores.at[x, 'chars'],
                             label=reviews.get(x, {}).get('label', 'unread')))
            for scope in SCOPE:
                lo, hi = contrast(selected, [], reviews, scope)
                low, high = contrast(selected, base, reviews, scope)
                vs_low, vs_high = contrast(rankings['fa1'][:k], selected, reviews, scope)
                if model in MODELS and k == K and scope == 'main':
                    m = metrics[model]
                    assert (lo, hi, low, high) == (m['yes'], m['yes'] + m['unknown'],
                                                    m['net_yes_low'], m['net_yes_high'])
                prefixes.append(dict(model=model, k=k, endpoint=scope, hits_low=lo, hits_high=hi,
                                     net_vs_metadata_low=low, net_vs_metadata_high=high,
                                     fa1_minus_model_low=vs_low, fa1_minus_model_high=vs_high,
                                     shared_docs=len(set(selected) & set(base)),
                                     shared_families=len(set(scores.loc[selected, 'family']) &
                                                         set(scores.loc[base, 'family'])),
                                     total_chars=scores.loc[selected, 'chars'].sum()))
    a, b = rankings['fa1'], rankings['metadata']
    for family in sorted(set(scores.loc[a + b, 'family'])):
        def drop(ids):
            return [x for x in ids if scores.at[x, 'family'] != family]
        left, right = drop(a), drop(b)
        low, high = contrast(left, right, reviews)
        deleted.append(dict(omit_family=family, remaining_fa1=len(left),
                            remaining_metadata=len(right), net_low=low, net_high=high))
    unseen = sorted({row['doc_id'] for row in rows if row['label'] == 'unread'})
    (out / 'extra_ids.csv').write_text('doc_id\n' + '\n'.join(unseen) + '\n', encoding='utf8')
    for name, records in [('prefix', prefixes), ('details', rows), ('omit_family', deleted)]:
        pd.DataFrame(records).to_csv(out / f'{name}.csv', index=False)


def main(out):
    reviews = verify_inputs()
    scores = diagnostic_scores()
    rankings = rank_lists(scores)
    out.mkdir(parents=True, exist_ok=False)
    subprocess.run([sys.executable, '-B', str(HERE / 'evaluate.py'), str(out)], check=True)
    scores.to_csv(out / 'diagnostic_scores.csv', float_format='%.12g')
    compare(scores, rankings, reviews, out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
