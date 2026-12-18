"""Exercise the upstream DocETL pipeline with two fixed responses and no model calls."""

import copy
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

from bridge import HERE, bind_outputs, export_threads, read_threads


CASES = {
    "ZH-F7ADA917BB": (
        "报名方向与临考准备对象错位。",
        "复旦报名方向是拓扑学。",
        "作者自报",
        "核对报名回执，再逐场准备。",
        "未核实正式录取结果。",
        [("ZH-F7ADA917BB", "我在复旦报名里填的是拓扑学")],
    ),
    "ZH-6EE06AADEA": (
        "作者报告面试排名靠前，评论另有本科门槛的传闻。",
        "考核表现与可能的生源筛选应当分开追查。",
        "作者自报与评论转述",
        "查同院同年规则及非211反例。",
        "评论中的转述未核实为政策。",
        [("ZH-6EE06AADEA", "最后成绩35个人排第3"),
         ("ZH-6EE06AADEA:comment-0011", "最低211")],
    ),
}


def main():
    original_dir = Path.cwd()
    threads, _ = read_threads()
    inputs = export_threads(threads, CASES)
    with tempfile.TemporaryDirectory(prefix="docetl-replay-", dir=original_dir) as folder:
        os.environ.setdefault("DOCETL_HOME_DIR", folder)
        os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")
        from docetl.operations.utils.llm import LLMResult
        from docetl.operations.utils.validation import validate_output_types
        from docetl.runner import DSLRunner

        def fixed_response(model, operation, messages, schema, **kwargs):
            assert operation == "map"
            prompt = messages[0]["content"]
            sid = next(sid for sid in CASES if f"串 ID {sid}" in prompt)
            process, statement, speech_act, action, boundary, quotes = CASES[sid]
            result = {
                "process": process,
                "findings": [{
                    "finding_id": "f1", "statement": statement, "subject": "申请者",
                    "stage": "面试", "speech_act": speech_act, "strongest_judgment": process,
                    "decision_implication": action, "boundary": boundary,
                }],
                "evidence": [
                    {"finding_id": "f1", "source_id": source, "field": "text", "quote": quote}
                    for source, quote in quotes
                ],
            }
            assert all(source in prompt and quote in prompt for source, quote in quotes)
            valid, errors = validate_output_types(result, schema, model)
            assert valid, errors
            return LLMResult(response=result, validated=True, total_cost=0.0)

        try:
            os.chdir(folder)
            Path("threads.json").write_text(json.dumps(inputs, ensure_ascii=False), encoding="utf-8")
            runner = DSLRunner.from_yaml(str(HERE / "extract.yaml"), max_threads=2)
            with patch.object(runner.api, "call_llm", side_effect=fixed_response) as fake:
                assert runner.load_run_save() == 0 and fake.call_count == 2
            raw = json.loads(Path("candidates.json").read_text(encoding="utf-8"))
            bound = bind_outputs(threads, inputs, raw)
            assert [len(row["findings"][0]["evidence"]) for row in bound] == [1, 2]
            false_quote = copy.deepcopy(raw)
            false_quote[0]["evidence"][0]["quote"] = "验收用，原文没有这条引文"
            bad_array = [{**raw[0], "findings": "", "evidence": {}}, raw[1]]
            duplicate_anchor = copy.deepcopy(raw)
            duplicate_anchor[0]["evidence"].append(duplicate_anchor[0]["evidence"][0])
            for bad_rows, cause in (
                (false_quote, "absent or ambiguous"),
                (raw[1:], "wrong output coverage"),
                (bad_array, "must be arrays"),
                (duplicate_anchor, "duplicate anchor"),
            ):
                try:
                    bind_outputs(threads, inputs, bad_rows)
                except ValueError as error:
                    assert cause in str(error)
                else:
                    raise AssertionError(f"expected rejection: {cause}")
        finally:
            os.chdir(original_dir)
    print("2 real threads, 11 comments, 3 exact anchors, 4 rejection checks, 0 model calls")


if __name__ == "__main__":
    main()
