"""Translate sourced schedule incompatibilities to bounded integer capacity."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "joint_followup/options"))
from retrieve import corpus


def read(name, delimiter="\t"):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def max_retained(names, edges):
    """Return the number and all maximizers using a solver and an exact small-graph check."""
    edges = sorted(edges)
    if not edges:
        return len(names), [names]
    values = np.array([[int(name in edge) for name in names] for edge in edges])
    answer = milp(-np.ones(len(names)), integrality=np.ones(len(names)),
                  bounds=Bounds(0, 1), constraints=LinearConstraint(values, 0, 1))
    if not answer.success:
        raise RuntimeError(answer.message)
    optimum = sum(round(x) for x in answer.x)
    best = []
    for size in range(len(names), -1, -1):
        best = [group for group in combinations(names, size) if all(
            not (a in group and b in group) for a, b in edges)]
        if best:
            break
    if len(best[0]) != optimum:
        raise ValueError("Integer optimization and exact check disagree.")
    return optimum, best


def new_evidence(rows, episodes, docs):
    anchors = []
    for row in rows:
        text = row["evidence"]
        if not text:
            continue
        doc_id = row.get("source_id") or episodes[row["episode"]]["source_id"]
        doc = docs[doc_id]
        occurrences = []
        left = doc["text"].find(text)
        while left != -1:
            occurrences.append([left, left + len(text)])
            left = doc["text"].find(text, left + 1)
        if not occurrences:
            raise ValueError((doc_id, text))
        anchors.append(dict(source_id=doc_id, sha256=doc["sha"],
                            positions=json.dumps(occurrences, separators=(",", ":")), evidence=text))
    return anchors


def replay(out):
    docs, ids, _, _ = corpus()
    episodes = {row["id"]: row for row in read("episodes.tsv")}
    nodes = read("nodes.tsv")
    relations = read("relations.tsv")
    controls = read("controls.tsv")
    candidates = read("locked/candidates.csv", ",")
    coverage = []
    decisions = []
    reorders = []
    for ep, definition in episodes.items():
        source_id = definition["source_id"]
        block = [r for r in nodes if r["episode"] == ep]
        names = tuple(row["node"] for row in block)
        if len(names) != len(set(names)):
            raise ValueError(f"Duplicate node in {ep}")
        rel = {tuple(sorted((r["left"], r["right"]))): r for r in relations if r["episode"] == ep}
        if set(rel) != {tuple(sorted(x)) for x in combinations(names, 2)}:
            raise ValueError(f"Some within-event pairs have no recorded interpretation in {ep}")
        first = {k for k, v in rel.items() if v["evidence_level"] == "direct"}
        after = first | {k for k, v in rel.items() if v["after_recheck"] == "direct"}
        contextual = after | {k for k, v in rel.items() if v["evidence_level"] == "context"}
        open_pairs = sorted(set(rel) - contextual)
        started = tuple(r["node"] for r in block if r["started"] == "1")
        resolved = []
        drops = []
        admissible_caps = []
        for extra in product((False, True), repeat=len(open_pairs)):
            taken = {k for k, present in zip(open_pairs, extra) if present}
            edges = contextual | taken
            observed, best = max_retained(names, edges)
            admissible_caps.append(observed)
            accepted = len(edges) >= int(definition["min_context_edges"])
            # Compare an approved adjustment that clears *all* reported clashes involving a node.
            for name in names:
                new_best, _ = max_retained(names, {pair for pair in edges if name not in pair})
                if accepted:
                    drops.append((name, new_best - observed))
            if accepted:
                resolved.append(observed)
            decisions.append(dict(episode=ep, context_accepted=int(accepted), completed_unknown_edges="|".join(
                "+".join(pair) for pair in sorted(taken)), max_retained=observed,
                maximal_schedules="|".join("+".join(group) for group in best)))
        for name in names:
            gains = [gain for node, gain in drops if node == name]
            reorders.append(dict(episode=ep, node=name, min_gain=min(gains), max_gain=max(gains)))
        coverage.append(dict(episode=ep, source_id=source_id, family=ids[source_id]["family"],
                             scope=definition["scope"], invited=len(names),
                             confirmed_started=len(started),
                             explicit_not_started=sum(r["started"] == "0" for r in block),
                             first_direct_cap=max_retained(names, first)[0],
                             rechecked_direct_cap=max_retained(names, after)[0],
                             contextual_cap_min=min(resolved), contextual_cap_max=max(resolved),
                             cap_without_group_minimum=max(admissible_caps), pair_unknown=len(open_pairs)))
    read_threads = {r["source_id"] for r in episodes.values()} | {r["source_id"] for r in controls}
    comments = Counter(doc["thread_id"] for doc in docs.values()
                       if doc["kind"] == "comment" and doc["thread_id"] in read_threads)
    out.mkdir(parents=True, exist_ok=True)
    write(out / "capacity.csv", coverage)
    write(out / "schedules.csv", decisions)
    write(out / "hypothetical_reschedule.csv", reorders)
    write(out / "evidence.csv", new_evidence(nodes + relations + controls, episodes, docs))
    write(out / "sources_reviewed.csv", [
        dict(source_id=key, family=ids[key]["family"], comments=comments[key]) for key in sorted(read_threads)])
    tracked = ("episodes.tsv", "nodes.tsv", "relations.tsv", "controls.tsv", "locked/candidates.csv")
    summary = dict(
        candidate_sources=len(candidates), candidate_families=len({r["family"] for r in candidates}),
        outside_prior_b=sum(r["prior_b"] == "0" for r in candidates),
        source_articles_read=len(read_threads), associated_comments=sum(comments.values()),
        measured_episodes=len(episodes), measured_families=len({r["family"] for r in coverage}),
        nodes=len(nodes), enrolled_pair_comparisons=len(relations),
        upper_caps={key: sum(r[key] for r in coverage)
                    for key in ("first_direct_cap", "rechecked_direct_cap", "contextual_cap_min",
                                "contextual_cap_max", "cap_without_group_minimum")},
        algorithm=dict(scipy=scipy.__version__, numpy=np.__version__),
        inputs={key: sha256((HERE / key).read_bytes()).hexdigest() for key in tracked},
    )
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    replay(parser.parse_args().output)
