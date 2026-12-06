"""Invoke upstream extraction, chunking, Unicode tokenization, and span alignment."""
from dataclasses import asdict
import sys

from integrations.workbench.exchange import WorkPending
from .common import UPSTREAM, context_text, evidence, module_fingerprints

PROMPT = """以目标单元为唯一证据，在原文顺序输出可定位的完整中文短语。选出独立申请/考试/工作事件、具体数字、主体及其立场。对提问、转述、反讽、个人推断标清身份和不确定性。区分正文与评论的说法。母文和教学样例仅供理解。每条以 signal 为类名，signal_attributes 给出 type（例如申请事件/观点/提问）、subject、meaning 三个非空字段。无可抽取内容时返回空列表。"""
ATTR = {"type": "object", "properties": {k: {"type": "string", "minLength": 1} for k in ("type", "subject", "meaning")},
        "required": ["type", "subject", "meaning"], "additionalProperties": False}
FORMAT = {"type": "object", "additionalProperties": False, "required": ["extractions"], "properties": {
    "extractions": {"type": "array", "items": {"type": "object", "additionalProperties": False,
        "required": ["signal", "signal_attributes"], "properties": {
            "signal": {"type": "string", "minLength": 1}, "signal_attributes": ATTR}}}}}


def analyze(docs, exchanges, output_dir, commit, run_id):
    sys.path.insert(0, str(UPSTREAM / "langextract"))
    import langextract as lx
    from langextract.core import base_model, data, tokenizer, types

    class WorkLanguageModel(base_model.BaseLanguageModel):
        def __init__(self, exchange):
            super().__init__()
            self.exchange = exchange

        def infer(self, batch_prompts, **kwargs):
            pending = None
            answers = []
            for prompt in batch_prompts:
                try:
                    output = self.exchange.complete(prompt, task_type="extract.align", response_format=FORMAT)
                    answers.append([types.ScoredOutput(output=output)])
                except WorkPending as exc:
                    pending = exc
            if pending:
                raise pending
            return answers

    example = data.ExampleData(text="要求数分高代都至少3.0以上吗？", extractions=[
        data.Extraction(extraction_class="signal", extraction_text="要求数分高代都至少3.0以上吗？",
                        attributes={"type": "提问", "subject": "发帖者", "meaning": "询问课程绩点门槛，未证实有该规则"})])
    raw, rows = [], []
    pending = None
    for doc in docs:
        exchange = exchanges[doc["document_id"]]
        unit = data.Document(text=doc["text"], document_id=doc["document_id"], additional_context=context_text(doc))
        try:
            result, = lx.extract(text_or_documents=[unit], prompt_description=PROMPT, examples=[example],
                model=WorkLanguageModel(exchange), use_schema_constraints=False, fence_output=False,
                max_char_buffer=3500, batch_length=64, max_workers=1, show_progress=False,
                resolver_params={"suppress_parse_errors": False}, tokenizer=tokenizer.UnicodeTokenizer())
        except WorkPending as exc:
            pending = exc
            continue
        if result.document_id != doc["document_id"]:
            raise ValueError("LangExtract changed source identity")
        extractions = []
        for i, ext in enumerate(result.extractions or [], 1):
            interval = asdict(ext.char_interval) if ext.char_interval else {}
            native = {"class": ext.extraction_class, "text": ext.extraction_text, "attributes": ext.attributes,
                      "char_interval": interval, "alignment": ext.alignment_status.value if ext.alignment_status else None}
            extractions.append(native)
            record = evidence(doc, "langextract", commit, run_id, i, ext.attributes["type"], native,
                              ext.extraction_text, (interval.get("start_pos"), interval.get("end_pos")))
            if native["alignment"] != "match_exact":
                record["status"] = "review"
            rows.append(record)
        raw.append({"document_id": doc["document_id"], "extractions": extractions})
        if not extractions:
            rows.append(evidence(doc, "langextract", commit, run_id, 0, "无抽取项", {"native_count": 0}))
    if pending:
        raise pending
    return raw, rows, {"native_modules": module_fingerprints("langextract", [
        "langextract.extraction", "langextract.annotation", "langextract.chunking", "langextract.resolver", "langextract.core.tokenizer"])}
