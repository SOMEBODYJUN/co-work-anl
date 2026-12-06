"""Invoke Google's LangExtract native API on canonical documents."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "integrations" / "upstream" / "langextract"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default="gpt-4o-mini")
    parser.add_argument("--prompt", default="Extract entities, events, and claims relevant to the research question. Keep extracted text verbatim.")
    args = parser.parse_args()
    import langextract as lx  # the upstream package, not a reimplementation
    rows = []
    for line in args.input.read_text(encoding="utf-8").splitlines():
        document = json.loads(line)
        try:
            result = lx.extract(text_or_documents=document["text"], prompt_description=args.prompt,
                                model_id=args.model)
            for ordinal, extraction in enumerate(result.extractions, 1):
                interval = getattr(extraction, "char_interval", None)
                start = getattr(interval, "start_pos", None) if interval else None
                end = getattr(interval, "end_pos", None) if interval else None
                span = document["text"][start:end] if isinstance(start, int) and isinstance(end, int) else None
                rows.append({"schema_version": "college-analyses.result/v1", "run_id": "langextract",
                             "tool": "langextract", "document_id": document["document_id"],
                             "segment_id": None, "entity_id": f"{document['document_id']}:entity-{ordinal:04d}",
                             "event_id": None, "evidence_id": f"{document['document_id']}:evidence-{ordinal:04d}",
                             "label": getattr(extraction, "extraction_class", None),
                             "value": getattr(extraction, "attributes", None), "evidence_span": span,
                             "char_start": start, "char_end": end, "status": "ok" if span is not None else "review",
                             "provenance": {"source_document_id": document["document_id"],
                                            "upstream_commit": "recorded-by-runner", "grounded": span is not None}})
        except Exception as exc:  # preserve a resumable row rather than dropping a document
            rows.append({"schema_version": "college-analyses.result/v1", "run_id": "langextract",
                         "tool": "langextract", "document_id": document["document_id"], "status": "error",
                         "error": {"type": type(exc).__name__, "message": str(exc)},
                         "provenance": {"source_document_id": document["document_id"],
                                        "upstream_commit": "recorded-by-runner"}})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + ("\n" if rows else ""), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
