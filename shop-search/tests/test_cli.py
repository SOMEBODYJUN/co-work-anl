"""Exercise the public CLI boundary, including an AI-authored research round."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class CLITests(unittest.TestCase):
    def test_create_record_assessment_reopen_and_invalidate(self):
        project = Path(__file__).resolve().parents[1]
        env = {**os.environ, "PYTHONPATH": str(project / "src")}
        with TemporaryDirectory() as temporary:
            state = Path(temporary) / "runs"

            def call(*args):
                return subprocess.run(
                    [sys.executable, "-m", "shop_search", "--state-dir", str(state), *args],
                    env=env, cwd=temporary, capture_output=True, text=True,
                )

            created = call("search", "不装电池的有线鼠标")
            self.assertEqual(created.returncode, 0, created.stderr)
            first = json.loads(created.stdout)
            self.assertIsNone(first["decision"])
            self.assertEqual(first["queries"], [])
            self.assertNotIn("risk", first["request"])
            run_id = first["run_id"]
            records = [
                {"id": "source", "kind": "source", "author": "test-agent", "content": {
                    "url": "https://example.test/manual", "text": "Synthetic source only; not purchase evidence."
                }, "references": []},
                {"id": "model", "kind": "candidate", "author": "test-agent", "content": {
                    "model": "Synthetic model", "variant": "Wired"
                }, "references": ["source"]},
                {"id": "assessment", "kind": "assessment", "author": "test-agent", "content": {
                    "status": "options", "summary": "Synthetic AI conclusion preserved verbatim.",
                    "recommended": ["model"], "uncertainty": "Synthetic record; not a real recommendation."
                }, "references": ["model", "source"]},
            ]
            batch = Path(temporary) / "round.json"
            batch.write_text(json.dumps(records), encoding="utf-8")
            resumed = call("resume", run_id, "--entries", str(batch))
            self.assertEqual(resumed.returncode, 0, resumed.stderr)
            report = json.loads(resumed.stdout)
            self.assertEqual(report["decision"]["author"], "test-agent")
            self.assertEqual(report["decision"]["summary"], records[-1]["content"]["summary"])
            reopened = call("report", run_id, "--format", "json")
            self.assertEqual(json.loads(reopened.stdout), report)
            rendered = call("report", run_id, "--format", "markdown")
            self.assertEqual(rendered.returncode, 0, rendered.stderr)
            self.assertIn("test-agent", rendered.stdout)
            self.assertIn("Synthetic AI conclusion preserved verbatim.", rendered.stdout)
            batch.write_text(json.dumps([{
                "id": "later", "kind": "source", "author": "test-agent",
                "content": {"text": "New source for AI reassessment."}, "references": []
            }]), encoding="utf-8")
            invalidated = call("resume", run_id, "--entries", str(batch))
            self.assertEqual(invalidated.returncode, 0, invalidated.stderr)
            self.assertIsNone(json.loads(invalidated.stdout)["decision"])
            self.assertFalse(json.loads(invalidated.stdout)["assessment_current"])
            invalidated_markdown = call("report", run_id, "--format", "markdown")
            self.assertNotIn("Synthetic AI conclusion preserved verbatim.", invalidated_markdown.stdout)
            audited = call("audit", run_id)
            self.assertEqual(audited.returncode, 0, audited.stderr)
            self.assertIn("Structural", json.loads(audited.stdout)["limitation"])

    def test_old_semantic_payload_fails_with_actionable_message(self):
        project = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as temporary:
            request = Path(temporary) / "request.json"
            request.write_text(json.dumps({"need": "鼠标", "risk": "high"}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "shop_search", "--state-dir", str(Path(temporary) / "runs"),
                 "search", "--request", str(request)],
                env={**os.environ, "PYTHONPATH": str(project / "src")},
                cwd=temporary, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("risk", result.stderr)
