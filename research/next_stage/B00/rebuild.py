"""B00. One reported person × phase × application, then one row per person-phase.

Rebuild the historical consumers on a private copy, retaining the actual matrices
and scores. No source path is used as a destination. See CORRECTIONS.md.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
R = D.parents[2]
B = Path("research/B/20261213_quant_study")
M = R / "plans/next_work_20261214/package/evidence/prior_review/reviews/batch2_measurement"
J = Path("joint_followup/structure")
C = Path("joint_followup/conditional")
S = Path("continuation/structure_transfer")
I = Path("continuation/interaction_next")
PROJECTS = R / "research/B/20261214_restarted/project_conditions/v1/results/matrix.csv"
B8 = "ZH-B8404EDAE7"
F0 = "ZH-F000228C4B"
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
           MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
read = pd.read_csv


def sha(file):
    with file.open("rb") as h:
        return hashlib.file_digest(h, "sha256").hexdigest()


def save(table, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(path, index=False)


def checked_evidence():
    aliases, ranks, pre = [read(M / f"{x}.csv", keep_default_na=False)
                            for x in ("pair_sources", "ordinal_source", "b8404")]
    docs = {a["source_id"]: a for a in map(json.loads, (R / "data/sources/articles.jsonl").open())}
    for frame in (aliases, ranks, pre):
        for row in frame.itertuples():
            src = docs[row.sid]
            assert src["sha"] == row.sha and src["text"][row.start:row.end] == row.quote
    assert aliases.new_id.is_unique and aliases.old_id.is_unique and len(aliases) == 9
    assert not ranks.duplicated(["sid", "stage"]).any() and len(ranks) == 11
    layers = read(R / B / "continuation/report_layers/results/matrix.csv", dtype=str)
    layers = layers[(layers.source_id == B8) & (layers.phase == "pre")].copy()
    layers["start"] = layers.table_start.astype(int)
    pre = pre.merge(layers[["target", "start", "strict_e", "strict_a", "context_a", "note"]],
                    on="start", validate="1:1")
    assert len(pre) == 9 and pre.entry.eq(pre.strict_e.astype(int)).all()
    project = read(PROJECTS)
    current = project[(project.sid == B8) & (project.phase == "pre")]
    assert len(project) == 299 and len(current) == 5
    for row in current.itertuples():
        assert row.quote == docs[B8]["text"][row.start:row.end] and row.sha == docs[B8]["sha"]
    pre = pre.merge(current[["route", "start", "entry"]].rename(columns={"entry": "route_y"}),
                    how="left", on="start", validate="1:1")
    assert pre.route.count() == 5 and pre.dropna(subset=["route"]).eval("route_y == entry").all()
    return aliases, ranks, pre


def stage(root):
    study = root / B
    # Inputs listed in the original replay. Work on real, unlinked copies.
    for file in ["data/current/current_fusion.sqlite", "data/current/application_analysis_wide.csv",
                 "data/sources/articles.jsonl", "data/sources/comments.jsonl",
                 "research/B/v0.9_recovered/data/document_report_indicator_matrix.csv",
                 B / "reporting/report_structure.py", B / "entry/entry_model.py"]:
        (root / file).parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(R / file, root / file)
    for folder in [J, C, S, I, "portfolios", "joint_followup/credentials", "joint_followup/eligibility"]:
        shutil.copytree(R / B / folder, study / folder)
    return study


def replay(root, out, evidence):
    aliases, ranks, pre = evidence
    study = stage(root)
    pkg = study / C / "src/entryconditional"
    shutil.copyfile(M / "review_exact.py", pkg / "review_exact.py")
    shutil.copyfile(study / J / "development/predictions.csv", study / J / "old_folds.csv")

    def run(*args, **kwargs):
        print(" ".join(map(str, args)).replace(str(root), "COPY"), flush=True)
        subprocess.run([sys.executable, "-B", *args], cwd=root, check=True,
                       env={**ENV, "PYTHONPATH": str(pkg.parent)}, **kwargs)

    def apply_patch(chunk):
        subprocess.run(["patch", "-s", "--batch", "--forward", "-F0", "-p1"], input=chunk,
                       cwd=study, text=True, check=True)

    # Reuse the checked-in correction hunks, preserving every original assertion in
    # the frozen files. Replay the exact-likelihood adapter before changing inputs.
    patch = (M / "temporary_changes.diff").read_text()
    cut = patch.index("--- a/joint_followup/structure/measure.py")
    apply_patch(patch[:cut])
    run("-m", "entryconditional.run", root, root / "old")
    for name, keys in (("scores", ["application_id"]), ("metrics", ["partition", "scope", "model"])):
        frozen = read(study / C / f"results/{name}.csv").set_index(keys).sort_index()
        check = read(root / f"old/{name}.csv").set_index(keys).sort_index()
        pd.testing.assert_frame_equal(frozen, check, check_exact=True)
    apply_patch(patch[cut:])

    # Use independent, validated source keys, including the stage. Do not let an
    # unreviewed matching string in a different source inherit an ordinal.
    lookup = {(r.sid, r.stage, r.quote): r.ordinal for r in ranks.itertuples()}
    decision = study / J / "adjudications.py"
    decision.write_text(
        f"REPEAT = {dict(zip(aliases.new_id, aliases.old_id))!r}\n"
        f"ORDINAL = {lookup!r}\n"
        "def ordinal(row):\n"
        "    if '/' in row.rank:\n"
        "        return int(row.rank.split('/')[0])\n"
        "    return ORDINAL.get((row.doc, row.stage, row.rank_anchor))\n")
    file = study / J / "measure.py"
    line = "[ordinal(t,a) for t,a in zip(x['rank'],x.rank_anchor)]"
    assert file.read_text().count(line) == 1
    file.write_text(file.read_text().replace(line, "[ordinal(row) for row in x.itertuples()]"))
    for part, args in [("development", []), ("transfer/results", ["--transfer"])]:
        target = study / J / part
        shutil.rmtree(target)
        run(study / J / "fit.py", target, *args)
        old = read(R / B / J / part / "predictions.csv").set_index("application_id")
        new = read(target / "predictions.csv").set_index("application_id")
        assert old.loc[new.index, "fold"].equals(new.fold)
        assert set(old.index) - set(new.index) == (set() if args else {B8 + ":AP009", B8 + ":AP011"})
    run("-m", "entryconditional.run", root, root / "conditional")
    for folder, script in [(S, "replay.py"), (I, "compare.py")]:
        shutil.rmtree(study / folder / "results")
        run(study / folder / script, study / folder / "results")
    run(study / I / "attribution.py", study / I / "results", root / "attribution.json")

    # Publish the matrices consumed downstream, with the folded scores and masks.
    exports = {
        "": (study / J / "transfer/results", "ledger.csv profile_values.csv anchors.csv coverage.csv"),
        "development": (study / J / "development", "predictions.csv scores.csv"),
        "transfer": (study / J / "transfer/results", "predictions.csv scores.csv"),
        "conditional": (root / "conditional", "metrics.csv pairs.csv scores.csv support.csv people.csv coverage.csv"),
        "structure_transfer": (study / S / "results", "events.csv units.csv coverage.csv scores.csv predictions.csv"),
        "interaction": (study / I / "results", "units.csv coverage.csv scores.csv cells.csv predictions.csv checks.json"),
    }
    for sub, (source, names) in exports.items():
        (out / sub).mkdir(parents=True, exist_ok=True)
        for name in names.split():
            shutil.copyfile(source / name, out / sub / name)
    shutil.copyfile(root / "attribution.json", out / "interaction/attribution.json")
    return {str(f.relative_to(root)): sha(f) for f in study.rglob("*.py")
            if f.name in ["measure.py", "fit.py", "assemble.py", "assemble_next.py",
                          "adjudications.py", "model.py", "data.py", "review_exact.py"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the replay")
    out = parser.parse_args().output.resolve()
    if out.exists():
        parser.error("Use a fresh output directory to preserve earlier releases.")
    evidence = checked_evidence()
    with tempfile.TemporaryDirectory(dir=R.parent) as where:
        temp = Path(where)
        patched = replay(temp, temp / "export", evidence)
        source = temp / "export"
        finish(source, evidence, patched)
        shutil.copytree(source, out)


def attendance(out, aliases, pre, diff):
    """Re-run the fixed 18+41 adjudications and separately report the changed draw."""
    origin = R / B / "attendance"
    sys.path.insert(0, str(origin))
    import compare
    import targeted_review as tr
    first, second = origin / "source_review.csv", origin / "targeted/source_review.csv"
    original = compare.frame()
    frozen = compare.choose(original)
    old_stage, _ = compare.apply_source_review(original, frozen, first)
    old = tr.apply_reviews(old_stage, tr.select(old_stage, 6)[1], second)
    old["direct_review_positives_only"] = old.recalibrated.mask(old.status.eq("inferred_yes"))
    prior = read(origin / "targeted/recalibrated.csv")
    pd.testing.assert_frame_equal(old[prior.columns], prior, check_exact=True)
    data = original[~original.application_id.isin(aliases.new_id)].copy()
    assert len(old) == 491 and len(data) == 482
    # Bring across evidence attached to the other label, even for unchanged y=1.
    source = original.set_index("application_id")
    for a in aliases.itertuples():
        i = data.application_id.eq(a.old_id)
        assert i.sum() == 1
        assert source.at[a.old_id, "stage"] == source.at[a.new_id, "stage"] == a.stage
        alias_review = source.at[a.new_id, "review"]
        if a.sid != B8 and pd.notna(alias_review):
            assert data.loc[i, "review"].dropna().isin([alias_review]).all()
            data.loc[i, "review"] = alias_review
    # Only the pre-stage invitations. No retrospective change to summer.
    starts = pre.set_index("old")
    marked = data.application_id.isin(starts.index)
    assert marked.sum() == 5
    coding = {"0": "no", "1": "yes", "?": "unknown"}
    data.loc[marked, "review"] = data.application_id.map(starts.strict_a.map(coding))
    data["targeted"] = data.attendance_value.where(data.review.isna(), data.review.map(compare.STATUS))
    now = compare.choose(data)
    save(pd.concat([frozen.assign(version="frozen"), now.assign(version="redraw_only")]),
         out / "attendance/first_selection.csv")
    # Keep actual adjudications with their original IDs. Do not invent the responses
    # we would have obtained if we had sampled the revised frame in the past.
    assert set(frozen.application_id).issubset(data.application_id)
    follow, _ = compare.apply_source_review(data, frozen, first)
    ranking, sample, design = tr.select(follow, 6)
    revised = tr.apply_reviews(follow, sample, second)
    assert len(sample) == 41 and len(frozen) == 18
    revised["strict_start"] = revised.adjudicated_attendance
    revised["context_start"] = revised.strict_start
    mask = revised.application_id.isin(starts.index)
    revised.loc[mask, "context_start"] = revised.application_id.map(
        starts.context_a.map(coding).map(compare.STATUS))
    revised["alias"] = revised.application_id.map(aliases.set_index("old_id").new_id)
    save(ranking, out / "attendance/ranking.csv")
    save(sample[["thread_id", "application_id", "weight"]], out / "attendance/second_selection.csv")
    cols = ("application_id alias person_id stage source_docs school department program attendance_value "
            "review targeted new_review expanded requiring_negative_evidence status adjudicated_status "
            "strict_start context_start").split()
    save(revised[cols], out / "attendance/matrix.csv")
    summaries = {"frozen": compare.summarize(old, "adjudicated_attendance"),
                 "strict": compare.summarize(revised, "strict_start"),
                 "context": compare.summarize(revised, "context_start")}
    # Independent paired interval from event sums, not a second use of the same
    # denominator as an observation. Sign is summer minus pre.
    key = "common_people_summer_minus_pre"
    for outcome, name in [("strict_start", "strict"), ("context_start", "context")]:
        people = revised.groupby(["person_id", "stage"])[outcome].agg(["sum", "size", "count"])
        loo = (people["sum"] / people["size"]).unstack().dropna()
        hii = (1 - (people["count"] - people["sum"]) / people["size"]).unstack().dropna()
        assert len(loo) == len(hii) == 36
        estimates = [(loo.summer - hii.pre).mean(), (hii.summer - loo.pre).mean()]
        np.testing.assert_allclose(estimates, summaries[name][key]["all_unresolved_assignments_bounds"])
        for j, bound in enumerate(("lower", "upper")):
            diff("attendance/" + name, bound + "_pp",
                 100 * summaries["frozen"][key]["all_unresolved_assignments_bounds"][j],
                 100 * estimates[j], "36 paired person labels")
    diff("attendance", "invitations", len(old), len(revised), "Nine aliases across four sources")
    for source, target in ((frozen, now), (now, frozen)):
        assert len(set(source.application_id) - set(target.application_id)) == 3
    info = {"bounds": summaries, "second_selection": design,
            "new_draw_only": sorted(set(now.application_id) - set(frozen.application_id)),
            "frozen_only": sorted(set(frozen.application_id) - set(now.application_id))}
    (out / "attendance/summary.json").write_text(json.dumps(info, indent=2) + "\n")


def finish(out, evidence, patched):
    aliases, ranks, pre = evidence
    changes = []

    def diff(consumer, item, old, new, scope):
        changes.append([consumer, item, old, new, scope])

    old = read(R / B / J / "transfer/results/ledger.csv")
    led = read(out / "ledger.csv")
    assert len(old) == len(led) == 861 and old.application_id.equals(led.application_id)
    assert old.used.sum() == 730 and led.used.sum() == 728
    assert led.set_index("application_id").repeated_as.dropna().to_dict() == dict(zip(aliases.new_id, aliases.old_id))
    lost = set(led.loc[old.used.ne(led.used), "application_id"])
    assert lost == {B8 + ":AP009", B8 + ":AP011"}
    assert led.validation_group.equals(old.validation_group) and led.partition.equals(old.partition)
    np.testing.assert_allclose(old.rank1[led.used], led.rank1[led.used], equal_nan=True)
    diff("structure", "used", int(old.used.sum()), int(led.used.sum()), "|".join(sorted(lost)))
    diff("structure", "aliases", int(old.repeated_as.count()), int(led.repeated_as.count()), "861 raw rows retained")
    keep = led[led.used].set_index("application_id")
    save(aliases, out / "aliases.csv")
    save(pre, out / "b8404_pre.csv")
    rows = keep.loc[pre.old]
    assert rows.y.tolist() == pre.entry.tolist() and rows.case_n.eq(16).all()
    assert set(keep.query("doc == @B8 and stage == 'pre'").index) == set(pre.old)
    assert keep.query("doc == @F0 and stage == 'summer'").y.agg(["sum", "size"]).tolist() == [11, 16]
    diff("project_conditions/v1", "B8404_pre", "4/5", f"{int(pre.route_y.sum())}/{pre.route.count()}", "299 routes, partial list")
    diff("structure", "F000_summer", "11/16", "11/16", "Five aliases already excluded")
    events = read(out / "structure_transfer/events.csv")
    assert set(events[events.layer.eq("admission")].key) == set(keep.index)
    for layer in ["admission", "wide"]:
        original = read(R / B / S / "results/events.csv")
        before, after = [t.loc[t.layer.eq(layer), "key"] for t in (original, events)]
        assert set(before) - set(after) == lost and set(after) <= set(before)
        diff("structure_transfer", layer, len(before), len(after), "|".join(sorted(lost)))
    a = read(R / B / I / "results/units.csv")
    z = read(out / "interaction/units.csv")
    assert a[["sid", "person", "phase", "panel"]].equals(z[["sid", "person", "phase", "panel"]])
    delta = a.n.ne(z.n) | a.k.ne(z.k)
    assert delta.sum() == 1 and z[delta].iloc[0][["sid", "phase", "k", "n"]].tolist() == [B8, "pre", 5, 9]
    diff("interaction", "B8404_pre", "7/11", "5/9", "Positive invitation, not attendance")
    added = a.either.isna() & z.either.notna()
    assert (z[added].sid.nunique(), int(added.sum()), z[added].n.sum()) == (4, 7, 37)
    assert z[added & z.cet500.notna()].sid.unique().tolist() == [F0]
    assert z[added & z.cet500.notna()].n.sum() == 16
    assert z[added & z.rank_time.isin(["stage", "both"])].n.sum() == 15
    audit = z[a.top3.isna() & z.top3.notna()].copy()
    audit["old_either"] = a.either
    audit["newly_resolved"] = added
    audit = audit.merge(ranks[["sid", "stage", "sha", "start", "end", "quote", "ordinal"]],
                        left_on=["sid", "phase", "ordinal"], right_on=["sid", "stage", "ordinal"],
                        validate="1:1")
    assert len(audit) == 11
    save(audit, out / "ordinal_changes.csv")
    # Regression cases, including two negative predicates required for OR=0.
    for pct, rank, expected in [(None, 1, 1), (None, 3, 1), (1, None, 1),
                                (0, None, None), (0, 4, 0), (None, 4, None)]:
        assert disjunction(pct, rank) == expected
    reference = [disjunction(x.top5, x.ordinal) for x in z.itertuples()]
    np.testing.assert_allclose(np.array(reference, dtype=float), z.either, equal_nan=True)
    for sub, file, query, measures in [
        ("conditional", "metrics", "scope=='all' and model in ['conditional_track','prior_project']",
         ["pairs", "person_accuracy", "pair_accuracy"]),
        ("interaction", "coverage", "panel=='development' and subset=='joint'",
         ["reports", "people", "groups"]),
        ("interaction", "scores", "panel=='lists' and C==1 and subset=='all' and model=='product'",
         ["gain", "gain_re", "gain_refit"])]:
        base = C if sub == "conditional" else I
        key = ["partition", "model"] if sub == "conditional" else ["rule"]
        x, y = [read(f / f"{file}.csv").query(query).set_index(key).sort_index()
                for f in [R / B / base / "results", out / sub]]
        assert x.index.equals(y.index)
        for idx in x.index:
            for measure in measures:
                diff(sub + "/" + file, measure, x.at[idx, measure], y.at[idx, measure],
                     "/".join(idx) if isinstance(idx, tuple) else idx)
    attendance(out, aliases, pre, diff)
    save(pd.DataFrame(changes, columns="consumer metric old revised scope".split()),
         out / "entry_diffs.csv")
    inputs = {M / name for name in ("temporary_changes.diff", "review_exact.py", "pair_sources.csv",
                                     "ordinal_source.csv", "b8404.csv")}
    inputs.update([R / "data/current/current_fusion.sqlite", R / "data/current/application_analysis_wide.csv",
                   R / "data/sources/articles.jsonl", R / "data/sources/comments.jsonl", PROJECTS,
                   R / "research/B/v0.9_recovered/data/document_report_indicator_matrix.csv",
                   R / B / "reporting/report_structure.py", R / B / "entry/entry_model.py",
                   R / B / "continuation/report_layers/results/matrix.csv", R / B / "semantic/reading_notes.csv"])
    for sec in [J, C, S, I, "portfolios", "joint_followup/credentials", "joint_followup/eligibility", "attendance"]:
        inputs.update(f for f in (R / B / sec).rglob("*") if f.is_file()
                      and f.suffix in (".csv", ".py", ".psv", ".json", ".md"))
    libraries = ["numpy", "pandas", "scipy", "scikit-learn", "joblib", "threadpoolctl"]
    manifest = dict(input_version="b46b6fba73db4967b2e295c9358cc97b4091aa46",
                    inputs_sha256={str(f.relative_to(R)): sha(f) for f in sorted(inputs)},
                    copied_code_sha256=patched, python=sys.version.split()[0],
                    libraries={n: importlib.metadata.version(n) for n in libraries},
                    conditional_replay="review_exact.py, exact match to saved scores and metrics before corrections",
                    code_sha256=sha(Path(__file__)))
    (out / "input_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def disjunction(pct, ordinal):
    if pct == 1 or (pd.notna(ordinal) and ordinal <= 3):
        return 1
    if pct == 0 and pd.notna(ordinal) and ordinal > 3:
        return 0
    return None



if __name__ == "__main__":
    main()
