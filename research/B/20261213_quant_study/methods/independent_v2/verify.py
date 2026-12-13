"""Check computed results, cohort fields and the sole extra program comparison."""
from pathlib import Path
import hashlib
import sqlite3
import sys

import pandas as pd

q, data = map(Path, sys.argv[1:])
r = q / "challenge"
p = pd.read_csv(r / "pair_rank.csv")
c = pd.read_csv(r / "coverage.csv")
assert (c.total == c.key_incomplete + c.no_other_group + c.same_fold_only + c.heldout).all()
assert (c.max_supported == c.same_fold_only + c.heldout).all()
for scope in ("admission", "activity"):
    d = pd.read_csv(q / "support" / f"{scope}_heldout.csv").set_index("application_id")
    d = d[d.eligible_school]
    u = pd.read_csv(r / f"{scope}_logo.csv").set_index("application_id")
    assert u.index.equals(d.index)
    old = pd.read_csv(q / "support/comparison.csv")
    old = old[(old.scope == scope) & (old.subset == "all")].set_index("model")
    new = p[(p.scope == scope) & (p.split == "five") & (p.subset == "all")].iloc[0]
    for k in old.index:
        assert abs(old.loc[k, "within_person_equal"] - new[k]) < 1e-9
    matches = d[u.n_program_stage.gt(0)]
    eligible = matches[matches.duplicated(["person_id", "stage"], keep=False)]
    assert set(eligible.index) == {"M01-A-v0.2:XH-202B7AFE17:" + k for k in ("A026", "A029")}
    assert eligible.y.eq(1).all()
    assert set(d[u.n_program_stage.gt(0) & d.n_program_stage.eq(0)].index) == {
        "R02:BC:ZUEL:stats:pre", "M01-A-v0.2:XH-202B7AFE17:A026"}
    print(scope, "groups with only one stage", int(d.groupby("validation_group").stage.nunique().eq(1).sum()))
    if scope == "admission":
        w = pd.read_csv(data / "application_analysis_wide.csv").set_index("application_id")
        current = d[w.loc[d.index, "include_current_supported_inference"].eq(1)]
        print("current admission label counts", current.groupby(["stage", "y"]).size().to_dict())
        assert len(current[current.stage.eq("pre")]) == current.loc[current.stage.eq("pre"), "y"].sum() == 61
        z = p[(p.scope == scope) & (p.subset == "both_current")]
        assert z.mixed.eq(27).all() and z.persons.eq(4).all()
with sqlite3.connect((data / "current_fusion.sqlite").resolve().as_uri() + "?mode=ro&immutable=1", uri=True) as db:
    for sid, keys in {"XH-202B7AFE17": ["预推免情况：", "入面：", "中南财-统计与数学学院-应用统计-没去",
                                      "武大-湖北国家应用数学中心-数据科学", "被拒："],
                      "ZH-BC82B0150B": ["预推免湖南大学", "中南财-应统", "面试复盘", "中南财-应统没有问什么专业问题"]}.items():
        year, body, sha = db.execute("SELECT year,text,sha FROM source_documents WHERE source_id=?", (sid,)).fetchone()
        print(sid, year, sha, hashlib.sha256(body.encode()).hexdigest())
        end = 0
        for key in keys:
            start = body.index(key, end)
            end = start + len(key)
            print(start, end, key)
