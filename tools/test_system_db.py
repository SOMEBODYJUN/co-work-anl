from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

import system_db


class SystemDbTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.db = self.root / "runtime.sqlite"
        self.articles = self.root / "articles.jsonl"
        self.comments = self.root / "comments.jsonl"
        self.articles.write_text(json.dumps({"source_id": "A1", "thread_id": "A1", "kind": "article", "title": "数学基础", "year": 2026, "text": "数学基础和导师", "meta": {}, "sha": "a" * 64}, ensure_ascii=False) + "\n", encoding="utf-8")
        self.comments.write_text(json.dumps({"source_id": "A1:c1", "thread_id": "A1", "kind": "comment", "title": "", "year": None, "text": "导师支持", "meta": {}, "sha": "b" * 64}, ensure_ascii=False) + "\n", encoding="utf-8")
        self.addCleanup(self.tmp.cleanup)

    def test_migrate_import_rebuild_and_search(self):
        system_db.init(self.db)
        system_db.import_sources(self.db, self.articles, self.comments)
        self.assertEqual(system_db.search(self.db, ["数学"], 10)[0]["source_id"], "A1")
        self.assertEqual({row["source_id"] for row in system_db.search(self.db, ["导师"], 10)}, {"A1", "A1:c1"})
        result = system_db.status(self.db)
        self.assertEqual(result["counts"]["source_documents"], 2)
        self.assertEqual(result["fts"]["source_search"], "ok")

    def test_integration_registry_and_event_chain(self):
        system_db.init(self.db)
        manifest = self.root / "integrations.json"
        manifest.write_text(json.dumps({"schema": 1, "integrations": [{"integration_id": "x", "project_name": "X", "upstream_url": "https://example.invalid/x", "pinned_revision": "abc", "version": "1", "license": "MIT", "role": "test", "source_path": "x", "adapter_path": "x", "status": "planned", "input_contract": "in", "output_contract": "out", "limitation": "none", "updated_at": "2026-12-18"}]}), encoding="utf-8")
        self.assertEqual(system_db.load_integrations(self.db, manifest)["integrations"], 1)
        events = self.root / "events.jsonl"
        e = {"schema": 1, "seq": 1, "event_id": "e1", "event_type": "x", "entity_type": "x", "entity_id": "x", "occurred_at": "2026-12-18T00:00:00+00:00", "actor": "test", "payload": {"a": 1}, "prev_sha256": "GENESIS"}
        e["sha256"] = system_db.digest(json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        events.write_text(json.dumps(e) + "\n", encoding="utf-8")
        self.assertEqual(system_db.ingest_events(self.db, events)["events"], 1)
        with self.assertRaisesRegex(ValueError, "contiguous"):
            bad = dict(e, seq=3)
            events.write_text(json.dumps(bad) + "\n", encoding="utf-8")
            system_db.ingest_events(self.db, events)


if __name__ == "__main__":
    unittest.main()
