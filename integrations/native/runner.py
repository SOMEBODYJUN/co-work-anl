"""Run a pinned analysis stage; replay with identical inputs after supplying requested answers."""
import argparse
import json
import hashlib
from pathlib import Path

from integrations.workbench.exchange import WorkPending
from .common import attach_context, exchange_for, pinned_commit, write_jsonl, write_json


def run(tool, documents, exchange_dir, output_dir, run_id):
    tools = {"docetl": "docetl", "langextract": "langextract", "llmcode": "LLMCode"}
    tool = tools[tool.lower()]
    if not documents or len({d["document_id"] for d in documents}) != len(documents):
        raise ValueError("expected a nonempty collection of uniquely identified source units")
    commit = pinned_commit(tool)
    if tool == "docetl":
        from .docetl_map import analyze
    elif tool == "langextract":
        from .langextract_ground import analyze
    else:
        from .llmcode_coding import analyze
    output_dir = Path(output_dir)
    documents = attach_context(documents)
    exchanges = {d["document_id"]: exchange_for(exchange_dir, tool, commit, d) for d in documents}
    raw, rows, sources = analyze(documents, exchanges, output_dir, commit, run_id)
    request_ids = {key: ex.completed_request_ids for key, ex in exchanges.items()}
    if any(not ids for ids in request_ids.values()):
        raise ValueError("native stage completed a unit without a verified Work reply")
    for row in rows:
        row["provenance"]["work_request_ids"] = request_ids[row["document_id"]]
    write_jsonl(output_dir / "native.jsonl", raw)
    write_jsonl(output_dir / "results.jsonl", rows)
    entry = {"docetl": "docetl.runner.DSLRunner.load_run_save / MapOperation",
             "langextract": "langextract.extract / UnicodeTokenizer",
             "LLMCode": "llmcode.coding.code_texts"}[tool]
    receipt = {**sources, "input_units": {k: {"text_sha256": ex.context["text_sha256"],
               "parent_text_sha256": ex.context["parent_text_sha256"]} for k, ex in exchanges.items()}, "run_id": run_id, "stage": tool, "upstream_commit": commit, "native_entrypoint": entry,
               "units": len(documents), "rows": len(rows), "request_ids_by_unit": request_ids,
               "output_sha256": {n: hashlib.sha256((output_dir / n).read_bytes()).hexdigest()
                                 for n in ("native.jsonl", "results.jsonl")}}
    write_json(output_dir / "receipt.json", receipt)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", choices=["docetl", "langextract", "llmcode"])
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--exchange", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--unit", action="append", help="repeat to run on exact document IDs")
    args = parser.parse_args()
    docs = [json.loads(line) for line in args.input.read_text(encoding="utf-8").split("\n") if line.strip()]
    docs = attach_context(docs)
    if args.unit:
        wanted = set(args.unit)
        docs = [d for d in docs if d["document_id"] in wanted]
        if len(docs) != len(wanted):
            parser.error("one or more requested unit IDs are absent")
    try:
        print(json.dumps(run(args.tool, docs, args.exchange, args.output, args.run_id), ensure_ascii=False))
    except WorkPending as pending:
        print(json.dumps({"status": "awaiting-work-gpt", "request_id": pending.request_id}))
        return 75
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
