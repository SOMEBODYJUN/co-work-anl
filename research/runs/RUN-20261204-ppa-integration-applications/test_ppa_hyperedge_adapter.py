#!/usr/bin/env python3

import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "artifacts"))
from ppa_hyperedge_adapter import ContractError, adapt_edge


GRAPH = json.loads((Path(__file__).parents[2] / "graph.json").read_text(encoding="utf-8"))


class AdapterContractTests(unittest.TestCase):
    def test_preserves_conjunctive_scope_and_navigation_boundary(self):
        record = adapt_edge(GRAPH, "E03")
        self.assertEqual(record["premises_mode"], "ALL")
        self.assertEqual([item["object_id"] for item in record["premises"]], ["R01", "CMP", "LOC"])
        self.assertIn("局部 J", record["conditions"]["scope"])
        self.assertEqual(record["translation"]["level"], "navigation-only")
        self.assertEqual(record["translation"]["formal_promotion"], "blocked")

    def test_missing_scope_is_rejected(self):
        graph = copy.deepcopy(GRAPH)
        edge = next(item for item in graph["edges"] if item["id"] == "E03")
        del edge["scope"]
        with self.assertRaises(ContractError):
            adapt_edge(graph, "E03")

    def test_relation_change_is_rejected_when_pinned(self):
        graph = copy.deepcopy(GRAPH)
        edge = next(item for item in graph["edges"] if item["id"] == "E05")
        self.assertEqual(edge["relation"], "conditional")
        edge["relation"] = "implies"
        with self.assertRaises(ContractError):
            adapt_edge(graph, "E05", expected_relation="conditional")

    def test_missing_status_is_rejected(self):
        graph = copy.deepcopy(GRAPH)
        edge = next(item for item in graph["edges"] if item["id"] == "E05")
        del edge["status"]
        with self.assertRaises(ContractError):
            adapt_edge(graph, "E05")


if __name__ == "__main__":
    unittest.main()
