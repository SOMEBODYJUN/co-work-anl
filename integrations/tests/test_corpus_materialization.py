import csv
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from integrations.bridge.normalize import normalize
from integrations.bridge.result_validate import validate_results
from integrations.bridge.validate import validate
from integrations.corpus.build import INTEGRATIONS, comment_units


def read_jsonl(path):
    with path.open(encoding="utf-8", newline="\n") as stream:
        return [json.loads(line) for line in stream]


class CorpusTests(unittest.TestCase):
    def test_all_article_strings_and_comment_occurrences_are_traceable(self):
        base = INTEGRATIONS
        raw = read_jsonl(base / "source/corpus_v3.jsonl")
        docs = {d["document_id"]: d for d in read_jsonl(base / "normalized/corpus.jsonl")}
        self.assertEqual(len(raw), len(docs))
        for line_no, row in enumerate(raw, 1):
            doc = docs[row["doc_id"]]
            self.assertEqual(doc["text"], row["body"])
            self.assertEqual(doc["provenance"]["raw_line"], line_no)
        comments = read_jsonl(base / "corpus/comments.jsonl")
        self.assertEqual(len(comments), len({c["document_id"] for c in comments}))
        tables = {}
        occurrences = Counter()
        for c in comments:
            meta = c["provenance"]
            path = base / meta["source_file"]
            if path not in tables:
                with path.open(encoding="utf-8-sig", newline="") as f:
                    tables[path] = list(csv.DictReader(f))
            for record in meta["csv_records"]:
                row = tables[path][record - 2]
                self.assertEqual(row["comment_id"], c["source"]["native_id"])
                self.assertEqual(row["content"], c["text"])
                self.assertEqual(docs[c["parent_document_id"]]["source"]["native_id"],
                                 row.get("note_id") or row["content_id"])
                occurrences[path, record] += 1
            for s in c["segments"]:
                self.assertEqual(s["text"], c["text"][s["char_start"]:s["char_end"]])
        self.assertEqual(sum(len(rows) for rows in tables.values()), len(occurrences))
        self.assertTrue(all(count == 1 for count in occurrences.values()))

    def test_unicode_separators_roundtrip_in_source_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src, canon, results = [root / (name + ".jsonl") for name in ("in", "canon", "out")]
            body = "甲\u2028乙\u2029丙\u0085丁"
            src.write_text(json.dumps({"doc_id": "ZH-ABCDE1", "body": body}, ensure_ascii=False) + "\n")
            report = normalize(src, canon, None, None)
            self.assertEqual(report["repairs"], [])
            self.assertEqual(validate(canon)["status"], "ok")
            self.assertEqual(read_jsonl(canon)[0]["text"], body)
            result = {"schema_version": "college-analyses.result/v1", "run_id": "r",
                      "tool": "langextract", "document_id": "ZH-ABCDE1", "status": "ok",
                      "evidence_id": "q", "evidence_span": body, "char_start": 0, "char_end": len(body),
                      "provenance": {"source_document_id": "ZH-ABCDE1", "upstream_commit": "1234567"}}
            results.write_text(json.dumps(result, ensure_ascii=False) + "\n")
            self.assertEqual(validate_results(results, canon)["status"], "ok")

    def test_comment_ids_stable_across_order_and_duplicate_ingest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "weibo_comments.csv"
            parent = {"document_id": "WE-A1", "source": {"title": "题", "url": "url"}, "text": "正文"}
            parents = {("weibo", "p"): parent}
            published = {("weibo", "old"): "WE-A1:comment-0001"}
            def generate(rows):
                with path.open("w", newline="", encoding="utf-8") as stream:
                    w = csv.writer(stream)
                    w.writerow(["comment_id", "note_id", "content"])
                    w.writerows(rows)
                units, report = comment_units("weibo", path, "note_id", parents, root, published)
                return {u["source"]["native_id"]: u for u in units}, report
            old = ["old", "p", "相同"], ["new", "p", "相同"], ["blank", "p", ""]
            first, _ = generate(old)
            next_batch, report = generate([old[2], old[1], old[0], old[0]])
            self.assertEqual({k: u["document_id"] for k, u in first.items()},
                             {k: u["document_id"] for k, u in next_batch.items()})
            self.assertEqual(report["exact_duplicate_rows"], 1)
            self.assertEqual(report["empty_comment_bodies"], 1)
            with self.assertRaisesRegex(ValueError, "conflicting copies"):
                generate([old[0], ["old", "p", "改写"]])
            with self.assertRaisesRegex(ValueError, "canonical parent"):
                generate([["extra", "unknown", "无从定位"]])


if __name__ == "__main__":
    unittest.main()
