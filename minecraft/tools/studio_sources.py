"""Index local editions and read small, addressable parts without copying books into Git."""
from __future__ import annotations

import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "minecraft/design/studio-v1/source-index.json"
PRIVATE = ROOT / ".state/studio-v1/pages"
HEADING = re.compile(r"^第[0-9零〇一二三四五六七八九十百千两]+[章回节]")
LOCATOR = re.compile(r"u([1-9]\d*):(?:page|p([1-9]\d*)-([1-9]\d*))")


def save_page(name, data):
    PRIVATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = PRIVATE / name
    target.write_bytes(data)
    return str(target.relative_to(ROOT))


def text_units(data, edition, unit):
    encoding = edition.get("encoding", "utf-8-sig")
    try:
        lines = data.decode(encoding).splitlines()
    except UnicodeDecodeError:
        encoding = "gb18030"
        lines = data.decode(encoding).splitlines()
    if not lines:
        raise ValueError("empty TXT")
    # Exceptions are line coordinates tied to the exact edition by SHA-256.
    marks = {i: "heading" for i, line in enumerate(lines, 1)
             if len(line) <= 100 and HEADING.match(line)}
    marks.update(dict.fromkeys(edition.get("extra_headings", []), "irregular"))
    marks.update(dict.fromkeys(edition.get("untitled_markers", []), "untitled"))
    if not marks:
        marks = {1: "body"}
    end = edition.get("trailer_start", len(lines) + 1)
    starts = sorted(marks)
    meta = dict(encoding=encoding, lines=len(lines), preamble=starts[0] - 1,
                trailer=len(lines) + 1 - end)
    units, paragraphs = [], []
    for i, (begin, stop) in enumerate(zip(starts, starts[1:] + [end]), 1):
        marker = marks[begin]
        title = lines[begin - 1] if marker in {"heading", "irregular"} else None
        first_line = begin + (marker != "body")
        info = dict(unit=i, marker=marker, title=title, first_line=begin, last_line=stop - 1)
        units.append(info)
        if unit is None or unit == i:
            indices = [n for n in range(first_line, stop) if lines[n - 1].strip()]
            info["paragraph_count"] = len(indices)
            if unit == i:
                paragraphs = [dict(line=n, text=lines[n - 1]) for n in indices]
    return meta, units, paragraphs


def member(base, href):
    url = urlsplit(href)
    path = posixpath.normpath(posixpath.join(posixpath.dirname(base), unquote(url.path)))
    if url.scheme or url.netloc or path == ".." or path.startswith(("/", "../")):
        raise ValueError("expected an internal EPUB resource")
    return path


def resource(archive, path):
    entry = archive.getinfo(path)
    if entry.file_size > 32 * 1024 * 1024:
        raise ValueError("EPUB member exceeds 32 MiB")
    return archive.read(entry)


def xhtml_paragraphs(body):
    """Text in body order including nested inline spans and text outside p tags."""
    blocks = {"p", "li", "div", "br", "section", "h1", "h2", "h3", "h4", "h5", "h6", "tr"}
    text, rows = [], []

    def flush():
        paragraph = "".join(text).strip()
        if paragraph:
            rows.append(dict(text=paragraph))
        text.clear()

    def collect(node):
        tag = node.tag.rsplit("}", 1)[-1]
        if tag in {"script", "style", "video", "audio"}:
            return
        if tag in blocks:
            flush()
        text.append(node.text or "")
        for child in node:
            collect(child)
            text.append(child.tail or "")
        if tag in blocks:
            flush()

    collect(body)
    flush()
    return rows


def epub_units(data, unit, digest):
    with ZipFile(BytesIO(data)) as archive:
        container = ET.fromstring(resource(archive, "META-INF/container.xml"))
        rootfile = container.find(".//{*}rootfile")
        if rootfile is None:
            raise ValueError("missing EPUB rootfile")
        package = member("", rootfile.attrib["full-path"])
        opf = ET.fromstring(resource(archive, package))
        items = {item.attrib["id"]: (member(package, item.attrib["href"]), item.attrib["media-type"])
                 for item in opf.findall("{*}manifest/{*}item")}
        media = dict(items.values())
        meta = dict(package=package, image_files=sum(t.startswith("image/") for t in media.values()),
                    audio_files=sum(t.startswith("audio/") for t in media.values()))
        units, paragraphs = [], []
        spine = opf.findall("{*}spine/{*}itemref")
        # Keep navigation labels separate. Two labels may point to the same spine file.
        labels = {}
        if unit is None:
            for path, mime in media.items():
                if mime != "application/x-dtbncx+xml":
                    continue
                ncx = ET.fromstring(resource(archive, path))
                for point in ncx.iterfind(".//{*}navPoint"):
                    target = point.find("{*}content")
                    if target is not None:
                        ref = member(path, target.attrib["src"])
                        labels.setdefault(ref, []).append(point.findtext("{*}navLabel/{*}text"))
        for i, ref in enumerate(spine, 1):
            path, mime = items[ref.attrib["idref"]]
            if mime not in {"application/xhtml+xml", "text/html"}:
                raise ValueError("expected an XHTML spine")
            if unit and i != unit:
                units.append(dict(unit=i, path=path))
                continue
            doc = ET.fromstring(resource(archive, path))
            body = doc.find("{*}body")
            if body is None:
                raise ValueError(f"missing XHTML body in unit {i}")
            images = [member(path, img.attrib["src"]) for img in body.iterfind(".//{*}img")]
            rows = xhtml_paragraphs(body)
            info = dict(unit=i, path=path, title=doc.findtext("{*}head/{*}title"),
                        images=images, paragraph_count=len(rows))
            if path in labels:
                info["navigation"] = labels[path]
            units.append(info)
            if unit == i:
                paragraphs = rows
                renders = []
                for j, image in enumerate(images, 1):
                    ext = {"image/jpeg": "jpg", "image/png": "png"}.get(media.get(image))
                    if ext:
                        renders.append(save_page(f"{digest}-u{i}-{j}.{ext}", resource(archive, image)))
                if renders:
                    info.update(render=renders[0], renders=renders)
        return meta, units, paragraphs


