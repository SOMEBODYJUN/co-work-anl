"""Independent support and OOF audit. Consumes adapter output, imports no adapter code.

Unlike iterating over stages present in the held-out fold, fit BOTH training
stages even when a validation group contains only one. No test outcomes enter
feature formation, normalization, training or the support rule.
"""
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.sparse import hstack, csr_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits

KEYS = {"school": [], "direction": ["direction"], "dept": ["department"],
        "program": ["program"], "joint": ["department", "program"]}
MODELS = ["school_stage", "pooled", "plus_school", "plus_blend", "plus_separate"]


def load(path, wide, scope):
    raw = pd.read_csv(path / f"{scope}_heldout.csv", float_precision="round_trip")
    d = raw[raw.eligible_school].reset_index(drop=True)
    assert d.application_id.is_unique and d.y.isin([0, 1]).all()
    w = wide.loc[d.application_id].reset_index(drop=True)
    assert (w.include_activity_entry == 1).all()
    if scope == "admission":
        assert (w.include == 1).all()
    for name in ["person_id", "school", "phase", "source_docs", "department", "program", "direction"]:
        assert d[name].equals(w[name].replace("", "unknown"))
    assert (w.activity_entry_value.astype(int) == d.y).all()
    d["current"] = w.include_current_supported_inference.astype(int)
    g = d.validation_group
    assert d.groupby(g).fold.nunique().max() == 1
    for name in ["person_id", "source_docs", "family_ids"]:
        x = d[name] if name == "person_id" else d[name].map(json.loads).explode()
        assert g.loc[x.index].groupby(x).nunique().max() == 1
    return d


def codes(d):
    # Integer key codes are arbitrary. No test frequencies enter the training side.
    result = {}
    for name, fields in KEYS.items():
        cols = d[["school", "stage"] + fields]
        z = pd.factorize(pd.MultiIndex.from_frame(cols))[0]
        z[cols.eq("unknown").any(axis=1)] = -1
        result[name] = z
    return result


def counts(key, g, train):
    """Unique training groups per key, minus own group for training rows."""
    c = np.unique(np.stack([key[train], g[train]]), axis=1)
    f = np.bincount(c[0, c[0] >= 0], minlength=key.max()+1)
    return np.where(key < 0, np.nan, f[np.maximum(key, 0)] - train.astype(int))


def features(cnt, train, stages):
    """By-stage empirical mid-CDF, train z-score, blend, partial-out, z-score."""
    result = np.full((len(train), 4), np.nan)
    for stage in ("pre", "summer"):
        rows = stages == stage
        tr = train[rows]

        def z(x):
            return (x - np.nanmean(x[tr])) / np.nanstd(x[tr])

        def score(field):
            x = cnt[field][rows]
            hist = np.bincount(x[tr & np.isfinite(x)].astype(int),
                               minlength=int(np.nanmax(x))+1)
            prob = (np.cumsum(hist) - hist/2) / hist.sum()
            mid = np.where(np.isnan(x), np.nan, prob[np.nan_to_num(x).astype(int)])
            return np.clip(z(mid), -3, 3)

        school, direction = score("school"), score("direction")
        joint = tr & np.isfinite(direction)
        cov = np.cov(school[joint], direction[joint], ddof=0)
        slope = cov[0, 1] / cov[0, 0]
        partial = z(direction - slope * school)
        blend = np.clip(z(np.where(np.isnan(direction), school, (school + direction)/2)), -3, 3)
        result[rows] = np.column_stack([school, direction, blend, partial])
    return result


def predict(d, partition):
    g = pd.factorize(d.validation_group)[0]
    code = codes(d)
    cats = d[["school", "stage", "department", "program", "direction"]].copy()
    cats["sd"] = d.school + "|" + d.direction
    cats["ds"] = d.direction + "|" + d.stage
    res = pd.DataFrame(index=d.index, columns=[*MODELS, *KEYS], dtype=float)
    for cut in partition.unique():
        test = partition.to_numpy() == cut
        train = ~test
        assert not set(g[test]) & set(g[train])
        cnt = {name: counts(key, g, train) for name, key in code.items()}
        for name in KEYS:
            res.loc[test, name] = cnt[name][test]
        val = features(cnt, train, d.stage.to_numpy())
        if partition.name == "fold":
            expected = d.loc[test, ["school_rank", "direction_rank", "blend", "residual"]]
            np.testing.assert_allclose(val[test], expected, atol=1e-10, rtol=0, equal_nan=True)
        ohe = OneHotEncoder(handle_unknown="ignore").fit(cats[train])
        encoded = ohe.transform(cats)
        thin, main = [sum(len(q) for q in ohe.categories_[:k]) for k in (2, 5)]
        pooled = hstack([encoded[:, :main], encoded[:, main:]*0.5], format="csr")
        blocks = [encoded[:, :thin], pooled]
        for ids in ([0], [2], [0, 3]):
            blocks.append(hstack([pooled, csr_matrix(np.nan_to_num(val[:, ids]))], format="csr"))
        for model, x in zip(MODELS, blocks):
            lr = LogisticRegression(C=0.5, max_iter=1000).fit(x[train], d.y[train])
            assert lr.n_iter_[0] < 1000
            res.loc[test, model] = lr.predict_proba(x[test])[:, 1]
    assert res[MODELS].notna().all().all()
    return res


