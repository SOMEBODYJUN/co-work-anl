"""Offline tests using only temporary homes, a toy git repo and no application accounts."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("desktop", HERE.parent / "integrations/prepare.py")
desktop = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(desktop)


class DesktopAdapters(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="pp 桌面 ")
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name).resolve()

    def test_pins_and_missing_checkout(self):
        desktop.verify_pins(desktop.PINS)
        with self.assertRaises(ValueError):
            desktop.source("maodie", self.path)
        with patch.dict(desktop.PINS, {"maodie": ("wrong/project", "1" * 40)}):
            with self.assertRaises(ValueError):
                desktop.verify_pins(["maodie"])

    def test_dock_protects_existing_plugin(self):
        target = self.path / ".gemini/config/plugins/skill-dock"
        target.mkdir(parents=True)
        marker = target / "existing"
        marker.write_bytes(b"mine")
        with self.assertRaises(ValueError):
            desktop.install_dock(self.path, self.path)
        self.assertEqual(marker.read_bytes(), b"mine")

    @unittest.skipUnless(shutil.which("git"), "requires git")
    def test_isolated_replay_preserves_local_edits(self):
        repo = self.path / "sample"
        repo.mkdir()
        git = lambda *args: desktop.run(repo, "git", *args, capture=True)
        git("init", "-q")
        git("config", "core.autocrlf", "false")
        (repo / "name").write_bytes(b"old\n")
        git("add", "name")
        git("-c", "user.name=fixture", "-c", "user.email=dev@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "test")
        sha = git("rev-parse", "HEAD")
        (repo / "name").write_bytes(b"new\n")
        (self.path / "patches").mkdir()
        (self.path / "patches/sample.patch").write_text(git("diff") + "\n", encoding="utf-8")
        dest = self.path / "桌面 目录"
        with patch.object(desktop, "HERE", self.path), patch.dict(desktop.PINS, {"sample": ("org/sample", sha)}):
            def replay():
                return desktop.prepare("sample", dest, self.path, self.path)
            target = replay()
            self.assertEqual((target / "name").read_bytes(), b"new\n")
            self.assertEqual(target, replay())
            (target / "name").write_bytes(b"keep")
            with self.assertRaises(ValueError):
                replay()
            self.assertEqual((target / "name").read_bytes(), b"keep")
            desktop.run(target, "git", "add", "name")
            with self.assertRaises(ValueError):
                replay()

    @unittest.skipUnless(shutil.which("node"), "requires node")
    def test_shared_cards(self):
        subprocess.run(["node", "--test", str(HERE / "test_integrations_cards.mjs")], check=True,
                       stdout=subprocess.PIPE, timeout=30)


if __name__ == "__main__":
    unittest.main()
