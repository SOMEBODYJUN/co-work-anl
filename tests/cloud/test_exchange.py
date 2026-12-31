"""Two disposable local endpoints. Every transfer runs the real 1.76.1 CLI."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "stations/cloud/sync.py"
SPEC = importlib.util.spec_from_file_location("exchange", SCRIPT)
cloud = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cloud)
RCLONE = Path(os.environ["PP_TEST_RCLONE"]).resolve()


class ExchangeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory(prefix="云本 双端 ")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.local = self.root / "本机 甲" / "CloudExchange"
        self.peer = self.root / "云端 乙" / "CloudExchange"
        self.config = self.root / "状态" / "sync.json"
        self.state = self.config.with_name("state.json")
        self.a = self.local / "task-公开文献 对照.md"
        self.b = self.peer / self.a.name
        self.setup = ("setup", "--local", self.local, "--peer", self.peer)
        self.cli(*self.setup)

    def cli(self, *args, status=0):
        result = subprocess.run([sys.executable, "-I", "-X", "utf8", SCRIPT,
                                 "--rclone", RCLONE, "--config", self.config, *args],
                                encoding="utf-8", capture_output=True, timeout=60)
        report = result.stdout + result.stderr
        self.assertEqual(result.returncode, status, report)
        return report

    def test_incremental_dry_run_conflict_and_explicit_merge(self):
        self.a.write_bytes(b"start")
        new = self.peer / "task-返回结果.txt"
        new.write_bytes(b"cloud")
        preview = self.cli("preview")
        self.assertIn("取回 " + new.name, preview)
        self.assertIn("上传 " + self.a.name, preview)
        self.assertEqual(list(self.peer.iterdir()), [new])
        self.assertEqual(list(self.local.iterdir()), [self.a])
        self.assertFalse(self.state.exists())
        self.cli("run")
        self.assertEqual((self.local / new.name).read_bytes(), b"cloud")
        self.assertEqual(self.b.read_bytes(), b"start")
        previous = self.b.stat()
        self.cli("run")
        self.assertEqual(previous.st_mtime_ns, self.b.stat().st_mtime_ns)
        self.assertFalse((self.peer / ".history").exists())
        # Same length and timestamp must still propagate.
        self.a.write_bytes(b"local")
        os.utime(self.a, ns=(previous.st_atime_ns, previous.st_mtime_ns))
        self.cli("run")
        self.assertEqual(self.b.read_bytes(), b"local")
        self.assertEqual(next((self.peer / ".history").glob("*/" + self.a.name)).read_bytes(), b"start")
        self.b.write_bytes(b"cloud")
        self.cli("run")
        self.assertEqual(self.a.read_bytes(), b"cloud")
        self.a.write_bytes(b"ours")
        self.b.write_bytes(b"theirs")
        self.assertIn("请合并", self.cli("preview", status=2))
        self.assertFalse((self.local / ".merge").exists())
        self.assertIn("请合并", self.cli("run", status=2))
        self.assertEqual(self.a.read_bytes(), b"ours")
        self.assertEqual(self.b.read_bytes(), b"theirs")
        self.assertEqual(next((self.local / ".merge").glob("*/" + self.a.name)).read_bytes(), b"theirs")
        self.b.write_bytes(b"changed again")
        self.cli("merge", "--name", self.a.name, status=1)
        self.assertEqual(self.b.read_bytes(), b"changed again")
        self.cli("run", status=2)
        self.a.write_bytes(b"ours plus changed again")
        self.cli("merge", "--name", self.a.name)
        self.assertEqual(self.b.read_bytes(), self.a.read_bytes())
        self.assertIn("上传 0，取回 0", self.cli("run"))

    def test_never_propagate_deletions_or_scan_elsewhere(self):
        self.a.write_bytes(b"original")
        self.cli("run")
        self.a.unlink()
        self.b.write_bytes(b"changed after deletion")
        self.assertIn("单侧缺失", self.cli("run"))
        self.assertEqual(self.b.read_bytes(), b"changed after deletion")
        self.assertFalse(self.a.exists())
        self.cli("restore", "--name", self.a.name)
        self.assertEqual(self.a.read_bytes(), self.b.read_bytes())
        self.b.unlink()
        self.cli("run")
        self.assertFalse(self.b.exists())
        self.assertTrue(self.a.exists())
        self.cli("restore", "--name", self.a.name)
        self.assertEqual(self.a.read_bytes(), self.b.read_bytes())
        self.cli(*self.setup)
        self.cli("setup", "--local", self.root / "K70 PRO" / "CloudExchange", status=1)
        self.assertFalse((self.root / "K70 PRO").exists())

    def test_local_publication_and_sensitive_exclusions(self):
        for item in (".venv", "node_modules", "K70 PRO", "models", "build", "qrxnote", "财务"):
            (self.local / item).mkdir()
            (self.local / item / self.a.name).write_bytes(b"off limits")
        for item in ("task-cookies.md", ".env", "task-token.md", "task-data.zip", "private.md",
                     "task-账单.md", "method-key.exe", "task-venv.md", "task-weights.md"):
            (self.local / item).write_bytes(b"not allowed")
        fake = b"DO_NOT_EVER_EXPORT_123456"
        (self.local / "note-摘要.md").write_bytes(b'{"access_token": "' + fake + b'"}')
        (self.local / "task-过大.txt").write_bytes(b"k" * (cloud.LIMIT + 1))
        (self.local / "task-二进制.md").write_bytes(b"x\x00y")
        (self.peer / "task-远端.md").write_bytes(b"Cookie: " + fake)
        (self.peer / "note-未选择.md").write_bytes(b"not selected")
        method = self.local / "method-授权副本.md"
        method.write_bytes(b"exported method")
        note = self.local / "note-已选.md"
        note.write_bytes(b"exported note")
        outside = self.root / "private.md"
        outside.write_bytes(b"do not read")
        os.link(outside, self.local / "task-硬连接.md")
        if os.name != "nt":
            (self.local / "task-符号连接.md").symlink_to(outside)
        report = self.cli("run", status=2)
        self.assertNotIn(fake.decode(), report)
        for file in self.config.parent.iterdir():
            self.assertNotIn(fake, file.read_bytes())
        self.assertEqual({p.name for p in self.peer.iterdir()},
                         {"task-远端.md", "note-未选择.md", method.name, note.name})
        self.assertFalse((self.local / "task-远端.md").exists())
        self.assertFalse((self.local / "note-未选择.md").exists())
        (self.peer / method.name).write_bytes(b"cloud changed method")
        self.assertIn("请合并", self.cli("run", status=2))
        self.assertEqual(method.read_bytes(), b"exported method")
        self.assertEqual((self.peer / method.name).read_bytes(), b"cloud changed method")

    def test_daily_restart_lock_and_interrupted_native_copy(self):
        self.a.write_bytes(b"before")
        self.cli("due")
        self.a.write_bytes(b"after")
        self.assertIn("跳过", self.cli("due"))
        self.assertEqual(self.b.read_bytes(), b"before")
        with cloud.lock(self.config.parent):
            self.assertIn("已有交接", self.cli("run", status=1))
        state = json.loads(self.state.read_bytes())
        state["last"] = "2000-01-01"
        # Use the real CLI to reproduce a move-to-backup followed by a process stop.
        backup = ".history/" + "a" * 32
        state["pending"] = dict(name=self.a.name, dest="peer", old=cloud.digest(b"before"),
                                new=cloud.digest(b"after"), backup=backup)
        cloud.write(self.state, state)
        saved = self.peer / backup / self.b.name
        subprocess.run([RCLONE, "--config", os.devnull, "moveto", self.b, saved], check=True)
        self.cli("preview")
        self.assertFalse(self.b.exists())
        self.assertEqual(saved.read_bytes(), b"before")
        self.cli("due")
        self.assertEqual(self.b.read_bytes(), b"after")
        self.assertNotIn("pending", json.loads(self.state.read_bytes()))
        self.assertEqual(saved.read_bytes(), b"before")
        self.assertIn("跳过", self.cli("due"))

    def test_directory_swap_and_case_collisions(self):
        self.a.write_bytes(b"first")
        self.b.with_name("task-Case.md").write_bytes(b"one")
        (self.local / "task-case.md").write_bytes(b"two")
        self.assertIn("大小写", self.cli("run", status=1))
        self.assertFalse(self.b.exists())
        if os.name != "nt":
            moved = self.local.with_name("others")
            self.local.rename(moved)
            self.local.symlink_to(moved, target_is_directory=True)
            self.cli("run", status=1)
            self.assertFalse(self.b.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
