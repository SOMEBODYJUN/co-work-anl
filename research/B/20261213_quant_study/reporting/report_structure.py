"""Evaluate document-level reporting structure under source-family holdout.

Reconstruct randomly withheld reporting indicators, not applicant qualities.
All preprocessing is fit within the training set. The factor training inputs
are cross-fitted residuals from that set, so the baseline does not see its own
training responses before residuals are formed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import FactorAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[4]
OLD = ROOT / 'research/B/v0.9_recovered/data/document_report_indicator_matrix.csv'
DB = ROOT / 'data/current/current_fusion.sqlite'
META = ['doc_id', 'group_id', 'narrative_cluster', 'genre', 'platform', 'body_chars']


def digest(path):
    return hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()


def load_inputs():
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as db:
        articles = pd.read_sql_query('''
            SELECT s.source_id AS doc_id, s.meta, s.text,
                (SELECT count(*) FROM source_documents c WHERE c.kind='comment' AND c.thread_id=s.thread_id) AS comments
            FROM source_documents s WHERE s.kind='article' ORDER BY s.source_id
        ''', db)
        joined = pd.read_sql_query('''
            SELECT s.thread_id AS doc_id, count(DISTINCT e.owner_id) AS supported_facts
            FROM evidence e JOIN source_documents s ON s.source_id=e.source_id
            JOIN facts f ON e.owner_id=f.fact_id
            WHERE e.owner_type='fact' AND e.span_valid=1
            GROUP BY s.thread_id
        ''', db)
    data = pd.read_csv(OLD)
    assert data.doc_id.is_unique and articles.doc_id.is_unique
    parent = dict(zip(articles.doc_id, articles.doc_id))

    def find(item):
        while item != parent[item]:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    buckets = {}

    def connect(key, doc_id):
        other = buckets.setdefault(key, doc_id)
        parent[find(doc_id)] = find(other)

    for row in articles.itertuples(index=False):
        metadata = json.loads(row.meta) if isinstance(row.meta, str) else row.meta
        if isinstance(metadata, str):
            metadata = json.loads(metadata)
        metadata = metadata or {}
        if metadata.get('author_key_hash'):
            connect(('author', metadata.get('platform'), metadata['author_key_hash']), row.doc_id)
        normalized = ''.join(row.text.split())
        if normalized:
            connect(('body', hashlib.sha256(normalized.encode()).hexdigest()), row.doc_id)
    for row in data.itertuples(index=False):
        if row.doc_id in parent:
            connect(('legacy', row.group_id), row.doc_id)
    articles['family'] = articles.doc_id.map(find)
    articles['corpus_chars'] = articles.text.str.len()
    articles = articles[['doc_id', 'family', 'corpus_chars', 'comments']].merge(joined, how='left', validate='1:1')
    matrix = data.merge(articles, how='inner', on='doc_id', validate='1:1')
    targets = [col for col in data if col not in META]
    assert set(matrix[targets].to_numpy().ravel()) == {0, 1}
    matrix['log_length'] = np.log1p(matrix.corpus_chars)
    matrix['log_comments'] = np.log1p(matrix.comments)
    return data, articles, matrix, targets


def fit_baseline(data, y, train, test):
    transform = ColumnTransformer([
        ('category', OneHotEncoder(handle_unknown='ignore', sparse_output=False), ['genre', 'platform']),
        ('scale', StandardScaler(), ['log_length', 'log_comments']),
    ])
    x_train = transform.fit_transform(data.iloc[train])
    x_test = transform.transform(data.iloc[test])
    prediction = np.empty((len(test), y.shape[1]))
    for j in range(y.shape[1]):
        observed = y[train, j]
        if np.unique(observed).size == 1:
            prediction[:, j] = (observed.sum() + 0.5) / (len(observed) + 1)
        else:
            model = LogisticRegression(C=1, max_iter=500).fit(x_train, observed)
            prediction[:, j] = model.predict_proba(x_test)[:, 1]
    return prediction


def update_probability(baseline, residual):
    return expit(logit(baseline) + residual / np.maximum(baseline * (1 - baseline), 0.12))


def project(model, observations, visible):
    loadings = model.components_.T
    centered = observations[visible] - model.mean_[visible]
    visible_loadings = loadings[visible]
    noise = np.maximum(model.noise_variance_[visible], 0.01)
    n = loadings.shape[1]
    posterior = np.linalg.solve(np.eye(n) + (visible_loadings.T / noise) @ visible_loadings,
                                (visible_loadings.T / noise) @ centered)
    return posterior, model.mean_ + loadings @ posterior


def evaluate(matrix, targets):
    y = matrix[targets].to_numpy(float)
    groups = matrix.family.to_numpy()
    values, loads, scores, status = [], [], [], []
    with threadpool_limits(limits=1):
        for fold, (train, test) in enumerate(GroupKFold(5).split(y, groups=groups)):
            assert set(groups[train]).isdisjoint(groups[test])
            baseline = fit_baseline(matrix, y, train, test)
            internal = np.empty_like(y[train])
            for inner, val in GroupKFold(4).split(y[train], groups=groups[train]):
                internal[val] = fit_baseline(matrix, y, train[inner], train[val])
            factors = {}
            for rank in (1, 2, 3):
                fit = FactorAnalysis(n_components=rank, svd_method='lapack', max_iter=1500, tol=0.001)
                factors[rank] = fit.fit(y[train] - internal)
                status.append({'fold': fold, 'rank': rank, 'iterations': fit.n_iter_, 'n_train': len(train), 'n_test': len(test),
                               'loglike': fit.loglike_[-1], 'converged': bool(fit.n_iter_<fit.max_iter)})
                for k, loading in enumerate(fit.components_, start=1):
                    for feature, weight in zip(targets, loading):
                        loads.append((fold, rank, k, feature, weight))
            for seed in (19, 91):
                rng = np.random.default_rng(seed)
                mask = np.array([rng.permutation(len(targets)) for _ in range(len(matrix))])[:, :12]
                for i, row in enumerate(test):
                    visible = mask[row]
                    hidden = np.setdiff1d(np.arange(len(targets)), visible)
                    current = y[row] - baseline[i]
                    forecasts = {'metadata': baseline[i],
                                 'visible_mean': update_probability(baseline[i], current[visible].sum() / (len(visible) + 4))}
                    for rank, model in factors.items():
                        posterior, projected = project(model, current, visible)
                        forecasts[f'fa{rank}'] = update_probability(baseline[i], projected)
                        for axis, score in enumerate(posterior, start=1):
                            scores.append((seed, fold, matrix.doc_id.iloc[row], rank, axis, score))
                    for name, probability in forecasts.items():
                        values.extend((seed, fold, matrix.doc_id.iloc[row], groups[row], targets[j], name, int(y[row,j]), probability[j]) for j in hidden)
    columns = ['mask_seed', 'fold', 'doc_id', 'family', 'indicator', 'model', 'reported', 'probability']
    return (pd.DataFrame(values, columns=columns), pd.DataFrame(loads, columns=['fold','rank','axis','indicator','loading']),
            pd.DataFrame(scores, columns=['mask_seed','fold','doc_id','rank','axis','exposure']), status)


def save(out):
    out.mkdir(parents=True, exist_ok=True)
    old, corpus, matrix, targets = load_inputs()
    predictions, loadings, exposures, fit = evaluate(matrix, targets)
    predictions.to_csv(out/'predictions.csv', index=False)
    loadings.to_csv(out/'loadings.csv', index=False)
    exposures.to_csv(out/'exposures.csv', index=False)
    matrix.to_csv(out/'matrix.csv', index=False)
    p = predictions.probability.clip(1e-8, 1-1e-8)
    predictions['log_loss'] = -(predictions.reported * np.log(p) + (1-predictions.reported) * np.log1p(-p))
    predictions['brier'] = (predictions.reported - p)**2
    summary = {'inputs': {str(path.relative_to(ROOT)): digest(path) for path in (OLD, DB)},
               'corpus_article_count': len(corpus), 'legacy': len(old), 'exact_joined': len(matrix),
               'exact_joined_with_current_fact_evidence': int(matrix.supported_facts.notna().sum()),
               'not_in_current_articles': sorted(set(old.doc_id)-set(matrix.doc_id)),
               'groups': matrix.family.nunique(), 'targets': targets, 'fit': fit,
               'loss': predictions.groupby('model')[['log_loss','brier']].mean().round(8).to_dict('index')}
    (out/'summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('fit','not_in_current_articles','targets')},indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    save(parser.parse_args().output)
