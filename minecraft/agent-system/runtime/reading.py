"""Public coordinates and derived observations. All original bytes and renders stay local."""
from __future__ import annotations

from functools import cached_property
from pathlib import Path
import re
from types import SimpleNamespace
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET

from ledger import DATA, PRIVATE, ROOT, digest, encode, identifier, load, public, require, write
import studio_sources as reader


BOOKS = DATA / "books"
BINDINGS = PRIVATE / "bindings"


def parser_id():
    return digest(Path(reader.__file__).read_bytes())


def inspect(path, fmt=None, **kwargs):
    # Upload services sometimes rename files without preserving their extension.
    source = SimpleNamespace(read_bytes=path.read_bytes, suffix="." + fmt) if fmt else path
    try:
        return reader.inspect_book(source, **kwargs)
    except Exception as exc:
        raise ValueError("无法解析原件或定位越界。核对格式、段落、图版。PDF 需要 PyMuPDF") from exc


def book_path(code):
    return BOOKS / (identifier(code) + ".json")


def registration(rows):
    require(rows and isinstance(rows, list), "批次应为含 id 和 path 的 JSON 列表")
    changes, bindings = {}, {}
    known = {load(p)["sha256"]: p.stem for p in BOOKS.glob("*.json")}
    for row in rows:
        code, path = identifier(row["id"]), Path(row["path"]).resolve()
        require(path.is_file() and (not path.is_relative_to(ROOT) or path.is_relative_to(PRIVATE.resolve())),
                "只在仓库外或 .state/production/ 内绑定授权原件")
        fmt = row.get("format", path.suffix.lower().lstrip("."))
        require(fmt in ("txt", "epub", "pdf"), "未知格式，显式指定 txt、epub 或 pdf")
        scan = inspect(path, fmt, units=True)
        fingerprint = scan["sha256"]
        require(known.get(fingerprint, code) == code,
                "同一版本已登记，请复用编号 " + known.get(fingerprint, ""))
        known[fingerprint] = code
        require(code not in bindings, "重复书号")
        # Empty text + no picture is not a readable image-only page.
        lengths = [u["paragraph_count"] or (0 if scan["format"] == "pdf" or u.get("images") else -1)
                   for u in scan["units"]]
        book = dict(id=code, sha256=fingerprint, format=scan["format"], parser=parser_id(),
                    lengths=lengths)
        card = book_path(code)
        if card.exists():
            require(load(card) == book, "同编号原件或解析结果不一致。新版须另登记，保留旧定位")
        else:
            changes[card] = encode(book)
        bindings[code] = str(path)
    for code, path in bindings.items():
        write(BINDINGS / f"{code}.json", encode(path))
    return changes, dict(registered=list(bindings), new=len(changes))


