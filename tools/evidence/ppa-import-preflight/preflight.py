#!/usr/bin/env python3
"""Inventory committed PPA assets without importing or changing either tree."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def inventory(repo, commit):
    entries = []
    for row in git(repo, "ls-tree", "-rz", commit).split(b"\0"):
        if not row:
            continue
        metadata, name = row.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        if kind != "blob":
            raise ValueError("Non-blob entry requires an explicit migration policy")
        entries.append({"path": name.decode(), "mode": mode, "git_blob": oid})
    output = io.BytesIO(subprocess.run(
        ["git", "-C", str(repo), "cat-file", "--batch"], check=True,
        input="".join(e["git_blob"] + "\n" for e in entries).encode(),
        stdout=subprocess.PIPE).stdout)
    content = {}
    for entry in entries:
        oid, kind, size = output.readline().decode().split()
        if oid != entry["git_blob"] or kind != "blob":
            raise ValueError("Unexpected Git object response")
        raw = output.read(int(size))
        if len(raw) != int(size) or output.read(1) != b"\n":
            raise ValueError("Incomplete Git object")
        entry.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        content[entry["path"]] = raw
    return entries, content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--source-ref", default="refs/remotes/origin/main")
    parser.add_argument("--target-ref", default="refs/remotes/origin/rebuild/research-v2")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    for repo, expected in ((args.source, "https://github.com/SOMEBODYJUN/ppa.git"),
                           (args.target, "https://github.com/SOMEBODYJUN/co-work-anl.git")):
        if git(repo, "remote", "get-url", "origin").decode().strip() != expected:
            raise ValueError("Unexpected repository origin")
    if git(args.source, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Complete source ancestry before comparing branches")
    source_head = git(args.source, "rev-parse", args.source_ref).decode().strip()
    target_head = git(args.target, "rev-parse", args.target_ref).decode().strip()
    files, content = inventory(args.source, source_head)
    graph = json.loads(content["research/graph.json"])
    nodes, edges = graph["nodes"], graph["edges"]
    node_ids = [n["id"] for n in nodes]
    edge_ids = [e["id"] for e in edges]
    assert len(node_ids) == len(set(node_ids)), "Duplicate source node IDs"
    assert len(edge_ids) == len(set(edge_ids)), "Duplicate source edge IDs"
    assert all(set(e["inputs"] + [e["output"]]) <= set(node_ids) for e in edges), "Dangling endpoints"
    ledger = content["CLAIMS.md"].decode()
    headings = re.findall(r"^## (C\d+[^\n]*)", ledger, re.M)
    states = re.findall(r"^- \*\*Status\*\*[：:]\s*`([^`]+)`", ledger, re.M)
    assert len(headings) == len(states), "Claim versions need individual status fields"
    checklist = content["research/audit/DD2_ACCEPTANCE_CHECKLIST.md"].decode()
    tasks = re.findall(r"^- \[([ x])\] `([A-Z0-9.]+)`", checklist, re.M)
    registry_raw = git(args.target, "show", target_head + ":research/registry.json")
    registry = json.loads(registry_raw)
    target_ids = {o["object_id"] for o in registry["objects"]}
    branches = []
    for row in git(args.source, "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/origin/").decode().splitlines():
        ref, commit = row.split()
        if ref.endswith("/HEAD") or ref == "refs/remotes/origin/main":
            continue
        comparison = subprocess.run(["git", "-C", str(args.source), "merge-base", "--is-ancestor", commit, source_head])
        if comparison.returncode not in (0, 1):
            raise ValueError("Cannot determine branch ancestry")
        left, right = map(int, git(args.source, "rev-list", "--left-right", "--count", source_head + "..." + commit).split())
        branches.append({
            "ref": ref, "commit": commit,
            "is_ancestor_of_main": comparison.returncode == 0,
            "main_only_commits": left, "branch_only_commits": right,
            "branch_only_log": git(args.source, "log", "--format=%H %s", source_head + ".." + commit).decode().splitlines(),
            "patch_equivalence": git(args.source, "cherry", source_head, commit).decode().splitlines(),
        })
    result = {
        "schema": "ppa-import-preflight/1",
        "scope": "Committed-source inventory and structural comparison only; no mathematical revalidation or formal registration.",
        "source": {"remote": "https://github.com/SOMEBODYJUN/ppa.git", "ref": args.source_ref, "commit": source_head, "branches": branches},
        "target": {"remote": "https://github.com/SOMEBODYJUN/co-work-anl.git", "ref": args.target_ref, "commit": target_head,
                   "registry_sha256": hashlib.sha256(registry_raw).hexdigest(), "registry_schema": registry["schema"],
                   "objects": len(registry["objects"]), "materials": len(registry["materials"]), "edge_files": len(registry["edge_files"])},
        "summary": {
            "files": len(files), "bytes": sum(f["bytes"] for f in files),
            "top_level_files": dict(sorted(Counter(f["path"].split("/")[0] for f in files).items())),
            "claim_versions": len(headings), "claim_source_statuses": dict(sorted(Counter(states).items())),
            "graph_schema": graph["schema"], "nodes": len(nodes), "edges": len(edges),
            "conjunctive_edges_with_multiple_inputs": sum(len(e["inputs"]) > 1 for e in edges),
            "maximum_inputs": max(len(e["inputs"]) for e in edges),
            "relations": dict(sorted(Counter(e["relation"] for e in edges).items())),
            "node_source_statuses": dict(sorted(Counter(n.get("evidence_status", "<missing>") for n in nodes).items())),
            "distinct_free_text_edge_statuses": len({e["status"] for e in edges}),
            "unprefixed_node_id_collisions": sorted(set(node_ids) & target_ids),
            "proposed_prefixed_node_id_collisions": sorted({"ppa/" + n for n in node_ids} & target_ids),
            "dd2_checklist": {"checked": sum(s == "x" for s, _ in tasks), "unchecked": sum(s == " " for s, _ in tasks),
                              "first_unchecked": next((name for state, name in tasks if state == " "), None)},
        },
        "files": files,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"source_commit": source_head, "target_commit": target_head, **result["summary"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