def fit_both(d):
    a = predict(d, d.fold)
    for name in KEYS:
        np.testing.assert_equal(a[name].to_numpy(), d[f"n_{name}_stage"].to_numpy())
    delta = (a[MODELS] - d[MODELS]).abs().max()
    assert delta.max() < 1e-9, delta
    b = predict(d, d.validation_group)
    for k in KEYS:
        assert a[k].isna().equals(b[k].isna())
        assert not (a[k] > b[k]).any()
    return a, b, delta.to_dict()


def summarize(d, a, b, scope):
    # Pair availability is determined without outcomes. Ranking can only be
    # scored after conditioning on one entry and one non-entry.
    i, j = np.array([ij for _, sample in d.groupby(["person_id", "stage"])
                     for ij in combinations(sample.index, 2)]).T
    outcome = d.y.to_numpy()[i] - d.y.to_numpy()[j]
    meta = d.loc[i, ["person_id", "stage", "validation_group"]].reset_index(drop=True)
    pairs, matches, rows, models = [], [], [], []
    rank = {}
    for name, z in (("five", a), ("logo", b)):
        p = z[MODELS].to_numpy()
        delta = (p[i] - p[j])*outcome[:, None]
        credit = np.where(abs(delta) < 1e-12, .5, delta > 0)
        rank[name] = meta.join(pd.DataFrame(credit, columns=MODELS))
        loss = np.where(d.y.to_numpy()[:, None], -np.log(p), -np.log1p(-p))
        for model, score in pd.DataFrame(loss, columns=MODELS).items():
            ll = score.groupby(d.person_id).mean()
            models.append(dict(scope=scope, split=name, model=model, rows=len(d), persons=len(ll),
                               groups=d.validation_group.nunique(), person_equal_logloss=ll.mean()))
    for k in KEYS:
        rows.append(dict(scope=scope, key=k, total=len(d), key_incomplete=a[k].isna().sum(),
                         no_other_group=b[k].eq(0).sum(),
                         same_fold_only=(a[k].eq(0) & b[k].gt(0)).sum(), heldout=a[k].gt(0).sum(),
                         max_supported=b[k].gt(0).sum()))
    is_mixed = outcome != 0
    for name, z in (("five", a), ("logo", b)):
        # "current" denotes the narrower verified admission mask only.
        windows = {"all": np.ones(len(i), dtype=bool)}
        if scope == "admission":
            current = d.current.eq(1).to_numpy()
            windows["both_current"] = current[i] & current[j]
            windows["both_inherited"] = ~current[i] & ~current[j]
        for k in KEYS:
            count = z[k].to_numpy()
            missing = np.isnan(count[i]) | np.isnan(count[j])
            keep = (count[i] > 0) & (count[j] > 0)
            windows[k + "_keep"] = keep
            windows[k + "_zero"] = ~missing & ~keep
            windows[k + "_missing"] = missing
            grp = ["person_id", "stage"]
            def same_stage(mask):
                return rank[name][is_mixed & mask].groupby(grp)[MODELS].mean()
            kept = same_stage(keep)
            for alt, mask in [("all_other", ~keep), ("complete_zero", ~missing & ~keep)]:
                diff = (kept - same_stage(mask)).dropna()
                unit = diff.groupby(level=0).mean()
                matches.append(dict(scope=scope, split=name, key=k, contrast=alt,
                                    person_stages=len(diff), persons=len(unit), **unit.mean().to_dict()))
        for label, mask in windows.items():
            sub = rank[name][mask & is_mixed]
            person = sub.groupby("person_id")[MODELS].mean()
            both = mask & is_mixed
            rev = ((rank["five"][MODELS] - rank["logo"][MODELS]).abs() == 1)
            pairs.append(dict(scope=scope, split=name, subset=label, candidate=mask.sum(),
                              mixed=len(sub), persons=len(person), groups=sub.validation_group.nunique(),
                              pooled_reversed=rev.pooled[both].sum(),
                              school_plus_reversed=rev.plus_school[both].sum(),
                              pooled_ties=sub.pooled.eq(.5).sum(), **person.mean().to_dict()))
    return {"pair_rank": pairs, "paired_stage": matches, "coverage": rows, "loss": models}


def main(path, wide, out):
    out.mkdir(exist_ok=False)
    w = pd.read_csv(wide, keep_default_na=False).set_index("application_id")
    tables = {}
    for scope in ("admission", "activity"):
        d = load(path, w, scope)
        a, b, delta = fit_both(d)
        print(scope, len(d), delta, flush=True)
        b.rename(columns={k: f"n_{k}_stage" for k in KEYS}).set_index(d.application_id).to_csv(
            out / f"{scope}_logo.csv", float_format="%.13g")
        for name, records in summarize(d, a, b, scope).items():
            tables.setdefault(name, []).extend(records)
    for name, records in tables.items():
        pd.DataFrame(records).to_csv(out / f"{name}.csv", index=False, float_format="%.10g")


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main(*map(Path, sys.argv[1:]))
