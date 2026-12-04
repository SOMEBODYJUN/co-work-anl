#!/usr/bin/env python3
"""Read one PPA hyperedge as a safe, navigation-only work-studio record."""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any


RELATIONS = {
    "conditional",
    "equivalence",
    "implies",
    "limits",
    "necessary",
    "open",
    "refutes",
    "sharpness",
    "sufficient",
}
REQUIRED_EDGE_FIELDS = ("id", "inputs", "output", "relation", "scope", "status")


class ContractError(ValueError):
    """Raised when a PPA edge cannot be translated without losing semantics."""


def _node_ref(node: dict[str, Any]) -> dict[str, str]:
    path, separator, anchor = node["file"].partition("#")
    if not separator or not anchor:
        raise ContractError(f"node {node['id']} has no anchored body reference")
    return {
        "object_id": node["id"],
        "label": node["label"],
        "body_ref": node["file"],
        "path": path,
        "anchor": anchor,
    }


def adapt_edge(
    graph: dict[str, Any],
    edge_id: str,
    *,
    expected_relation: str | None = None,
) -> dict[str, Any]:
    """Map a PPA edge while retaining every field needed for safe reading.

    The result deliberately remains ``navigation-only``. PPA does not carry
    the registry pins, proof snapshots, condition-payment records, or review
    verdicts used by the generic work-studio runtime.
    """

    if graph.get("schema") != "ppa-hypergraph/1":
        raise ContractError("unsupported graph schema")
    nodes = {node.get("id"): node for node in graph.get("nodes", [])}
    edges = {edge.get("id"): edge for edge in graph.get("edges", [])}
    if edge_id not in edges:
        raise ContractError(f"unknown edge {edge_id}")
    edge = edges[edge_id]
    missing = [field for field in REQUIRED_EDGE_FIELDS if field not in edge]
    if missing:
        raise ContractError(f"edge {edge_id} is missing {', '.join(missing)}")
    if not isinstance(edge["inputs"], list) or not edge["inputs"]:
        raise ContractError(f"edge {edge_id} needs a non-empty conjunctive inputs list")
    if len(edge["inputs"]) != len(set(edge["inputs"])):
        raise ContractError(f"edge {edge_id} repeats a conjunctive input")
    if edge["relation"] not in RELATIONS:
        raise ContractError(f"edge {edge_id} has an unknown relation")
    if expected_relation is not None and edge["relation"] != expected_relation:
        raise ContractError(
            f"edge {edge_id} relation changed from expected {expected_relation} "
            f"to {edge['relation']}"
        )
    if not str(edge["scope"]).strip() or not str(edge["status"]).strip():
        raise ContractError(f"edge {edge_id} needs non-empty scope and status")
    missing_nodes = [node_id for node_id in [*edge["inputs"], edge["output"]] if node_id not in nodes]
    if missing_nodes:
        raise ContractError(f"edge {edge_id} references unknown nodes: {missing_nodes}")

    premise_refs = [_node_ref(nodes[node_id]) for node_id in edge["inputs"]]
    target_ref = _node_ref(nodes[edge["output"]])
    return {
        "schema": "ppa-hyperedge-adapter/1",
        "source": {
            "graph_schema": graph["schema"],
            "graph_path": "research/graph.json",
            "edge_id": edge_id,
        },
        "premises_mode": "ALL",
        "premises": premise_refs,
        "target": target_ref,
        "relation_mode": edge["relation"],
        "conditions": {
            "scope": edge["scope"],
            "ppa_status": edge["status"],
        },
        "translation": {
            "level": "navigation-only",
            "formal_promotion": "blocked",
            "missing_fields": [
                "object_version_pin",
                "evidence_sha256",
                "joint_closing_proof",
                "remaining_obligations",
                "review_verdict",
            ],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, default=Path("research/graph.json"))
    parser.add_argument("--edge", required=True)
    parser.add_argument("--expected-relation")
    parser.add_argument("--output", type=Path, default=Path("-"))
    args = parser.parse_args()
    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    result = adapt_edge(graph, args.edge, expected_relation=args.expected_relation)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if str(args.output) == "-":
        print(rendered, end="")
    else:
        args.output.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
