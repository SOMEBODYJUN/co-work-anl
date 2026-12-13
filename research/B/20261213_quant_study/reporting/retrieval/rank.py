"""Lock a retrieval benchmark before re-reading candidate sources."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from sklearn.decomposition import FactorAnalysis
from sklearn.model_selection import GroupKFold
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from report_structure import DB, OLD, fit_baseline, load_inputs, project

TARGETS = ('occupational_skill_requirement', 'industry_interface')
MODELS = ('metadata', 'fa1', 'fa2', 'fa3')
K = 12


def rank():
    _, _, matrix, features = load_inputs()
    values = matrix[features].to_numpy(float)
    groups = matrix.family.to_numpy()
    hidden = np.array([features.index(target) for target in TARGETS])
    visible = np.setdiff1d(np.arange(values.shape[1]), hidden)
    ranked = []
    with threadpool_limits(limits=1):
        outer = GroupKFold(5).split(values, groups=groups)
        for fold, (train, test) in enumerate(outer):
            assert set(groups[train]).isdisjoint(groups[test])
            baseline = fit_baseline(matrix, values, train, test)
            residuals = np.empty_like(values[train])
            for inner, val in GroupKFold(4).split(values[train], groups=groups[train]):
                residuals[val] = values[train[val]] - fit_baseline(
                    matrix, values, train[inner], train[val])
            factors = [
                FactorAnalysis(n_components=d, svd_method='lapack', max_iter=1500, tol=0.001).fit(residuals)
                for d in range(1, 4)
            ]
            assert all(model.n_iter_ < model.max_iter for model in factors)
            for i, index in enumerate(test):
                row = matrix.iloc[index]
                forecast = {'metadata': baseline[i, hidden]}
                exposures = []
                # Never give the two target labels to the test-document transformation.
                observed = np.full(len(features), np.nan)
                observed[visible] = values[index, visible] - baseline[i, visible]
                for d, factor in enumerate(factors, start=1):
                    posterior, delta = project(factor, observed, visible)
                    p = baseline[i, hidden]
                    forecast[f'fa{d}'] = expit(logit(p) + delta[hidden] / np.maximum(p*(1-p), 0.12))
                    exposures.extend((f'fa{d}_axis{axis+1}', z) for axis, z in enumerate(posterior))
                ranked.append(dict(doc_id=row.doc_id, family=row.family, fold=fold, genre=row.genre,
                                   chars=row.corpus_chars, **dict(exposures),
                                   **{model: p.mean() for model,p in forecast.items()}))
    return pd.DataFrame(ranked).sort_values('doc_id')


def lock(out, frame):
    out.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out/'scores.csv', index=False, float_format='%.12g')
    top = []
    for model in MODELS:
        leader = frame.sort_values([model, 'doc_id'], ascending=[False, True]).drop_duplicates('family').head(K)
        top.extend(dict(model=model, order=i, doc_id=row.doc_id, family=row.family)
                   for i,row in enumerate(leader.itertuples(index=False), start=1))
    pd.DataFrame(top).to_csv(out/'ranks.csv', index=False)
    pd.DataFrame({'doc_id': sorted({r['doc_id'] for r in top})}).to_csv(out/'blind_ids.csv', index=False)
    paths = [Path(__file__), HERE.parent/'report_structure.py', DB, OLD]
    hashes = {str(path.relative_to(HERE.parents[4])): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in paths}
    (out/'inputs.json').write_text(json.dumps(
        dict(targets=TARGETS, k=K, sha256=hashes), indent=2)+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    lock(parser.parse_args().output, rank())


if __name__ == '__main__':
    main()
