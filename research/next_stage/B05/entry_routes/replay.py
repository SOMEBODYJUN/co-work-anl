"""Compare summer-camp and assessment entry using the same saved predictions."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from math import isclose, log
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scope_reconstruction"))
from replay import PRED, ROOT, SOURCES, loss, points, read, write

PROJECTS = HERE / "projects.psv"
CONTEXT = HERE / "context.psv"
UPDATED = HERE.parents[1] / "B00/roles/per_phase.csv"
LEDGER = ROOT / "research/B/20261213_quant_study/joint_followup/structure/transfer/results/ledger.csv"
CROSS = "ZH-BE1810BBE8"
LIST = "ZH-D0F494F9CA"


def anchor(doc, quote):
    assert doc["text"].count(quote) == 1, (doc["source_id"], quote)
    start = doc["text"].index(quote)
    return dict(source_sha=doc["sha"], start=start, end=start + len(quote))


def counts(rows, include_alternate=False):
    return len(rows), sum(row["camp_entry"] == "yes" or
                          (include_alternate and row["alternate"] == "alternate_exam")
                          for row in rows)


def scopes(sid, projects, archive_n, archive_k, row_audit):
    submitted = [row for row in projects if row["recruiting_scope"] != "not_submitted"]
    results = [("archived_project_labels", archive_n, archive_k)]
    if sid == CROSS:
        used = [row for row in row_audit if row["in_archive"]]
        assert (len(used), sum(row["archive_entry"] for row in used)) == (archive_n, archive_k)
        results.append(("archive_members_camp_only", *counts(used)))
    results.append(("reported_submitted_all_camps", *counts(submitted)))
    if sid == CROSS:
        ordinary = [row for row in submitted if row["recruiting_scope"] != "author_reported_lecture"]
        results.append(("reported_submitted_with_alternate", *counts(submitted, True)))
        results.append(("excluding_author_reported_lecture", *counts(ordinary)))
        results.append(("excluding_lecture_with_alternate", *counts(ordinary, True)))
    else:
        post_entry_scope = [row for row in submitted if row["alternate"] != "post_entry_block"]
        results.append(("only_post_entry_blocks_scenario", *counts(post_entry_scope)))
        camps = [row for row in submitted if row["recruiting_scope"] != "lab_preselection"]
        no_open_day = [row for row in camps if row["recruiting_scope"] != "open_day"]
        no_priority_camp = [row for row in no_open_day if row["recruiting_scope"] != "priority_camp"]
        results.append(("excluding_lab_preselection", *counts(camps)))
        results.append(("also_excluding_open_day", *counts(no_open_day)))
        results.append(("also_excluding_priority_camp", *counts(no_priority_camp)))
        results.append(("also_excluding_unclear_lecture", *counts(
            [row for row in no_priority_camp if row["recruiting_scope"] != "unclear_lecture"])))
        eligible_scenario = [row for row in no_open_day if row["alternate"] != "post_entry_block"]
        results.append(("open_day_and_post_entry_blocks_scenario", *counts(eligible_scenario)))
    return results


def run(out):
    projects = read(PROJECTS, "|")
    docs = {doc["source_id"]: doc for doc in map(json.loads, SOURCES.open(encoding="utf-8"))
            if doc["source_id"] in {CROSS, LIST}}
    evidence = [row | anchor(docs[row["source_id"]], row["anchor"]) for row in projects]
    assert len({(row["source_id"], row["project"]) for row in projects}) == len(projects)
    assert all(row["camp_entry"] in {"no", "yes"} or row["recruiting_scope"] == "not_submitted"
               for row in projects)
    for sid in docs:
        positions = [row["start"] for row in evidence if row["source_id"] == sid]
        assert positions == sorted(set(positions))
    context = [row | anchor(docs[row["source_id"]], row["anchor"]) for row in read(CONTEXT, "|")]

    ledger = {row["application_id"]: row for row in read(LEDGER)
              if json.loads(row["source_docs"]) == [CROSS] and row["stage"] == "summer"}
    audit = []
    for row in evidence:
        if row["source_id"] != CROSS:
            continue
        old = ledger.get(row["ledger_id"])
        audit.append(row | dict(in_archive=int(old is not None), archive_entry=int(old["y"]) if old else "",
                                archive_name=old["school"] if old else ""))
    assert {row["ledger_id"] for row in audit if row["in_archive"]} == set(ledger)

    updated = defaultdict(dict)
    for row in read(UPDATED):
        if row["sid"] in docs and row["phase"] == "summer" and row["name"] in {"profile", "actions"}:
            updated[row["sid"]][row["name"]] = row
    archived = points()
    scores = []
    for sid in (CROSS, LIST):
        first = archived[sid, "summer"]
        newer = updated[sid]
        archive_n, archive_k = int(first["profile"]["n"]), int(first["profile"]["k"])
        for model in (first, newer):
            assert all((int(row["n"]), int(row["k"])) == (archive_n, archive_k) for row in model.values())
            assert all(first[name][field] == newer[name][field] for name in model
                       for field in ("fold", "group", "person", "panel"))
        cases = scopes(sid, [row for row in evidence if row["source_id"] == sid],
                       archive_n, archive_k, audit)
        for version, pairs, prob, gain in (("frozen", first, "p", "gain"),
                                            ("work_lead_revision", newer, "p_new", "gain_new")):
            p, q = (float(pairs[name][prob]) for name in ("profile", "actions"))
            locked_gain = loss(archive_k, archive_n, p) - loss(archive_k, archive_n, q)
            assert isclose(locked_gain, float(pairs["actions"][gain]), abs_tol=1e-9)
            zero, one = log((1 - q) / (1 - p)), log(q / p)
            threshold = -zero / (one - zero)
            for case, n, k in cases:
                value = loss(k, n, p) - loss(k, n, q)
                assert isclose(value, (k * one + (n - k) * zero) / n, abs_tol=1e-12)
                scores.append(dict(source_id=sid, case=case, model_version=version, phase="summer",
                                   fold=pairs["profile"]["fold"], panel=pairs["profile"]["panel"],
                                   n=n, k=k, p_profile=p, p_actions=q, equal_loss_rate=threshold,
                                   gain=value, change_from_archive=0 if case.startswith("archived") else value - locked_gain))

    out.mkdir(parents=True, exist_ok=False)
    for name, rows in (("scores", scores), ("projects", evidence), ("archive_crosswalk", audit), ("context", context)):
        write(out / f"{name}.csv", rows)
    paths = (Path(__file__), Path(loss.__code__.co_filename), Path(points.__code__.co_filename),
             PROJECTS, CONTEXT, SOURCES, LEDGER, UPDATED, PRED)
    inputs = {path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest() for path in paths}
    (out / "inputs.json").write_text(json.dumps(inputs, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
