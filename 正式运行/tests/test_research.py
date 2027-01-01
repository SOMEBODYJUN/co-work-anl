"""Exercise data flow with disposable fixtures. No model evaluations or production writes."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
import os
import signal
import subprocess
import time
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from research import engine
from research.catalog import Catalog, readonly

BASE = ROOT / "rolling/research/A_rolling/state/knowledge.sqlite"
SOURCE = "[src:A#text:0001]"
DRAFT = dict(hypothesis="测试假设", report=dict(title="测试报告", body=SOURCE + "「甲」"),
             claims=[dict(title="测试观点", summary="测试摘要")])


def insert_round(db, seq, thread, with_semantic=True, with_report=True):
    db.execute("INSERT INTO rounds VALUES (?,?,?,?,?,?,?,?,?,?,?)",
               (seq, "article" if seq == 0 else "revisit", thread, "test", "", "{}", "{}", "{}", '"复核判断"', "test", ""))
    if with_report:
        db.execute("INSERT INTO reports VALUES ('R',?,?,?,?)", (seq + 1, thread, SOURCE, seq))
        db.execute("INSERT INTO claims VALUES ('C',?,?,?,'R',?,?)",
                   (seq + 1, thread, "假设", seq + 1, seq))
        db.execute("INSERT INTO evidence VALUES ('report','R',?,?)", (seq + 1, thread + "#text:0001"))
    if with_semantic:
        db.execute("INSERT INTO semantic_records VALUES (?,'a:b','test',?,'{}')", (seq, thread))
        db.execute("INSERT INTO semantic_links VALUES (?,'a:b','source',?,0)", (seq, thread + "#text:0001"))
        db.execute("INSERT INTO semantic_links VALUES (?,'a:b','claim','C',0)", (seq,))
        db.execute("INSERT INTO semantic_links VALUES (?,'a:b','category','CAT',0)", (seq,))


class Research(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.p = engine.parser()
        with closing(readonly(BASE)) as source, closing(sqlite3.connect(self.root / "base.db")) as db, db:
            for sql, in source.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY rowid"):
                db.execute(sql)
            for i, (key, text) in enumerate((("A", "甲"), ("B", "乙"), ("A:comment-0001", "丙"))):
                kind = "article" if len(key) == 1 else "comment"
                db.execute("INSERT INTO sources VALUES (?,?,?,?,?)", (
                    key, key[0], kind, i, json.dumps(dict(text=text, source_id=key, kind=kind))))
                db.execute("INSERT INTO blocks VALUES (?,?,?,?,?,?,?)",
                           (key + "#text:0001", key, "text", 1, 0, 1, text))
            db.execute("INSERT INTO categories VALUES ('CAT','测试','定义','{}',0)")
            insert_round(db, 0, "A")
        lanes = []
        for i in (1, 2):
            path = f"lane{i}.db"
            shutil.copyfile(self.root / "base.db", self.root / path)
            lanes.append({"id": f"rolling-{i}", "db": path})
        self.write("workspace.json", dict(base_seq=0, base_db="base.db", researchers=4,
                                          lanes=lanes, method_root=str(ROOT / "rolling")))

    def write(self, name, data):
        path = self.root / name
        path.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return str(path)

    def cli(self, *args):
        return engine.run(self.p.parse_args(["--root", str(self.root), *map(str, args)]))

    def take(self, task=1, session="a", role="author", slot=None):
        extra = ["--slot", slot] if slot else []
        return self.cli("take", "--role", role, "--session", session, "--task", task, "--model", "fixture", *extra)

    def send(self, cmd, data, task=1, session="a", *args):
        return self.cli(cmd, task, "--session", session, "--file", self.write("fixture", data), *args)

    def reviewer(self, task=1, session="b"):
        self.take(task, session, "reviewer")
        self.send("first", SOURCE, task, session)
        self.send("compare", "独立判断", task, session)

    def approve(self, task, data):
        self.take(task)
        self.send("first", SOURCE, task)
        self.send("draft", data, task)
        self.reviewer(task)
        self.send("review", dict(verdict="accept", feedback="核过", final=data), task, "b")

    def test_real_catalog_readonly(self):
        # Fixed migrated K289 baseline. Production lanes can change independently.
        self.write("workspace.json", dict(base_seq=289, base_db=str(BASE), researchers=4,
                                          method_root=str(ROOT / "rolling"), lanes=[]))
        with Catalog(self.root) as cat:
            records = [cat.semantic(key) for key in cat.semantic_keys()]
            self.assertEqual(len(records), 486)
            self.assertEqual(sum(len(r["raw_links"]) for r in records), 3958)
            hit = next(r for r in cat.search("semantic", "CAT-000007", limit=500) if r["seq"] == 94)
            self.assertIn("index_annotation", cat.semantic(hit["ref"]))
            self.assertEqual(len(cat.additional), 114)
            legacy = {k:a for k,a in cat.additional.items() if not cat.dbs[k.split(":")[1]].execute("SELECT 1 FROM semantic_records WHERE seq=?", (int(k.split(":")[2]),)).fetchone()}
            self.assertEqual(len(legacy),105)
            for field, expected in (("claims", 85), ("changed_reports", 46), ("observations", 21)):
                values = [key for a in legacy.values() for key in a[field]]
                self.assertEqual(len(values), expected)
                self.assertEqual(len(set(values)), expected)
            self.assertEqual(cat.additional["extra:base:149"]["reports"], ["base:R-000003@3"])
            for row in records:
                for key in row["links"].get("claim", []):
                    cat.show("report", cat.show("claim", key)["report"])
            self.assertEqual(cat.dbs["base"].execute("PRAGMA query_only").fetchone()[0], 1)
        status = self.cli("sync")
        self.assertEqual(status["queued_semantics"], 486)
        self.assertEqual(status["additional"]["queued"], 114)
        self.assertEqual(self.cli("sync")["created_tasks"], [])

    def test_late_rows_collisions_and_round_only(self):
        self.assertEqual(self.cli("status")["pending_sync"], 1)
        self.assertFalse((self.root / "research/state.sqlite").exists())
        self.assertEqual(self.cli("sync")["available_semantics"], 1)
        for i, thread in enumerate(("A", "B"), 1):
            with closing(sqlite3.connect(self.root / f"lane{i}.db")) as db, db:
                insert_round(db, 1, thread)
                insert_round(db, 2, thread, False)
                insert_round(db, 3, thread, False, False)
        with Catalog(self.root) as cat:
            self.assertEqual(len(cat.search("semantic")), 3)
            self.assertEqual(len(cat.search("claim")), 2)
            self.assertEqual(len(cat.search("claim", history=True)), 5)
            for i, thread in enumerate(("A", "B"), 1):
                row = cat.semantic(f"rolling-{i}:1:a:b")
                self.assertEqual(row["threads"], [thread])
                claim = cat.show("claim", row["links"]["claim"][0])
                self.assertEqual(claim["report"], f"rolling-{i}:R@2")
                self.assertEqual(cat.show("report", claim["report"])["title"], thread)
            with self.assertRaises(ValueError):
                cat.show("claim", "rolling-1:C@1")
            self.assertEqual(len(cat.additional), 2)
        self.assertEqual(self.cli("status")["pending_sync"], 2)
        result = self.cli("sync")
        self.assertEqual(result["queued_semantics"], 3)
        self.assertEqual(result["additional"]["queued"], 2)
        self.assertEqual(self.cli("sync")["created_tasks"], [])

    def test_concurrent_claim_recovery_and_slot(self):
        def compete(i):
            try:
                return self.take(session=f"worker{i}", slot=3)
            except ValueError:
                return None

        with ThreadPoolExecutor(5) as pool:
            result = list(pool.map(lambda _: self.cli("sync")["created_tasks"], range(4)))
            self.assertEqual(sum(map(len, result)), 1)
            self.assertEqual(sum(bool(r) for r in pool.map(compete, range(8))), 1)
        active = self.cli("status", "--slot", 3)["active"]
        self.assertEqual(active["stage"], "author_first")
        session = active["owner"]
        self.send("first", SOURCE, 1, session)
        self.send("checkpoint", "已追到第二个项目，待查时限", 1, session)
        self.assertEqual(self.take(session=session)["stage"], "author")
        self.send("reassign", "宿主退出", 1, "main", "--owner", session)
        self.assertIsNone(self.cli("status", "--slot", 3)["active"])
        self.take(slot=3)
        self.assertNotIn("history", self.cli("packet", 1, "--session", "a"))
        self.send("first", SOURCE)
        self.assertIn("第二个项目", str(self.cli("packet", 1, "--session", "a")["history"]))
        self.send("release", "交班")
        self.assertEqual(self.take()["stage"], "author")

    def test_blind_review_revisions_and_open_result(self):
        self.cli("sync")
        self.take()
        first = self.cli("packet", 1, "--session", "a")
        self.assertNotIn("semantics", first)
        self.assertIn("06_现实推断操作.md", first["method"])
        self.assertEqual(first["originals"][0]["parts"], 2)
        with self.assertRaises(ValueError):
            self.send("draft", DRAFT)
        self.send("first", SOURCE)
        with self.assertRaises(ValueError):
            self.send("first", SOURCE)
        self.send("draft", DRAFT)
        with self.assertRaises(ValueError):
            self.take(1, "a", "reviewer")
        self.take(1, "b", "reviewer")
        self.assertNotIn("测试报告", str(self.cli("packet", 1, "--session", "b")))
        self.send("first", SOURCE, 1, "b")
        packet = self.cli("packet", 1, "--session", "b")
        self.assertNotIn("history", packet)
        self.assertEqual(packet["semantics"][0]["ref"], "base:0:a:b")
        with self.assertRaises(ValueError):
            self.send("review", dict(verdict="accept", feedback="核过", final=DRAFT), 1, "b")
        self.send("compare", "独立理解", 1, "b")
        self.assertIn("测试报告", str(self.cli("packet", 1, "--session", "b")["history"]))
        self.send("review", dict(verdict="revise", feedback="核对身份"), 1, "b")
        self.assertEqual(self.take()["stage"], "author")
        self.assertIn("核对身份", str(self.cli("packet", 1, "--session", "a")["history"]))
        data = dict(DRAFT, claims=[])
        self.send("draft", data)
        self.reviewer(session="fresh")
        self.send("review", dict(verdict="accept", feedback="保持开放", final=data), 1, "fresh")
        with self.assertRaises(ValueError):
            self.send("publish", "自发", 1, "a")
        result = self.send("publish", "开放研究", 1, "main")
        self.assertEqual(result["claims"], [])
        self.assertTrue(self.cli("status")["done"])
        self.assertEqual(self.cli("show", "report", result["report"])["semantics"], ["base:0:a:b"])

    def test_publication_stale_parent_atomicity_and_citations(self):
        self.cli("sync")
        self.take()
        self.send("first", SOURCE)
        for bad in ("[src:missing]", SOURCE + "「乙」", SOURCE + "[report:R@1]",
                    SOURCE + "[claim:rolling-1:C@1]", SOURCE + "[report:base:R@99]",
                    SOURCE + "[semantic:base:0:wrong]", SOURCE + "[trial:1]"):
            with self.subTest(body=bad), self.assertRaises(ValueError):
                self.send("draft", dict(DRAFT, report=dict(title="无效", body=bad)))
        data = dict(DRAFT, report=dict(title="R", body=SOURCE + "[report:base:R@1]", parent="base:R@1"),
                    claims=[dict(title="C", summary="测试", parent="base:C@1")])
        self.send("draft", data)
        self.reviewer()
        self.send("review", dict(verdict="accept", feedback="准确", final=data), 1, "b")
        ids = self.send("publish", "第一版", 1, "main")
        claim = self.cli("show", "claim", ids["claims"][0])
        self.assertEqual(claim["report"], ids["report"])
        self.assertEqual(claim["parent"], "base:C@1")
        revision = dict(DRAFT, claims=[dict(title="C2", summary="修订", parent=claim["ref"])])
        for task in (2, 3):
            self.cli("propose", "--topic", "另一路", "--session", "main", "--refs", "base:0:a:b")
            self.approve(task, revision)
        updated = self.send("publish", "通过", 2, "main")
        with self.assertRaises(ValueError):
            self.send("publish", "过期", 3, "main")
        self.assertEqual(self.cli("dossier", 3, "--session", "main")["task"]["state"], "approved")
        self.assertEqual(len(self.cli("published")), 4)
        self.assertEqual(self.cli("show", "claim", updated["claims"][0])["version"], 2)
        self.assertEqual(self.cli("show", "claim", ids["claims"][0])["report"], ids["report"])
        self.assertEqual(self.cli("status")["published_semantics"], 1)
        self.assertFalse(self.cli("status")["done"])
        self.send("return", "需接新版", 3, "main")
        self.assertEqual(self.take(3)["stage"], "author")

    def test_auto_sync_unaddressed_material_and_close(self):
        self.cli("sync")
        with closing(sqlite3.connect(self.root / "lane1.db")) as db, db:
            insert_round(db, 1, "B")
        self.assertEqual(self.cli("status")["pending_sync"],1)
        self.take(1)
        self.assertEqual(self.cli("status")["pending_sync"],0)
        self.send("first", SOURCE)
        # A report may pursue a different relevant source; the uncovered primary input returns to the pool.
        d=dict(question="独立问题",report=dict(title="另一问题",body="[src:B#text:0001]"),claims=[])
        self.send("draft",d)
        self.reviewer()
        self.send("review",dict(verdict="accept",feedback="复核",final=d),1,"b")
        published=self.send("publish","发表",1,"main")
        self.assertTrue(published["returned_tasks"])
        self.assertEqual(self.cli("show","report",published["report"])["semantics"],[])
        task=published["returned_tasks"][0]
        self.take(task,"next")
        self.send("first",SOURCE,task,"next")
        self.send("checkpoint","实际研究 [src:A#text:0001]",task,"next")
        self.send("close","已有认识充分解释 [src:A#text:0001]",task,"coord")
        status=self.cli("status")
        self.assertEqual(status["closed_semantics"],1)
        self.assertEqual(status["published_semantics"],0)

    def test_experiment_feedback_revision_replay_and_failure(self):
        self.cli("sync")
        self.take()
        self.send("first", SOURCE)
        cmd = ("experiment", 1, "--session", "a")
        source = """import json,sys
