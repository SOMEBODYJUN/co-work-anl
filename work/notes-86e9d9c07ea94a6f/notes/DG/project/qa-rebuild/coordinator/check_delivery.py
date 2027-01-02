#!/usr/bin/env python3
"""Check DG delivery links and per-page provenance; visual review remains separate."""

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PAGE_HEADING = re.compile(r"^#{2,3} (?:物理第 |物理页 |第 )(\d+)(?: 页)?\s*$", re.M)
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
BROKEN = re.compile(r"(?m)^abla(?:_|\b)|^e(?:0|_|=|\b)|(?<!\\)qquad")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(path):
    body = path.read_text(encoding="utf-8")
    links = [m.group(1).split("#", 1)[0] for m in LINK.finditer(body)]
    local = [link for link in links if link and not re.match(r"^[a-z]+://", link)]
    missing = sorted({link for link in local if not (path.parent / link).is_file()})
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": sha(path),
        "lines": len(body.splitlines()),
        "links": len(links),
        "missing_local_links": missing,
        "broken_math_line_numbers": [body.count("\n", 0, m.start()) + 1 for m in BROKEN.finditer(body)],
        "page_headings": sorted(set(map(int, PAGE_HEADING.findall(body)))),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--study", type=Path, default=ROOT / "output/DG/study-notes.md")
    parser.add_argument("--source", type=Path, default=ROOT / "output/DG/source-transcript.md")
    args = parser.parse_args()
    source = check(args.source.resolve())
    study = check(args.study.resolve())
    missing_pages = sorted(set(range(1, 68)) - set(source["page_headings"]))
    print(json.dumps({"source": source, "study": study,
                      "source_missing_page_headings": missing_pages},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
