"""Read-only acceptance and negative controls for the six-project archive."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from integrations.workbench import runner
from integrations.workbench.exchange import WorkExchange, WorkPending, digest, inventory
from integrations.workbench.io import read_jsonl, write_json, write_jsonl


class WorkbenchVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study, cls.docs, cls.selection = runner.load_study(runner.DEFAULT_STUDY)
        cls.pilot = runner.ROOT/"integrations/experiments/pilot-v3"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)/"run"
        shutil.copytree(self.pilot,self.root)

    def test_unknown_pending_is_not_silently_retired(self):
        with self.assertRaises(WorkPending) as active:
            WorkExchange(self.root/"exchange","acceptance-control","test-commit").complete(
                "Outstanding test item",task_type="review")
        active_ids = set(json.loads((self.root/"run.json").read_text()).get("active_request_ids",[]))
        status = runner.classify_exchange(self.root,inventory(self.root/"exchange"),active_ids)
        self.assertIn(active.exception.request_id,{p["request_id"] for p in status["pending"]})
        with self.assertRaises(ValueError):
            runner.verify_run(self.root,self.study,self.docs,self.selection)

    def test_verify_never_repairs_substituted_projection(self):
        path = self.root/"evidence.jsonl"
        path.write_text('{"substitution": true}\n')
        with self.assertRaisesRegex(ValueError,"archived projection differs"):
            runner.verify_run(self.root,self.study,self.docs,self.selection)
        self.assertEqual(path.read_text(),'{"substitution": true}\n')

    def test_foreign_segment_on_exact_quote_is_rejected(self):
        path = self.root/"docetl/results.jsonl"
        rows = read_jsonl(path)
        row = next(r for r in rows if r.get("evidence_span"))
        row["segment_ids"] = [row["segment_id"]+"-other"]
        write_jsonl(path,rows)
        with self.assertRaisesRegex(ValueError,"wrong source segment"):
            runner.collect(self.root,self.study,self.docs,self.selection,export_dir=self.root/"elsewhere")

    def test_replacing_native_project_breaks_receipt(self):
        with (self.root/"socialscikit/project.json").open("a") as stream:
            stream.write(" ")
        with self.assertRaisesRegex(ValueError,"output hash mismatch"):
            runner.collect(self.root,self.study,self.docs,self.selection,export_dir=self.root/"elsewhere")

    def test_earlier_answer_to_same_study_cannot_be_used_for_changed_parent(self):
        path = self.root/"content-analysis/receipt.json"
        receipt = json.loads(path.read_text())
        older = runner.ROOT/"integrations/experiments/pilot-v2/exchange/requests"
        previous = [p.stem for p in older.glob("*.json")
                    if json.loads(p.read_text())["request"]["namespace"]=="content-analysis-plugin"]
        self.assertEqual(len(previous),2)
        for kind in ("requests","responses"):
            for rid in previous:
                shutil.copyfile(older.parent/kind/f"{rid}.json",self.root/"exchange"/kind/f"{rid}.json")
        receipt["request_ids"] = previous
        write_json(path,receipt)
        with self.assertRaisesRegex(ValueError,"stale blind coding"):
            runner.collect(self.root,self.study,self.docs,self.selection,export_dir=self.root/"elsewhere")

    def test_comment_cannot_move_to_another_article(self):
        docs = deepcopy(self.docs)
        comment = next(doc for doc in docs if doc["record_type"]=="comment")
        other = next(doc for doc in docs if doc["record_type"]=="article" and doc["document_id"]!=comment["parent_document_id"])
        comment["parent_document_id"] = other["document_id"]
        with self.assertRaisesRegex(ValueError,"captured CSV"):
            runner.check_sources(docs)

    def test_reduced_claim_cannot_cite_another_question(self):
        path = self.root/"synthesis/findings.jsonl"
        findings = read_jsonl(path)
        grouped = read_jsonl(self.root/"synthesis-input.jsonl")
        finding = next(f for f in findings if f["findings"])
        own = {r["evidence_id"] for r in grouped if r["question_id"]==finding["question_id"]}
        foreign = next(r["evidence_id"] for r in grouped if r["evidence_id"] not in own)
        finding["findings"][0]["evidence_ids"] = [foreign]
        write_jsonl(path,findings)
        receipt_path = self.root/"synthesis/receipt.json"
        receipt = json.loads(receipt_path.read_text())
        receipt["output_digest"] = digest(findings)
        write_json(receipt_path,receipt)
        import jsonschema
        with self.assertRaises((ValueError,jsonschema.ValidationError)):
            runner.check_synthesis(self.root,self.study,grouped)


if __name__ == "__main__":
    unittest.main()
