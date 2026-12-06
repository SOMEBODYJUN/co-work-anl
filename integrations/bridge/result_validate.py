"""Validate append-only results emitted by a native workflow adapter.

The six upstream projects use different native output formats.  This small
validator checks only the bridge contract after an adapter has written a
canonical JSONL receipt; it does not interpret, score, or replace an upstream
analysis.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
TOOLS = {"docetl", "langextract", "content-analysis-plugin", "aicoe", "LLMCode", "socialscikit"}
STATUSES = {"ok", "review", "error", "incomplete"}


def _documents(path: Path) -> dict[str, dict]:
    result: dict[str, dict] = {}
    with path.open(encoding="utf-8", newline="\n") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            document_id = row.get("document_id")
            if not isinstance(document_id, str) or not document_id:
                raise ValueError(f"canonical line {line_no}: invalid document_id")
            result[document_id] = row
    return result


def validate_results(path: Path, canonical: Path | None = None) -> dict:
    """Return a machine-readable report; never turn a partial file into success."""
    errors: list[str] = []
    rows = 0
    ids: set[str] = set()
    documents = _documents(canonical) if canonical else None
    run_ids: set[str] = set()
    status_counts: dict[str, int] = {}
    with path.open(encoding="utf-8", newline="\n") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            rows += 1
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_no}: invalid JSON: {exc.msg}")
                continue
            missing = {"schema_version", "run_id", "tool", "document_id", "status", "provenance"} - set(row)
            if missing:
                errors.append(f"line {line_no}: missing {sorted(missing)}")
            if row.get("schema_version") != "college-analyses.result/v1":
                errors.append(f"line {line_no}: invalid schema_version")
            tool = row.get("tool")
            if tool not in TOOLS:
                errors.append(f"line {line_no}: unknown tool {tool!r}")
            run_id = row.get("run_id")
            if not isinstance(run_id, str) or not run_id:
                errors.append(f"line {line_no}: invalid run_id")
            else:
                run_ids.add(run_id)
            document_id = row.get("document_id")
            if not isinstance(document_id, str) or not document_id:
                errors.append(f"line {line_no}: invalid document_id")
            elif documents is not None and document_id not in documents:
                errors.append(f"line {line_no}: unknown source document_id {document_id}")
            status = row.get("status")
            if isinstance(status, str):
                status_counts[status] = status_counts.get(status, 0) + 1
            if status not in STATUSES:
                errors.append(f"line {line_no}: invalid status {status!r}")
            provenance = row.get("provenance")
            if not isinstance(provenance, dict):
                errors.append(f"line {line_no}: provenance must be an object")
            else:
                if provenance.get("source_document_id") != document_id:
                    errors.append(f"line {line_no}: provenance source_document_id does not match document_id")
                commit = provenance.get("upstream_commit")
                if not isinstance(commit, str) or len(commit) < 7 or commit == "recorded-by-runner":
                    errors.append(f"line {line_no}: missing real upstream_commit")
            if status == "error" and not isinstance(row.get("error"), dict):
                errors.append(f"line {line_no}: error status requires error object")
            if status in {"ok", "review"}:
                start, end, span = row.get("char_start"), row.get("char_end"), row.get("evidence_span")
                grounded = start is not None or end is not None or span is not None
                if status == "ok" and (type(start) is not int or type(end) is not int or start < 0 or end <= start):
                    errors.append(f"line {line_no}: ok result requires non-negative char_start/char_end")
                if status == "ok" and (not isinstance(span, str) or not span):
                    errors.append(f"line {line_no}: ok result requires evidence_span")
                if grounded and (type(start) is not int or type(end) is not int or start < 0 or end <= start):
                    errors.append(f"line {line_no}: grounded {status} result has invalid char_start/char_end")
                if grounded and (not isinstance(span, str) or not span):
                    errors.append(f"line {line_no}: grounded {status} result requires evidence_span")
                elif grounded and documents is not None and isinstance(document_id, str) and document_id in documents:
                    text = documents[document_id].get("text", "")
                    if type(start) is int and type(end) is int and (end > len(text) or text[start:end] != span):
                        errors.append(f"line {line_no}: evidence_span does not match canonical text")
            key = row.get("evidence_id") or row.get("entity_id") or row.get("event_id")
            if key is not None:
                if not isinstance(key, str) or not key:
                    errors.append(f"line {line_no}: result identity must be a non-empty string")
                elif key in ids:
                    errors.append(f"line {line_no}: duplicate result identity {key}")
                else:
                    ids.add(key)
    if rows == 0:
        errors.append("result file is empty")
    if rows and not (status_counts.get("ok", 0) or status_counts.get("review", 0)):
        errors.append("result file contains no grounded or review rows")
    return {"path": str(path), "rows": rows, "run_ids": sorted(run_ids),
            "status_counts": status_counts,
            "errors": errors, "status": "ok" if not errors else "error"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    parser.add_argument("--canonical", type=Path)
    args = parser.parse_args()
    report = validate_results(args.results, args.canonical)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