def pdf_units(data, unit, digest):
    try:
        import pymupdf
    except ImportError as exc:
        raise ValueError("PDF requires PyMuPDF (tested with 1.26.6)") from exc
    with pymupdf.open(stream=data, filetype="pdf") as pdf:
        if pdf.needs_pass:
            raise ValueError("encrypted PDF")
        toc = pdf.get_toc()
        meta = dict(bookmarks=len(toc))
        units, paragraphs = [], []
        for i in range(1, len(pdf) + 1):
            if unit and i != unit:
                units.append(dict(unit=i))
                continue
            page = pdf[i - 1]
            rows = [dict(bbox=list(b[:4]), text=b[4].strip())
                    for b in page.get_text("blocks", sort=True) if b[6] == 0 and b[4].strip()]
            info = dict(unit=i, label=page.get_label() or None, image_count=len(page.get_images()),
                        paragraph_count=len(rows))
            if toc:
                info["bookmarks"] = [title for _, title, page_num in toc if page_num == i]
            units.append(info)
            if unit == i:
                paragraphs = rows
                scale = min(300 / 72, 2600 / max(page.rect.width, page.rect.height))
                pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False)
                info["render"] = save_page(f"{digest}-u{i}.png", pix.tobytes("png"))
        if unit is None:
            meta.update(pages_with_text=sum(row["paragraph_count"] > 0 for row in units),
                        pages_with_images=sum(row["image_count"] > 0 for row in units))
        return meta, units, paragraphs


def inspect_book(path, *, source=None, units=False, unit=None, start=1, count=8, locator=None):
    if locator:
        match = LOCATOR.fullmatch(locator)
        if not match or unit is not None:
            raise ValueError("expected one locator uN:pA-B or uN:page")
        unit = int(match[1])
        if match[2]:
            start = int(match[2])
            count = int(match[3]) - start + 1
    if (unit is not None and unit < 1) or start < 1 or not 1 <= count <= 100:
        raise ValueError("unit and start are 1-based, count must be in 1..100")
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    card = next((item for item in catalog if item["sha256"] == digest), {})
    if source is not None and source != card.get("id"):
        raise ValueError(f"SHA-256 mismatch or unknown source {source}")
    fmt = card.get("format", path.suffix.lower().lstrip("."))
    if fmt == "txt":
        meta, entries, rows = text_units(data, card.get("structure", {}), unit)
    elif fmt == "epub":
        meta, entries, rows = epub_units(data, unit, digest)
    elif fmt == "pdf":
        meta, entries, rows = pdf_units(data, unit, digest)
    else:
        raise ValueError("expected a TXT, EPUB or PDF file")
    if not entries or (unit is not None and unit > len(entries)):
        raise ValueError("unit out of range")
    result = dict(source=card.get("id"), sha256=digest, format=fmt, unit_count=len(entries))
    if unit is None:
        result.update(meta)
        if units:
            result["units"] = entries
        return result

    info = entries[unit - 1]
    end = min(start + count - 1, len(rows))
    if start > max(len(rows), 1):
        raise ValueError("paragraph out of range")
    if rows:
        actual = f"u{unit}:p{start}-{end}"
    else:
        actual = f"u{unit}:page"
    if locator and locator != actual:
        raise ValueError(f"requested interval unavailable (resolved to {actual})")
    next_position = None
    if end < len(rows):
        next_position = dict(unit=unit, start=end + 1)
    elif unit < len(entries):
        next_position = dict(unit=unit + 1, start=1)
    result.update(info)
    result.update(locator=actual, paragraphs=[dict(n=n, **rows[n - 1]) for n in range(start, end + 1)],
                  next=next_position)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan", help="structural metadata, no body text")
    scan.add_argument("--units", action="store_true", help="include private unit index and titles")
    read = commands.add_parser("read", help="read one local interval")
    for command in (scan, read):
        command.add_argument("path", type=Path)
        command.add_argument("--source", help="require this source ID and exact registered SHA-256")
    selection = read.add_mutually_exclusive_group(required=True)
    selection.add_argument("--unit", type=int)
    selection.add_argument("--locator", help="exact reading interval uN:pA-B or uN:page")
    read.add_argument("--start", type=int, default=1)
    read.add_argument("--count", type=int, default=8)
    args = vars(parser.parse_args())
    args.pop("command")
    try:
        result = inspect_book(**args)
    except (ValueError, OSError, RuntimeError, KeyError, ET.ParseError, BadZipFile) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
