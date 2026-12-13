"""Recover the next fixed author-list batch with checks against frozen sources."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path

from replay import HERE, STATES, feasible_counts, grouped, read, write

EXTENSION = HERE / "extension"
ROOT = HERE.parents[4]
QUEUE = HERE.parent / "report_layers/locked/queue.csv"
SOURCES = ROOT / "data/sources"


def psv(name):
    with (EXTENSION / f"{name}.psv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="|"))
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"Malformed row in {name}")
    return rows


def find(text, anchor, start, end):
    if not anchor:
        return ""
    pos = text.find(anchor, start, end)
    if pos < 0 or text.find(anchor, pos + 1, end) >= 0:
        raise ValueError(f"Missing or ambiguous anchor: {anchor!r}")
    return pos


def outside(text, anchor, start, end):
    if not anchor:
        return ""
    pos = find(text[:start] + text[end:], anchor, 0, len(text) - end + start)
    return pos if pos < start else pos + end - start


def admissible(entry, started):
    return {(e, a) for e, a in STATES if entry in ("?", str(e)) and started in ("?", str(a))}


def verify_queue():
    ranked = read(QUEUE)
    selected = {row["source_id"]: row for row in ranked if 8 <= int(row["order"]) <= 17}
    choices = {row["source"]: row for row in psv("dispositions")}
    if selected.keys() != choices.keys():
        raise ValueError("The disposition list differs from the frozen ranks 8 to 17")
    for source, row in selected.items():
        if row["order"] != choices[source]["order"]:
            raise ValueError(source)
    return selected, choices


def data(path, selected):
    with path.open(encoding="utf-8") as stream:
        return [row for line in stream if (row := json.loads(line))["thread_id"] in selected]


def measure(articles, selected, choices, links):
    scopes = {row["scope"]: row for row in psv("scopes")}
    records = []
    for item in psv("items"):
        scope = scopes[item["scope"]]
        source = scope["source"]
        doc = articles[source]
        text = doc["text"]
        start = find(text, scope["begin"], 0, len(text))
        stop = find(text, scope["end"], start + len(scope["begin"]), len(text))
        pos = find(text, item["anchor"], start, stop)
        section = outside(text, item["section"], start, stop)
        evidence = outside(text, item["evidence"], start, stop)
        strict_e = item["body_e"] or item["table_e"]
        strict_a = item["body_a"] or item["table_a"]
        if (item["body_e"] or item["body_a"]) and evidence == "":
            raise ValueError(f"Missing primary evidence: {item}")
        if item["use"] == "formal":
            before = admissible(item["table_e"], item["table_a"])
            after = admissible(strict_e, strict_a)
            if not after or not after <= before:
                raise ValueError(f"Contradictory or impossible states: {item}")
        family = selected[source]["family"]
        records.append(dict(**item, source_id=source, family=family,
                            dependence_group=links.get(family, family),
                            rank=choices[source]["order"], prior=selected[source]["prior"],
                            phase=scope["phase"], scope_status=scope["scope_status"],
                            source_sha=doc["sha"], table_start=pos, table_end=pos + len(item["anchor"]),
                            section_start=section, section_end="" if section == "" else section + len(item["section"]),
                            evidence_start=evidence, evidence_end="" if evidence == "" else evidence + len(item["evidence"]),
                            strict_e=strict_e, strict_a=strict_a, expanded=int(section != "")))
    if len({(r["scope"], r["target"]) for r in records}) != len(records):
        raise ValueError("Duplicate paths within a scope")
    if {r["source_id"] for r in records} != {source for source, row in choices.items()
                                            if row["decision"] != "no_application_list"}:
        raise ValueError("An included source has no matrix rows")
    return records


def summary(records):
    rows = []
    for scope, current in [*sorted(grouped(records, "scope").items()), ("all", records)]:
        for layer in ("table", "strict"):
            fields = layer + "_e", layer + "_a"
            feasible = feasible_counts(current, *fields)
            rows.append(dict(scope=scope, layer=layer, rows=len(current),
                             joint_known=sum(len(admissible(*(r[f] for f in fields))) == 1 for r in current),
                             entry_low=min(t[0] for t in feasible), entry_high=max(t[0] for t in feasible),
                             start_low=min(t[2] for t in feasible), start_high=max(t[2] for t in feasible),
                             expanded=sum(r["expanded"] for r in current)))
    return rows


def main(output):
    selected, choices = verify_queue()
    articles = {r["source_id"]: r for r in data(SOURCES / "articles.jsonl", selected)}
    for source, row in selected.items():
        if articles[source]["sha"] != row["source_sha"]:
            raise ValueError(f"Source changed after selection: {source}")
    links = {}
    link_evidence = []
    for link in psv("linked_sources"):
        source, linked = link["source"], link["linked_source"]
        pair = (selected[source]["family"], selected[linked]["family"])
        shared = "+".join(sorted(pair))
        links.update(dict.fromkeys(pair, shared))
        body = articles[source]["text"]
        pos = find(body, link["anchor"], 0, len(body))
        link_evidence.append(dict(**link, start=pos, end=pos + len(link["anchor"]),
                                  source_sha=articles[source]["sha"], sensitivity_group=shared))

    records = measure(articles, selected, choices, links)
    main_rows = [r for r in records if r["use"] == "formal" and r["scope_status"] == "main"]
    activity_rows = [r for r in records if r["use"] == "formal"]
    comments = [dict(source_id=r["source_id"], thread_id=r["thread_id"], source_sha=r["sha"],
                     author_marker=json.loads(r["meta"])["speaker_metadata"]["is_author"], used=0)
                for r in data(SOURCES / "comments.jsonl", selected)]
    paths = [QUEUE, SOURCES / "articles.jsonl", SOURCES / "comments.jsonl", *sorted(EXTENSION.glob("*.psv"))]
    output.mkdir(parents=True)
    for name, table in (("matrix", records), ("formal", main_rows), ("including_activity", activity_rows),
                        ("coverage", summary(main_rows)), ("comments", comments), ("links", link_evidence)):
        write(output / f"{name}.csv", table)
    (output / "measure.json").write_text(json.dumps(dict(
        screened=len(selected), measured=len({r["source_id"] for r in records}),
        selected_comments=len(comments), row_uses=Counter(r["use"] for r in records),
        input_hashes={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in paths},
    ), ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
