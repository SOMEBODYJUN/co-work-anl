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
    def test_research_packet_contains_full_cognition_and_input_inventory(self):
        repo = ROOT.parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "pilot"
            (run / "input" / "thread").mkdir(parents=True)
            (run / "input.json").write_text(json.dumps({"kind": "pilot", "base": -1}, ensure_ascii=False), encoding="utf-8")
            (run / "input" / "thread" / "thread.md").write_text("真实样本", encoding="utf-8")
            out = run / "packets" / "research"
            result = packet.build(repo, run, "research", "pilot", out)
            context = (out / "context.md").read_text(encoding="utf-8")
            self.assertIn((repo / "research/knowledge_transfer/01_研究认知传承.md").read_text(encoding="utf-8"), context)
            self.assertIn((repo / "research/knowledge_transfer/06_现实推断操作.md").read_text(encoding="utf-8"), context)
            self.assertIn("role: research", context)
            self.assertIn("thread/thread.md", context)
            self.assertIn("research.md", context)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["packet_sha256"], result["packet_sha256"])
            self.assertTrue(any(x["path"].endswith("input.json") for x in manifest["run_files"]))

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
