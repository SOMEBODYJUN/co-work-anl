#!/usr/bin/env python3
"""Validate canonical documents and reject silent provenance loss."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED = {"schema_version", "document_id", "source", "text", "segments", "provenance", "status"}


def validate(path: Path) -> dict:
    errors: list[str] = []
    ids: set[str] = set()
    count = 0
    with path.open(encoding="utf-8", newline="\n") as stream:
        for line_no, line in enumerate(stream, 1):
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_no}: invalid JSON: {exc}")
                continue
            count += 1
            missing = REQUIRED - set(row)
            if missing:
                errors.append(f"line {line_no}: missing {sorted(missing)}")
            document_id = row.get("document_id")
            if not isinstance(document_id, str) or not document_id:
                errors.append(f"line {line_no}: invalid document_id")
            elif document_id in ids:
                errors.append(f"line {line_no}: duplicate document_id {document_id}")
            else:
                ids.add(document_id)
            text = row.get("text")
            segment_ids: list[str] = []
            for segment in row.get("segments", []):
                if not isinstance(segment, dict):
                    errors.append(f"line {line_no}: non-object segment")
                    continue
                start, end = segment.get("char_start"), segment.get("char_end")
                if not isinstance(start, int) or not isinstance(end, int) or not 0 <= start <= end <= len(text or ""):
                    errors.append(f"line {line_no}: invalid span {start}:{end}")
                elif text[start:end] != segment.get("text"):
                    errors.append(f"line {line_no}: segment text does not match source span")
                segment_ids.append(segment.get("segment_id", ""))
            if len(segment_ids) != len(set(segment_ids)):
                errors.append(f"line {line_no}: duplicate segment_id")
            if row.get("status") not in {"ready", "ready-with-quarantine", "quarantined"}:
                errors.append(f"line {line_no}: unknown status {row.get('status')!r}")
    return {"path": str(path), "records": count, "document_ids": len(ids),
            "errors": errors, "status": "ok" if not errors else "error"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    report = validate(args.path)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
