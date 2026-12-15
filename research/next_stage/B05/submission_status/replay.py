"""Rescore locked person-phase probabilities on source-matched submitted lists."""

import argparse
from collections import defaultdict
from csv import DictReader
from hashlib import sha256
import json
from math import ceil, exp, fsum, isclose, log, log1p
from pathlib import Path
import sqlite3
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scope_reconstruction"))
from replay import PRED, ROOT, SOURCES, loss, points, read, write

REVISED = HERE.parents[1] / "B00/roles/per_phase.csv"
FROZEN_MATRIX = PRED.with_name("matrix.csv")
FROZEN_COEFFICIENTS = PRED.with_name("parameters.csv")
REVISED_MATRIX = REVISED.with_name("matrix_vnext.csv")
REVISED_COEFFICIENTS = REVISED.with_name("coefficients.csv")
LEDGER = ROOT / "research/B/20261213_quant_study/joint_followup/structure/transfer/results/ledger.csv"
WIDE = ROOT / "data/current/application_analysis_wide.csv"
DATABASE = WIDE.with_name("current_fusion.sqlite")
PROJECTS = HERE / "projects.psv"
CONTEXT = HERE / "context.psv"
PENDING = "ZH-4602428486"
PROJECTION = "ZH-6B914725D8"
LAB = "ZH-E68FEBE693"


def anchor_rows(rows, docs):
    for row in rows:
        doc = docs[row["source_id"]]
        quote = row["quote"]
        assert doc["text"].count(quote) == 1, row
        start = doc["text"].index(quote)
        yield row | dict(source_sha=doc["sha"], start=start, end=start + len(quote))


def cases(sid, rows):
    archived = [row for row in rows if row["archive_entry"] != ""]
    known = [row for row in rows if row["role"] == "submitted" and row["entry"] != "pending"]
    n, k = len(known), sum(row["entry"] == "yes" for row in known)
    yield "archived", len(archived), sum(row["archive_entry"] for row in archived), 0
    yield "submitted_known", n, k, 0
    if sid == PENDING:
        assert sum(row["entry"] == "pending" for row in rows) == 1
        yield "submitted_including_pending", n + 1, k, 1
    elif sid == PROJECTION:
        beihang = next(row for row in known if row["project"] == "北航计算机")
        assert beihang["archive_entry"] == "" and beihang["entry"] == "yes"
        yield "archive_plus_recovered_positive_only", len(archived) + 1, k, 0
        for recovered_failures in range(1, n - k):
            yield "partial_negative_recovery", k + recovered_failures, k, 0
        yield "if_harbin_and_shenzhen_both_submitted", n + 1, k, 0
    elif sid == LAB:
        by_route = {row["entry"]: row for row in rows if row["role"] == "lab_route"}
        assert len(by_route) == 2
        yield "including_beihang_lab", n + 1, k + 1, 0
        yield "including_ustc_lab", n + 1, k, 0
        yield "including_both_lab_routes", n + 2, k + 1, 0
        yield "counting_ustc_lab_interview_as_entry", n + 2, k + 2, 0


def sigmoid(eta):
    return 1 / (1 + exp(-eta))


def from_saved_fit(model, prob, matrix, coefficients):
    logits, count_slopes = [], []
    for name in ("profile", "actions"):
        row = model[name]
        features = matrix[row["sid"], row["phase"]]
        fit = coefficients[row["fold"], name]
        assert isclose(float(features["log_n"]), log(int(row["n"])), abs_tol=1e-10)
        eta = float(fit["intercept"]) + fsum(
            float(fit[column]) * float(features[column])
            for column in fit if column in features and fit[column]
        )
        assert isclose(sigmoid(eta), float(row[prob]), abs_tol=1e-10)
        logits.append(eta)
        count_slopes.append(float(fit["log_n"]))
    return logits, count_slopes


def rescore(sid, model_version, model, prob, old_gain, case_rows, matrix, coefficients):
    ref, alt = model["profile"], model["actions"]
    p, q = float(ref[prob]), float(alt[prob])
    assert p != q
    failure_gain = log1p(-q) - log1p(-p)
    entry_gain = log(q) - log(p)
    threshold = -failure_gain / (entry_gain - failure_gain)
    archive_n, archive_k = int(ref["n"]), int(ref["k"])
    logits, count_slopes = from_saved_fit(model, prob, matrix, coefficients)
    for case, n, observed_k, pending in case_rows:
        shift = log(n / archive_n)
        adjusted_p, adjusted_q = (
            sigmoid(eta + slope * shift) for eta, slope in zip(logits, count_slopes, strict=True)
        )
        for k in range(observed_k, observed_k + pending + 1):
            gain = loss(k, n, p) - loss(k, n, q)
            assert isclose(gain, (k * entry_gain + (n - k) * failure_gain) / n, abs_tol=1e-12)
            if case == "archived":
                assert (n, k) == (int(ref["n"]), int(ref["k"]))
                assert isclose(gain, float(alt[old_gain]), abs_tol=1e-9)
            yield dict(source_id=sid, phase="pre", model_version=model_version, group=ref["group"],
                       panel=ref["panel"], fold=ref["fold"], case=case, n=n, k=k,
                       pending=pending, p_profile=p, p_actions=q, gain=gain, equal_loss_rate=threshold,
                       first_k_at_or_above_threshold=ceil(n * threshold),
                       p_profile_updated_n=adjusted_p, p_actions_updated_n=adjusted_q,
                       gain_updated_n=loss(k, n, adjusted_p) - loss(k, n, adjusted_q),
                       gain_updated_n_archive_rate=(loss(archive_k, archive_n, adjusted_p)
                                                    - loss(archive_k, archive_n, adjusted_q)))


