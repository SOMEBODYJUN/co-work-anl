"""Fit an upstream Qlib processor on a group-isolated fold.

The Qlib datetime level holds *split codes* 0 and 1 here. No dates are
fabricated. Temporal eligibility can be checked separately against evidence.
"""
from dataclasses import dataclass
import json

import numpy as np
import pandas as pd
import qlib
from qlib.data.dataset import DatasetH
from qlib.data.dataset.handler import DataHandlerLP
from qlib.data.dataset.loader import StaticDataLoader
from qlib.data.dataset.processor import DropnaLabel, RobustZScoreNorm, ZScoreNorm


@dataclass
class Fold:
    train_x: pd.DataFrame
    train_y: pd.Series
    test_x: pd.DataFrame
    parameters: pd.DataFrame


def _keys(frame, column):
    values = frame[column]
    if values.isna().any() or values.astype(str).str.strip().eq("").any():
        raise ValueError(f"missing {column}")
    if column not in {"family_ids", "source_docs"}:
        return set(values.astype(str))
    result = set()
    for raw in values:
        parts = json.loads(raw) if isinstance(raw, str) else raw
        if (not isinstance(parts, list) or not parts or
                any(not isinstance(x, str) or not x.strip() for x in parts)):
            raise ValueError(f"expected nonempty ID list in {column}")
        result.update(parts)
    return result


def check_split(train, test):
    for frame in (train, test):
        if frame.empty or not frame.application_id.is_unique:
            raise ValueError("empty split or duplicate application_id")
    for key in ("application_id", "person_id", "validation_group", "family_ids", "source_docs"):
        if _keys(train, key) & _keys(test, key):
            raise ValueError(f"overlap in {key}")


def _numeric(frame, features, mode):
    x = frame.set_index("application_id")[features].astype("float64").copy()
    if mode == "asof":
        # Unproved chronology is missing, as are observations simultaneous
        # with the decision when finer ordering is unknown.
        decision = pd.to_datetime(frame["cutoff"], utc=True, errors="coerce")
        for name in features:
            known = pd.to_datetime(frame[name + "_known_at"], utc=True, errors="coerce")
            x.loc[~known.lt(decision).to_numpy(), name] = np.nan
    elif mode != "retrospective":
        raise ValueError("specify retrospective or asof")
    if np.isinf(x.to_numpy()).any():
        raise ValueError("infinite input")
    return x


def prepare_fold(train, test, features, *, mode, scaler="z"):
    """Return ID-indexed numeric matrices. Unknown feature values remain NaN.

    train must have a binary y, with NaN allowed. Its unlabeled rows never
    enter any fit. test need not have y. See README for the grouping schema.
    """
    if qlib.__version__ != "0.9.8":
        raise RuntimeError("build the pinned Qlib 0.9.8 with setup_qlib.sh")
    check_split(train, test)
    features = list(features)
    if (not features or len(set(features)) != len(features) or
            set(features) & {"y", "application_id", "person_id", "validation_group",
                             "family_ids", "source_docs", "fold", "cutoff"}):
        raise ValueError("use unique numeric features, no labels or grouping keys")
    if not train["y"].dropna().isin((0, 1)).all():
        raise ValueError("y must be binary or missing")
    train = train.loc[train.y.notna()].copy()
    if train.empty:
        raise ValueError("no labeled training rows")
    a, b = (_numeric(frame, features, mode) for frame in (train, test))
    if a.isna().all().any():
        raise ValueError("no eligible training observations in one or more features")

    def table(x, y):
        return pd.concat({"feature": x, "label": pd.DataFrame({"y": y}, index=x.index)}, axis=1)

    raw = pd.concat([table(a, train.y.to_numpy(dtype=float)), table(b, np.nan)],
                    keys=[0, 1], names=["datetime", "instrument"]).sort_index()
    norms = {"z": ZScoreNorm, "robust": RobustZScoreNorm}
    if scaler not in norms:
        raise ValueError("scaler must be z or robust")
    processor = norms[scaler](fit_start_time=0, fit_end_time=0, fields_group="feature")
    handler = DataHandlerLP(data_loader=StaticDataLoader(raw), infer_processors=[processor],
                            learn_processors=[DropnaLabel()], process_type=DataHandlerLP.PTYPE_A)
    ds = DatasetH(handler, segments={"train": (0, 0), "test": (1, 1)})
    learn = ds.prepare("train", col_set=["feature", "label"], data_key=DataHandlerLP.DK_L)
    infer = ds.prepare("test", col_set="feature", data_key=DataHandlerLP.DK_I)
    if len(learn) != len(a) or len(infer) != len(b):
        raise RuntimeError("unexpected Qlib sample loss")
    learn = learn.droplevel("datetime").loc[a.index]
    infer = infer.droplevel("datetime").loc[b.index]
    parameters = pd.DataFrame({"center": processor.mean_train, "scale": processor.std_train,
                               "n_fit": a.count().to_numpy(), "n_infer": b.count().to_numpy()},
                              index=features)
    parameters.index.name = "feature"
    # Qlib's z mode passes a constant through unchanged, robust uses EPS.
    # Neither case identifies a standardized contrast. Make it explicit.
    if (a.nunique() < 2).any() or (scaler == "robust" and (parameters.scale <= 1.4826e-12).any()):
        raise ValueError("zero training dispersion")
    return Fold(learn["feature"], learn["label"]["y"], infer, parameters)
