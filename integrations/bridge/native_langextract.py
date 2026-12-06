"""Invoke Google's LangExtract native API on canonical documents."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "integrations" / "upstream" / "langextract"))
UPSTREAM = ROOT / "integrations" / "upstream" / "langextract"


def upstream_commit() -> str:
    return subprocess.check_output(["git", "-C", str(UPSTREAM), "rev-parse", "HEAD"], text=True).strip()


def segment_for(document: dict, start: int | None, end: int | None) -> str | None:
    if not isinstance(start, int) or not isinstance(end, int):
        return None
    for segment in document.get("segments", []):
        if start >= segment.get("char_start", -1) and end <= segment.get("char_end", -1):
            return segment.get("segment_id")
    return f"{document['document_id']}:seg-unmapped"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default="gpt-4o-mini")
    parser.add_argument("--prompt", default="Extract entities, events, and claims relevant to the research question. Keep extracted text verbatim.")
    parser.add_argument("--run-id")
    parser.add_argument("--allow-partial", action="store_true", help="write rows but return success when some documents failed")
    args = parser.parse_args()
    import langextract as lx  # the upstream package, not a reimplementation
    commit = upstream_commit()
    run_id = args.run_id or f"langextract-{commit[:12]}-{hashlib.sha256(args.input.read_bytes()).hexdigest()[:12]}"
    rows = []
    failures = 0
    with args.input.open(encoding="utf-8", newline="\n") as stream:
        for line in stream:
            document = json.loads(line)
            try:
                result = lx.extract(text_or_documents=document["text"], prompt_description=args.prompt,
                                    model_id=args.model)
                extractions = list(getattr(result, "extractions", None) or [])
                if not extractions:
                    rows.append({"schema_version": "college-analyses.result/v1", "run_id": run_id,
                                 "tool": "langextract", "document_id": document["document_id"],
                                 "status": "incomplete", "error": {"type": "NoExtractions", "message": "native tool returned no grounded extractions"},
                                 "provenance": {"source_document_id": document["document_id"],
                                                "upstream_commit": commit}})
                for ordinal, extraction in enumerate(extractions, 1):
                    interval = getattr(extraction, "char_interval", None)
                    start = getattr(interval, "start_pos", None) if interval else None
                    end = getattr(interval, "end_pos", None) if interval else None
                    span = document["text"][start:end] if isinstance(start, int) and isinstance(end, int) else None
                    rows.append({"schema_version": "college-analyses.result/v1", "run_id": run_id,
                                 "tool": "langextract", "document_id": document["document_id"],
                                 "segment_id": segment_for(document, start, end), "entity_id": f"{document['document_id']}:entity-{ordinal:04d}",
                                 "event_id": None, "evidence_id": f"{document['document_id']}:evidence-{ordinal:04d}",
                                 "label": getattr(extraction, "extraction_class", None),
                                 "value": getattr(extraction, "attributes", None), "evidence_span": span,
                                 "char_start": start, "char_end": end, "status": "ok" if span is not None else "review",
                                 "provenance": {"source_document_id": document["document_id"],
                                                "upstream_commit": commit, "grounded": span is not None}})
            except Exception as exc:  # preserve a resumable row rather than dropping a document
                failures += 1
                rows.append({"schema_version": "college-analyses.result/v1", "run_id": run_id,
                             "tool": "langextract", "document_id": document["document_id"], "status": "error",
                             "error": {"type": type(exc).__name__, "message": str(exc)},
                             "provenance": {"source_document_id": document["document_id"],
                                            "upstream_commit": commit}})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + ("\n" if rows else ""), encoding="utf-8")
    return 2 if failures and not args.allow_partial else 0


if __name__ == "__main__":
    raise SystemExit(main())
