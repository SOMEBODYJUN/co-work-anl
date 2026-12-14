"""Measure the fourth reporting panel and check sensitivity to endpoint and source."""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from math import exp, log
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "report_calibration"))
from measure import load_sources, read
from profile import EXTENSION, aggregate, intervals, scope_margins, slope, source

ROOT = HERE.parents[4]


def find_unique(text, excerpt, start=0, end=None):
    if not excerpt:
        return "", ""
    if end is None:
        end = len(text)
    offset = text.find(excerpt, start, end)
    if offset < 0 or text.find(excerpt, offset + 1, end) >= 0:
        raise ValueError(f"Expected one exact anchor in the relevant section: {excerpt!r}")
    return offset, offset + len(excerpt)


def measure():
    queue = {r["rank"]: r for r in read(HERE / "locked/queue.csv")}
    dispositions = read(HERE / "dispositions.psv", "|")
    if Counter(row["rank"] for row in dispositions) != Counter(queue.keys()):
        raise ValueError("Expected exactly one review for every candidate")
    included = {row["rank"] for row in dispositions if row["decision"] == "include"}
    scopes = {r["scope"]: r for r in read(HERE / "scopes.psv", "|")}
    docs = load_sources(ROOT / "data/sources/articles.jsonl")
    comments = load_sources(ROOT / "data/sources/comments.jsonl")
    threads = {row["source_id"] for row in queue.values()}
    thread_ids = [dict(source_id=key, thread=doc["thread_id"], sha=doc["sha"])
                  for key, doc in comments.items() if doc["thread_id"] in threads]
    rows = read(HERE / "observations.psv", "|")
    if included != {row["rank"] for row in rows}:
        raise ValueError("Reviewed scope differs from observations")
    if len({(row["scope"], row["target"]) for row in rows}) != len(rows):
        raise ValueError("A path appears twice in the same scope")
    for r in rows:
        q = queue[r["rank"]]
        d = docs[q["source_id"]]
        if d["sha"] != q["sha"]:
            raise ValueError(f"Source revision changed: {q['source_id']}")
        r.update(source_id=q["source_id"], sha=q["sha"], family=q["family"], prior=q["prior"])
        scope = scopes[r["scope"]]
        scope_start, _ = find_unique(d["text"], scope["start_marker"])
        scope_end, _ = find_unique(d["text"], scope["end_marker"])
        start, end = find_unique(d["text"], r["listed"], scope_start, scope_end)
        r.update(listed_start=start, listed_end=end, scope_start=scope_start, scope_end=scope_end)
        for field in ("heading", "content", "source_evidence"):
            start, end = find_unique(d["text"], r[field])
            r.update({f"{field}_start": start, f"{field}_end": end})
        if r["start"] == "1" and not r["source_evidence"]:
            raise ValueError(f"Opening an assessment needs an anchor: {r['target']}")
        if r["entry"] == "0" and r["camp_participation"] != "0":
            raise ValueError(f"Participation without an entry in formal frame: {r['target']}")
    return rows, thread_ids


def project_scopes(rows, observation, detail):
    return scope_margins([dict(row, expanded=int(bool(row[detail]))) for row in rows],
                         "scope", "entry", observation, "family")


@lru_cache(maxsize=None)
def support_size(margin):
    return len(source.support(*margin[:3]))


def output_summary(panel, scopes, odds, omitted=""):
    lo, hi = intervals(scopes, log(odds))
    slope_low, slope_high = aggregate(scopes, lambda margin: slope(*margin))
    return dict(panel=panel, dropped_family=omitted, scopes=len(scopes),
                families=len({family for family, _ in scopes.values()}),
                informative_always=sum(all(support_size(m) > 1 for m in margins)
                                      for _, margins in scopes.values()),
                informative_possible=sum(any(support_size(m) > 1 for m in margins)
                                         for _, margins in scopes.values()),
                slope_low=str(slope_low), slope_high=str(slope_high),
                odds=odds, gain_low=lo, gain_high=hi)


