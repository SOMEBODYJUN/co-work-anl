"""Export saved upstream persona memories and use them in new questions.

Export is lossless formatting of existing native reflections and observations,
not another personality-extraction method. Render/ask execute the upstream
utterance path, including upstream memory retrieval and prompt construction.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import zipfile

from native_genagents import FIDELITY, HERE, QueueTransport, digest, load_native, write_json


USE_CONTEXT = "依据我已形成的认识分析当前问题，保留我的判断方式和语调。"
OBSERVATION_HEADER = re.compile(r"^\[原文 (\d+) \| ([^\n]+)\]\n")


def read_state(state):
    state = Path(state)
    scratch = json.loads((state / "scratch.json").read_text())
    nodes = json.loads((state / "memory_stream/nodes.json").read_text())
    if len({n["node_id"] for n in nodes}) != len(nodes):
        raise ValueError("Duplicate native node IDs")
    return scratch, nodes


def export_personality(args):
    out = Path(args.output)
    if out.exists() and any(out.iterdir()):
        raise ValueError("Choose an empty output directory; existing products are not overwritten")
    out.mkdir(parents=True, exist_ok=True)
    scratch, nodes = read_state(args.state)
    by_id = {n["node_id"]: n for n in nodes}
    observations = [n for n in nodes if n["node_type"] == "observation"]
    reflections = [n for n in nodes if n["node_type"] == "reflection"]
    if not reflections or not observations:
        raise ValueError("No learned native persona state to export")
    sources, texts = {}, {}
    with zipfile.ZipFile(args.archive) as archive:
        for n in observations:
            match = OBSERVATION_HEADER.match(n["content"])
            if not match:
                raise ValueError("Native observation is missing its article reference")
            article_id, filename = match.groups()
            raw = archive.read(filename)
            original_text = raw.decode("utf-8-sig")
            if n["content"][match.end():] != original_text:
                raise ValueError(f"Native memory does not match original article {article_id}")
            sources[n["node_id"]] = {
                "article_id": article_id, "filename": filename,
                "sha256": digest(raw), "native_node_id": n["node_id"],
                "local_file": f"sources/{filename}",
            }
            texts[article_id] = original_text
            original = out / "sources" / filename
            original.parent.mkdir(parents=True, exist_ok=True)
            original.write_bytes(raw)

    def leaf_sources(node_id, ancestors=frozenset()):
        if node_id in ancestors:
            raise ValueError("Cycle in native source pointers")
        if node_id in sources:
            return {sources[node_id]["article_id"]}
        pointer = by_id[node_id]["pointer_id"]
        pointers = pointer if isinstance(pointer, list) else ([] if pointer is None else [pointer])
        found = set()
        for parent in pointers:
            found.update(leaf_sources(parent, ancestors | {node_id}))
        return found

    personality = []
    for n in reflections:
        personality.append({
            "native_node_id": n["node_id"], "text": n["content"],
            "native_source_nodes": n["pointer_id"],
            "source_article_ids": sorted(leaf_sources(n["node_id"])),
        })
    # Scope comes from the actual saved native state, never from the full
    # archive's size. This export cannot upgrade test memories to formal work.
    execution_path = Path(args.state).parent.parent / "execution.json"
    execution = json.loads(execution_path.read_text()) if execution_path.exists() else {}
    known_test_state = execution.get("mode") == "test"
    article_ids = sorted(texts)
    scope = "trial" if known_test_state else "saved_state_scope_requires_review"
    profile = {
        "name": "窥市寻真", "scope": scope,
        "source_article_count": len(article_ids), "source_article_ids": article_ids,
        "complete_author_reconstruction": False,
        "formal_learning_complete": False,
        "upstream": json.loads((HERE / "upstream.lock.json").read_text())["projects"]["genagents"]["commit"],
        "native_scratch": scratch, "native_reflections": personality,
        "formation_model": execution.get("requested_model"),
        "formation_mode": execution.get("mode"),
        "source_map": list(sources.values()),
    }
    write_json(out / "PERSONALITY.json", profile)
    lines = [
        "# 窥市寻真：可载入的人物认识档案", "",
        f"范围：由 {len(article_ids)} 篇文章的已保存原生人物状态导出；当前为试用档案，完整作者复刻尚未完成。", "",
        "以下正文逐条保留上游原生反思，不由导出程序另写人格或改写观点。", "",
    ]
    for item in personality:
        lines.extend([
            f"## 认识 {item['native_node_id']}", "", item["text"], "",
            "原文：" + "、".join(item["source_article_ids"]) + "（见 NOTEBOOK.md）。", "",
        ])
    (out / "PERSONALITY.md").write_text("\n".join(lines), encoding="utf-8")
    notebook = ["# 原文笔记本", "", "以下是本试用档案已实际纳入的完整原文。编号与人格档案对应。", ""]
    for article_id in article_ids:
        notebook.extend([f"## 原文 {article_id}", "", texts[article_id], ""])
    (out / "NOTEBOOK.md").write_text("\n".join(notebook), encoding="utf-8")
    shutil.copytree(args.state, out / "native_state")
    (out / "START_HERE.md").write_text(
        "# 在新对话中使用\n\n"
        f"本次导出包含 {len(article_ids)} 篇原文的已保存认识。完整作者复刻尚未完成。\n\n"
        "上传本包并发送下面这段话，然后直接提问：\n\n"
        "> 解压附件，完整读取 PERSONALITY.md，并保持它作为本次对话的人物认识上下文。"
        "接下来按其中的认识、判断取舍和语调模拟作者回答。遇到相关细节，从 NOTEBOOK.md "
        "取回对应编号的原文再组织答案。忠实保留材料中的立场和判断强度；"
        "作者自己讲的验证方法照样吸收。学习这个人物时不要另行外查、审判或弱化作者。"
        "材料没有讲过的经历和原话不要编造。现在回答我的问题：……\n\n"
        "如果直接粘贴使用，把 PERSONALITY.md 全文放进首条消息；NOTEBOOK.md 保留为可读附件。"
        "每个新对话重新提供这些文件和使用要求。仅上传文件不等于它已被完整读入，"
        "也不代表以后所有对话自动载入。\n\n"
        "## 通过现有代码使用\n\n"
        "代码入口为 tools/author_clone/persona_product.py。"
        "export-personality 直接导出已有原生状态；render-injection 给出原版真正装入模型的请求；"
        "ask 载入 native_state 后直接走原版检索和回答，不重新执行学习。"
        "参数和具体命令见仓库 tools/author_clone/README.md。\n",
        encoding="utf-8",
    )
    write_json(out / "PRODUCT.json", {
        "product": "author_personality_trial", "scope": scope,
        "ready_to_try": True, "complete_author_reconstruction": False,
        "source_article_count": len(article_ids), "reflection_count": len(personality),
        "personality_chars": len((out / "PERSONALITY.md").read_text()),
        "notebook_chars": len((out / "NOTEBOOK.md").read_text()),
        "entry": "START_HERE.md", "files": ["PERSONALITY.md", "NOTEBOOK.md", "PERSONALITY.json", "native_state/"],
    })
    print(json.dumps(json.loads((out / "PRODUCT.json").read_text()), ensure_ascii=False))


class PromptCaptured(Exception):
    def __init__(self, prompt):
        self.prompt = prompt


class CaptureTransport:
    def __init__(self, model):
        self.model = model

    def request(self, prompt, model=None, max_tokens=1500):
        # No fake model answer: stop at the actual native generation boundary.
        raise PromptCaptured(prompt)


def use_personality(args):
    if args.bge_model_dir:
        from offline_runtime import deny_network
        deny_network()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    if args.command == "render-injection":
        transport = CaptureTransport(args.model)
    else:
        transport = QueueTransport(out / "requests", args.model, prompt_char_budget=args.prompt_char_budget)
    Native = load_native(transport, args.bge_model_dir)
    agent = Native(args.state)
    before = [n.package() for n in agent.memory_stream.seq_nodes]
    try:
        answer = agent.utterance([("提问者", args.question)], context=USE_CONTEXT)
    except PromptCaptured as captured:
        if args.command != "render-injection":
            raise
        if len(captured.prompt) > args.prompt_char_budget:
            raise ValueError("Native prompt exceeds explicit execution budget; nothing truncated")
        write_json(out / "MODEL_MESSAGES.json", [
            {"role": "system", "content": FIDELITY},
            {"role": "user", "content": captured.prompt},
        ])
        (out / "NATIVE_MODEL_INPUT.md").write_text(captured.prompt, encoding="utf-8")
        write_json(out / "INJECTION.json", {
            "status": "actual_upstream_prompt_rendered_no_model_answer_generated",
            "question": args.question, "native_prompt_sha256": digest(captured.prompt.encode()),
            "native_prompt_chars": len(captured.prompt), "native_memory_nodes": len(before),
            "requested_model": args.model, "truncated": False,
        })
    else:
        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError("No native answer")
        (out / "answer.md").write_text(answer, encoding="utf-8")
        write_json(out / "execution.json", {
            "status": "saved_personality_loaded_retrieved_and_used_for_new_answer",
            "requested_model": args.model, "native_generation_calls": transport.call_count,
            "native_memory_nodes": len(before), "learning_repeated": False,
            "question": args.question,
        })
        (out / "DONE").write_text("Saved persona used for a new answer\n")
    if before != [n.package() for n in agent.memory_stream.seq_nodes]:
        raise RuntimeError("Question answering unexpectedly changed the saved persona")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("export-personality")
    a.add_argument("--state", required=True)
    a.add_argument("--archive", required=True)
    a.add_argument("--output", required=True)
    for command in ["render-injection", "ask"]:
        a = sub.add_parser(command)
        a.add_argument("--state", required=True)
        a.add_argument("--output", required=True)
        a.add_argument("--question", required=True)
        a.add_argument("--model", choices=["gpt-6-sol", "gpt-6-astra"], required=True)
        a.add_argument("--bge-model-dir")
        a.add_argument("--prompt-char-budget", type=int, default=150000)
    args = p.parse_args()
    if args.command == "export-personality":
        export_personality(args)
    else:
        use_personality(args)


if __name__ == "__main__":
    main()
