"""Local-only fixtures, no real health, financial or messaging data."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from pp_test_paths import private_temp
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/inbox.py"
SPEC = importlib.util.spec_from_file_location("pp_inbox", SCRIPT)
inbox = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(inbox)


class InboxTests(unittest.TestCase):
    def setUp(self):
        temp = private_temp()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.source = self.root / "示例 文件.html"
        self.source.write_text("<style>hidden</style><p>你好 &amp; hello</p><script>ignored()</script>",
                               encoding="utf-8")
        self.dest = self.root / "Inbox"

    def test_import_html_and_duplicate(self):
        args = [sys.executable, "-I", "-X", "utf8", SCRIPT, self.source, "--kind", "wechat",
                "--dest", self.dest, "--title", "读物"]
        first = json.loads(subprocess.check_output(args))
        self.assertEqual(first["status"], "imported")
        folder = self.dest / hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.assertEqual((folder / "raw").read_bytes(), self.source.read_bytes())
        self.assertEqual((folder / "extracted.txt").read_text(encoding="utf-8"), "你好 & hello")
        manifest = json.loads((folder / "manifest.json").read_bytes())
        self.assertTrue(manifest["draft"])
        self.assertEqual(manifest["source_name"], self.source.name)
        self.assertEqual(manifest["title"], "读物")
        other = self.root / "copy.txt"
        other.write_bytes(self.source.read_bytes())
        result = inbox.ingest(other, self.dest, "document")
        self.assertEqual(result["status"], "duplicate")
        self.assertEqual(len(list(self.dest.iterdir())), 1)

    def test_preserve_each_user_edit(self):
        for name in ("raw", "manifest.json", "extracted.txt", "note.md"):
            target = self.dest / name
            with self.subTest(name=name):
                file = Path(inbox.ingest(self.source, target, "note")["directory"]) / name
                file.write_bytes(b"local edit")
                self.assertEqual(inbox.ingest(self.source, target, "note")["status"], "conflict")
                self.assertEqual(file.read_bytes(), b"local edit")


    def test_reject_database_and_non_files(self):
        with self.assertRaises(inbox.Problem):
            inbox.ingest(self.root, self.dest, "wechat")
        self.source.write_bytes(b"SQLite format 3\x00demo")
        with self.assertRaises(inbox.Problem):
            inbox.ingest(self.source, self.dest, "finance")
        self.assertFalse(list(self.dest.iterdir()))

    def test_no_links(self):
        link = self.root / "alias.html"
        try:
            link.symlink_to(self.source)
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(inbox.Problem):
            inbox.ingest(link, self.dest, "health")
        self.dest.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(inbox.Problem):
            inbox.ingest(self.source, self.dest, "health")

    def test_changed_source_leaves_no_partial_output(self):
        def change(*args):
            self.source.write_bytes(b"updated")
            return "copy"
        with patch.object(inbox, "extract", change), self.assertRaises(inbox.Problem):
            inbox.ingest(self.source, self.dest, "note")
        self.assertFalse(list(self.dest.iterdir()))

    def test_windows_cross_api_ctime_difference_and_handle_change(self):
        initial = self.source.lstat()
        fields = {name: getattr(initial, name) for name in (
            "st_mode", "st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns")}
        opened = SimpleNamespace(**dict(fields, st_ctime_ns=initial.st_ctime_ns + 1))
        with patch.object(inbox, "os") as windows:
            windows.name = "nt"
            windows.fstat.side_effect = [opened, opened]
            self.assertEqual(inbox.digest(self.source), hashlib.sha256(self.source.read_bytes()).hexdigest())
            changed = SimpleNamespace(**dict(fields, st_ctime_ns=initial.st_ctime_ns + 2))
            windows.fstat.side_effect = [opened, changed]
            with self.assertRaises(inbox.Problem):
                inbox.digest(self.source)
            for name in ("st_dev", "st_ino", "st_size", "st_mtime_ns"):
                with self.subTest(field=name):
                    other = SimpleNamespace(**{**fields, name: fields[name] + 1})
                    windows.fstat.side_effect = [other, other]
                    with self.assertRaises(inbox.Problem):
                        inbox.digest(self.source)

    def test_replaced_source_with_identical_content_is_rejected(self):
        def replace(*args):
            other = self.root / "replacement.html"
            other.write_bytes(self.source.read_bytes())
            other.replace(self.source)
            return "copy"
        with patch.object(inbox, "extract", replace), self.assertRaises(inbox.Problem):
            inbox.ingest(self.source, self.dest, "note")
        self.assertFalse(list(self.dest.iterdir()))

    def test_large_file_is_preserved_without_extraction(self):
        f = self.root / "big.txt"
        f.write_bytes(b"A" * (inbox.LIMIT + 1))
        folder = Path(inbox.ingest(f, self.dest, "document")["directory"])
        self.assertFalse((folder / "extracted.txt").exists())
        self.assertEqual((folder / "raw").stat().st_size, f.stat().st_size)


if __name__ == "__main__":
    unittest.main()
