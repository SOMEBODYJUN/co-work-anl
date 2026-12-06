"""Run DocETL reduce on mixed-method evidence grouped by research question."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

from integrations.workbench.exchange import WorkExchange, WorkPending, digest
from .common import module_fingerprints, pinned_commit, write_json, write_jsonl
from .docetl_runtime import execute

PARTS = ("findings", "limitations", "contradictions", "next_checks")
INPUT_FIELDS = ("question_id", "question", "evidence_id", "tool", "document_id", "label", "evidence_span")
PROMPT = """{{ reduce_key.question_id }}
研究问题：{{ inputs[0].question }}
逐条阅读下方证据。保持文章和评论、重复转载、同一单元多工具编码与独立来源的区别。说明对同一说法的支持和反例，尚缺什么，下一步核实哪些公告或数据。区别可观察文本与外部事实。给出 findings、limitations、contradictions、next_checks。每项有 text 与 evidence_ids，只能引用本组列出的具体证据。没有可证冲突时 contradictions 可空。不可从目的抽样推录取概率。下方为证据材料：
{% for row in inputs %}{{ row.evidence_json }}
{% endfor %}"""


def response_schema(ids):
    claim = {"type": "object", "required": ["text", "evidence_ids"], "additionalProperties": False,
             "properties": {"text": {"type": "string", "minLength": 1}, "evidence_ids": {
                 "type": "array", "minItems": 1, "uniqueItems": True,
                 "items": {"type": "string", "enum": sorted(ids)}}}}
    return {"type": "object", "required": list(PARTS), "additionalProperties": False,
            "properties": {part: {"type": "array", "items": claim, "minItems": int(part == "limitations")} for part in PARTS}}


def run(records, exchange_dir, output_dir, run_id):
    commit = pinned_commit("docetl")
    by_group = defaultdict(dict)
    questions = {}
    inputs = []
    if not records:
        raise ValueError("evidence list is empty")
    for row in sorted(records, key=lambda r: (r["question_id"], r["evidence_id"])):
        if any(not isinstance(row.get(k), str) or not row[k].strip() for k in INPUT_FIELDS):
            raise ValueError("evidence requires a question, source unit, tool, label, excerpt, and identifiers")
        qid, eid = row["question_id"], row["evidence_id"]
        if "\n" in qid or questions.setdefault(qid, row["question"]) != row["question"] or eid in by_group[qid]:
            raise ValueError(f"ambiguous group or duplicate evidence: {qid} {eid}")
        by_group[qid][eid] = row
        # Preserve UTF-8 and deterministic ordering in the actual native Jinja prompt.
        compact = {k: v for k, v in row.items() if k not in ("question_id", "question")}
        inputs.append({"question_id": qid, "question": row["question"],
                       "evidence_json": json.dumps(compact, ensure_ascii=False, sort_keys=True, separators=(",", ":"))})
    exchanges = {qid: WorkExchange(exchange_dir, "docetl", commit, {
        "question_id": qid, "evidence_sha256": digest(group), "input_tools": sorted({r["tool"] for r in group.values()})
    }) for qid, group in by_group.items()}

    def complete(messages, native_schema):
        qid = messages[0]["content"].split("\n", 1)[0]
        return json.loads(exchanges[qid].complete(messages, task_type="reduce.cross-tool-synthesis",
            response_format=response_schema(by_group[qid]), metadata={"native_schema": native_schema}))

    output = execute(inputs, {"name": "evidence_synthesis", "type": "reduce", "reduce_key": "question_id",
        "prompt": PROMPT, "output": {"schema": {k: "list[{text: string, evidence_ids: list[string]}]" for k in PARTS}}}, complete)
    output.sort(key=lambda row: row["question_id"])
    if [r["question_id"] for r in output] != sorted(questions):
        raise ValueError("native reduce lost or duplicated a question")
    directory = Path(output_dir)
    # Some DocETL versions add bookkeeping fields to a reduced item. Keep these in native.jsonl.
    write_jsonl(directory / "native.jsonl", output)
    findings = [{"run_id": run_id, "question_id": row["question_id"], "question": questions[row["question_id"]],
                 **{k: row[k] for k in PARTS}, "work_request_ids": exchanges[row["question_id"]].completed_request_ids}
                for row in output]
    write_jsonl(directory / "findings.jsonl", findings)
    receipt = {"native_modules": module_fingerprints("docetl", ["docetl.runner", "docetl.operations.reduce"]),
               "input_evidence_by_question": {k: e.context["evidence_sha256"] for k,e in exchanges.items()}, "run_id": run_id, "stage": "docetl-reduce", "native_entrypoint": "docetl.operations.reduce.ReduceOperation",
               "upstream_commit": commit, "input_rows": len(records), "output_groups": len(output),
               "input_tools": sorted({r["tool"] for r in records}), "output_digest": digest(findings),
               "request_ids_by_question": {qid: e.completed_request_ids for qid, e in exchanges.items()}}
    write_json(directory / "receipt.json", receipt)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("input", "exchange", "output"):
        parser.add_argument("--" + arg, type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    try:
        receipt = run([json.loads(x) for x in args.input.read_text(encoding="utf-8").split("\n") if x.strip()],
                      args.exchange, args.output, args.run_id)
        print(json.dumps(receipt, ensure_ascii=False))
    except WorkPending as pending:
        print(json.dumps({"status": "awaiting-work-gpt", "request_id": pending.request_id}))
        return 75
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
