"""Synthetic losslessness, location, and capacity accounting checks."""
from __future__ import annotations

import hashlib
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from tools.author_clone.article_units import (
    build_units, build_units_from_archive, format_memory, split_article,
)


class ArticleUnitTests(unittest.TestCase):
    def test_exact_byte_and_character_offsets_with_crlf_unicode_bom(self):
        raw = ("\ufeff---\r\npublished_at: \"2025-02-03 12:34\"\r\n---\r\n\r\n"
               "甲乙🙂\r\n\r\nvery-long-paragraph-αβγ\r\n尾\r\n").encode("utf-8")
        units = split_article(raw, article_id="0042",
                              filename="0042_2025-02-03_标题.md", max_chars=12)
        self.assertEqual(b"".join(u["text"].encode() for u in units), raw)
        self.assertEqual(units[0]["text"][0], "\ufeff")
        self.assertEqual(units[0]["published_at"], "2025-02-03 12:34")
        self.assertEqual(units[0]["global_time"], 4200001)
        decoded = raw.decode("utf-8")
        for i, unit in enumerate(units):
            self.assertLessEqual(len(unit["text"]), 12)
            self.assertEqual(decoded[unit["char_start"]:unit["char_end"]], unit["text"])
            self.assertEqual(raw[unit["byte_start"]:unit["byte_end"]], unit["text"].encode())
            self.assertEqual(unit["article_sha256"], hashlib.sha256(raw).hexdigest())
            self.assertTrue(format_memory(unit).endswith(unit["text"]))
            if i:
                self.assertEqual(unit["char_start"], units[i - 1]["char_end"])
                self.assertEqual(unit["byte_start"], units[i - 1]["byte_end"])
        self.assertEqual(units[-1]["byte_end"], len(raw))

    def test_manifest_subset_does_not_reset_global_time_and_hashes_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "0123_2024-01-02_one.md"
            raw = b"---\npublished_at: 2024-01-02 03:04\n---\n\nbody\n"
            path.write_bytes(raw)
            row = {"id": "0123", "filename": path.name, "path": str(path),
                   "sha256": hashlib.sha256(raw).hexdigest()}
            units, report = build_units({"articles": [row]}, max_chars=20)
            self.assertEqual(units[0]["global_time"], 12300001)
            self.assertEqual(report["article_count"], 1)
            self.assertEqual(report["original_chars"], len(raw))
            self.assertEqual(report["longest_retrieval_memory_chars"],
                             sum(len(format_memory(u)) for u in units))
            path.write_bytes(raw + b"changed")
            with self.assertRaisesRegex(ValueError, "changed"):
                build_units({"articles": [row]})

    def test_archive_skips_catalog_and_rejects_bad_utf8(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "source.zip"
            with ZipFile(archive, "w") as z:
                z.writestr("0002_2024-02-02_two.md", "二\r\n\r\nsecond")
                z.writestr("0001_2024-02-01_one.md", "first\n")
                z.writestr("00_文章清单.md", "catalog")
            units, report = build_units_from_archive(archive, max_chars=5)
            self.assertEqual(report["article_count"], 2)
            self.assertEqual([u["article_id"] for u in units if u["unit_index"] == 1],
                             ["0001", "0002"])
            self.assertEqual(report["original_bytes"], len("二\r\n\r\nsecond".encode()) + 6)
            with self.assertRaises(UnicodeDecodeError):
                split_article(b"\xff", article_id="0001", filename="0001_2024-02-01_bad.md")


if __name__ == "__main__":
    unittest.main()
