"""P0 control-plane tests. They use only temporary local files and no models."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import college_research as cr


class CollegeResearchControlTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.plane = cr.ControlPlane(self.root, actor="test")
        self.plane.source_create("F1", ["S1", "S1-comment-1"])
        self.plane.question_create(
            "Q1", "choose preparation under a fixed time budget",
            "Task-specific preparation may replace a generic list",
            "math undergraduates, interview stage", alternatives=["uniform list", "task-specific list"])

    def test_source_lifecycle_and_coverage_state(self):
        for target in ("reserved", "reading", "locked", "adjudicated", "consumed"):
            self.plane.source_transition("F1", target, "test transition")
        projection = self.plane.projection()
        self.assertEqual(projection["sources"]["F1"]["state"], "consumed")
        self.assertEqual(len(self.plane._events()), 7)  # question.created + source.created + five transitions
        with self.assertRaisesRegex(ValueError, "invalid source transition"):
            self.plane.source_transition("F1", "pending", "cannot move consumed directly")

    def test_exposure_is_family_bound_and_blocks_validation_manifest(self):
        self.plane.exposure_record("F1", "S1", "A_read", "used in prior A reading")
        manifest = {
            "schema": 1, "run_id": "R1", "question_id": "Q1", "purpose": "validation",
            "repo_head": "a" * 64, "repo_branch": "college-analyses",
            "source_family_ids": ["F1"], "allowed_evidence": ["S1"],
            "method": {"name": "baseline", "version": "1"}, "budget": {"chars": 1000},
            "seats": [{"role": "main_reader"}],
        }
        path = self.root / "manifest.json"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        loaded = cr.load_manifest(self.root, path)
        with self.assertRaisesRegex(ValueError, "known exposed"):
            cr.verify_manifest(self.root, loaded, self.plane.projection())
        with self.assertRaisesRegex(ValueError, "outside family"):
            self.plane.exposure_record("F1", "S2", "B_read", "wrong source")

    def test_run_manifest_and_seat_record_never_launch(self):
        manifest = {
            "schema": 1, "run_id": "R1", "question_id": "Q1", "purpose": "development",
            "repo_head": "a" * 64, "repo_branch": "college-analyses",
            "source_family_ids": ["F1"], "allowed_evidence": ["S1"],
            "method": {"name": "baseline", "version": "1"}, "budget": {"chars": 1000},
            "seats": [{"role": "main_reader"}, {"role": "independent_reader"}],
        }
        path = self.root / "manifest.json"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        loaded = cr.load_manifest(self.root, path)
        cr.verify_manifest(self.root, loaded, self.plane.projection())
        self.plane.append("run.created", "run", "R1", {**loaded, "manifest_sha256": cr.stable_digest(loaded)})
        self.plane.transition("run", "R1", "active", "start local packet")
        self.plane.append("run.seat_recorded", "run", "R1", {
            "seat": "main_reader", "agent_id": "agent-x", "model": "gpt-6.3-astra",
            "reasoning_effort": "ultra", "output_sha256": "a" * 64, "visible": ["manifest.json"]})
        row = self.plane.projection()["runs"]["R1"]
        self.assertEqual(row["state"], "active")
        self.assertEqual(row["seats"]["main_reader"]["agent_id"], "agent-x")
        self.assertFalse((self.root / "research/runs").exists())

    def test_contracts_require_reasoned_inference_and_explicit_unknowns(self):
        a = {"schema": 1, "kind": "a_read", "run_id": "R1", "source_family_id": "F1",
             "current_judgment": "background may condition the opportunity", "scope": "one gate",
             "claims": [{"claim_id": "C1", "statement": "A condition changes the observed opportunity",
                         "scope": "one person and gate", "inference_bridge": "the condition changes what the gate can observe",
                         "alternatives": ["selection may explain the difference"],
                         "counterevidence": [], "would_change": "same gate with a different condition",
                         "uncertainty": "One local account supports this explanation; evaluator intent is inferred",
                         "decision_implication": "check the gate-specific condition",
                         "evidence": [{"source_id": "S1", "field": "text", "quote": "the quoted passage",
                                       "role": "support", "speech_act": "author self-report"}]}]}
        self.assertTrue(cr.validate_a(a)["valid"])
        bad = json.loads(json.dumps(a)); bad["claims"][0]["evidence"][0]["role"] = "context"
        with self.assertRaisesRegex(ValueError, "support evidence"):
            cr.validate_a(bad)
        b = {"schema": 1, "kind": "b_measurement", "measurement_request_id": "M1",
             "dictionary_version": "v1", "unit_definition": "person x project x gate",
             "denominator": "eligible observed attempts", "time_window": "before gate",
             "results": [{"unit_id": "U1", "value_status": "unknown", "missing_reason": "no outcome in source", "evidence_ids": []}]}
        self.assertTrue(cr.validate_b(b)["valid"])
        b["results"][0]["missing_reason"] = ""
        with self.assertRaisesRegex(ValueError, "missing_reason"):
            cr.validate_b(b)

    def test_event_chain_detects_tampering_and_rebuilds_projection(self):
        path = self.plane.events_path
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace('"source_ids": ["S1", "S1-comment-1"]',
                                          '"source_ids": ["S1", "TAMPERED"]', 1), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "event digest mismatch"):
            self.plane.rebuild()
        path.write_text(original, encoding="utf-8")
        rebuilt = self.plane.rebuild()
        self.assertEqual(rebuilt["questions"]["Q1"]["state"], "open")

    def test_cli_help_and_contract_command(self):
        script = Path(__file__).resolve().parent / "college_research.py"
        help_result = subprocess.run([sys.executable, str(script), "--help"], capture_output=True, text=True)
        self.assertEqual(help_result.returncode, 0, help_result.stderr)
        contract = self.root / "consumer.json"
        contract.write_text(json.dumps({"schema": 1, "kind": "consumer_diff", "consumer_id": "A01",
                                        "claim_revision": "C1.v1", "before": "old", "after": "new",
                                        "consumed": True, "verification": "rendered and recomputed"}), encoding="utf-8")
        result = subprocess.run([sys.executable, str(script), "--root", str(self.root), "contract", "consumer", str(contract)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"valid": true', result.stdout)


    def test_discovery_cli_runs_without_a_preselected_question(self):
        # A fresh reader has sources and a research goal, but no question or answer.
        root = self.root / "discovery"
        plane = cr.ControlPlane(root)
        plane.source_create("F2", ["S2"])
        guides = [root / relative for relative in cr.REASONING_GUIDES]
        for index, guide in enumerate(guides):
            guide.parent.mkdir(parents=True, exist_ok=True)
            guide.write_text(f"Shared reasoning fixture {index}: explain the generating process.\n", encoding="utf-8")
        manifest = {
            "schema": 1, "run_id": "D1", "mode": "discovery", "purpose": "development",
            "research_goal": "Understand this experience and discover useful relations",
            "repo_head": "b" * 40, "repo_branch": "college-analyses",
            "source_family_ids": ["F2"], "allowed_evidence": ["S2"],
            "method": {"name": "whole-source reading", "version": "1"},
            "budget": {"chars": 1000}, "seats": [{"role": "main_reader"}],
        }
        path = root / "manifest.json"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        script = Path(cr.__file__)
        result = subprocess.run([sys.executable, str(script), "--root", str(root),
                                 "run", "plan", str(path)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        row = plane.rebuild()["runs"]["D1"]
        self.assertNotIn("question_id", row)
        self.assertEqual(row["seat_plan"], manifest["seats"])
        packet_result = subprocess.run([sys.executable, str(script), "--root", str(root),
                                       "run", "packet", "D1", "main_reader"], capture_output=True, text=True)
        self.assertEqual(packet_result.returncode, 0, packet_result.stderr)
        packet = json.loads(packet_result.stdout)
        self.assertIn("Shared reasoning fixture 0", packet["reasoning_context"]["text"])
        self.assertIn("Shared reasoning fixture 1", packet["reasoning_context"]["text"])
        guides[0].write_text("A later revision must not silently replace a saved context.\n", encoding="utf-8")
        self.assertEqual(cr.seat_packet(row, "main_reader", {})["reasoning_context"], packet["reasoning_context"])
        bad_seat = subprocess.run([sys.executable, str(script), "--root", str(root),
                                  "run", "record-seat", "D1", "undeclared",
                                  "--agent-id", "test-only", "--model", "test-only",
                                  "--reasoning-effort", "test-only", "--output-sha", "a" * 64],
                                 capture_output=True, text=True)
        self.assertEqual(bad_seat.returncode, 2)
        self.assertIn("not declared", bad_seat.stderr)
        receipt_command = [sys.executable, str(script), "--root", str(root),
                           "run", "record-seat", "D1", "main_reader", "--agent-id", "test-only",
                           "--model", "test-only", "--reasoning-effort", "test-only", "--output-sha", "a" * 64]
        before = plane.events_path.read_bytes()
        missing_context = subprocess.run(receipt_command, capture_output=True, text=True)
        self.assertEqual(missing_context.returncode, 2)
        self.assertIn("context-sha", missing_context.stderr)
        self.assertEqual(before, plane.events_path.read_bytes())
        acknowledged = subprocess.run(receipt_command + ["--context-sha", packet["reasoning_context"]["sha256"]],
                                      capture_output=True, text=True)
        self.assertEqual(acknowledged.returncode, 0, acknowledged.stderr)
        self.assertEqual(plane.rebuild()["runs"]["D1"]["seats"]["main_reader"]["reasoning_context_sha256"],
                         packet["reasoning_context"]["sha256"])
        plane.exposure_record("F2", "S2", "development", "used above")
        manifest["purpose"] = "validation"
        with self.assertRaisesRegex(ValueError, "known exposed"):
            cr.verify_manifest(root, manifest, plane.projection())
        manifest["question_id"] = "DOES-NOT-EXIST"
        with self.assertRaisesRegex(ValueError, "not registered"):
            cr.verify_manifest(root, manifest, plane.projection())
        manifest.pop("question_id")
        manifest.pop("research_goal")
        path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "research_goal"):
            cr.load_manifest(root, path)

    def test_open_question_can_be_developed_before_a_judgment_exists(self):
        self.plane.question_create("NEW", question="Why was willingness asked at that point?")
        self.assertIsNone(self.plane.projection()["questions"]["NEW"]["current_judgment"])
        before = self.plane.events_path.read_bytes()
        with self.assertRaisesRegex(ValueError, "scope"):
            self.plane.transition("question", "NEW", "framed", "premature")
        self.assertEqual(before, self.plane.events_path.read_bytes())
        self.plane.question_update("NEW", scope="the same project, year and gate")
        self.plane.transition("question", "NEW", "framed", "scope established")
        self.plane.transition("question", "NEW", "searching", "compare process evidence")
        self.plane.transition("question", "NEW", "adjudicating", "qualitative evidence; no measurement needed")
        self.assertEqual(self.plane.rebuild()["questions"]["NEW"]["state"], "adjudicating")

    def test_local_findings_need_uncertainty_but_not_an_immediate_action(self):
        a = {"schema": 1, "kind": "a_read", "run_id": "D1", "source_family_id": "F1",
             "reading_summary": "An interaction was reported, with its purpose still to be studied",
             "scope": "one interaction", "claims": []}
        self.assertEqual(cr.validate_a(a)["claims"], 0)
        claim = {"claim_id": "LOCAL", "statement": "The question may assess attendance intent",
                 "scope": "one reported gate", "inference_bridge": "The follow-up concerned competing offers",
                 "would_change": "Routine administrative questioning would weaken this explanation",
                 "uncertainty": "Evaluator intent remains inferred; selection into questioning is unresolved",
                 "alternatives": ["administrative confirmation"], "counterevidence": [],
                 "evidence": [{"source_id": "S1", "field": "text", "quote": "test fixture only",
                               "role": "support", "speech_act": "author self-report"}]}
        a["claims"] = [claim]
        self.assertTrue(cr.validate_a(a)["valid"])
        del claim["uncertainty"]
        with self.assertRaisesRegex(ValueError, "uncertainty"):
            cr.validate_a(a)

    def test_rejected_events_leave_the_log_usable(self):
        before = self.plane.events_path.read_bytes()
        with self.assertRaisesRegex(ValueError, "invalid source transition"):
            self.plane.source_transition("F1", "consumed", "invalid shortcut")
        self.assertEqual(before, self.plane.events_path.read_bytes())
        self.plane.source_transition("F1", "reserved", "valid next step")
        self.assertEqual(self.plane.rebuild()["sources"]["F1"]["state"], "reserved")

    def test_shared_context_does_not_disclose_another_readers_answer(self):
        run = {"run_id": "R2", "question_id": "Q1", "seat_plan": [{"role": "independent_reader"}],
               "source_family_ids": ["F1"], "allowed_evidence": ["S1"], "repo_head": "b" * 40,
               "repo_branch": "college-analyses", "method": {}, "budget": {},
               "reasoning_context": {"text": "Common method, not a case answer.",
                                     "sha256": cr.hashlib.sha256(b"Common method, not a case answer.").hexdigest()}}
        packet = cr.seat_packet(run, "independent_reader", self.plane.projection()["questions"])
        encoded = json.dumps(packet)
        self.assertNotIn("Task-specific preparation may replace a generic list", encoded)
        self.assertNotIn("alternatives", packet["question"])
        self.assertNotIn("current_judgment", packet["question"])
        run["reasoning_context"]["text"] = "tampered"
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            cr.seat_packet(run, "independent_reader", {})


if __name__ == "__main__":
    unittest.main()
