"""Compare GPT answers to author passages using TwinBench's opinion/logic/style rubric."""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path

from author_delivery import read
from native_genagents import HERE, QueueTransport, digest, parse_model_json, worker_receipts, write_json
from persona_product import source_passage


def twinbench_rubric():
    project = read(HERE / "upstream.lock.json")["projects"]["TwinBench"]
    name = "twinvoice/generative/Dimension_2/judge_step2.py"
    raw = (HERE / "upstream/TwinBench" / name).read_bytes()
    if digest(raw) != project["source_hashes"][name]:
        raise ValueError("TwinBench judge source differs from the pinned version")
    module = ast.parse(raw)
    for statement in module.body:
        if isinstance(statement, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "JUDGE_PROMPT" for t in statement.targets):
            return ast.literal_eval(statement.value)
    raise ValueError("Pinned TwinBench rubric was not found")


def validate_judgment(data):
    result = data.get("analysis")
    if not isinstance(result, dict) or not {"opinion_consistency", "logical_factual_fidelity", "stylistic_similarity"} <= result.keys():
        raise ValueError("TwinBench judgment needs all three dimensions")
    if type(data.get("final_score")) is not int or not 1 <= data["final_score"] <= 5:
        raise ValueError("TwinBench score must be an integer from 1 to 5")
    if not isinstance(data.get("final_justification"), str) or not data["final_justification"].strip():
        raise ValueError("TwinBench judgment must explain its score")
    return data


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for action in ("baseline", "judge"):
        a = sub.add_parser(action)
        a.add_argument("--case", required=True, help="JSON with question and located reference passages")
        a.add_argument("--output", required=True)
        a.add_argument("--model", choices=("gpt-6-sol", "gpt-6-astra"), required=True)
        a.add_argument("--agent-receipt", required=True)
        if action == "judge":
            a.add_argument("--profile", required=True)
            a.add_argument("--baseline", required=True)
            a.add_argument("--persona-answer", required=True)
    args = p.parse_args(argv)
    case = read(args.case)
    out = Path(args.output)
    mode = "formal" if args.model == "gpt-6-astra" else "test"
    workers = worker_receipts(args.agent_receipt, args.model, mode)
    queue = QueueTransport(out / "requests", args.model, workers=[r["agent_id"] for r in workers],
                           binding={"stage": args.command, "worker": workers[0]},
                           role_instruction=("直接回答这个问题。" if args.command == "baseline" else
                           "只评价回答是否保留作者的观点、推理和语调。不要审判原文观点。"))
    if args.command == "baseline":
        def validate_baseline(data):
            if not isinstance(data.get("answer"), str) or not data["answer"].strip():
                raise ValueError("Baseline requires an actual answer")
            return data
        with queue.contract('返回 JSON 对象 {"answer":"回答正文"}。', validate_baseline):
            baseline = parse_model_json(queue.request(case["question"]))
        write_json(out / "baseline.json", {
            "question": case["question"], "model": args.model, "answer": baseline["answer"],
            "worker_assignments": workers,
        })
        return 0
    artifact = read(Path(args.profile) / "artifact.json")
    persona = read(args.persona_answer)
    baseline = read(args.baseline)
    if (persona["snapshot_sha256"] != artifact["snapshot_sha256"]
            or persona["question"] != case["question"] or baseline["question"] != case["question"]
            or baseline["model"] != persona["model"]):
        raise ValueError("Comparison requires the same question and answer model")
    if not baseline["answer"].strip() or not case["references"]:
        raise ValueError("Comparison needs a baseline and actual author passages")
    gold = "\n\n".join(source_passage(args.profile, ref) for ref in case["references"])
    rubric = twinbench_rubric()
    answers = {"baseline": baseline["answer"], "profile": persona["answer"]}
    order = sorted(answers, key=lambda key: digest((case["question"] + key).encode()))
    results = {}
    for key in order:
        prompt = rubric.format(context=case["question"], ground_truth_reply=gold, lmut_reply=answers[key])
        with queue.contract("把实际作者原文作为比较依据，保留原评分, final_score 为 JSON 整数。", validate_judgment):
            results[key] = parse_model_json(queue.request(prompt))
    write_json(out / "fidelity.json", {
        "question": case["question"], "profile_snapshot": artifact["snapshot_sha256"],
        "judge_model": args.model, "worker_assignments": workers,
        "references": case["references"], "scores": results,
        "profile_minus_baseline": results["profile"]["final_score"] - results["baseline"]["final_score"],
        "scope": "comparison_with_author_passages_not_a_live_answer_from_the_author",
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
