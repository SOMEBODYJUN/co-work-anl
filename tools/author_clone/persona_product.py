"""Export saved upstream persona memories and use them in new questions.

Export is lossless formatting of existing native reflections and observations,
not another personality-extraction method. Render/ask execute the upstream
utterance path, including upstream memory retrieval and prompt construction.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import date
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
import zipfile

from native_genagents import (FIDELITY, HERE, QueueTransport, digest, encoder_fingerprint,
                              load_native, run_lock, worker_receipts, write_json)
from author_delivery import file_sha, open_bundle, portable_snapshot, read, within
from author_study import insight_text, lineage, observation, task_tag
from state_store import snapshot_sha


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
        "作者自己讲的验证方法照样吸收。现在回答我的问题：……\n\n"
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


def restore_profile(package, output):
    out = Path(output).resolve()
    if out.exists() and any(out.iterdir()):
        raise ValueError("Choose a fresh profile directory")
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as temp:
        staging = Path(temp) / "profile"
        artifact, state = open_bundle(package, staging)
        if artifact["kind"] != "profile":
            raise ValueError("This ZIP is a batch, not the cumulative profile")
        identity, nodes, _, parts = portable_snapshot(state, artifact["articles"])
        if not any(task_tag(n["content"]) == "profile" for n in nodes):
            raise ValueError("Missing native cumulative reflections")
        for row in artifact["articles"]:
            target = within(staging / "sources", row["filename"])
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"".join(u["text"].encode("utf-8") for u in parts[row["id"]]))
        if out.exists():
            out.rmdir()
        staging.rename(out)
    return {"profile": str(out), "context": str(out / "AUTHOR_CONTEXT.md") if (out / "AUTHOR_CONTEXT.md").is_file() else None,
            "snapshot_sha256": artifact["snapshot_sha256"],
            "articles": len(artifact["articles"]), "mode": identity["mode"]}


def retrieved(stream, candidates, question, limit):
    if not candidates:
        return []
    view = type(stream)([n.package() for n in candidates],
                        {n.content: stream.embeddings[n.content] for n in candidates})
    return view.retrieve([question], 0, n_count=limit)[question]


def answer_context(agent, question, articles, as_of=None, prior=None):
    """Require learned context and original source text in the native answer prompt."""
    stream = agent.memory_stream
    nodes = stream.seq_nodes
    leaves = lineage(nodes)
    rows = {r["id"]: r for r in articles}
    units = {n.node_id: observation(n.content) for n in nodes if n.node_type == "observation"}
    max_date = {n.node_id: max((units[i]["date"] for i in leaves[n.node_id]), default="")
                for n in nodes}
    # Batch lenses see all preceding observations in their batch. The synthesis
    # requests run after the full merge, so use a conservative bound there.
    latest_seen = ""
    exposure = {}
    for node in nodes:
        if node.node_id in units:
            latest_seen = max(latest_seen, units[node.node_id]["date"])
            exposure[node.node_id] = units[node.node_id]["date"]
        else:
            exposure[node.node_id] = max(latest_seen, max_date[node.node_id])
    active = [n for n in nodes if exposure[n.node_id] and (as_of is None or exposure[n.node_id] <= as_of)]
    if not active:
        raise ValueError("The selected date has no author material")
    reflections = [n for n in active if n.node_type == "reflection"]
    profile = [n for n in reflections if task_tag(n.content) == "profile"]
    previous = [n for n in reflections if task_tag(n.content) != "profile"]
    profile += retrieved(stream, previous, question, 18)
    originals = [n for n in active if n.node_type == "observation"]
    direct = retrieved(stream, originals, question, 12)
    supporting = set().union(*(leaves[n.node_id] for n in profile))
    associated = retrieved(stream, [n for n in originals if n.node_id in supporting], question, 8)
    chosen = {n.node_id: n for n in direct + associated}
    by_part = {(units[n.node_id]["article_id"], units[n.node_id]["unit_index"]): n for n in originals}
    for n in direct:
        unit = units[n.node_id]
        for step in (-1, 1):
            neighbor = by_part.get((unit["article_id"], unit["unit_index"] + step))
            if neighbor:
                chosen[neighbor.node_id] = neighbor
    if prior:
        for source in prior["sources"].values():
            node = by_part.get((source["article_id"], source["unit_index"]))
            if node:
                chosen[node.node_id] = node
    snippets, sources = [], {}
    for n in sorted(chosen.values(), key=lambda node: node.created):
        unit = units[n.node_id]
        article = rows[unit["article_id"]]
        tag = f'A{unit["article_id"]}-{unit["unit_index"]}'
        source = {key: value for key, value in unit.items() if key != "text"}
        source["file"] = f'sources/{article["filename"]}'
        sources[tag] = source
        snippets.append(f'[{tag}] {source["date"]} {article["filename"]}\n{unit["text"]}')
    background = (
        f"作者：{agent.get_fullname()}\n"
        + ("材料截至：" + as_of + "\n" if as_of else "")
        + "从作者原文提炼的认识\n"
        + "\n".join(f"[{max_date[n.node_id]}] {insight_text(n.content)}" for n in profile)
        + "\n\n可回查原文：\n" + "\n".join(snippets)
    )
    return background, sources, [n.node_id for n in profile]


def ask_profile(args, transport, Native, out):
    from genagents.modules.interaction import run_gpt_generate_utterance
    root = Path(args.profile).resolve()
    artifact = read(root / "artifact.json")
    if artifact.get("kind") != "profile":
        raise ValueError("Restore a cumulative profile before asking")
    state = root / "native_state"
    if snapshot_sha(state) != artifact["snapshot_sha256"]:
        raise ValueError("Profile bytes do not match the delivered artifact")
    identity, _, _, _ = portable_snapshot(state, artifact["articles"])
    if identity["embedding_fingerprint"] != encoder_fingerprint(args.bge_model_dir):
        raise ValueError("Use the profile's original query encoder")
    for row in artifact["articles"]:
        path = within(root / "sources", row["filename"])
        if path.is_file() and digest(path.read_bytes()) != row["sha256"]:
            raise ValueError(f'Original source was changed: {row["id"]}')
        if not path.is_file():
            raise ValueError("Restore the profile and original notebook together")
    as_of = date.fromisoformat(args.as_of).isoformat() if args.as_of else None
    agent = Native(str(state))
    prior = read(args.prior_answer) if args.prior_answer else None
    if prior and (prior["snapshot_sha256"] != artifact["snapshot_sha256"]
                  or as_of and (not prior["as_of"] or prior["as_of"] > as_of)):
        raise ValueError("The previous answer must use the same profile and a compatible historical cutoff")
    query = args.question if not prior else prior["question"] + "\n" + args.question
    background, sources, reflection_ids = answer_context(agent, query, artifact["articles"], as_of, prior)
    write_json(out / "AVAILABLE_SOURCES.json", sources)
    context = (
        USE_CONTEXT + " 对给定新情况，沿材料中的分析顺序形成判断。"
        "有不同时间或适用条件时分别交代。仅引用已经显示的原文编号。"
        ' utterance 字段返回 {"answer":"回答正文","sources":["A编号-段号"]}。'
    )

    def validate(data):
        result = data.get("utterance")
        if not isinstance(result, dict) or set(result) != {"answer", "sources"}:
            raise ValueError("Answer must include text and source IDs")
        text, refs = result["answer"], result["sources"]
        if not isinstance(text, str) or not text.strip() or not isinstance(refs, list):
            raise ValueError("Answer or source list is missing")
        if any(not isinstance(ref, str) or ref not in sources for ref in refs):
            raise ValueError("Answer cites a passage outside the supplied sources")
        return data

    dialogue = f"[提问者]: {args.question}\n[{agent.get_fullname()}]: [Fill in]"
    if prior:
        dialogue = (f'[提问者]: {prior["question"]}\n[{agent.get_fullname()}]: {prior["answer"]}\n'
                    f'前一轮原文段落：{"、".join(prior["sources"])}\n' + dialogue)
    with transport.contract(context, validate):
        answer = run_gpt_generate_utterance(
            background, dialogue,
            context, gpt_version=args.model)[0]
    validate({"utterance": answer})
    (out / "answer.md").write_text(answer["answer"], encoding="utf-8")
    write_json(out / "answer.json", {
        "answer": answer["answer"], "sources": {key: sources[key] for key in dict.fromkeys(answer["sources"])},
        "snapshot_sha256": artifact["snapshot_sha256"], "as_of": as_of, "reflection_ids": reflection_ids,
        "question": args.question, "model": args.model,
    })


def source_passage(root, source):
    file = within(root, source["file"])
    raw = file.read_bytes()
    if digest(raw) != source["article_sha256"]:
        raise ValueError("Source file differs from the saved original")
    return raw[source["byte_start"]:source["byte_end"]].decode("utf-8")


class PromptCaptured(Exception):
    def __init__(self, prompt):
        self.prompt = prompt


class CaptureTransport:
    def __init__(self, model):
        self.model = model
        self.instruction = ""

    @contextmanager
    def contract(self, instruction, validate):
        self.instruction = instruction
        yield

    def request(self, prompt, model=None, max_tokens=1500):
        # No fake model answer: stop at the actual native generation boundary.
        raise PromptCaptured(prompt)


def answer_binding(args):
    artifact = read(Path(args.profile) / "artifact.json")
    if artifact.get("kind") != "profile":
        raise ValueError("Restore a cumulative profile before binding an answer")
    request = {"snapshot_sha256": artifact["snapshot_sha256"], "run_id": artifact["run_id"],
               "question": args.question, "model": args.model,
               "as_of": date.fromisoformat(args.as_of).isoformat() if args.as_of else None,
               "prior_answer_sha256": file_sha(args.prior_answer) if args.prior_answer else None}
    key = digest(json.dumps(request, sort_keys=True, ensure_ascii=False).encode())
    return request, f'{artifact["run_id"]}/answer/{key}'


def bind_answer(args):
    from author_work import MODELS, WORKER_INSTRUCTION, bind_worker
    out = Path(args.output).resolve()
    request, run_id = answer_binding(args)
    mode = "formal" if args.model == MODELS["formal"]["model"] else "test"
    with run_lock(out):
        bound = out / "answer_task.json"
        if bound.exists() and read(bound) != request:
            raise ValueError("Use a separate output directory for each question")
        if (out / "answer.json").exists():
            raise ValueError("This question has already been answered")
        write_json(bound, request)
        worker = out / "worker.json"
        bind_worker(worker, args, MODELS[mode], run_id)
    print(json.dumps({"worker_receipt": str(worker), "worker_instruction": WORKER_INSTRUCTION}, ensure_ascii=False))


def use_personality(args):
    if args.bge_model_dir:
        from offline_runtime import deny_network
        deny_network()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    if args.command == "render-injection":
        transport = CaptureTransport(args.model)
    else:
        workers = []
        binding = None
        if args.profile:
            binding, run_id = answer_binding(args)
            task = out / "answer_task.json"
            if not task.is_file() or read(task) != binding:
                raise ValueError("Bind the actual answer worker using bind-answer for this question")
            mode = "formal" if args.model == "gpt-6-astra" else "test"
            workers = worker_receipts(out / "worker.json", args.model, mode)
            if workers[0]["run_id"] != run_id:
                raise ValueError("The worker does not belong to this question")
        transport = QueueTransport(out / "requests", args.model, prompt_char_budget=args.prompt_char_budget,
                                   binding=binding, workers=[r["agent_id"] for r in workers])
    Native = load_native(transport, args.bge_model_dir)
    agent = None if args.profile else Native(args.state)
    if agent is not None:
        agent.scratch.pop("task", None)
    before = [n.package() for n in agent.memory_stream.seq_nodes] if agent else []
    try:
        if args.profile:
            ask_profile(args, transport, Native, out)
            return
        answer = agent.utterance([("提问者", args.question)], context=USE_CONTEXT)
    except PromptCaptured as captured:
        if args.command != "render-injection":
            raise
        instructions = FIDELITY + "\n" + transport.instruction
        if len(captured.prompt) + len(instructions) > args.prompt_char_budget:
            raise ValueError("Native prompt exceeds explicit execution budget; nothing truncated")
        write_json(out / "MODEL_MESSAGES.json", [
            {"role": "system", "content": instructions},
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
    if agent is not None and before != [n.package() for n in agent.memory_stream.seq_nodes]:
        raise RuntimeError("Question answering unexpectedly changed the saved persona")


def question_arguments(parser, *, model=True):
    parser.add_argument("--as-of")
    parser.add_argument("--prior-answer")
    parser.add_argument("--output", required=True)
    parser.add_argument("--question", required=True)
    if model:
        parser.add_argument("--model", choices=["gpt-6-sol", "gpt-6-astra"], required=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("export-personality")
    a.add_argument("--state", required=True)
    a.add_argument("--archive", required=True)
    a.add_argument("--output", required=True)
    for command in ["render-injection", "ask"]:
        a = sub.add_parser(command)
        inp = a.add_mutually_exclusive_group(required=True)
        inp.add_argument("--state")
        inp.add_argument("--profile")
        question_arguments(a)
        from author_work import available_encoder
        a.add_argument("--bge-model-dir", default=available_encoder())
        a.add_argument("--prompt-char-budget", type=int, default=150000)
    a = sub.add_parser("bind-answer")
    a.add_argument("--profile", required=True)
    question_arguments(a, model=False)
    from author_work import assignment_arguments
    assignment_arguments(a)
    a = sub.add_parser("restore")
    a.add_argument("--package", required=True)
    a.add_argument("--output", required=True)
    a = sub.add_parser("source")
    a.add_argument("--profile", required=True)
    a.add_argument("--answer")
    a.add_argument("--id", required=True)
    args = p.parse_args()
    if args.command == "restore":
        print(json.dumps(restore_profile(args.package, args.output), ensure_ascii=False))
    elif args.command == "source":
        index = args.answer or Path(args.profile) / "AUTHOR_CONTEXT.json"
        print(source_passage(args.profile, read(index)["sources"][args.id]), end="")
    elif args.command == "bind-answer":
        bind_answer(args)
    elif args.command == "export-personality":
        export_personality(args)
    else:
        with run_lock(args.output):
            use_personality(args)


if __name__ == "__main__":
    main()
