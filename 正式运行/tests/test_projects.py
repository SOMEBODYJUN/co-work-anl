"""Independent checkouts, disjoint writers, and Git snapshot exchange. No model calls."""
from contextlib import closing
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import unittest

import test_research as research_fixture
import test_lanes as lane_fixture
from research import engine, profiles
from research.catalog import Catalog
import lanes


class Projects(unittest.TestCase):
    def setUp(self):
        self.fixture = research_fixture.Research()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.seed = self.fixture.root
        for number in (1, 2):
            with closing(sqlite3.connect(self.seed / f"lane{number}.db")) as db, db:
                for seq in range(1, 5):
                    research_fixture.insert_round(db, seq, "A" if number == 1 else "B")
        self.fixture.cli("sync", "--batch", "1")
        tmp = tempfile.TemporaryDirectory(dir=self.seed.parent)
        self.addCleanup(tmp.cleanup)
        self.temp = Path(tmp.name)
        self.parser = engine.parser()

    def cli(self, root, *args):
        return engine.run(self.parser.parse_args(["--root", str(root), *map(str, args)]))

    def clone(self, number):
        root = self.temp / f"researcher-{number}"
        shutil.copytree(self.seed, root)
        profiles.activate(root, f"研究者{number}", 4)
        self.cli(root, "sync")
        return root

    def send(self, root, command, task, session, content):
        path = root / f"{session}-{command}.txt"
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
        return self.cli(root, command, task, "--session", session, "--file", path)

    def publish(self, root, task=None, parent=None, trial=False):
        if task is None:
            with engine.state(root, write=True) as db:
                task = db.execute("SELECT id FROM task WHERE state='author_pool' ORDER BY id").fetchone()[0]
        with engine.state(root) as db, Catalog(root) as cat:
            ref = engine.refs(db, task)[0]
            thread = cat.material(ref)["threads"][0]
        source = f"[src:{thread}#text:0001]"
        final = dict(question="Synthetic comparison", report=dict(title="Synthetic report", body=source), claims=[])
        if parent:
            final["report"]["parent"] = parent
            final["report"]["body"] += f" [report:{parent}]"
        author, reviewer = f"author-{task}", f"reviewer-{task}"
        self.cli(root, "take", "--role", "author", "--task", task, "--session", author, "--model", "fixture")
        self.send(root, "first", task, author, source)
        if trial:
            candidate, dataset, evaluator = [root/name for name in ("candidate.json", "data.json", "evaluate.py")]
            candidate.write_text("{}")
            dataset.write_text("{}")
            evaluator.write_text('print(\'{"metrics":{"value":' + str(profiles.load(root)["number"]) + '}}\')')
            result = self.cli(root, "experiment", task, "--session", author, "--hypothesis", "Fixture measure",
                              "--candidate", candidate, "--dataset", dataset, "--evaluator", evaluator)
            final["report"]["body"] += f" [trial:{result['id']}]"
        self.send(root, "draft", task, author, final)
        self.cli(root, "take", "--role", "reviewer", "--task", task, "--session", reviewer, "--model", "fixture")
        self.send(root, "first", task, reviewer, source)
        self.send(root, "compare", task, reviewer, "Synthetic independent comparison")
        self.send(root, "review", task, reviewer, dict(verdict="accept", feedback="Fixture checked", final=final))
        return self.send(root, "publish", task, "coordinator", "Synthetic publication decision")

    def exchange(self, source, target):
        path = profiles.state_path(source)
        out = target / path.relative_to(source)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, out)

    def test_four_independent_material_partitions_preserve_baseline(self):
        original = (self.seed / "research/state.sqlite").read_bytes()
        expected = set()
        with closing(sqlite3.connect(self.seed / "research/state.sqlite")) as db:
            expected.update(r[0] for r in db.execute("SELECT ref FROM inputs WHERE primary_batch=1"))
        seen, tasks = set(), set()
        for number in range(1, 5):
            root = self.clone(number)
            with engine.state(root, write=True) as db:
                owned = {r[0] for r in db.execute("SELECT ref FROM inputs WHERE primary_batch=1")}
                self.assertFalse(owned & seen)
                seen.update(owned)
                with db:
                    tasks.add(engine.new_task(db, "Independent topic", [next(iter(expected))]))
            self.assertEqual((root / "research/state.sqlite").read_bytes(), original)
            self.assertEqual(self.cli(root, "sync")["created_tasks"], [])
        self.assertEqual(seen, expected)
        self.assertEqual(len(tasks), 4)

    def test_peer_publications_cursor_and_independent_revision_branch(self):
        first, second = self.clone(1), self.clone(2)
        one = self.publish(first, trial=True)["report"]
        self.exchange(first, second)
        with Catalog(second) as cat:
            cursor = cat.index()["cursor"]
            self.assertTrue(cat.trace(one)["original_blocks"])
            self.assertIn("[trial:researcher-1:1]", cat.show("report", one)["body"])
            self.assertEqual(cat.show("trial", "researcher-1:1")["metrics"], {"value": 1})
        two = self.publish(second, trial=True)["report"]
        with Catalog(second) as cat:
            self.assertEqual(cat.show("trial", "researcher-2:1")["metrics"], {"value": 2})
            self.assertEqual(cat.show("trial", "researcher-1:1")["metrics"], {"value": 1})
            updates = {r["ref"] for r in cat.index(previous=cursor)["updates"]}
            self.assertIn(two, updates)
        self.exchange(second, first)
        with Catalog(first) as cat:
            key = next(k for k in cat.semantic_keys() if cat.owns(k))
        task = self.cli(first, "propose", "--session", "coord", "--topic", "Continue own result", "--refs", key)["task"]
        revised = self.publish(first, task, one)["report"]
        self.assertEqual(revised, one.rsplit("@", 1)[0] + "@2")
        self.exchange(first, second)
        with Catalog(second) as cat:
            self.assertIn(revised, {r["ref"] for r in cat.index(previous=cursor)["updates"]})
            key = next(k for k in cat.semantic_keys() if cat.owns(k))
        task = self.cli(second, "propose", "--session", "coord", "--topic", "Independent branch", "--refs", key)["task"]
        fork = self.publish(second, task, revised)["report"]
        self.assertNotEqual(fork.rsplit("@", 1)[0], revised.rsplit("@", 1)[0])
        with Catalog(second) as cat:
            self.assertEqual(cat.show("report", fork)["parent"], revised)
            self.assertIn(revised, cat.trace(fork)["dependencies_including_root"])

    def test_git_merges_disjoint_research_states(self):
        def git(root, *args):
            return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.test", *args], cwd=root, stderr=subprocess.DEVNULL)
        (self.seed / ".gitignore").write_text(".project-local.json\n*.txt\n", encoding="utf-8")
        git(self.seed, "init", "-q")
        git(self.seed, "add", ".")
        git(self.seed, "commit", "-qm", "Fixture seed")
        bare = self.temp / "remote.git"
        git(self.temp, "init", "--bare", "-q", str(bare))
        git(self.seed, "remote", "add", "origin", str(bare))
        git(self.seed, "push", "-q", "origin", "HEAD")
        roots = []
        for number in (1, 2):
            root = self.temp / f"git-{number}"
            git(self.temp, "clone", "-q", str(bare), str(root))
            profiles.activate(root, f"研究者{number}", 4)
            self.cli(root, "sync")
            self.publish(root)
            git(root, "add", f"research/streams/researcher-{number}")
            git(root, "commit", "-qm", f"Researcher {number}")
            roots.append(root)
        git(roots[0], "push", "-q", "origin", "HEAD")
        git(roots[1], "pull", "-q", "--no-rebase", "--no-edit")
        git(roots[1], "push", "-q", "origin", "HEAD")
        reader = self.temp / "reader"
        git(self.temp, "clone", "-q", str(bare), str(reader))
        with Catalog(reader) as cat:
            self.assertEqual(len(cat.search("report", "Synthetic report")), 2)
            self.assertEqual(set(cat.research_cursors), {"research", "research/researcher-1", "research/researcher-2"})
        profiles.activate(reader, "研究协调者", 4)
        self.cli(reader, "sync")
        board = self.cli(reader, "board")
        self.assertEqual({row["stream"] for row in board["streams"]},
                         {"research", "research/coordinator", "research/researcher-1", "research/researcher-2"})
        self.assertEqual(len(self.cli(reader, "published")), 2)

    def test_single_rolling_chat_initializes_only_its_queue(self):
        fixture = lane_fixture.TestLanes()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        lane_fixture.small_database(fixture.base)
        profiles.activate(fixture.root, "滚雪球2", 4)
        plan = lanes.init(fixture.root, 3, only=[2])
        (fixture.root / "workspace.json").write_text(json.dumps(dict(base_seq=plan["base_seq"],
            base_db="rolling/" + lanes.DB.as_posix(), method_root="rolling", researchers=4, lanes=plan["lanes"])))
        self.assertEqual([p.name for p in (fixture.root / "lanes").iterdir()], ["rolling-2"])
        self.assertEqual(lanes.entry(fixture.root, 2, prepare=True)["stage"], "research_first")
        self.assertEqual(lanes.status(fixture.root)["unpublished_lanes"], ["rolling-1"])
        with self.assertRaises(ValueError):
            profiles.check_role(fixture.root, "滚雪球1")


if __name__ == "__main__":
    unittest.main()
