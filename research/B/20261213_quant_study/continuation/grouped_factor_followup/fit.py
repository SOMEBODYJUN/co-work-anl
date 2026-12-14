"""Rank new source families from article text alone, before reading judgments."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import sys

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
OLD = STUDY / "reporting" / "retrieval"
sys.path.insert(0, str(OLD))
import rank as legacy
from report_structure import DB, ROOT, load_inputs


K = 8
METHODS = ("factor", "meta", "direct", "task")


def digest(path):
    with path.open("rb") as handle:
        return sha256(handle.read()).hexdigest()


def articles():
    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        return dict(db.execute("SELECT source_id, text FROM source_documents WHERE kind='article'"))


def train_targets():
    expected = json.loads((OLD / "locked/inputs.json").read_text())["sha256"]
    for path, hashed in expected.items():
        assert digest(ROOT / path) == hashed
    _, corpus, labeled, _ = load_inputs()
    oof = legacy.rank()
    saved = pd.read_csv(OLD / "locked/scores.csv")
    pd.testing.assert_frame_equal(saved.reset_index(drop=True), oof.reset_index(drop=True),
                                  rtol=1e-10, atol=1e-11)
    assert oof.groupby("family").fold.nunique().max() == 1
    training = labeled.merge(oof[["doc_id", "family", "fold", "fa1", "metadata"]],
                             on=["doc_id", "family"], validate="1:1")
    assert len(training) == len(labeled) == len(oof)
    training["factor"] = training.fa1
    training["meta"] = training.metadata
    training["direct"] = training[list(legacy.TARGETS)].mean(axis=1)
    training["task"] = training.actual_work_task
    training["weight"] = 1.0 / training.groupby("family").family.transform("size")
    candidates = corpus[~corpus.family.isin(training.family)].copy().reset_index(drop=True)
    assert set(training.family).isdisjoint(candidates.family)
    assert set(training.doc_id).isdisjoint(candidates.doc_id)
    return training, candidates, len(corpus)


def as_csv(frame, path):
    frame.to_csv(path, index=False, float_format="%.12g")


def compute(out):
    out.mkdir(parents=True, exist_ok=False)
    train, test, n_corpus = train_targets()
    body = articles()
    tokenize = TfidfVectorizer(analyzer="char", ngram_range=(2, 3), min_df=3, sublinear_tf=True)
    x = tokenize.fit_transform(train.doc_id.map(body))
    xt = tokenize.transform(test.doc_id.map(body))
    sim = (xt @ x.T).toarray()
    test["closest"] = train.doc_id.to_numpy()[sim.argmax(axis=1)]
    test["cosine"] = sim.max(axis=1)
    near = test.groupby("family").cosine.transform("max").ge(.85)
    empty = xt.getnnz(axis=1) == 0
    test["status"] = np.select([near, empty], ["near_family", "zero_vector"], default="eligible")
    solver = Ridge(alpha=1., fit_intercept=True, solver="lsqr", tol=1e-10, max_iter=1000)
    y = train[list(METHODS)].to_numpy()
    solver.fit(x, y, sample_weight=train.weight.to_numpy())
    assert (solver.n_iter_ < solver.max_iter).all()
    estimate = solver.predict(xt)
    # Dual ridge solution independently checks weighting and the unpenalized intercept.
    gram = (x @ x.T).toarray() + np.diag(1. / train.weight)
    n = len(train)
    system = np.block([[gram, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
    dual = np.linalg.solve(system, np.vstack([y, np.zeros((1, len(METHODS)))]))
    alt = sim @ dual[:-1] + dual[-1]
    error = float(np.max(np.abs(estimate - alt)))
    assert error < 1e-7
    test[list(METHODS)] = estimate
    eligible = test.loc[test.status == "eligible"]
    valid = eligible[["doc_id", "family", "corpus_chars", *METHODS]]
    rows = []
    for key in METHODS:
        top = valid.sort_values([key, "doc_id"], ascending=[False, True]).drop_duplicates("family").head(K)
        assert len(top) == top.family.nunique() == K
        rows.extend(dict(model=key, position=i, doc_id=r.doc_id, family=r.family,
                         chars=r.corpus_chars, score=getattr(r, key))
                    for i, r in enumerate(top.itertuples(), start=1))
    ranked = pd.DataFrame(rows)
    ids = pd.DataFrame({"doc_id": sorted(set(ranked.doc_id))})
    as_csv(test[["doc_id","family","corpus_chars","closest","cosine","status",*METHODS]], out / "frame.csv")
    as_csv(train[["doc_id","family","fold","weight",*METHODS]], out / "targets.csv")
    as_csv(ranked, out / "ranked.csv")
    as_csv(ids, out / "review_ids.csv")
    paths = [OLD/"locked/scores.csv", OLD/"locked/inputs.json", HERE/"DESIGN.md", HERE/"fit.py",
             HERE/"upstream.py", HERE/"requirements.txt"]
    hashes = {str(p.relative_to(ROOT)): digest(p) for p in paths}
    counts = dict(corpus=n_corpus, train=len(train), train_families=train.family.nunique(),
                  train_family_unlabeled=n_corpus-len(train)-len(test),
                  outside_train=len(test), outside_families=test.family.nunique(),
                  status=test.status.value_counts().to_dict(), eligible_families=eligible.family.nunique(),
                  review_union=len(ids), review_families=ranked.family.nunique(),
                  legacy_replayed=len(train), vocabulary=x.shape[1], lsqr_steps=solver.n_iter_.tolist(),
                  max_abs_dual_error=error, inputs=hashes)
    (out / "lock.json").write_text(json.dumps(counts, indent=2, sort_keys=True) + "\n")
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    with threadpool_limits(1):
        compute(parser.parse_args().output)
