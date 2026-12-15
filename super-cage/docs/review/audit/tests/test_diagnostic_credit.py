"""Synthetic harness-policy tests; no product result is created by these mocks."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

AUDIT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("audit_diagnostic_runner", AUDIT / "run.py")
RUNNER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RUNNER)


class DiagnosticCreditTests(unittest.TestCase):
    def run_synthetic_batch(self, status):
        def suite(name, level, required, ref, env):
            return {"file": name, "results": [{"id": item, "status": status} for item in required]}

        output = io.StringIO()
        with patch.object(RUNNER, "revision", return_value="a" * 40), \
                patch.object(RUNNER, "git", return_value="b" * 40), \
                patch.object(RUNNER, "run_suite", side_effect=suite), contextlib.redirect_stdout(output):
            code = RUNNER.main()
        return code, json.loads(output.getvalue())

    def test_all_green_diagnostics_still_cannot_pass_target_acceptance(self):
        code, report = self.run_synthetic_batch("PASS")
        self.assertEqual(code, 2)
        self.assertEqual(report["target_acceptance"], "UNVERIFIED")
        self.assertEqual(report["target_summary"]["PASS"], 0)
        self.assertEqual(report["acceptance_credit"], 0)
        self.assertGreater(report["diagnostic_summary"]["PASS"], 0)

    def test_diagnostic_failure_stays_red_without_claiming_target_execution(self):
        code, report = self.run_synthetic_batch("FAIL")
        self.assertEqual(code, 1)
        self.assertEqual(report["target_acceptance"], "UNVERIFIED")
        self.assertEqual(report["target_summary"]["PASS"], 0)


if __name__ == "__main__":
    unittest.main()
