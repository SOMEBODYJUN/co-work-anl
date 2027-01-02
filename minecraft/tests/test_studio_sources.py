"""The public tests construct tiny sources. No user uploads are required."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("studio_sources", ROOT / "minecraft/tools/studio_sources.py")
sources = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sources)


class StudioSources(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        local = patch.multiple(sources, ROOT=self.root, PRIVATE=self.root / ".state/pages")
        local.start()
        self.addCleanup(local.stop)

    def test_duplicate_chapter_numbers_and_exact_resume(self):
        path = self.root / "story.txt"
        path.write_bytes("说明\r\n第1章初见\r\n　　石桥\r\n\r\n月光\r\n第1章再见\r\n雨".encode("gb18030"))
        scan = sources.inspect_book(path, units=True)
        self.assertEqual(scan["encoding"], "gb18030")
        self.assertEqual(scan["unit_count"], 2)
        self.assertEqual(scan["preamble"], 1)
        self.assertNotIn("石桥", json.dumps(scan, ensure_ascii=False))
        first = sources.inspect_book(path, unit=1, count=1)
        self.assertEqual(first["locator"], "u1:p1-1")
        self.assertEqual(first["paragraphs"], [{"n": 1, "line": 3, "text": "　　石桥"}])
        second = sources.inspect_book(path, **first["next"])
        self.assertEqual(second["paragraphs"][0]["line"], 5)
        last = sources.inspect_book(path, **second["next"])
        self.assertEqual(last["paragraphs"][0]["text"], "雨")
        self.assertIsNone(last["next"])
        self.assertEqual(last, sources.inspect_book(path, locator=last["locator"]))

    def test_only_exact_edition_uses_manual_boundaries(self):
        path = self.root / "story.txt"
        path.write_text("第1章\n一\n错写的章题\n二\n分隔符\n三\n尾注", encoding="utf-8")
        edition = {"extra_headings": [3], "untitled_markers": [5], "trailer_start": 7}
        card = {"id": "src-test", "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "format": "txt", "structure": edition}
        catalog = self.root / "index.json"
        catalog.write_text(json.dumps([card]), encoding="utf-8")
        with patch.object(sources, "CATALOG", catalog):
            scan = sources.inspect_book(path, units=True, source="src-test")
            self.assertEqual([u["marker"] for u in scan["units"]], ["heading", "irregular", "untitled"])
            self.assertEqual(sources.inspect_book(path, unit=3)["paragraphs"], [{"n": 1, "line": 6, "text": "三"}])
            path.write_bytes(path.read_bytes() + b"!")
            self.assertEqual(sources.inspect_book(path)["unit_count"], 1)
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                sources.inspect_book(path, source="src-test")

    def test_bounds_and_plain_text(self):
        path = self.root / "notes.txt"
        path.write_text("雨夜\n石桥", encoding="utf-8")
        self.assertEqual(sources.inspect_book(path, unit=1)["paragraphs"][0]["line"], 1)
        for options in ({"unit": 0}, {"unit": 2}, {"unit": 1, "count": 101},
                        {"unit": 1, "start": 3}, {"locator": "u1:p1-3"},
                        {"locator": "u1:p2-1"}, {"locator": "u1:page"}, {"locator": "bad"}):
            with self.subTest(**options), self.assertRaises(ValueError):
                sources.inspect_book(path, **options)

    def test_epub_spine_beats_zip_and_navigation_order(self):
        path = self.root / "test.epub"
        with ZipFile(path, "w") as archive:
            archive.writestr("META-INF/container.xml",
                             '<container><rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
            archive.writestr("OPS/book.opf", """
                <package xmlns="http://www.idpf.org/2007/opf">
                  <manifest>
                    <item id="b" href="txt/b.xhtml" media-type="application/xhtml+xml"/>
                    <item id="a" href="a.xhtml" media-type="application/xhtml+xml"/>
                    <item id="img" href="plate.jpg" media-type="image/jpeg"/>
                    <item id="audio" href="missing.mp3" media-type="audio/mpeg"/>
                    <item id="toc" href="nav.ncx" media-type="application/x-dtbncx+xml"/>
                  </manifest>
                  <spine toc="toc"><itemref idref="a"/><itemref idref="b"/></spine>
                </package>""")
            archive.writestr("OPS/nav.ncx", """
                <ncx><navMap>
                  <navPoint><navLabel><text>Alias</text></navLabel><content src="txt/b.xhtml#b"/></navPoint>
                  <navPoint><navLabel><text>B</text></navLabel><content src="txt/b.xhtml"/></navPoint>
                </navMap></ncx>""")
            archive.writestr("OPS/txt/b.xhtml", """
                <html xmlns="http://www.w3.org/1999/xhtml"><head><title>B</title></head>
                <body><p>石<span>桥</span>\n旧址</p><audio src="../missing.mp3"/><p>雨</p></body></html>""")
            archive.writestr("OPS/a.xhtml", '<html><body><img src="plate.jpg"/></body></html>')
            archive.writestr("OPS/plate.jpg", b"test image bytes")
        scan = sources.inspect_book(path, units=True)
        self.assertEqual(scan["audio_files"], 1)
        self.assertEqual(scan["image_files"], 1)
        self.assertEqual(scan["units"][1]["navigation"], ["Alias", "B"])
        self.assertFalse(sources.PRIVATE.exists())
        plate = sources.inspect_book(path, locator="u1:page")
        self.assertEqual((self.root / plate["render"]).read_bytes(), b"test image bytes")
        body = sources.inspect_book(path, **plate["next"])
        self.assertEqual(body["locator"], "u2:p1-2")
        self.assertEqual(body["path"], "OPS/txt/b.xhtml")
        self.assertEqual(body["paragraphs"][0]["text"], "石桥\n旧址")

    def test_epub_resource_paths_stay_internal(self):
        for href in ("https://example.invalid/", "//example.invalid/foo", "../../out", "%2Ftmp/out"):
            with self.subTest(href=href), self.assertRaises(ValueError):
                sources.member("OPS/book.opf", href)

    @unittest.skipUnless(importlib.util.find_spec("pymupdf"), "optional PDF reader unavailable")
    def test_pdf_text_and_image_pages(self):
        import pymupdf
        path = self.root / "test.pdf"
        with pymupdf.open() as book:
            page = book.new_page(width=150, height=100)
            page.insert_text((15, 30), "Stone bridge")
            image = page.get_pixmap().tobytes("png")
            scan = book.new_page(width=150, height=100)
            scan.insert_image(scan.rect, stream=image)
            book.set_toc([[1, "Intro", 1]])
            book.save(path)
        index = sources.inspect_book(path, units=True)
        self.assertEqual(index["pages_with_text"], 1)
        self.assertEqual(index["pages_with_images"], 1)
        self.assertEqual(index["units"][0]["bookmarks"], ["Intro"])
        self.assertFalse(sources.PRIVATE.exists())
        words = sources.inspect_book(path, locator="u1:p1-1")
        self.assertEqual(words["paragraphs"][0]["text"], "Stone bridge")
        self.assertEqual(len(words["paragraphs"][0]["bbox"]), 4)
        plate = sources.inspect_book(path, **words["next"])
        self.assertEqual(plate["paragraphs"], [])
        self.assertEqual(plate["locator"], "u2:page")
        self.assertTrue((self.root / plate["render"]).read_bytes().startswith(b"\x89PNG"))
        self.assertIsNone(plate["next"])


if __name__ == "__main__":
    unittest.main()
