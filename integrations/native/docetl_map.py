"""Execute the DocETL DSLRunner, replacing its map inference boundary."""
import json

from .common import context_text, evidence, module_fingerprints
from .docetl_runtime import execute

PROMPT = """{{ input.document_id }}
请阅读下面的完整研究单元。第一行是稳定ID。区分自述经历、转述、提问、个人判断、广告或噪声。
给出所有适用的中文主题标签，例如申请过程、考试准备、项目方向、升学去向、培养体验、职业去向。每个有研究意义的独立事实或意见写一条 signals，含 topic、kind、claim、quote。quote 是同一单元内可唯一定位的短原句。保留叙述主体、时间、条件及不确定性；帖子中的说法只代表作者表述。涉及多人、多学校、多轮申请时分开，不把提问当结论。无可用事实时 signals 可以为空，disposition 说明原因。整理内容时保留少数意见和负例。
{{ input.context_description }}
下列是唯一可以引用的目标单元原文：
{{ input.text }}"""

SCHEMA = {
    "type": "object", "required": ["topics", "disposition", "signals"], "additionalProperties": False,
    "properties": {
        "topics": {"type": "array", "items": {"type": "string"}},
        "disposition": {"type": "string", "minLength": 1},
        "signals": {"type": "array", "items": {"type": "object", "additionalProperties": False,
            "required": ["topic", "kind", "claim", "quote"],
            "properties": {k: {"type": "string", "minLength": 1} for k in ["topic", "kind", "claim", "quote"]}}},
    },
}


def analyze(docs, exchanges, output_dir, commit, run_id):
    by_id = {doc["document_id"]: doc for doc in docs}

    def complete(messages, output_schema):
        source_id = messages[0]["content"].split("\n", 1)[0]
        raw = exchanges[source_id].complete(messages, task_type="map.characterize", response_format=SCHEMA,
                                            metadata={"native_schema": output_schema})
        return json.loads(raw)

    operation = {"name": "characterize", "type": "map", "prompt": PROMPT,
                 "output": {"schema": {"topics": "list[string]", "disposition": "string",
                                       "signals": "list[{topic: string, kind: string, claim: string, quote: string}]"}}}
    raw_rows = execute([{**d, "context_description": context_text(d)} for d in docs], operation, complete)
    if {d["document_id"] for d in raw_rows} != set(by_id) or len(raw_rows) != len(docs):
        raise ValueError("DocETL output lost or duplicated a pilot unit")
    raw_rows = [{key: item[key] for key in ("document_id", "topics", "disposition", "signals")} for item in raw_rows]
    raw_rows.sort(key=lambda d: d["document_id"])
    rows = []
    for item in raw_rows:
        doc = by_id[item["document_id"]]
        for i, sig in enumerate(item["signals"], 1):
            rows.append(evidence(doc, "docetl", commit, run_id, i, sig["topic"],
                                 {**sig, "topics": item["topics"], "disposition": item["disposition"]}, sig["quote"]))
        if not item["signals"]:
            rows.append(evidence(doc, "docetl", commit, run_id, 0, "无可抽取陈述",
                                 {"topics": item["topics"], "disposition": item["disposition"]}))
    return raw_rows, rows, {"native_modules": module_fingerprints("docetl", ["docetl.runner", "docetl.operations.map"])}