candidate, data = [json.load(open(f)) for f in sys.argv[1:]]
n = sum(x >= candidate["threshold"] for x in data)
print(json.dumps({"metrics":{"count":n, "total":len(data)}}))
"""
        data = self.write("data", [1, 2, 3])
        script = self.write("evaluate", source)
        candidate = self.write("candidate", {"threshold": 2})
        args = ("--dataset", data, "--evaluator", script, "--candidate", candidate, "--hypothesis", "测试")
        result = self.cli(*cmd, *args)
        self.assertEqual(result["metrics"], {"count": 2, "total": 3})
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["status"], "measured")
        self.cli("feedback", 1, "--id", 1, "--session", "a", "--file", self.write("comment", "核对临界值"))
        self.write("candidate", {"threshold": 3})
        self.assertEqual(self.cli(*cmd, *args, "--previous", 1)["metrics"]["count"], 1)
        self.write("evaluate", "raise SystemExit(9)")
        with self.assertRaisesRegex(ValueError, "原 evaluator"):
            self.cli(*cmd, *args, "--previous", 1)
        self.write("data", [])
        with self.assertRaisesRegex(ValueError, "原 dataset"):
            self.cli(*cmd, *args, "--previous", 1)
        replay = self.cli(*cmd, "--replay", 1)
        self.assertEqual(replay["metrics"], result["metrics"])
        self.assertEqual(self.cli("trial", replay["id"])["candidate"], self.cli("trial", 1)["candidate"])
        export = self.root / "export"
        self.cli("trial", 1, "--out", export)
        self.assertEqual((export / "evaluate.py").read_bytes(), source.encode())
        self.assertEqual((export / "stdout.bin").read_bytes(), result["stdout"].encode())
        with self.assertRaises(FileExistsError):
            self.cli("trial", 1, "--out", export)
        original = self.cli("trial", 1)
        self.assertEqual(original["language_feedback"][0]["body"], "核对临界值")
        self.assertEqual(original["evaluator"], source)
        self.assertEqual(json.loads(original["candidate"])["threshold"], 2)
        self.assertEqual(json.loads(original["dataset"]), [1, 2, 3])
        fail = self.cli(*cmd, *args)
        self.assertEqual(fail["exit_code"], 9)
        self.assertIsNone(fail["metrics"])
        self.write("evaluate", """print('{"metrics": {"score": true}}')""")
        self.assertEqual(self.cli(*cmd, *args)["status"], "invalid_metrics")
        sentinel = self.root / "orphan"
        child = f"import time; time.sleep(1.6); open({str(sentinel)!r}, 'w').close()"
        self.write("evaluate", "import sys, subprocess, time\n"
                   f"subprocess.Popen([sys.executable, '-c', {child!r}])\ntime.sleep(10)")
        self.assertEqual(self.cli(*cmd, *args, "--timeout", 1)["status"], "timeout")
        time.sleep(1)
        self.assertFalse(sentinel.exists(), "超时子进程仍在运行")
        with self.assertRaises(ValueError):
            self.send("draft", dict(DRAFT, report=dict(title="失败不可冒充实测", body=SOURCE + "[trial:4]")))
        self.send("draft", dict(DRAFT, report=dict(title="实测", body=SOURCE + "[trial:1]")))


    @unittest.skipUnless(os.name == "posix", "Process group test")
    def test_interrupted_experiment_stops_children_and_saves_status(self):
        self.cli("sync")
        self.take()
        self.send("first", SOURCE)
        pidfile = self.root / "child.pid"
        sentinel = self.root / "late-output"
        child = "import sys,time;from pathlib import Path;time.sleep(1.5);Path(sys.argv[1]).write_text('alive')"
        evaluator = ("import json,sys,subprocess,time\nfrom pathlib import Path\n"
                     "d=json.load(open(sys.argv[2]))\n"
                     f"p=subprocess.Popen([sys.executable,'-c',{child!r},d['sentinel']])\n"
                     "Path(d['pidfile']).write_text(str(p.pid))\ntime.sleep(30)\n")
        command = [sys.executable, str(ROOT / "research/engine.py"), "--root", str(self.root),
                   "experiment", "1", "--session", "a", "--hypothesis", "interruption fixture",
                   "--candidate", self.write("candidate", {}),
                   "--dataset", self.write("dataset", dict(sentinel=str(sentinel), pidfile=str(pidfile))),
                   "--evaluator", self.write("evaluator", evaluator)]
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            deadline = time.monotonic() + 5
            while not pidfile.exists() and time.monotonic() < deadline:
                time.sleep(.02)
            self.assertTrue(pidfile.exists())
            process.send_signal(signal.SIGINT)
            process.communicate(timeout=5)
            self.assertNotEqual(process.returncode, 0)
            result = self.cli("trial", 1)
            self.assertEqual(result["status"], "interrupted")
            self.assertEqual(result["exit_code"], -signal.SIGKILL)
            time.sleep(1.7)
            self.assertFalse(sentinel.exists(), "Interrupted evaluator left its child running")
        finally:
            if process.poll() is None:
                process.kill()
                process.communicate()
            if pidfile.exists():
                try:
                    os.kill(int(pidfile.read_text()), signal.SIGKILL)
                except ProcessLookupError:
                    pass


if __name__ == "__main__":
    unittest.main()
