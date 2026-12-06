import json
import unittest
from pathlib import Path

from integrations.bridge.normalize import normalize
from integrations.bridge.validate import validate
from integrations.bridge.runner import doctor, plan


ROOT = Path(__file__).resolve().parents[2]


class BridgeContractTests(unittest.TestCase):
    def test_normalized_snapshot_is_unique_and_span_safe(self):
        path = ROOT / "integrations" / "normalized" / "corpus.jsonl"
        report = validate(path)
        self.assertEqual(report["status"], "ok", report)
        self.assertEqual(report["records"], 2234)
        normalization = json.loads((path.parent / "normalization_report.json").read_text(encoding="utf-8"))
        self.assertEqual(len(normalization["repairs"]), 2)
        self.assertFalse(normalization["quarantined"])

    def test_all_upstreams_are_pinned_and_complete(self):
        report = doctor()
        self.assertEqual(report["status"], "ok", report)
        self.assertEqual(len(report["checks"]), 6)

    def test_plan_has_six_native_handoffs(self):
        report = plan(ROOT / "integrations" / "runs" / "test")
        self.assertEqual([item["stage"] for item in report["handoffs"]], [1, 2, 3, 4, 5, 6])
        self.assertTrue(all(item["native_entrypoint"] for item in report["handoffs"]))


if __name__ == "__main__":
    unittest.main()
