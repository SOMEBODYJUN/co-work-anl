"""Deterministic context assembly tests.

These tests intentionally do not call a model. They verify that a host agent
receives the complete cognition packet and the exact run input it must read.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import packet


class TestPacket(unittest.TestCase):
    def test_prompt_contract_requires_open_reality_inference(self):
        common = (ROOT / "prompts/common.md").read_text(encoding="utf-8")
        pilot = (ROOT / "prompts/pilot_research.md").read_text(encoding="utf-8")
        review = (ROOT / "prompts/reviewer.md").read_text(encoding="utf-8")
        self.assertIn("现实过程", common)
        self.assertIn("开放语义", common)
        self.assertIn("竞争解释", pilot)
        self.assertIn("撤回", review)

    def test_research_packet_contains_full_cognition_and_input_inventory(self):
        repo = ROOT.parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "pilot"
            (run / "input" / "thread").mkdir(parents=True)
            (run / "input.json").write_text(json.dumps({"kind": "pilot", "base": -1}, ensure_ascii=False), encoding="utf-8")
            (run / "input" / "categories.json").write_text("[{\"name\":\"current category\"}]", encoding="utf-8")
            (run / "input" / "previous.json").write_text("{\"handoff\":\"previous handoff\"}", encoding="utf-8")
            (run / "input" / "thread" / "thread.md").write_text("真实样本", encoding="utf-8")
            out = run / "packets" / "research"
            result = packet.build(repo, run, "research", "pilot", out)
            context = (out / "context.md").read_text(encoding="utf-8")
            self.assertIn((repo / "research/knowledge_transfer/01_研究认知传承.md").read_text(encoding="utf-8"), context)
            self.assertIn((repo / "research/knowledge_transfer/02_历轮研究认识与修正.md").read_text(encoding="utf-8"), context)
            self.assertIn((repo / "research/knowledge_transfer/05_给接手Work的阅读指令.md").read_text(encoding="utf-8"), context)
            self.assertIn((repo / "research/knowledge_transfer/06_现实推断操作.md").read_text(encoding="utf-8"), context)
            self.assertIn((repo / "prompts/WORK_A_DRAFT.md").read_text(encoding="utf-8"), context)
            self.assertIn("File-backed historical source: research/knowledge_transfer/03_101项历史具体教训.md", context)
            self.assertIn("cognition_history_index.md", context)
            self.assertIn("role: research", context)
            self.assertIn("thread/thread.md", context)
            self.assertIn("current category", context)
            self.assertIn("previous handoff", context)
            self.assertIn("research.md", context)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["packet_sha256"], result["packet_sha256"])
            layers = {(x["layer"], x["inline"]) for x in manifest["cognition_sources"]}
            self.assertIn(("core", True), layers)
            self.assertIn(("supplemental", True), layers)
            self.assertIn(("history_source", False), layers)
            self.assertIn(("navigation", False), layers)
            self.assertIn(("practice", True), layers)
            self.assertTrue(any(x["path"].endswith("input.json") for x in manifest["run_files"]))
            self.assertEqual({x["path"].split("/")[-1] for x in manifest["control_files"]}, {"categories.json", "previous.json"})

    def test_review_packet_is_independent_and_synthesis_adds_overlay(self):
        repo = ROOT.parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "formal"
            (run / "input").mkdir(parents=True)
            (run / "input.json").write_text("{}", encoding="utf-8")
            (run / "research.md").write_text("Research artifact", encoding="utf-8")
            out = run / "packets" / "review"
            packet.build(repo, run, "review", "synthesis", out)
            context = (out / "context.md").read_text(encoding="utf-8")
            self.assertIn("Review reads the original material independently", context)
            self.assertIn("Research artifact to inspect after independent reading", context)
            self.assertIn("专题综合", context)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest["prompt_sources"]), 3)

    def test_review_requires_research_artifact(self):
        repo = ROOT.parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "formal"
            (run / "input").mkdir(parents=True)
            (run / "input.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                packet.build(repo, run, "review", "formal", run / "packets/review")


if __name__ == "__main__":
    unittest.main(verbosity=2)