def run(out):
    supplied = read(PROJECTS, "|")
    ids = {row["source_id"] for row in supplied}
    docs = {doc["source_id"]: doc for doc in map(json.loads, SOURCES.open(encoding="utf-8"))
            if doc["source_id"] in ids}
    projects = list(anchor_rows(supplied, docs))
    context = list(anchor_rows(read(CONTEXT, "|"), docs))
    assert len({(row["source_id"], row["start"]) for row in projects}) == len(projects)
    assert all(row["entry"] in {"", "yes", "no", "pending"} for row in projects)
    for sid in ids:
        offsets = [row["start"] for row in projects if row["source_id"] == sid]
        assert offsets == sorted(offsets)

    ledger = {row["application_id"]: row for row in read(LEDGER)
              if row["stage"] == "pre" and bool(ids.intersection(json.loads(row["source_docs"])))}
    with WIDE.open(newline="", encoding="utf-8-sig") as stream:
        wide = {row["application_id"]: row for row in DictReader(stream)}

    crosswalk = defaultdict(list)
    for row in projects:
        event_id = row["event_id"]
        previous = ledger.get(event_id)
        if previous:
            assert json.loads(previous["source_docs"]) == [row["source_id"]]
            assert int(previous["y"]) == {"yes": 1, "no": 0}[row["entry"]]
        original = wide[event_id] if event_id else {}
        crosswalk[row["source_id"]].append(
            row | dict(archive_entry=int(previous["y"]) if previous else "",
                       wide_school=original.get("school", ""),
                       wide_entry=original.get("activity_entry_value", ""),
                       wide_disposition=original.get("endpoint_reason", "")))
    assert {row["event_id"] for rows in crosswalk.values() for row in rows
            if row["archive_entry"] != ""} == set(ledger)

    state_crosswalk = []
    with sqlite3.connect(DATABASE.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        for row in crosswalk[PROJECTION]:
            claims = dict(db.execute(
                """SELECT field, value FROM application_state_claims
                   WHERE application_id = ? AND basis LIKE 'direct:%'
                     AND field IN ('initial_screen', 'assessment_available')""",
                (row["event_id"],),
            ))
            assert claims["assessment_available"] == row["entry"]
            state_crosswalk.append(dict(event_id=row["event_id"], project=row["project"], **claims,
                                        entry_export=row["wide_entry"], school_export=row["wide_school"],
                                        disposition=row["wide_disposition"]))

    matches = points()
    revisions = defaultdict(dict)
    for row in read(REVISED):
        if row["sid"] in ids and row["phase"] == "pre" and row["name"] in {"profile", "actions"}:
            revisions[row["sid"]][row["name"]] = row
    versions = [
        ("frozen", "p", "gain", FROZEN_MATRIX, FROZEN_COEFFICIENTS, None),
        ("work_lead_revision", "p_new", "gain_new", REVISED_MATRIX, REVISED_COEFFICIENTS, "work_lead"),
    ]
    fits = {}
    for version, prob, gain, matrix_path, coefficients_path, fit_version in versions:
        matrix = {(row["sid"], row["phase"]): row for row in read(matrix_path)}
        coefficients = {
            (row["fold"], row["name"]): row for row in read(coefficients_path)
            if row["ctrl"] == "usual" and row["C"] == "1" and row.get("version") == fit_version
        }
        fits[version] = prob, gain, matrix, coefficients
    scores = []
    for sid, rows in crosswalk.items():
        old, new = matches[sid, "pre"], revisions[sid]
        for field in ("n", "k", "panel", "fold", "group", "person"):
            assert len({version[name][field] for version in (old, new)
                        for name in ("profile", "actions")}) == 1
        case_rows = list(cases(sid, rows))
        for version, model in (("frozen", old), ("work_lead_revision", new)):
            prob, gain, matrix, coefficients = fits[version]
            scores.extend(rescore(sid, version, model, prob, gain, case_rows, matrix, coefficients))

    out.mkdir(parents=True, exist_ok=False)
    write(out / "project_crosswalk.csv", [row for rows in crosswalk.values() for row in rows])
    write(out / "state_crosswalk.csv", state_crosswalk)
    write(out / "context.csv", context)
    write(out / "scores.csv", scores)
    paths = (SOURCES, PRED, REVISED, LEDGER, WIDE, DATABASE, PROJECTS, CONTEXT, Path(__file__).resolve(),
             FROZEN_MATRIX, FROZEN_COEFFICIENTS, REVISED_MATRIX, REVISED_COEFFICIENTS,
             HERE.parent / "scope_reconstruction/replay.py", HERE.parent / "denominator_followup/compare.py")
    inputs = {path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest() for path in paths}
    (out / "inputs.json").write_text(json.dumps(inputs, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