class Books:
    @cached_property
    def catalog(self):
        return {p.stem: load(p) for p in sorted(BOOKS.glob("*.json"))}

    def card(self, code):
        require(code in self.catalog, "原件未登记 " + code)
        return self.catalog[code]

    def path(self, code):
        path = load(BINDINGS / f"{identifier(code)}.json")
        return Path(path) if path and Path(path).is_file() else None

    def verify(self, code):
        card, path = self.card(code), self.path(code)
        require(path and card["parser"] == parser_id() and digest(path.read_bytes()) == card["sha256"],
                f"{code} 原件缺失、变动或解析器改变，核对授权并重新登记")

    def read(self, code, **kwargs):
        book, path = self.card(code), self.path(code)
        require(path and book["parser"] == parser_id(), "原件未绑定或解析器版本改变")
        data = inspect(path, book["format"], **kwargs)
        require(data["sha256"] == book["sha256"], "原件摘要不符，请重新登记")
        return data

    def browse(self, args):
        if args.unit is not None:
            page = self.read(args.id, unit=args.unit, start=args.start, count=args.count)
            return {}, dict(private_preview=page, coverage=False)
        scan = self.read(args.id, units=True)
        units = scan.pop("units")
        if args.text:
            book = self.card(args.id)
            data = self.path(args.id).read_bytes()
            require(digest(data) == book["sha256"], "检索时原件已改变")
            matches, total = [], 0
            for unit, n, text in paragraphs(scan, units, data):
                pos = text.casefold().find(args.text.casefold())
                if pos < 0:
                    continue
                total += 1
                if args.start <= total < args.start + args.count:
                    matches.append(dict(window=f"{args.id}@u{unit}:p{n}-{n}",
                                        context=text[max(0, pos-32):pos+len(args.text)+32]))
            return {}, dict(private_matches=matches, total=total, coverage=False,
                            limitation="正文文字检索。扫描图像须另行目读")
        if args.term:
            units = [u for u in units if args.term.casefold() in str(u).casefold()]
        return {}, dict(private_index=scan, matches=len(units), coverage=False,
                        units=units[args.start - 1:args.start - 1 + args.count])

    def segment(self, ref):
        code, sep, locator = ref.partition("@")
        match = reader.LOCATOR.fullmatch(locator)
        require(sep and match, "定位用 book@u1:p1-3 或 book@u1:page")
        sizes = self.card(code)["lengths"]
        unit = int(match[1])
        require(1 <= unit <= len(sizes), "单元越界")
        size = sizes[unit - 1]
        if not match[2]:
            require(size == 0, "非纯图页，须按真实段落定位")
            return (code, unit), 1, 1
        lo, hi = int(match[2]), int(match[3])
        require(1 <= lo <= hi <= size, "段落越界")
        return (code, unit), lo, hi

    def reserve(self, job, refs, occupied):
        for ref in refs:
            key, lo, hi = self.segment(ref)
            require(not any(a <= hi and b >= lo for a, b in occupied.get(key, [])),
                    "已覆盖或有重叠工作。先 coverage 选缺口，其他专题用独立 --lens")
            occupied.setdefault(key, []).append((lo, hi))
            code = key[0]
            self.verify(code)
            job["books"][code] = digest(encode(self.card(code)))
            job["windows"].append(ref)

    def gaps(self, windows, observed):
        gaps = []
        for ref in windows:
            (code, unit), lo, hi = self.segment(ref)
            for start, end in subtract(lo, hi, observed.get((code, unit), [])):
                gaps.append(ref if ref.endswith(":page") else f"{code}@u{unit}:p{start}-{end}")
        return gaps

    def coverage(self, code, intervals, start, count):
        sizes = self.card(code)["lengths"]
        missing, unread, seen, empty = [], 0, 0, []
        for unit, size in enumerate(sizes, 1):
            if size < 0:
                empty.append(unit)
                continue
            key = (code, unit)
            ref = f"{code}@u{unit}:" + (f"p1-{size}" if size else "page")
            gaps = self.gaps([ref], intervals)
            missing.extend(gaps)
            unseen = sum(b - a + 1 for _, a, b in map(self.segment, gaps))
            unread += unseen
            seen += (size or 1) - unseen
        return dict(id=code, observed=seen, unread=unread, gap_count=len(missing),
                    gaps=missing[start - 1:start - 1 + count], blank_units=empty,
                    measure="段落或纯图页。扫描、浏览、已预约未观察都不算覆盖")

    def window(self, job, draft, args, gaps):
        ref = args.window
        key, lo, hi = self.segment(ref)
        require(any(key == k and a <= lo <= hi <= b for k, a, b in map(self.segment, gaps)),
                "定位不在本次未读范围内。先用 context 查看缺口，或 extend 扩窗")
        code, locator = ref.split("@")
        data = self.read(code, locator=locator)
        paths = data.get("renders", [data["render"]] if data.get("render") else [])
        require(data["paragraphs"] or paths, "该单元无可读取文字或可渲染图片")
        receipt = digest(encode([data, [digest(Path(p).read_bytes()) for p in paths]]))
        local = draft / ".reads" / digest(ref.encode())
        if args.command == "read":
            # A local receipt proves retrieval only. It is deliberately not coverage.
            write(local, encode(receipt))
            remember(draft, data, paths)
            return {}, dict(private_window=data, visual_required=bool(paths), observed=False)
        require(load(local) == receipt, "本次尚未实际取回该窗口，或其内容已变")
        require(not paths or args.visual, "先查看所有 render 图版，再显式 --visual 确认")
        require(not args.visual or paths, "本窗口没有图版")
        note = public(args.note)
        check_copy(draft, note.encode(), text=True)
        job["observations"].append(dict(window=ref, note=note, visual=bool(paths),
                                         attempt=job["lease"]["attempt"]))
        return None


def subtract(lo, hi, intervals):
    for start, end in sorted(intervals):
        if start > hi:
            break
        if start > lo:
            yield lo, start - 1
        lo = max(lo, end + 1)
    if lo <= hi:
        yield lo, hi


def fragments(text):
    # A guard against ordinary copy/paste accidents, never a rights assessment.
    text = re.sub(r"\s+", "", text)
    return {digest(text[i:i + 24].encode())[:20] for i in range(len(text) - 23)}


def remember(draft, data, paths):
    mark = draft / ".reads/marks.json"
    known = load(mark, {})
    src = "".join(p["text"] for p in data["paragraphs"])
    write(mark, encode(dict(words=sorted(set(known.get("words", [])) | fragments(src)),
                            pages=sorted(set(known.get("pages", [])) |
                                         {digest(Path(p).read_bytes()) for p in paths}))))


def check_copy(draft, data, text):
    marks = load(draft / ".reads/marks.json")
    if marks:
        require(digest(data) not in marks["pages"] and
                (not text or not fragments(data.decode()).intersection(marks["words"])),
                "疑似直接复制本次原文或提取图。只公开自己的观察与创作")


def paragraphs(scan, units, data):
    """Stream private keyword hits in the reader's coordinate system, without rendering."""
    if scan["format"] == "txt":
        lines = data.decode(scan["encoding"]).splitlines()
        for info in units:
            first = info["first_line"] - (info["marker"] == "body")
            rows = (s for s in lines[first:info["last_line"]] if s.strip())
            for n, text in enumerate(rows, 1):
                yield info["unit"], n, text
    elif scan["format"] == "epub":
        with ZipFile(BytesIO(data)) as archive:
            for info in units:
                doc = ET.fromstring(reader.resource(archive, info["path"]))
                body = doc.find("{*}body")
                for n, row in enumerate(reader.xhtml_paragraphs(body), 1):
                    yield info["unit"], n, row["text"]
    else:
        import pymupdf
        with pymupdf.open(stream=data, filetype="pdf") as pdf:
            for i, page in enumerate(pdf, 1):
                rows = (b[4].strip() for b in page.get_text("blocks", sort=True)
                        if b[6] == 0 and b[4].strip())
                for n, text in enumerate(rows, 1):
                    yield i, n, text
