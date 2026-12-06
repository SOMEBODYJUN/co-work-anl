#!/usr/bin/env python3
"""Create a traceable canonical JSONL view of the supplied corpus.

The raw input is retained verbatim. This command only creates a derived view
and an explicit repair log; it never guesses a missing fact.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _read_manifest(path: Path | None) -> dict[str, dict[str, str]]:
    if not path or not path.is_file():
        return {}
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return {row.get("doc_id", ""): row for row in csv.DictReader(stream) if row.get("doc_id")}


def _markdown_index(root: Path | None) -> dict[str, Path]:
    if not root or not root.exists():
        return {}
    result: dict[str, Path] = {}
    for path in root.rglob("*.md"):
        match = re.match(r"([A-Za-z]{2}-[A-F0-9]{6,})_", path.name)
        if match:
            result.setdefault(match.group(1), path)
    return result


def _markdown_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].lstrip("\r\n")
    return text


def _parse_chunk(lines: list[str]) -> tuple[dict[str, Any] | None, str]:
    raw = "\n".join(lines)
    try:
        value = json.loads(raw)
        if isinstance(value, dict):
            return value, "json"
    except json.JSONDecodeError:
        pass
    # For malformed inputs with physical newlines inside a JSON string, escaping the
    # line joins repairs that serialization defect without rewriting content.
    try:
        value = json.loads("\\n".join(lines))
        if isinstance(value, dict):
            return value, "escaped-line-breaks"
    except json.JSONDecodeError:
        return None, "unparseable"
    return None, "unparseable"


def _segments(text: str, document_id: str) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    # Keep contiguous non-empty lines together and retain exact source offsets.
    start: int | None = None
    for index, line in enumerate(text.splitlines(keepends=True)):
        content = line.rstrip("\r\n")
        if content.strip() and start is None:
            start = index
        if start is not None and not content.strip():
            block = "".join(text.splitlines(keepends=True)[start:index]).rstrip("\r\n")
            offset = sum(len(x) for x in text.splitlines(keepends=True)[:start])
            result.append({"segment_id": f"{document_id}:seg-{len(result)+1:04d}",
                           "text": block, "char_start": offset,
                           "char_end": offset + len(block), "unit": "paragraph"})
            start = None
    lines = text.splitlines(keepends=True)
    if start is not None:
        block = "".join(lines[start:]).rstrip("\r\n")
        offset = sum(len(x) for x in lines[:start])
        result.append({"segment_id": f"{document_id}:seg-{len(result)+1:04d}",
                       "text": block, "char_start": offset,
                       "char_end": offset + len(block), "unit": "paragraph"})
    if not result and text:
        result.append({"segment_id": f"{document_id}:seg-0001", "text": text,
                       "char_start": 0, "char_end": len(text), "unit": "document"})
    return result


def _canonical(record: dict[str, Any], *, line: int, parse_mode: str,
               source_sha: str, manifest_row: dict[str, str] | None) -> dict[str, Any]:
    document_id = str(record.get("doc_id") or "").strip()
    text = record.get("body")
    if not document_id or not isinstance(text, str):
        raise ValueError("record needs doc_id and string body")
    source = {"platform": record.get("platform", "unknown"),
              "native_id": str(record.get("native_id", "")),
              "title": record.get("title", ""), "url": record.get("url", ""),
              "author": record.get("author", ""), "published_year": record.get("year"),
              "keyword": record.get("kw", "")}
    if manifest_row:
        source["manifest_row"] = {key: manifest_row.get(key, "")
                                   for key in ("platform", "native_id", "title", "year", "url", "kw")}
    return {"schema_version": "college-analyses.document/v1", "document_id": document_id,
            "source": source, "text": text, "segments": _segments(text, document_id),
            "comments": [], "evidence": [], "labels": [],
            "provenance": {"source_sha256": source_sha, "raw_line": line,
                           "parse_mode": parse_mode, "declared_chars": record.get("chars"),
                           "actual_chars": len(text)}, "status": "ready"}


def normalize(input_path: Path, output_path: Path, markdown_root: Path | None,
              manifest_path: Path | None) -> dict[str, Any]:
    source_sha = _sha256(input_path)
    manifest, markdown = _read_manifest(manifest_path), _markdown_index(markdown_root)
    records: list[dict[str, Any]] = []
    repairs: list[dict[str, Any]] = []
    quarantined: list[dict[str, Any]] = []
    # JSON Lines uses physical LF delimiters. U+2028, U+0085, and U+2029
    # inside a JSON string are source characters, not a record boundary.
    lines = input_path.read_bytes().decode("utf-8-sig").split("\n")
    index = 0
    while index < len(lines):
        first = index
        chunk = [lines[index]]
        index += 1
        if not chunk[0].strip():
            continue
        value, mode = _parse_chunk(chunk)
        if value is None:
            while index < len(lines) and not lines[index].lstrip().startswith("{"):
                chunk.append(lines[index])
                index += 1
            value, mode = _parse_chunk(chunk)
        if value is None:
            joined = "\n".join(chunk)
            match = re.search(r'"doc_id"\s*:\s*"([A-Za-z]{2}-[A-F0-9]+)"', joined)
            document_id = match.group(1) if match else None
            markdown_path = markdown.get(document_id or "")
            if document_id and markdown_path:
                row = manifest.get(document_id, {})
                body = _markdown_body(markdown_path)
                value = {"doc_id": document_id, "platform": row.get("platform", document_id[:2].lower()),
                         "native_id": row.get("native_id", ""), "title": row.get("title", ""),
                         "year": row.get("year") or None, "url": row.get("url", ""),
                         "kw": row.get("kw", ""), "body": body, "chars": len(body)}
                mode = "markdown-fallback"
            else:
                quarantined.append({"line_start": first + 1, "line_end": index,
                                    "document_id": document_id, "reason": "unparseable"})
                continue
        try:
            canonical = _canonical(value, line=first + 1, parse_mode=mode,
                                   source_sha=source_sha, manifest_row=manifest.get(str(value.get("doc_id"))))
        except ValueError as exc:
            quarantined.append({"line_start": first + 1, "line_end": index, "reason": str(exc)})
            continue
        records.append(canonical)
        if mode != "json":
            repairs.append({"document_id": canonical["document_id"], "line_start": first + 1,
                            "line_end": index, "method": mode})
    ids = [row["document_id"] for row in records]
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    if duplicates:
        raise ValueError(f"duplicate document_id values: {duplicates[:5]}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as stream:
        for row in records:
            stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    report = {"schema_version": "college-analyses.normalization-report/v1",
              "input": str(input_path), "input_sha256": source_sha, "output": str(output_path),
              "records": len(records), "repairs": repairs, "quarantined": quarantined,
              "duplicate_document_ids": duplicates,
              "status": "ready-with-quarantine" if quarantined else "ready"}
    output_path.with_name("normalization_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--markdown-root", type=Path)
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    report = normalize(args.input, args.output, args.markdown_root, args.manifest)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
