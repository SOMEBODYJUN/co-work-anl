import json
import tempfile
import unittest
from pathlib import Path

from integrations.bridge.result_validate import validate_results


class ResultContractTests(unittest.TestCase):
    def test_result_requires_exact_canonical_evidence(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = Path(directory)
            canonical = root / "canonical.jsonl"
            results = root / "results.jsonl"
            canonical.write_text(json.dumps({"document_id": "D1", "text": "abcdef"}) + "\n", encoding="utf-8")
            results.write_text(json.dumps({
                "schema_version": "college-analyses.result/v1",
                "run_id": "run-1",
                "tool": "langextract",
                "document_id": "D1",
                "evidence_id": "D1:evidence-0001",
                "status": "ok",
                "evidence_span": "bc",
                "char_start": 1,
                "char_end": 3,
                "provenance": {"source_document_id": "D1", "upstream_commit": "1234567"},
            }) + "\n", encoding="utf-8")
            report = validate_results(results, canonical)
            self.assertEqual(report["status"], "ok", report)

    def test_python_slicing_cannot_clip_or_coerce_evidence_offsets(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            canonical = root / "canonical.jsonl"
            canonical.write_text(json.dumps({"document_id":"X","text":"abcde"})+"\n")
            for begin,end,quote in ((0,100000,"abcde"),(False,5,"abcde"),(0,True,"a")):
                row = {"schema_version":"college-analyses.result/v1","tool":"aicoe",
                       "run_id":"test","document_id":"X","status":"review",
                       "char_start":begin,"char_end":end,"evidence_span":quote,
                       "provenance":{"source_document_id":"X","upstream_commit":"0123456789"}}
                results = root / "results.jsonl"
                results.write_text(json.dumps(row)+"\n")
                with self.subTest(begin=begin,end=end):
                    self.assertEqual(validate_results(results,canonical)["status"],"error")

    def test_placeholder_commit_and_empty_file_fail_closed(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = Path(directory)
            canonical = root / "canonical.jsonl"
            results = root / "results.jsonl"
            canonical.write_text(json.dumps({"document_id": "D1", "text": "abc"}) + "\n", encoding="utf-8")
            results.write_text(json.dumps({
                "schema_version": "college-analyses.result/v1",
                "run_id": "run-1",
                "tool": "langextract",
                "document_id": "D1",
                "status": "error",
                "error": {"type": "RuntimeError", "message": "failed"},
                "provenance": {"source_document_id": "D1", "upstream_commit": "recorded-by-runner"},
            }) + "\n", encoding="utf-8")
            report = validate_results(results, canonical)
            self.assertEqual(report["status"], "error")
            self.assertTrue(any("real upstream_commit" in error for error in report["errors"]))


if __name__ == "__main__":
    unittest.main()
