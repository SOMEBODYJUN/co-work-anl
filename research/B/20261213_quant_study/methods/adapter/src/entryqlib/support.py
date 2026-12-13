"""Other-source support for project labels and held-out entry comparisons."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

from .fold import check_split, prepare_fold
from .study import digest, fit_predict, FINE, INTERACT, matrix, metrics, pair_table

LEVELS = {
    "school_stage": ["school", "stage"],
    "direction_stage": ["school", "direction", "stage"],
    "dept_stage": ["school", "department", "stage"],
    "program_stage": ["school", "program", "stage"],
    "joint_stage": ["school", "department", "program", "stage"],
    "joint_degree": ["school", "department", "program", "degree", "stage"],
    "joint_campus": ["school", "department", "program", "degree", "campus", "stage"],
    "joint_alias_sensitivity": ["school", "candidate_department", "program", "stage"],
}
# Exclude a short reviewed list of unnamed or unresolved institutions,
# retaining them in the raw audit. Never silently rewrite the frozen input.
UNRESOLVED = {"华师（简称未消歧）", "工人所（简称未消歧）", "交大（简称未消歧）",
              "中国科学院（某所）", "某985（匿名）", "本校", "本校（匿名）",
              "未具名夏令营", "中国科学院数学相关机构", "中国石油大学（校区未明）"}
MODELS = {
    "school_stage": (FINE[:2], [], []),
    "pooled": (FINE, INTERACT, []),
    "plus_school": (FINE, INTERACT, ["school_rank"]),
    "plus_blend": (FINE, INTERACT, ["blend"]),
    "plus_separate": (FINE, INTERACT, ["school_rank", "residual_term"]),
}


def load_rows(initial, wide):
    old = matrix(initial / "matrix.csv")
    folds = pd.read_csv(initial / "predictions.csv").query('model == "intercept"')
    old["fold"] = folds.set_index("application_id").loc[old.index, "fold"]
    if old.groupby("person_id")[["validation_group", "fold"]].nunique().max().max() != 1:
        raise ValueError("person changes validation group or fold")
    data = pd.read_csv(wide, keep_default_na=False).set_index("application_id", drop=False)
    data["stage"] = data.phase.map(lambda p: "summer" if p.startswith("summer") else
                                   "pre" if p.startswith("pre") else "other")
    data = data[data.include_activity_entry.eq(1) & data.stage.ne("other")].copy()
    for key in ("school", "direction", "department", "program", "degree", "campus"):
        data[key] = data[key].replace("", "unknown")
    data["y"] = pd.to_numeric(data.activity_entry_value)
    if not data.y.isin([0, 1]).all() or not data.index.is_unique:
        raise ValueError("unexpected endpoint or duplicate ID")
    ids = old.index[old.stage.ne("other")]
    if set(ids) != set(data.index[data.include.eq(1)]):
        raise ValueError("scope mismatch")
    for key in ["y", "person_id", *FINE]:
        if not old.loc[ids, key].eq(data.loc[ids, key]).all():
            raise ValueError(f"frozen field changed: {key}")
    # Wider activity rows are attached only when their exact person AND
    # each source document already have a compatible training/test assignment.
    doc_map = {}
    for row in old.itertuples():
        for doc in json.loads(row.source_docs):
            key = (row.person_id, doc)
            group = (row.validation_group, row.fold, row.family_ids)
            if key in doc_map and group != doc_map[key]:
                raise ValueError("ambiguous source assignment")
            doc_map[key] = group
    assignment = []
    for r in data.itertuples():
        matches = {doc_map[(r.person_id, doc)] for doc in json.loads(r.source_docs)}
        if len(matches) != 1:
            raise ValueError("ambiguous assignment")
        assignment.append(matches.pop())
    data[["validation_group", "fold", "family_ids"]] = pd.DataFrame(assignment, index=data.index)
    data["school_direction"] = data.school + "|" + data.direction
    data["direction_stage"] = data.direction + "|" + data.stage
    data["candidate_department"] = data.department
    alias = data.school.eq("武汉大学") & data.program.eq("数据科学") & data.department.eq("湖北应用数学中心")
    data.loc[alias, "candidate_department"] = "湖北国家应用数学中心"
    data["eligible_school"] = ~data.school.isin(UNRESOLVED | {"unknown"})
    return data


def reference_counts(train, rows, keys):
    """Literal label matches in *other* validation groups (never other rows of self)."""
    index = defaultdict(set)
    for key in train[keys + ["validation_group"]].itertuples(index=False, name=None):
        index[key[:-1]].add(key[-1])
    counts = []
    for key in rows[keys + ["validation_group"]].itertuples(index=False, name=None):
        counts.append(np.nan if "unknown" in key[:-1] else len(index[key[:-1]] - {key[-1]}))
    return pd.Series(counts, index=rows.index, dtype="float64")


def coverage(data):
    parts = []
    for fold, test in data.groupby("fold"):
        train = data[data.fold.ne(fold)]
        check_split(train, test)
        result = test[["person_id", "validation_group", "source_docs", "family_ids", "fold", "stage",
                       "phase", "school", "department", "direction", "program", "degree", "campus",
                       "include", "evidence_level", "eligible_school", "y"]].copy()
        for label, keys in LEVELS.items():
            result["n_" + label] = reference_counts(train, test, keys)
        parts.append(result)
    return pd.concat(parts).loc[data.index]


def coverage_summary(result, scope):
    for mask, subset in [("raw", result), ("screened", result[result.eligible_school])]:
        for level in LEVELS:
            s = subset["n_" + level]
            yield dict(scope=scope, mask=mask, level=level, total=len(subset), known=s.count(),
                       zero=s.eq(0).sum(), one_plus=s.ge(1).sum(), three_plus=s.ge(3).sum(),
                       five_plus=s.ge(5).sum(), pos_one_plus=subset.loc[s.ge(1), "y"].sum(),
                       groups_one_plus=subset.loc[s.ge(1), "validation_group"].nunique())


def midrank(ref, x):
    """Frozen empirical mid-distribution. Equal training counts receive equal rank."""
    vals = np.sort(ref.dropna().to_numpy())
    if not len(vals):
        raise ValueError("empty training reference")
    ranks = (np.searchsorted(vals, x, "left") + np.searchsorted(vals, x, "right")) / (2*len(vals))
    return pd.Series(ranks, index=x.index).where(x.notna())


def exposures(train, test):
    """One outer fold and one stage. All moments, ranks, slopes use training only."""
    check_split(train, test)
    if len(set(train.stage) | set(test.stage)) != 1:
        raise ValueError("expected one stage")
    a, b = train.copy(), test.copy()
    descriptors = {"school_rank": "school_stage", "direction_rank": "direction_stage"}
    for name, level in descriptors.items():
        counts = reference_counts(a, a, LEVELS[level])
        a[name] = midrank(counts, counts)
        b[name] = midrank(counts, reference_counts(a, b, LEVELS[level]))
    ranks = prepare_fold(a, b, list(descriptors), mode="retrospective")
    for frame, xx in ((a, ranks.train_x), (b, ranks.test_x)):
        frame[list(descriptors)] = xx.clip(-3, 3)
        frame["blend"] = frame[list(descriptors)].mean(axis=1, skipna=True)
    joint = a[list(descriptors)].dropna()
    X = np.column_stack([np.ones(len(joint)), joint.school_rank])
    beta, _, rank, _ = np.linalg.lstsq(X, joint.direction_rank.to_numpy(), rcond=None)
    if rank < 2:
        raise ValueError("unidentified residual")
    for frame in (a, b):
        frame["residual"] = frame.direction_rank - (beta[0] + beta[1]*frame.school_rank)
    final = prepare_fold(a, b, ["blend", "residual"], mode="retrospective")
    for frame, xx in ((a, final.train_x), (b, final.test_x)):
        frame["blend"] = xx.blend.clip(-3, 3)
        frame["residual"] = xx.residual
        # Numeric interaction active only on observed directions. Its absence
        # is already encoded by the direction and direction_stage categories.
        frame["residual_term"] = frame.residual.where(frame.direction_rank.notna(), 0.0)
    params = dict(train=len(a), test=len(b), joint_train=len(joint),
                  correlation=joint.corr().iloc[0, 1], intercept=beta[0], slope=beta[1],
                  residual_correlation=a.school_rank.corr(a.residual))
    for block in (ranks, final):
        for name, row in block.parameters.iterrows():
            params[name + "_mean"] = row.center
            params[name + "_scale"] = row.scale
    return a, b, params


def predict(data):
    result, params = [], []
    for fold, held_out in data.groupby("fold"):
        tr, te = [], []
        for stage, held_stage in held_out.groupby("stage"):
            a, b, param = exposures(data[data.fold.ne(fold) & data.stage.eq(stage)], held_stage.drop(columns="y"))
            tr.append(a)
            te.append(b)
            params.append(dict(fold=fold, stage=stage, **param))
        train, test = pd.concat(tr), pd.concat(te)
        pred = test[["school_rank", "direction_rank", "blend", "residual"]].copy()
        for name, args in MODELS.items():
            pred[name] = fit_predict(train, test, train.y, *args)
        result.append(pred)
    return pd.concat(result).loc[data.index], pd.DataFrame(params)


def effects(df):
    """Sensitivity to evaluation groups, keeping predictions fixed (no refit)."""
    losses = {}
    for name in MODELS:
        losses[name] = (-(df.y*np.log(df[name]) + (1-df.y)*np.log1p(-df[name]))).groupby(df.person_id).mean()
    result = pd.DataFrame(losses)
    result["validation_group"] = df.groupby("person_id").validation_group.first()
    for name in MODELS:
        pairs = pair_table(df, name).groupby("person_id")[["pairs", "credit"]].sum()
        result["pairs"] = pairs.pairs
        result[name + "_rank"] = pairs.credit / pairs.pairs
    return result


def dominance(per_person):
    for metric in ("loss", "rank"):
        suffix = "" if metric == "loss" else "_rank"
        sign = 1 if metric == "loss" else -1
        for name in ("plus_school", "plus_blend", "plus_separate"):
            d = sign * (per_person["pooled" + suffix] - per_person[name + suffix]).dropna()
            by_group = d.groupby(per_person.validation_group).agg(["sum", "size"])
            remaining = (d.sum() - by_group["sum"]) / (len(d)-by_group["size"])
            yield dict(metric=metric, alternative=name, persons=len(d), groups=len(by_group), mean_gain=d.mean(),
                       improved=(d>1e-12).sum(), worsened=(d < -1e-12).sum(), ties=(d.abs()<=1e-12).sum(),
                       min_omit_group=remaining.min(), max_omit_group=remaining.max())


def run(initial, wide, out):
    data = load_rows(initial, wide)
    out.mkdir(parents=True, exist_ok=False)
    summary, comparisons, params, sensitivity = [], [], [], []
    for scope, subset in [("admission", data[data.include.eq(1)]), ("activity", data)]:
        counts = coverage(subset)
        summary.extend(coverage_summary(counts, scope))
        usable = subset[subset.eligible_school].copy()
        pred, par = predict(usable)
        params.append(par.assign(scope=scope))
        merged = counts.join(pred)
        merged.to_csv(out / (scope + "_heldout.csv"))
        eligible = merged.loc[usable.index]
        per_person = effects(eligible)
        per_person.to_csv(out / (scope + "_persons.csv"))
        sensitivity.extend(dict(scope=scope, **d) for d in dominance(per_person))
        slices = {
            "all": eligible,
            "summer": eligible[eligible.stage.eq("summer")],
            "pre": eligible[eligible.stage.eq("pre")],
            "direction_known": eligible[eligible.direction_rank.notna()],
            "school_unseen": eligible[eligible.n_school_stage.eq(0)],
            "school_seen": eligible[eligible.n_school_stage.gt(0)],
            "common_admission_rows": eligible[eligible.include.eq(1)],
            "additional_activity_rows": eligible[eligible.include.eq(0)],
            "current_entry_evidence": eligible[eligible.evidence_level.ne("inherited")],
        }
        for label, sample in slices.items():
            if sample.empty or (scope == "admission" and label == "common_admission_rows"):
                continue
            for name in MODELS:
                comparisons.append(dict(scope=scope, subset=label, model=name, **metrics(sample, name)))
    pd.DataFrame(summary).to_csv(out / "coverage.csv", index=False)
    pd.DataFrame(comparisons).to_csv(out / "comparison.csv", index=False)
    pd.DataFrame(sensitivity).to_csv(out / "sensitivity.csv", index=False)
    pd.concat(params).to_csv(out / "parameters.csv", index=False)
    files = [initial / "matrix.csv", initial / "predictions.csv", wide]
    (out / "inputs.sha256").write_text("".join(f"{digest(f)}  {f.name}\n" for f in files))
    print(pd.DataFrame(comparisons).query('subset=="all"').to_string(index=False))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("initial", type=Path)
    p.add_argument("wide", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    with threadpool_limits(limits=1):
        run(args.initial, args.wide, args.out)


if __name__ == "__main__":
    main()
