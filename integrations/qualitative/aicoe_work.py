"""Run all five original AICoE stages with a resumable Work chat client."""
from __future__ import annotations

import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from integrations.qualitative.common import receipt, result, upstream, write_rows
from integrations.workbench.exchange import WorkExchange, digest

CONTEXT = (
    "材料为升学或就业讨论中的原帖与评论，每一份文本只代表该作者的发言。"
    "研究具体行动、目标或体验，以及会改变解释的相反说法。区分提问、建议、"
    "经历、自述结果和证据不足。不得把转述当作官方制度或从个案估算概率。"
    "按原生格式用中文作答，所有摘录严格取自原文。"
)
STAGES = ["open-coding", "consolidation", "application", "patterns", "synthesis"]


class RejectedResponse(BaseException):
    """Escape native retry/fallback on an immutable, malformed Work response."""


class WorkClient:
    model = "current-work-gpt"

    def __init__(self, exchange):
        self.exchange = exchange
        self.stage = 0

    def confirm(self, label):
        match = re.match(r"Stage ([1-5]):", label)
        if match:
            self.stage = int(match[1])
        return True

    def chat_completion(self, messages, **kwargs):
        text = self.exchange.complete(
            messages, task_type=STAGES[self.stage - 1],
            metadata={"format": "original AICoE stage prompt", "stage": self.stage})
        from aicoe.stages import code_application, code_consolidation, findings_synthesis, open_coding, theoretical_findings
        validators = [open_coding.validate_format, code_consolidation.validate_format,
                      code_application.validate_format, theoretical_findings.validate_format,
                      findings_synthesis.validate_format]
        if not validators[self.stage - 1](text):
            raise RejectedResponse(f"stage {self.stage}: response failed original AICoE format validator")
        return {"choices": [{"message": {"role": "assistant", "content": text}, "finish_reason": "end_turn"}]}


def run(documents, exchange_dir, output_dir, run_id):

    _, commit = upstream("aicoe")
    from aicoe import pipeline, qdpx
    from aicoe.config import RunConfig

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    docs = {doc["document_id"]: doc for doc in documents}
    if not docs or len(docs) != len(documents):
        raise ValueError("AICoE needs distinct source units")
    # Pin the complete corpus context. Rebuilding native outputs from the exchange
    # avoids upstream's filename-only stage cache after changed input or answers.
    context = {"units": [{"id": doc_id, "kind": doc["record_type"], "parent": doc.get("parent_document_id"),
                          "sha256": digest(doc["text"])} for doc_id, doc in sorted(docs.items())]}
    exchange = WorkExchange(exchange_dir, "aicoe", commit, context=context)
    client = WorkClient(exchange)
    with TemporaryDirectory(dir=output_dir) as temp:
        stage = Path(temp)
        source = stage / "sources"
        source.mkdir()
        for doc_id, doc in sorted(docs.items()):
            if not re.fullmatch(r"[\w.:-]+", doc_id) or not doc["text"].strip():
                raise ValueError(f"invalid transcript id or empty text: {doc_id!r}")
            (source / f"{doc_id}.txt").write_text(doc["text"], encoding="utf-8")
        native = stage / "native"
        config = RunConfig(results_dir=str(native), input_dir=str(source),
                           context=CONTEXT, chunk_utterances=False, max_workers=4, use_description=True,
                           open_coding_max_codes=4, consolidation_max_codes=3)
        try:
            pipeline.run(config, client, confirm=client.confirm)
        except RejectedResponse as exc:
            raise ValueError(str(exc)) from exc
        synth = native / "synthesis/synthesis.json"
        if not synth.exists() or not json.loads(synth.read_text()).get("consolidated_findings"):
            raise ValueError("AICoE produced no synthesis; inspect the native Work responses")
        rows = []
        for doc_id, doc in sorted(docs.items()):
            files = sorted((native / "applied_codes/with_descriptions" / doc_id).glob("*.json"))
            for path in files:
                application = json.loads(path.read_text())
                label = application["code"][0]
                for part in application["parts"]:
                    rows.append(result(doc, "aicoe", commit, run_id, label, part["text"],
                                       {"native_file": str(path.relative_to(native)),
                                        "match": part["match"], "utterance_ids": part["utterance_ids"]}))
        if not rows:
            raise ValueError("AICoE synthesis lacks any applied text evidence")
        (native / "project.qdpx").write_bytes(qdpx.build_qdpx(str(native), project_name=run_id))
        write_rows(stage / "results.jsonl", rows)
        # Native files include the five stages, snapshots, report and portable QDPX.
        previous = output_dir / "native"
        if previous.exists():
            previous.rename(stage / "previous-native")
        try:
            native.rename(previous)
        except OSError:
            if (stage / "previous-native").exists():
                (stage / "previous-native").rename(previous)
            raise
        (stage / "results.jsonl").replace(output_dir / "results.jsonl")
    receipt(output_dir, "aicoe", commit, run_id, documents, exchange_dir, exchange.completed_request_ids,
            ["aicoe/pipeline.py","aicoe/claude_client.py","aicoe/stages/open_coding.py",
             "aicoe/stages/code_consolidation.py","aicoe/stages/code_application.py",
             "aicoe/stages/theoretical_findings.py","aicoe/stages/findings_synthesis.py",
             "aicoe/assembly.py","aicoe/qdpx.py"],
            "pipeline.run (stages 1–5), assembly.match_part, qdpx.build_qdpx",
            "Inject WorkClient at upstream chat_completion; keep all original stage prompts, parsers and anchoring. No Anthropic client instantiated.")
    return {"tool": "aicoe", "upstream_commit": commit, "rows": len(rows), "stages": STAGES}
