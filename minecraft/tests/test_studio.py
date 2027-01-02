"""Design desk regressions with fresh SQLite files and no book text."""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

MC = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("studio", MC / "tools/studio.py")
desk = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(desk)

SOURCE = {"id": "src", "title": "节录", "kind": "test", "summary": "两盏灯", "locator": "u1",
          "sha256": "b" * 64, "tags": ["回声"], "structure": {"unit_count": 2}}
READ = {"id": "a", "title": "读", "lane": "A", "refs": ["src"],
        "reads": [{"source": "src", "locator": "u1:p1-10"}]}
LINK = {"id": "b", "title": "串联", "lane": "B", "depends_on": ["a"]}
ITEM = {"id": "lamp", "title": "两盏灯", "summary": "玩家能同时看见两段路", "refs": ["src"],
        "needs": [{"id": "echo", "title": "熄灯后听见什么", "lane": "C"}], "tags": ["回声"]}


class StudioTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.db = self.base / "unit.sqlite"
        self.batch({"sources": [SOURCE], "tasks": [LINK, READ]})

    def cli(self, *args, db=None):
        return desk.run(["--db", str(db or self.db), *map(str, args)])

    def store(self, data):
        path = self.base / "data.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def batch(self, data):
        return self.cli("load", self.store(data))

    def complete(self, claim, result):
        return self.cli("finish", claim["task"]["id"], "--worker", claim["worker"],
                        "--lease", claim["lease"], "--result", self.store(result))

    def test_read_design_link_and_replay(self):
        self.assertEqual(self.cli("status")["states"], {"waiting": 1, "ready": 1})
        self.assertIsNone(self.cli("claim", "--lane", "B", "--worker", "w")["task"])
        first = self.cli("claim", "--lane", "A", "--worker", "reader")
        self.assertEqual(first["context"]["cards"], [SOURCE])
        self.assertIsNone(self.cli("progress", "src")["windows"][0]["coverage"])
        report = {"summary": "灯照哪里", "designs": [ITEM], "coverage": {"through": 10},
                  "knowledge": [{"id": "note", "title": "风吹灯", "summary": "交错",
                                 "refs": ["src"], "locator": "u1:p2"}],
                  "gaps": [{"id": "c", "title": "复访", "lane": "C", "refs": ["lamp"]}]}
        receipt = self.complete(first, report)
        self.assertEqual(receipt, self.complete(first, report))
        self.assertEqual(self.cli("archive", "a")["stage"], "archived")
        self.assertEqual(receipt, self.complete(first, report))
        with self.assertRaises(ValueError):
            self.complete(first, {**report, "summary": "改稿"})
        self.assertEqual(self.cli("status")["ready"], ["b", "c"])
        packet = self.cli("claim", "--id", "b", "--worker", "author")["context"]
        self.assertIn(ITEM, packet["cards"])
        self.assertEqual(packet["dependencies"][0]["summary"], "灯照哪里")
        self.assertEqual(self.cli("context", "c")["cards"], [ITEM])
        self.assertEqual(self.cli("show", "a")["job"]["receipt"], receipt)
        self.assertIn("lamp", [x["id"] for x in self.cli("search", "段路")])
        window = self.cli("progress", "src")["windows"][0]
        self.assertEqual((window["coverage"], window["stage"]), ({"through": 10}, "archived"))

    def test_atomic_error_and_revision_trace(self):
        first = self.cli("claim", "--worker", "artist")
        with self.assertRaises(ValueError):
            self.complete(first, {"summary": "实验", "designs": [ITEM],
                                  "gaps": [{**LINK, "id": "z", "refs": ["missing"]}]})
        self.assertEqual(self.cli("status")["counts"]["designs"], 0)
        self.assertEqual(self.cli("show", "a")["job"]["stage"], "running")
        self.complete(first, {"summary": "写入", "designs": [ITEM]})
        self.assertEqual(self.batch({"designs": [ITEM]})["added"]["designs"], [])
        with self.assertRaises(ValueError):
            self.batch({"designs": [{**ITEM, "summary": "overwrite"}]})
        revision = {**ITEM, "id": "lamp-v2", "supersedes": "lamp"}
        self.batch({"designs": [revision]})
        self.assertEqual(self.cli("context", "b")["superseded_inputs"], {"lamp": "lamp-v2"})
        self.assertIn({"id": "lamp-v2", "kind": "designs"}, self.cli("impact", "src")["referenced_by"])
        with self.assertRaises(sqlite3.IntegrityError):
            self.batch({"designs": [{**revision, "id": "conflicting-revision"}]})

    def test_same_task_claimed_by_only_one_worker(self):
        def take(name):
            return self.cli("claim", "--worker", name)["task"]
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(take, ("one", "two", "three", "four")))
        self.assertEqual([x for x in results if x], [READ])

    def test_explicit_block_then_new_priority(self):
        req = self.cli("claim", "--worker", "w")
        with self.assertRaises(ValueError):
            self.complete({**req, "worker": "another"}, {"summary": "错误认领"})
        self.cli("release", "a", "--worker", "w", "--lease", req["lease"],
                 "--reason", "missing image", "--block")
        self.assertEqual(self.cli("show", "a")["job"]["stage"], "blocked")
        self.cli("retry", "a", "--reason", "restored image")
        self.batch({"tasks": [{"id": "urgent", "title": "试走", "lane": "mc", "priority": 99}]})
        self.assertEqual(self.cli("claim", "--worker", "w")["task"]["id"], "urgent")

    def test_source_index_and_project_tasks(self):
        base = MC / "design/studio-v1"
        sources = self.cli("load", base / "source-index.json")["added"]["sources"]
        self.assertTrue({"src-midao", "src-beipai", "src-gaoyan"}.issubset(sources))
        self.assertEqual(self.cli("load", base / "source-index.json")["added"]["sources"], [])
        self.cli("load", base / "tasks.json")
        self.assertEqual(self.cli("context", "read-closing")["stage"], "ready")
        self.assertEqual(self.cli("context", "trade")["stage"], "waiting")

    def test_multi_page_progress_survives_snapshot(self):
        pages = [{"source": "src", "locator": "u2:p1"}, {"source": "src", "locator": "u2:p5"}]
        self.batch({"tasks": [{**READ, "id": "pair", "reads": pages}]})
        first = self.cli("claim", "--worker", "reader", "--id", "pair")
        self.complete(first, {"summary": "compare", "coverage": pages})
        result = self.cli("progress", "src")
        self.assertEqual([r["coverage"] for r in result["windows"] if r["task"] == "pair"],
                         [[pages[0]], [pages[1]]])
        export, target = self.base / "handoff.json", self.base / "target.sqlite"
        initial = self.cli("snapshot", export)
        self.cli("restore", export, db=target)
        self.assertEqual(self.cli("progress", "src", db=target), result)
        self.assertEqual(self.cli("snapshot", export, db=target), initial)

    def test_lease_expiry_release_and_retry(self):
        with patch.object(desk.time, "time", return_value=10):
            first = self.cli("claim", "--worker", "w", "--ttl", 5)
            self.cli("renew", "a", "--worker", "w", "--lease", first["lease"], "--ttl", 20)
        with patch.object(desk.time, "time", return_value=16):
            self.assertIsNone(self.cli("claim", "--worker", "other")["task"])
        with patch.object(desk.time, "time", return_value=30):
            second = self.cli("claim", "--worker", "w", "--ttl", 1)
            with self.assertRaises(ValueError):
                self.complete(first, {"summary": "late"})
            self.cli("release", "a", "--worker", "w", "--lease", second["lease"], "--reason", "retry")
            self.cli("claim", "--worker", "w", "--ttl", 1)
        self.assertEqual(self.cli("status")["states"], {"blocked": 1, "waiting": 1})
        self.cli("retry", "a", "--reason", "new file")
        self.assertEqual(self.cli("status")["ready"], ["a"])

    def test_overlap_and_read_version(self):
        def task(location, **extra):
            return {**READ, "id": location, "reads": [{"source": "src", "locator": location}], **extra}
        for location in ("u1:p1-10", "u1:p9-20", "u1:p10", "u1:page", "u2:p3-1", "u3:page"):
            with self.subTest(location=location), self.assertRaises(ValueError):
                self.batch({"tasks": [task(location)]})
        self.batch({"tasks": [task("u1:p11-19"), task("u1:p3", read_version="v2")]})
        with self.assertRaises(ValueError):
            self.batch({"sources": [{**SOURCE, "id": "copy"}]})
        with self.assertRaises(ValueError):
            self.batch({"tasks": [{**LINK, "id": "new", "depends_on": ["other"]},
                                  {**LINK, "id": "other", "depends_on": ["new"]}]})

    def test_rule_generated_tasks_are_bounded(self):
        self.batch({"designs": [ITEM, {**ITEM, "id": "another"}]})
        self.assertEqual(self.cli("scan-gaps")["missing"][0]["refs"], ["another", "lamp"])
        self.assertEqual(self.cli("scan-gaps", "--enqueue")["enqueued"], ["gap-echo"])
        self.assertEqual(self.cli("scan-gaps", "--enqueue")["enqueued"], [])
        third = self.cli("claim", "--worker", "c", "--lane", "C")
        with self.assertRaises(ValueError):
            self.complete(third, {"summary": "漏卡"})
        self.complete(third, {"summary": "回声", "designs": [{"id": "echo", "title": "回声",
                                                            "summary": "声源改变路线", "refs": ["lamp"]}]})
        self.assertEqual(self.cli("scan-gaps")["missing"], [])

    def test_restore_interrupted_and_complete(self):
        first = self.cli("claim", "--worker", "reader")
        receipt = self.complete(first, {"summary": "已读", "designs": [ITEM]})
        running = self.cli("claim", "--worker", "author")
        export = self.base / "checkpoint.json"
        other = self.base / "new.sqlite"
        self.cli("snapshot", export)
        self.assertNotIn(running["lease"], export.read_text())
        state = self.cli("restore", export, db=other)
        self.assertEqual(state["states"], {"done": 1, "blocked": 1})
        self.assertEqual(self.cli("show", "a", db=other)["job"]["receipt"], receipt)
        self.assertEqual(self.cli("show", "b")["job"]["stage"], "running")
        with self.assertRaises(ValueError):
            self.cli("restore", export)
        corrupt = json.loads(export.read_text())
        corrupt["jobs"][0]["receipt"]["outputs"]["designs"] = ["src"]
        with self.assertRaisesRegex(ValueError, "digest"):
            self.cli("restore", self.store(corrupt), db=self.base / "bad.sqlite")
        del corrupt["sha256"]
        corrupt["sha256"] = desk.digest(corrupt)
        with self.assertRaisesRegex(ValueError, "invalid additions"):
            self.cli("restore", self.store(corrupt), db=self.base / "bad.sqlite")
        self.assertEqual(self.cli("status", db=self.base / "bad.sqlite")["counts"]["tasks"], 0)
