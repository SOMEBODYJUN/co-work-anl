"""Exercise queue plumbing in disposable databases. No model calls or quality ratings."""
from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import lanes
from rolling.research.A_rolling import knowledge as k, packet

BASE = ROOT / "rolling" / lanes.DB


def small_database(path):
    """Use production DDL and eight synthetic source IDs. No production rows are copied."""
    with closing(k.connect(BASE)) as source, closing(sqlite3.connect(path)) as db, db:
        for (sql,) in source.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY rowid"):
            db.execute(sql)
        db.execute(f"PRAGMA user_version={k.SCHEMA_VERSION}")
        for i in range(8):
            tid = f"T-{i}"
            raw = dict(source_id=tid, thread_id=tid, text=tid, title="", kind="article")
            db.execute("INSERT INTO sources VALUES (?,?,?,?,?)", (tid, tid, "article", i, k.dump(raw)))
            db.execute("INSERT INTO blocks VALUES (?,?,?,?,?,?,?)", (tid+"#text:0001", tid, "text", 1, 0, 3, tid))
        rows = [("pilot", None), ("article", "T-1"), ("article", "T-2"), ("article", "T-3"), ("revisit", "T-2")]
        for seq, (kind, tid) in enumerate(rows):
            inp = {"threads": [{"id": "T-0"}]} if seq == 0 else {}
            db.execute("INSERT INTO rounds VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                       (seq, kind, tid, "test", "", k.dump(inp), "{}", "{}", "{}", "", ""))
        db.execute("INSERT INTO meta VALUES ('reading_plan',?)", (k.dump(dict(after=3, first=1, last=3, priority=3)),))
        db.execute("INSERT INTO reports VALUES ('R-1',1,'Test','Test',1)")


def synthetic_round(db, run, **kwargs):
    """Only for transaction tests against T-* fixture records."""
    manifest = k.prepare_round(db, run, **kwargs)
    text = (run / "research.md").read_text(encoding="utf-8")
    (run / "research.md").write_text(text.replace("<!-- research-in-progress -->", "TEST\n<!-- research-complete -->"), encoding="utf-8")
    for name in ("research.first.md", "review.first.md", "review.md"):
        (run / name).write_text("Synthetic fixture " + name, encoding="utf-8")
    k.save(run / "decision.json", {"promotion_audit": []})
    return manifest


class TestLanes(unittest.TestCase):
    def setUp(self):
        # Place fixture repositories beside the release, outside its live workspace.
        tmp = tempfile.TemporaryDirectory(dir=ROOT.parent)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.base = self.root / "rolling" / lanes.DB
        shutil.copytree(ROOT / "rolling", self.root / "rolling", ignore=lanes.IGNORE)
        self.base.parent.mkdir()

    def test_production_pending_boundaries(self):
        plan = lanes.plan(ROOT)
        self.assertEqual(plan["base_seq"], 289)
        self.assertEqual([len(row["items"]) for row in plan["lanes"]], [200]*10 + [64])
        ids = [item["thread"] for row in plan["lanes"] for item in row["items"]]
        with closing(k.connect(BASE)) as db:
            original = k.status(db)
            self.assertNotIn("corpus_coverage", original)
            self.assertEqual(original["reading_progress"]["units"], 155)
            self.assertEqual(original["reading_progress"]["next_refresh_in"], 5)
            self.assertEqual(original["coverage"]["remaining_revisits"], 0)
            excluded = {t["id"] for t in k.round_data(db, 0)["input"]["threads"]}
            excluded.update(row[0] for row in db.execute("SELECT thread FROM rounds WHERE kind='article'"))
            actual = [r[0] for r in db.execute("SELECT id FROM sources WHERE kind='article' ORDER BY ordinal,id")]
        self.assertEqual(ids, [tid for tid in actual if tid not in excluded])
        self.assertEqual(len(set(ids)), 2064)

    def test_resume_relocations_and_isolation(self):
        small_database(self.base)
        plan = lanes.init(self.root, 3)
        self.assertEqual([[x["thread"] for x in l["items"]] for l in plan["lanes"]],
                         [["T-3","T-1","T-4"], ["T-5","T-6","T-7"]])
        lane = self.root / plan["lanes"][1]["root"]
        self.assertEqual(list((lane / lanes.DB.parent / "rounds").iterdir()), [])
        entry = lanes.entry(self.root, 2, prepare=True)
        self.assertEqual(entry, lanes.entry(self.root, 2))
        self.assertEqual(k.load(self.root / entry["run"] / "input.json")["thread"], "T-5")
        original = (self.root / entry["first_read"]).read_bytes()
        self.assertTrue(k.load((self.root / entry["refresh"]).with_suffix(".json"))["full_method_included"])
        periodic = lanes._tool(lane, "refresh_context.py", "--reason", "periodic")
        self.assertFalse(k.load(periodic["out"])["full_method_included"])
        self.assertEqual(lanes.init(self.root, 3), plan)
        with self.assertRaises(ValueError):
            lanes.init(self.root, 4)
        moved = self.root / "moved"
        moved.mkdir()
        for folder in ("rolling", "lanes"):
            (self.root / folder).rename(moved / folder)
        fresh = lanes.entry(moved, 2, prepare=True)
        self.assertNotEqual(fresh["first_read"], entry["first_read"])
        self.assertEqual((moved / entry["first_read"]).read_bytes(), original)
        self.assertIn(str(moved), (moved / fresh["first_read"]).read_text(encoding="utf-8"))

    def test_revisits_scope_commit_order_and_replay(self):
        small_database(self.base)
        plan = lanes.init(self.root, 3)
        repo = self.root / plan["lanes"][0]["root"]
        with closing(k.connect(repo / lanes.DB, True)) as db:
            self.assertEqual(k.find(db,"T-7","source")[0]["thread"], "T-7")
            package = self.root / "synthesis"
            synthetic_round(db, package, question="Test", reports=["R-1@1"])
            packet.build(repo, package, "review", "synthesis", package / "packets/review")
            k.commit(db, package)
            self.assertEqual(k.reading_progress(db)["units"], 0)
            for i, tid in enumerate(("T-3","T-1","T-4"), 1):
                run = self.root / f"test-{i}"
                inp = synthetic_round(db, run)
                self.assertEqual(inp["thread"], tid)
                k.save(run / "input.json", dict(inp, thread="T-7"))
                packet.build(repo, run, "review", "formal", run / "packets/review")
                with self.assertRaisesRegex(ValueError, "Revisit|next uncommitted"):
                    k.commit(db, run)
                self.assertEqual(k.latest(db), inp["base"])
                k.save(run / "input.json", inp)
                (run / "packets/review").rename(run / "packets/mismatched")
                packet.build(repo, run, "review", "formal", run / "packets/review")
                receipt = k.commit(db, run)
                self.assertEqual(receipt, k.commit(db, run))
                self.assertEqual(k.reading_progress(db)["units"], i)
                self.assertEqual(k.reading_progress(db)["refresh_due"], i == 3)
                self.assertEqual(k.reading_progress(db)["next_refresh_in"], 3 - i % 3)
            self.assertTrue(k.prepare_round(db, self.root / "extra")["done"])
            self.assertTrue(k.status(db)["coverage"]["done"])
            self.assertFalse(k.status(db)["corpus_coverage"]["done"])
            self.assertEqual(k.status(db)["completed_articles"], 4)
        self.assertEqual(lanes.init(self.root, 3), plan)
        state = lanes.status(self.root)
        self.assertEqual(state["coverage"]["remaining_articles"], 3)
        self.assertEqual(state["coverage"]["remaining_revisits"], 0)
        self.assertEqual(state["lanes"][1]["last_round"], 4)

    def test_review_relocation_receipt_and_done(self):
        small_database(self.base)
        plan = lanes.init(self.root, 1)
        info = plan["lanes"][-1]
        n = info["number"]
        repo = self.root / info["root"]
        run = repo / lanes.DB.parent / "rounds/K000005"
        with closing(k.connect(repo / lanes.DB, True)) as db:
            synthetic_round(db, run)
        self.assertEqual(lanes.entry(self.root, n)["stage"], "check_review_packet")
        (run / "decision.json").write_text("{", encoding="utf-8")
        self.assertEqual(lanes.entry(self.root, n, prepare=True)["stage"], "review_continue")
        saved = (run / "packets/review/manifest.json").read_bytes()
        moved = self.root / "relocated"
        moved.mkdir()
        for folder in ("rolling", "lanes"):
            (self.root / folder).rename(moved / folder)
        run = moved / run.relative_to(self.root)
        stage = lanes.entry(moved, n, prepare=True)
        self.assertEqual(stage["stage"], "review_continue")
        self.assertIn(str(moved), (moved / stage["read_now"][0]).read_text(encoding="utf-8"))
        self.assertEqual((run / "packets/review-1/manifest.json").read_bytes(), saved)
        k.save(run / "decision.json", {"promotion_audit": []})
        k.save(run / "receipt.json", {"seq": 5})
        self.assertEqual(lanes.entry(moved, n)["stage"], "check_receipt")
        (run / "receipt.json").unlink()
        with closing(k.connect(moved / info["db"], True)) as db:
            k.commit(db, run)
        end = lanes.entry(moved, n, prepare=True)
        self.assertEqual(end["stage"], "done")
        self.assertEqual(end["read_now"], [end["last_receipt"]])
        self.assertFalse(end["corpus_coverage"]["done"])
        self.assertEqual(end["unfinished"], [])

    def test_k289_archived_delivery_and_guards(self):
        """Replay the last migrated round on an isolated K288 snapshot."""
        source_run = BASE.parent / "rounds/K000289"
        with closing(k.connect(BASE)) as db:
            k.backup(db, self.base)
            archived = k.round_data(db, 289)
        with closing(k.connect(self.base, True)) as db, db:
            for claim, version in db.execute("SELECT id,version FROM claims WHERE seq=289").fetchall():
                db.execute("DELETE FROM claim_categories WHERE id=? AND version=?", (claim, version))
                db.execute("DELETE FROM evidence WHERE kind='claim' AND id=? AND version=?", (claim, version))
            for report, version in db.execute("SELECT id,version FROM reports WHERE seq=289").fetchall():
                db.execute("DELETE FROM report_dependencies WHERE id=? AND version=?", (report, version))
                db.execute("DELETE FROM evidence WHERE kind='report' AND id=? AND version=?", (report, version))
            for (observation,) in db.execute("SELECT id FROM observations WHERE seq=289").fetchall():
                db.execute("DELETE FROM observation_categories WHERE observation=?", (observation,))
                db.execute("DELETE FROM observation_claims WHERE observation=?", (observation,))
            for table in ("semantic_links", "semantic_records", "relations", "observations", "claims", "reports", "rounds"):
                db.execute(f"DELETE FROM {table} WHERE seq=289")
        lanes.init(self.root, 3000)
        info = lanes.entry(self.root, 1, prepare=True)
        run = self.root / info["run"]
        repo = self.root / info["root"]
        out = run / "packets/review"
        self.assertEqual(k.load(run/"input.json")["thread"], archived["thread"])
        self.assertEqual(info["stage"], "research_first")
        self.assertEqual(info["read_now"], [info["first_read"]])
        # The Review decision names an external report; stage validation reads it.
        for report in k.load(source_run / "decision.json")["reports"]:
            if "file" in report:
                target = run / report["file"]
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source_run / report["file"], target)
        shutil.copytree(source_run / "drafts", run / "drafts")
        for name, expected, reading in (
            ("research.first.md", "research_continue", "packets/research/context.md"),
            ("research.md", "review_first", "packets/review/first_read.md"),
            ("review.first.md", "review_continue", "packets/review/context.md"),
            ("review.md", "review_continue", "packets/review/context.md"),
            ("decision.json", "main_review", "decision.json"),
        ):
            shutil.copyfile(source_run / name, run / name)
            stage = lanes.entry(self.root, 1, prepare=True)
            self.assertEqual(stage["stage"], expected)
            self.assertIn((run / reading).relative_to(self.root).as_posix(), stage["read_now"])
            self.assertEqual(stage["last_round"], 288)
            if expected == "review_first":
                self.assertEqual(stage["read_now"], [stage["first_read"]])
        with closing(k.connect(repo / lanes.DB, True)) as db:
            for name, message in (("research.md","no text"), ("research.first.md","research.first.md"),
                                  ("review.first.md","review.first.md")):
                path = run / name
                if name == "research.md":
                    size = k.load(run / "research.checkpoint.json")["prefix_bytes"]
                    path.write_bytes(path.read_bytes()[:size] + b"  \n<!-- research-complete -->\n")
                else:
                    path.write_text("  ", encoding="utf-8")
                if name != "review.first.md":
                    with self.assertRaisesRegex(ValueError, message):
                        packet.build(repo, run, "review", "formal", out)
                with self.assertRaisesRegex(ValueError, message):
                    k.commit(db, run)
                self.assertEqual(k.latest(db), 288)
                shutil.copyfile(source_run / name, path)
            review = k.load(out / "manifest.json")
            self.assertIn("first_read", review)
            self.assertNotIn(archived["artifacts"]["research.md"], (out/"first_read.md").read_text(encoding="utf-8"))
            out.rename(run / "packets/archived-review")
            with self.assertRaisesRegex(ValueError, "Missing Review manifest"):
                k.commit(db, run)
            (run / "packets/archived-review").rename(out)
            for name in ("review.md", "input.json", "input/thread.md", "research.md", "research.first.md"):
                path = run / name
                raw = path.read_bytes()
                if name == "review.md":
                    changed = b"   "
                elif name == "research.md":
                    changed = raw.replace(b"<!-- research-complete -->", b"extra\n<!-- research-complete -->")
                else:
                    changed = raw + b" "
                path.write_bytes(changed)
                with self.assertRaisesRegex(ValueError, "changed after dispatch|empty review.md"):
                    k.commit(db, run)
                self.assertEqual(k.latest(db), 288)
                path.write_bytes(raw)
            first = lanes._tool(repo, "knowledge.py", "round-commit", "--run", run)
            self.assertEqual(first, archived["changes"])
            self.assertEqual(first, k.commit(db, run))
            self.assertEqual(k.round_data(db, 289)["artifacts"], archived["artifacts"])
            self.assertEqual(k.status(db)["coverage"]["completed_units"], 1)
            self.assertEqual(k.next_article(db), {"id":"XH-319B724CE5"})
        self.assertEqual(lanes.status(self.root)["coverage"]["remaining_articles"], 2064)


if __name__ == "__main__":
    unittest.main()
