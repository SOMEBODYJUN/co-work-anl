"""Small public fixture, wholly synthetic. Timings exercise metadata handling."""
import numpy as np
import pandas as pd
import pytest

from entryqlib import prepare_fold


def sample():
    d = pd.DataFrame({
        "application_id": list("abcde"), "person_id": list("abcde"),
        "validation_group": list("abcde"), "source_docs": [[k] for k in "abcde"],
        "family_ids": [[k] for k in "abcde"], "y": [1, 0, 1, np.nan, 1],
        "cet": [500, 550, 600, 9000, 620], "rank": [4, 8, 12, 100, 8],
        "cutoff": ["2024-06-20"]*5,
        "cet_known_at": ["2024-01-01", "2024-06-19", "2024-06-21", None, "2024-06-20"],
        "rank_known_at": ["2024-03-01"]*5,
    })
    return d.iloc[[2, 0, 1, 3]].copy(), d.tail(1).copy()


def test_isolated_with_unknown_label():
    a, b = sample()
    f = prepare_fold(a, b.drop(columns="y"), ["cet", "rank"], mode="retrospective")
    assert list(f.train_y.index) == list("cab")
    assert list(f.train_y) == [1, 1, 0]
    np.testing.assert_allclose(f.parameters.center, [550, 8])
    np.testing.assert_allclose(f.test_x.loc["e"], [70/np.std([500, 550, 600]), 0])
    altered = prepare_fold(a, b.assign(y=0, cet=-99999), ["cet", "rank"], mode="retrospective")
    pd.testing.assert_frame_equal(f.train_x, altered.train_x)
    pd.testing.assert_frame_equal(f.parameters, altered.parameters)


def test_time_mask():
    a, b = sample()
    f = prepare_fold(a, b, ["cet", "rank"], mode="asof")
    assert f.parameters.loc["cet", "center"] == 525
    assert np.isnan(f.test_x.loc["e", "cet"]) and np.isnan(f.train_x.loc["c", "cet"])
    assert f.test_x.loc["e", "rank"] == 0
    with pytest.raises(ValueError, match="eligible"):
        prepare_fold(a.assign(cet_known_at=None), b, ["cet"], mode="asof")


def test_robust():
    a, b = sample()
    f = prepare_fold(a, b.assign(cet=9999), ["cet"], mode="retrospective", scaler="robust")
    assert f.test_x.loc["e", "cet"] == 3
    assert np.isclose(f.parameters.loc["cet", "scale"], 1.4826*50)
    with pytest.raises(ValueError, match="dispersion"):
        prepare_fold(a.assign(cet=1), b, ["cet"], mode="retrospective")


@pytest.mark.parametrize("key", ["application_id", "person_id", "validation_group", "family_ids", "source_docs"])
def test_group_overlap(key):
    a, b = sample()
    b[key] = a[key].iloc[:1].to_list()
    with pytest.raises(ValueError, match=key):
        prepare_fold(a, b, ["cet"], mode="retrospective")