def analyze(output):
    output.mkdir(parents=True, exist_ok=True)
    rows, comments = measure()
    source.write(output / "matrix.csv", rows)
    source.write(output / "comment_ids.csv", comments)
    coverage = []
    for scope, group in sorted(source.grouped(rows, "scope").items()):
        coverage.append(dict(scope=scope, family=group[0]["family"], paths=len(group),
                             table_joint=sum("?" not in (r["table_entry"], r["table_start"]) for r in group),
                             strict_joint=sum("?" not in (r["entry"], r["start"]) for r in group),
                             participation_joint=sum("?" not in (r["entry"], r["camp_participation"]) for r in group),
                             headings=sum(bool(r["heading"]) for r in group),
                             project_content=sum(bool(r["content"]) for r in group)))
    source.write(output / "coverage.csv", coverage)

    learn = [r for r in source.read(source.PRIOR)
             if r["scope"] not in source.TRAIN_EXCLUSIONS and "?" not in (r["entry"], r["start"])]
    train = scope_margins(learn, "slice", "entry", "start", "family")
    odds_set = (1, 2, exp(source.fit([m[0] for _, m in train.values()])))
    old = scope_margins([r for r in source.read(source.TRANSFER) if r["use"] == "formal"],
                        "scope", "strict_e", "strict_a", "family")
    old.update(scope_margins(source.read(EXTENSION), "scope", "strict_e", "strict_a", "dependence_group"))
    previous_panel = HERE.parent / "report_calibration/fresh/measured/formal.csv"
    old.update(scope_margins(source.read(previous_panel), "scope", "strict_e", "strict_a", "family"))

    current = project_scopes(rows, "start", "heading")
    group_set = {family for family, _ in current.values()}
    if set(current) & set(old) or group_set & {family for family, _ in old.values()}:
        raise ValueError("Duplicate source or scope in the transfer panel")
    all_scopes = {**old, **current}
    panels = dict(new_strict_headings=current, new_strict_project_content=project_scopes(rows, "start", "content"),
                  new_camp_participation_headings=project_scopes(rows, "camp_participation", "heading"),
                  old_pooled=old, pooled_with_new_strict_headings=all_scopes)
    summaries, contributions, margins_report = [], [], []
    for name, scopes in panels.items():
        for odds in odds_set:
            summaries.append(output_summary(name, scopes, odds))
            if name in ("new_strict_headings", "pooled_with_new_strict_headings"):
                for group in sorted({family for family, _ in scopes.values()}):
                    outside = {k: v for k, v in scopes.items() if v[0] != group}
                    summaries.append(output_summary(name, outside, odds, group))
            if name.startswith("new_"):
                for scope, value in scopes.items():
                    report = output_summary(name, {scope: value}, odds)
                    contributions.append(dict(scope=scope, family=value[0], **report))
        if name.startswith("new_"):
            for scope, (family, margins) in scopes.items():
                for n, m, k, x in margins:
                    margins_report.append(dict(panel=name, scope=scope, family=family,
                                               entry=n, detailed=m, opened=k, common=x,
                                               gain_at_odds_two=source.gain(n, m, k, x, log(2))))
    source.write(output / "scores.csv", summaries)
    source.write(output / "scopes.csv", contributions)
    source.write(output / "margins.csv", margins_report)

    followup = []
    for i, row in enumerate(rows):
        if (row["scope"], row["entry"], row["start"]) not in (
                ("NUM_S", "1", "?"), ("BAS_S", "1", "?")):
            continue
        for state in ("0", "1"):
            update = dict(row, start=state)
            revised = project_scopes(rows[:i] + [update] + rows[i + 1:], "start", "heading")
            low, high = intervals(revised, log(2))
            followup.append(dict(scope=row["scope"], source_id=row["source_id"], target=row["target"],
                                 opened_if_confirmed=state, gain_low=low, gain_high=high))
    source.write(output / "followup.csv", followup)
    inputs = [source.PRIOR, source.TRANSFER, EXTENSION, previous_panel, HERE / "locked/queue.csv",
              HERE / "dispositions.psv", HERE / "scopes.psv", HERE / "observations.psv",
              ROOT / "data/sources/articles.jsonl", ROOT / "data/sources/comments.jsonl"]
    (output / "run.json").write_text(json.dumps(dict(
        scipy=source.scipy_version, odds=odds_set,
        inputs={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in inputs}),
        ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    analyze(cli.parse_args().output)
