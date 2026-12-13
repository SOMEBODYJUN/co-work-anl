import numpy as np
import pandas as pd

from entryqlib.support import midrank, reference_counts, exposures


def test_count_is_not_a_row_total():
    frame = pd.DataFrame({"school": ["s", "s", "s", "unknown", "t"],
                          "validation_group": ["a", "a", "b", "c", "d"]})
    np.testing.assert_allclose(reference_counts(frame, frame, ["school"]), [1, 1, 1, np.nan, 0])
    x = pd.Series([-1, 0, 1, 2, 3, np.nan])
    np.testing.assert_allclose(midrank(pd.Series([0, 0, 2, np.nan]), x),
                               [0, 1/3, 2/3, 5/6, 1, np.nan])


def test_changed_holdout_cannot_change_fit():
    keys = list("abcdefghij")
    d = pd.DataFrame({"application_id": keys, "validation_group": keys, "person_id": keys,
                      "family_ids": [[k] for k in keys], "source_docs": [[k] for k in keys],
                      "stage": "summer", "school": list("aaaaabbcde"),
                      "direction": list("xxxyzxxxyz"), "y": [0,1]*5}).set_index("application_id", drop=False)
    a, b = d.head(8), d.tail(2).drop(columns="y")
    fit, first, p = exposures(a, b)
    fit2, second, q = exposures(a, b.assign(school="a", direction="unknown"))
    pd.testing.assert_frame_equal(fit, fit2)
    assert p == q and abs(p["residual_correlation"]) < 1e-12
    assert second.direction_rank.isna().all() and second.residual.isna().all()
    assert second.blend.notna().all() and (first.school_rank < second.school_rank).all()
