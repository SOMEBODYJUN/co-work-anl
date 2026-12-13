"""Reproduce the reported-entry comparison with Qlib in place of StandardScaler."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd
import qlib
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits

from .fold import prepare_fold

FINE = ["school", "stage", "department", "program", "direction"]
REPORT = ["has_department", "has_program", "has_direction", "has_multiple_sources"]
INTERACT = ["school_direction", "direction_stage"]
LENGTH = ["log_report_length"]
OLD = {
    "school_stage": (FINE[:2], [], []),
    "fine": (FINE, [], []),
    "partially_pooled": (FINE, INTERACT, []),
    "report_metadata": (["stage"] + REPORT, [], LENGTH),
    "pooled_plus_reporting": (FINE + REPORT, INTERACT, LENGTH),
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def matrix(path):
    data = pd.read_csv(path, dtype={key: str for key in FINE + REPORT}, keep_default_na=False,
                       float_precision="round_trip").set_index("application_id", drop=False)
    data["school_direction"] = data.school + "|" + data.direction
    data["direction_stage"] = data.direction + "|" + data.stage
    return data


def fit_predict(a, b, y, main, interactions, num):
    # Keep the original column order and penalty. Qlib already scaled num.
    encoder = ColumnTransformer([
        ("main", OneHotEncoder(handle_unknown="ignore"), main),
        ("interaction", OneHotEncoder(handle_unknown="ignore"), interactions),
        ("numeric", "passthrough", num)
    ], transformer_weights={"interaction": 0.5})
    model = make_pipeline(encoder, LogisticRegression(C=0.5, max_iter=1000))
    fitted = model.fit(a.loc[y.index], y)
    return fitted.predict_proba(b)[:, 1].clip(1e-8, 1 - 1e-8)


def pair_table(data, p):
    """Same-person, same-stage, discordant-outcome pairs only."""
    pairs = []
    for (pid, stage), rows in data.groupby(["person_id", "stage"]):
        if stage not in ("pre", "summer"):
            continue
        yes = rows.loc[rows.y.eq(1), p].to_numpy()
        no = rows.loc[rows.y.eq(0), p].to_numpy()
        delta = yes[:, None] - no
        if delta.size:
            tie = np.abs(delta) < 1e-12
            hits = int((~tie & (delta > 0)).sum())
            pairs.append((pid, stage, rows.validation_group.iloc[0], delta.size,
                          hits + 0.5*tie.sum(), int(tie.sum())))
    return pd.DataFrame(pairs, columns=["person_id", "stage", "group", "pairs", "credit", "ties"])


def metrics(data, p):
    if data.empty:
        return None
    prob = data[p]
    loss = -(data.y * np.log(prob) + (1-data.y) * np.log1p(-prob))
    pairs = pair_table(data, p)
    persons = pairs.groupby("person_id")[["pairs", "credit"]].sum()
    return dict(rows=len(data), positives=int(data.y.sum()), persons=data.person_id.nunique(),
                groups=data.validation_group.nunique(), person_equal_log_loss=loss.groupby(data.person_id).mean().mean(),
                brier=((data.y-prob)**2).mean(), avg_p=prob.mean(),
                auc=roc_auc_score(data.y, prob) if data.y.nunique() == 2 else None,
                pairs=int(pairs.pairs.sum()), ranking_persons=len(persons), ranking_groups=pairs.group.nunique(),
                ties=int(pairs.ties.sum()),
                within_person_stage=pairs.credit.sum()/pairs.pairs.sum() if len(pairs) else None,
                within_person_equal=(persons.credit/persons.pairs).mean() if len(pairs) else None)


def reference_run(data):
    all_pred, params = [], []
    for k, (train, test) in enumerate(GroupKFold(5).split(data, groups=data.validation_group)):
        a, b = data.iloc[train], data.iloc[test]
        pred = b[["person_id", "validation_group", "stage", "evidence_level", "y"]].copy()
        pred["fold"] = k
        pred["intercept"] = (a.y.sum()+0.5)/(len(a)+1)
        for scale in ("z", "robust"):
            f = prepare_fold(a, b.drop(columns="y"), LENGTH, scaler=scale, mode="retrospective")
            params.append(f.parameters.reset_index().assign(fold=k, scaler=scale))
            x, z = a.drop(columns=LENGTH).join(f.train_x), b.drop(columns=LENGTH+["y"]).join(f.test_x)
            for name, (main, inter, num) in OLD.items():
                if scale == "robust" and not num:
                    continue
                col = name if scale == "z" else name + "_robust"
                pred[col] = fit_predict(x, z, f.train_y, main, inter, num)
        all_pred.append(pred)
    return pd.concat(all_pred).loc[data.index], pd.concat(params, ignore_index=True)


def compare(pred, ref):
    names = ["intercept", *OLD]
    if set(ref.model) != set(names) or set(pred.index) != set(ref.application_id):
        raise ValueError("reference models or rows differ")
    diff = {}
    for name in names:
        old = ref.loc[ref.model.eq(name)].set_index("application_id")
        if not old.index.is_unique or set(pred.index) != set(old.index):
            raise ValueError(f"reference row mismatch for {name}")
        old = old.loc[pred.index]
        for key in ("fold", "y", "stage", "person_id", "validation_group", "evidence_level"):
            if not pred[key].eq(old[key]).all():
                raise ValueError(f"{key} changed in {name}")
        delta = (pred[name]-old.p).abs()
        if delta.isna().any() or delta.max() > 1e-9:
            raise ValueError(f"{name} replication failure: {delta.max()}")
        diff[name] = float(delta.max())
    return diff


def run(initial, out):
    data = matrix(initial / "matrix.csv")
    ref = pd.read_csv(initial / "predictions.csv", float_precision="round_trip")
    with threadpool_limits(limits=1):
        pred, params = reference_run(data)
    diff = compare(pred, ref)
    names = [*diff, "report_metadata_robust", "pooled_plus_reporting_robust"]
    result = {
        "qlib": qlib.__version__, "scope": "retrospective_reported_activity_entry",
        "inputs": {f: digest(initial / f) for f in ("matrix.csv", "predictions.csv")},
        "max_abs_probability_difference": diff, "all": {n: metrics(pred, n) for n in names},
    }
    out.mkdir(exist_ok=False, parents=True)
    pred.to_csv(out / "baseline_predictions.csv")
    params.to_csv(out / "parameters.csv", index=False)
    (out / "replication.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps(diff, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("initial", type=Path, help="entry/initial directory containing matrix and predictions")
    p.add_argument("out", type=Path, help="new output directory")
    args = p.parse_args()
    run(args.initial, args.out)


if __name__ == "__main__":
    main()
