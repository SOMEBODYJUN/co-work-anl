"""Storage contracts for AI ownership, not a shopping reasonableness benchmark."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from shop_search.service import load, resume, search
from test_service import FixtureProvider, entry


class AgentOwnershipTests(unittest.TestCase):
    def setUp(self):
        self.workspace = TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.directory = Path(self.workspace.name)
        self.initial = search({"need": "A fixture shopping task"}, state_dir=self.directory)
        self.run_id = self.initial["run_id"]

    def append(self, entries, **kwargs):
        return resume(self.run_id, state_dir=self.directory, entries=entries, **kwargs)

    def positive(self):
        return self.append([
            entry("c1", "candidate", {"name": "Fixture model", "variant": "CN"}),
            entry("a1", "assessment", {"status": "recommended", "summary": "An AI's fixture conclusion, not a product claim.",
                "recommended": ["c1"], "conditions": ["Only a storage contract test"]}, ["c1"], author="research-model"),
        ])

    def test_agent_positive_and_halt_conclusions_are_preserved_without_program_scoring(self):
        positive = self.positive()
        self.assertEqual(positive["decision"]["status"], "recommended")
        self.assertEqual(positive["decision"]["recommended"], ["c1"])
        self.assertEqual(positive["decision"]["author"], "research-model")
        self.assertEqual(positive["decision"]["entry_id"], "a1")
        self.assertTrue(positive["assessment_current"])
        # No evidence-count gate: the AI/human reviewer owns semantic quality.
        halt = self.append([entry("a2", "assessment", {"status": "insufficient", "summary": "The AI changed its conclusion after review.",
            "recommended": []}, ["a1"], author="review-model")])
        self.assertEqual(halt["decision"]["status"], "insufficient")
        self.assertEqual(halt["decision"]["author"], "review-model")
        self.assertEqual(halt["entries"][1]["content"], positive["entries"][1]["content"])

    def test_new_material_invalidates_display_but_preserves_old_assessment(self):
        positive = self.positive()
        updated = self.append([entry("s2", "source", {"text": "New external material"})])
        self.assertIsNone(updated["decision"])
        self.assertFalse(updated["assessment_current"])
        self.assertEqual(updated["entries"][1], positive["entries"][1])
        fresh = self.append([entry("a2", "assessment", {"status": "options", "summary": "AI revised after reading the new source",
            "recommended": ["c1"]}, ["s2", "c1"])])
        self.assertTrue(fresh["assessment_current"])
        self.assertEqual(fresh["decision"]["status"], "options")

    def test_later_queries_require_new_assessment(self):
        self.positive()
        result = resume(self.run_id, state_dir=self.directory, provider=FixtureProvider(), queries=["new query"])
        self.assertIsNone(result["decision"])
        self.assertFalse(result["assessment_current"])

    def test_ai_can_stop_with_explicit_gaps_even_if_search_plan_is_unfinished(self):
        resume(self.run_id, state_dir=self.directory, queries=["unperformed query"])
        result = self.append([entry("a1", "assessment", {"status": "insufficient", "summary": "Still needs the queued query", "recommended": []})])
        self.assertEqual(result["decision"]["status"], "insufficient")
        self.assertTrue(result["assessment_current"])
        self.assertEqual(result["pending_queries"], ["unperformed query"])

    def test_noop_resume_preserves_current_assessment(self):
        positive = self.positive()
        self.assertEqual(load(self.run_id, state_dir=self.directory), positive)
        result = resume(self.run_id, state_dir=self.directory)
        self.assertEqual(result["decision"], positive["decision"])
        self.assertEqual(result["revision"], positive["revision"])

    def test_candidate_ids_and_query_source_references_are_checked(self):
        with self.assertRaisesRegex(ValueError, "unknown candidate"):
            self.append([entry("a1", "assessment", {"status": "recommended", "summary": "Broken reference", "recommended": ["missing"]})])
        self.assertEqual(load(self.run_id, state_dir=self.directory), self.initial)
        searched = resume(self.run_id, state_dir=self.directory, provider=FixtureProvider(), queries=["explicit"])
        query_id, lead_id = searched["queries"][0]["id"], searched["leads"][0]["id"]
        source = self.append([entry("s1", "source", {"text": "AI-read original"}, [query_id, lead_id])])
        self.assertEqual(source["entries"][0]["references"], [query_id, lead_id])

    def test_v1_inputs_and_old_saved_decisions_cannot_silently_continue(self):
        with self.assertRaisesRegex(ValueError, "AI records requirements"):
            search({"need": "fixture", "risk": "high"}, state_dir=self.directory)
        path = self.directory / f"{self.run_id}.json"
        path.write_text(json.dumps({"schema_version": "1", "run_id": self.run_id,
            "decision": {"status": "recommended", "recommended": ["old-rule-result"]}}), encoding="utf-8")
        before = path.read_bytes()
        with self.assertRaisesRegex(ValueError, "v1 rule-engine report"):
            load(self.run_id, state_dir=self.directory)
        with self.assertRaisesRegex(ValueError, "v1 rule-engine report"):
            resume(self.run_id, state_dir=self.directory)
        self.assertEqual(path.read_bytes(), before)
