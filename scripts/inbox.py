#!/usr/bin/env python3
"""Turn one explicitly chosen export into an inert, content-addressed local draft."""
from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import stat
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from workstation import Problem, check, check_private_output, no_links

KINDS = ("wechat", "health", "note", "document", "finance")
LIMIT = 2 * 1024 * 1024


class VisibleText(HTMLParser):
    hidden_tags = {"script", "style", "template", "noscript"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.hidden_tags:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in self.hidden_tags:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())


def fingerprint(st, *, cross_api=False):
    common = st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns
    # CPython gh-157671: on Windows lstat may report creation time while
    # fstat reports change time. Compare ctime only within the same API there.
    return common if cross_api and os.name == "nt" else (*common, st.st_ctime_ns)


def digest(source, copy=None):
    no_links(source)
    initial = source.lstat()
    check(stat.S_ISREG(initial.st_mode), "仅接受单个普通文件")
    sha = hashlib.sha256()
    with source.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        check(stat.S_ISREG(opened.st_mode)
              and fingerprint(initial, cross_api=True) == fingerprint(opened, cross_api=True),
              "源文件已变化")
        while block := stream.read(1024 * 1024):
            if copy:
                if copy.tell() == 0:
                    check(not block.startswith(b"SQLite format 3\x00"), "请使用导出文件，不能导入数据库")
                copy.write(block)
            sha.update(block)
        check(fingerprint(opened) == fingerprint(os.fstat(stream.fileno())), "处理期间源文件已变化")
    no_links(source)
    check(fingerprint(initial) == fingerprint(source.lstat()), "处理期间源文件已变化")
    return sha.hexdigest()


def extract(file, suffix):
    if suffix not in {".md", ".txt", ".html", ".htm"} or file.stat().st_size > LIMIT:
        return None
    data = file.read_bytes()
    try:
        content = data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
    except UnicodeError:
        return None
    if suffix in {".html", ".htm"}:
        parser = VisibleText()
        parser.feed(content)
        parser.close()
        content = "\n".join(parser.parts)
    return content


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def unchanged(target):
    """Check every owned file plus the manifest. Never repair or merge an existing draft."""
    no_links(target)
    if not target.is_dir():
        return False
    file = target / "manifest.json"
    no_links(file)
    if not file.is_file() or file.stat().st_size > 65536:
        return False
    try:
        body = file.read_bytes()
        info = json.loads(body)
        if not isinstance(info, dict) or body != encode(info):
            return False
        seal = info.pop("manifest_hash", None)
        if seal != hashlib.sha256(encode(info)).hexdigest():
            return False
        files = info["files"]
        if not isinstance(files, dict) or set(files) not in (
                {"raw", "note.md"}, {"raw", "note.md", "extracted.txt"}):
            return False
        if info["hash"] != target.name or files["raw"] != target.name:
            return False
        for name, sha in files.items():
            path = target / name
            no_links(path)
            if not path.is_file() or digest(path) != sha:
                return False
    except (ValueError, KeyError):
        return False
    return True


def ingest(source, dest, kind, title=None):
    source, dest = [Path(p).expanduser().absolute() for p in (source, dest)]
    no_links(source)
    no_links(dest)
    check_private_output(dest)
    check(source.is_file() and not source.name.startswith("."), "需要单个普通导出文件")
    check(source.suffix.lower() not in {".sqlite", ".sqlite3", ".db", ".db3", ".mdb", ".accdb", ".key", ".pem"}
          and not source.name.lower().endswith(("-wal", "-shm", "-journal")), "请先在应用内导出文件")
    title = source.stem if title is None else title
    check(kind in KINDS and isinstance(title, str) and title.strip() and len(title) <= 1000, "类型或标题不合法")
    before = fingerprint(source.lstat())
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest, prefix=".pp-import-") as temp:
        stage = Path(temp) / "draft"
        stage.mkdir()
        raw = stage / "raw"
        with raw.open("xb") as output:
            sha = digest(source, output)
        files = {"raw": sha}
        content = extract(raw, source.suffix.casefold())
        if content is not None:
            extracted = stage / "extracted.txt"
            extracted.write_bytes(content.encode("utf-8"))
            files[extracted.name] = digest(extracted)
        note = stage / "note.md"
        caption = " ".join(title.splitlines())
        note.write_bytes((
            f"# 导入草稿\n\n    {caption}\n\n类别为 {kind}，原件保存在同目录的 raw 文件中。\n\n"
            "原件和提取文本仅供阅读。请核对出处与内容，再决定需要记录的观点或待办。\n"
        ).encode("utf-8"))
        files[note.name] = digest(note)
        info = {"title": title, "kind": kind, "source_name": source.name,
                "hash": sha, "draft": True, "files": files}
        info["manifest_hash"] = hashlib.sha256(encode(info)).hexdigest()
        (stage / "manifest.json").write_bytes(encode(info))
        check(before == fingerprint(source.lstat()) and digest(source) == sha and digest(raw) == sha,
              "源文件在导入期间发生变化，草稿未保存")
        target = dest / sha
        no_links(target)
        if target.exists():
            status = "duplicate" if unchanged(target) else "conflict"
        else:
            stage.rename(target)
            status = "imported"
    return {"status": status, "hash": sha, "directory": str(target)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--dest", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=KINDS)
    parser.add_argument("--title")
    args = parser.parse_args(argv)
    try:
        result = ingest(args.source, args.dest, args.kind, args.title)
    except (Problem, OSError, ValueError) as exc:
        message = str(exc) if isinstance(exc, Problem) else type(exc).__name__
        print(json.dumps({"status": "error", "error": message}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 2 if result["status"] == "conflict" else 0


if __name__ == "__main__":
    raise SystemExit(main())
