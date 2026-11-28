"""Lossless, located observations for the original author article archive.

``max_chars`` is an engineering execution setting, *not* a model context limit.
Every article is read in full. Units partition its original UTF-8 text without
normalizing whitespace, removing front matter, or writing an interpretation.
"""
from __future__ import annotations

import hashlib
import heapq
from pathlib import Path
import re
import zipfile


DEFAULT_MAX_CHARS = 800
RETRIEVAL_COUNT = 120  # Pinned genagents retrieve default, not a model limit.
ARTICLE_NAME = re.compile(r"^(\d{4})_(\d{4}-\d{2}-\d{2})_.*\.md$", re.I)
PARAGRAPH_GAP = re.compile(r"(?:\r\n|\r|\n)(?:[ \t]*(?:\r\n|\r|\n))+")
PUBLISHED_AT = re.compile(r'^published_at:\s*["\']?([^"\'\r\n]+)', re.M)


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _segments(text: str, max_chars: int):
    """Pack consecutive paragraphs, splitting only an oversized paragraph."""
    start = 0
    pending = ""
    for match in PARAGRAPH_GAP.finditer(text):
        end = match.end()
        block = text[start:end]
        if len(pending) + len(block) > max_chars and pending:
            yield pending
            pending = ""
        while len(block) > max_chars:
            yield block[:max_chars]
            block = block[max_chars:]
        pending += block
        start = end
    block = text[start:]
    if len(pending) + len(block) > max_chars and pending:
        yield pending
        pending = ""
    while len(block) > max_chars:
        yield block[:max_chars]
        block = block[max_chars:]
    pending += block
    if pending:
        yield pending


def split_article(raw: bytes, *, article_id: str, filename: str,
                  max_chars: int = DEFAULT_MAX_CHARS) -> list[dict]:
    """Return ordered observations with half-open original char/byte offsets.

    The UTF-8 BOM, if present, is itself a character of the first unit. Thus
    ``''.join(u['text'] for u in units).encode('utf-8') == raw`` even for BOM.
    ``global_time`` is stable across batches: numeric article ID * 100000
    plus the one-based unit index. It reflects archive order, not wall time.
    """
    if isinstance(max_chars, bool) or not isinstance(max_chars, int) or max_chars < 1:
        raise ValueError("max_chars must be a positive integer")
    if not isinstance(article_id, str) or not re.fullmatch(r"\d{4}", article_id):
        raise ValueError("article_id must be the four-digit archive identifier")
    match = ARTICLE_NAME.fullmatch(Path(filename).name)
    if not match or match.group(1) != article_id:
        raise ValueError("filename and article_id do not match an article Markdown")
    text = raw.decode("utf-8")  # Strict decode; never replace corrupted original.
    date = match.group(2)
    published = PUBLISHED_AT.search(text[:4096])
    published_at = published.group(1).strip() if published else date
    sha = _sha(raw)
    units = []
    char_start = byte_start = 0
    for index, part in enumerate(_segments(text, max_chars), 1):
        if index >= 100000:
            raise ValueError("article exceeds stable global_time slot size")
        char_end = char_start + len(part)
        byte_end = byte_start + len(part.encode("utf-8"))
        units.append({
            "article_id": article_id, "filename": Path(filename).name,
            "article_sha256": sha, "date": date, "published_at": published_at,
            "unit_index": index, "global_time": int(article_id) * 100000 + index,
            "char_start": char_start, "char_end": char_end,
            "byte_start": byte_start, "byte_end": byte_end, "text": part,
        })
        char_start, byte_start = char_end, byte_end
    if char_start != len(text) or byte_start != len(raw):
        raise AssertionError("unit partition failed to cover entire original")
    return units


def format_memory(unit: dict) -> str:
    """Minimal source/position prefix followed by the untouched original slice."""
    prefix = (f"[source={unit['article_id']} unit={unit['unit_index']} "
              f"date={unit['published_at']} time={unit['global_time']} "
              f"sha256={unit['article_sha256']} "
              f"chars={unit['char_start']}:{unit['char_end']} "
              f"bytes={unit['byte_start']}:{unit['byte_end']}]\n")
    return prefix + unit["text"]


def _build(rows, max_chars: int):
    units = []
    article_count = original_chars = original_bytes = 0
    largest = None
    seen = set()
    for article_id, filename, raw, expected_sha in rows:
        if article_id in seen:
            raise ValueError(f"duplicate article ID {article_id}")
        seen.add(article_id)
        if expected_sha and _sha(raw) != expected_sha:
            raise ValueError(f"original article changed: {article_id}")
        parts = split_article(raw, article_id=article_id, filename=filename,
                              max_chars=max_chars)
        # Verify original bytes, including CRLF and a possible UTF-8 BOM.
        if b"".join(p["text"].encode("utf-8") for p in parts) != raw:
            raise AssertionError(f"not lossless: {article_id}")
        units.extend(parts)
        article_count += 1
        chars = len(raw.decode("utf-8"))
        original_chars += chars
        original_bytes += len(raw)
        if largest is None or chars > largest["chars"]:
            largest = {"article_id": article_id, "filename": filename,
                       "chars": chars, "bytes": len(raw), "unit_count": len(parts)}
    if not units:
        raise ValueError("no article text units")
    lengths = [len(format_memory(u)) for u in units]
    top = heapq.nlargest(RETRIEVAL_COUNT, lengths)
    report = {
        "article_count": article_count, "original_chars": original_chars,
        "original_bytes": original_bytes, "unit_count": len(units),
        "unit_max_chars_setting": max_chars,
        "max_actual_unit_chars": max(len(u["text"]) for u in units),
        "largest_article": largest, "retrieval_count": RETRIEVAL_COUNT,
        "longest_retrieval_memory_chars": sum(top),
        "largest_formatted_memory_chars": max(lengths),
        "total_formatted_memory_chars": sum(lengths),
        "retrieval_scope": "original observation units only; generated reflections and prompt templates excluded",
        "capacity_note": "Character counts and max_chars are engineering measurements, not a model context or token limit.",
        "status": "input_partitioned_and_verified_not_learned",
    }
    return units, report


def build_units(manifest: dict, *, max_chars: int = DEFAULT_MAX_CHARS):
    """Read *every* manifest article, verify hashes, return (units, report)."""
    rows = ((row["id"], row["filename"], Path(row["path"]).read_bytes(),
             row["sha256"]) for row in manifest["articles"])
    return _build(rows, max_chars)


def build_units_from_archive(archive, *, max_chars: int = DEFAULT_MAX_CHARS):
    """Read every numbered Markdown in the source ZIP; skip only its catalog."""
    with zipfile.ZipFile(archive) as z:
        names = sorted(name for name in z.namelist()
                       if ARTICLE_NAME.fullmatch(Path(name).name))
        rows = ((ARTICLE_NAME.fullmatch(Path(name).name).group(1),
                 Path(name).name, z.read(name), None) for name in names)
        return _build(rows, max_chars)
