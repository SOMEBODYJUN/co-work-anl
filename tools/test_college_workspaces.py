"""Prepared Boss identities, real local Git publication and exact resume contracts.

Fixtures use a temporary bare origin. They do not run College research, call
models, use account credentials or publish to GitHub.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CollegeWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.source = self.root / "source"
        self.source.mkdir()
        actual = Path(__file__).resolve().parents[1]
        files = ["work.py", "AGENTS.md", "README.md", ".gitignore",
                 "prompts/research-runtime.md", "archives/college-analysis/README.md",
                 "research/registry.json", "research/agent-design/spec-template.json"]
        files += [str(p.relative_to(actual)) for p in (actual / "tools").glob("*.py")
                  if not p.name.startswith("test_")]
        files += [str(p.relative_to(actual))
                  for p in (actual / "archives/college-analysis/workspaces").rglob("*")
                  if p.is_file()]
        for name in files:
            destination = self.source / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(actual / name, destination)
        self.git(self.source, "init", "-q", "-b", "college-analyses")
        self.git(self.source, "config", "user.name", "Workspace fixture")
        self.git(self.source, "config", "user.email", "fixture@example.invalid")
        self.git(self.source, "add", ".")
        self.git(self.source, "commit", "-qm", "Platform fixture only")
        self.remote = self.root / "origin.git"
        self.git(self.root, "clone", "-q", "--bare", str(self.source), str(self.remote))

    def git(self, cwd, *args):
        result = subprocess.run(["git", *args], cwd=cwd, capture_output=True,
                                text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def start(self, boss, *, resume=True, directory=None):
        directory = directory or self.root / boss.lower()
        command = [sys.executable, str(self.source / "work.py"), "--repo", str(directory),
                   "start", "--remote", str(self.remote), "--branch", "college-analyses",
                   "--save", "college-analysis", "--actor", boss, "--role", "boss",
                   "--auth", "ssh"]
        if resume:
            command.append("--resume")
        return directory, subprocess.run(command, capture_output=True, text=True, timeout=30)

    def work(self, repo, *args):
        return subprocess.run([sys.executable, str(repo / "work.py"), *args],
                              cwd=repo, capture_output=True, text=True, timeout=45)

    def test_prepared_identities_resume_in_distinct_clones_without_starting_research(self):
        instances = []
        for boss in ("Boss1", "Boss2"):
            repo, result = self.start(boss)
            self.assertEqual(result.returncode, 0, result.stderr)
            receipt = json.loads(result.stdout)
            self.assertEqual(receipt["actor"], boss)
            self.assertEqual(receipt["archive_scope"], "archives/college-analysis")
            self.assertEqual(receipt["research_status"], "runtime-ready-problem-not-started")
            self.assertEqual(self.git(repo, "config", "wcg.actor"), boss)
            instances.append(self.git(repo, "config", "wcg.instance"))
            self.assertFalse((repo / "research/runs").exists())
        self.assertNotEqual(*instances)

    def test_existing_identity_requires_resume_and_cannot_silently_change_boss(self):
        repo, result = self.start("Boss1", resume=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--resume", result.stderr)
        repo, result = self.start("Boss1", directory=repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        _, changed = self.start("Boss2", directory=repo)
        self.assertNotEqual(changed.returncode, 0)
        self.assertEqual(self.git(repo, "config", "wcg.actor"), "Boss1")

    def test_two_boss_checkpoints_merge_preserve_both_and_visit_remote_journal(self):
        first, a = self.start("Boss1")
        second, b = self.start("Boss2")
        self.assertEqual(a.returncode, 0, a.stderr)
        self.assertEqual(b.returncode, 0, b.stderr)
        for boss, repo in (("Boss1", first), ("Boss2", second)):
            relative = "archives/college-analysis/workspaces/" + boss
            journal = repo / relative / "journal.md"
            with journal.open("a", encoding="utf-8") as stream:
                stream.write("\n" + boss + " platform fixture; no research experiment.\n")
            result = self.work(repo, "checkpoint", relative, "-m", boss + " platform fixture")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"], "pushed")
        visited = self.work(second, "visit", "Boss1", "--path", "journal.md")
        self.assertEqual(visited.returncode, 0, visited.stderr)
        self.assertIn("Boss1 platform fixture", json.loads(visited.stdout)["text"])
        for boss in ("Boss1", "Boss2"):
            text = self.git(self.remote, "show", "refs/heads/college-analyses:" +
                            "archives/college-analysis/workspaces/" + boss + "/journal.md")
            self.assertIn(boss + " platform fixture", text)

    def test_unassigned_template_cannot_create_run_or_force_old_model(self):
        repo, started = self.start("Boss1")
        self.assertEqual(started.returncode, 0, started.stderr)
        result = self.work(repo, "research", "init", "not-a-research-run", "--spec",
                           "research/agent-design/spec-template.json", "--mode", "open")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("template_only", result.stderr)
        self.assertFalse((repo / "research/runs/not-a-research-run").exists())
        module_path = str(repo / "tools")
        code = "import sys;sys.path.insert(0,sys.argv[1]);import research_runtime as r;print(r.WORKER_LAUNCH)"
        settings = subprocess.run([sys.executable, "-c", code, module_path],
                                  capture_output=True, text=True, check=True).stdout
        self.assertNotIn("gpt-6.1-sol", settings)
        self.assertNotIn("ultra", settings)


if __name__ == "__main__":
    unittest.main()
