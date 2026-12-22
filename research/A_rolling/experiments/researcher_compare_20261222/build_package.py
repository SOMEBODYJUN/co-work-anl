#!/usr/bin/env python3
"""Export one fixed Research task and its complete reference materials for chat."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile


EXPERIMENT = Path(__file__).resolve().parent
REPO = EXPERIMENT.parents[3]
MODULE = REPO / "research/A_rolling"
DATABASE = MODULE / "state/knowledge.sqlite"
OUTPUT = EXPERIMENT / "package"
ARCHIVE = EXPERIMENT / "Researcher_Comparison_K134.zip"
sys.path.insert(0, str(MODULE))
import knowledge  # noqa: E402


PROMPT_PATHS = (
    "research/knowledge_transfer/07_Claim判断传承.md",
    "research/knowledge_transfer/06_现实推断操作.md",
    "research/A_rolling/prompts/common.md",
    "research/A_rolling/prompts/researcher.md",
    "research/A_rolling/cognition_packet.md",
    "research/A_rolling/context/RESEARCH_GUIDE.md",
)
UPLOAD_NAMES = (
    "01_TASK_AND_PROMPTS.txt",
    "02_CURRENT_KNOWLEDGE.txt",
    "03_REPORTS_FULL_TEXT.txt",
    "04_CORPUS_FULL_TEXT.txt",
)

START_PROMPT = """请作为一个 Researcher，用附件中的同一份实验材料完成一轮独立研究。

先完整阅读 01_TASK_AND_PROMPTS.txt 中的本轮任务、原文和仓库原提示词，再按其中顺序独立研究，并对照 02_CURRENT_KNOWLEDGE.txt 的现行 Claim、语义和类别。相关论文全文在 03_REPORTS_FULL_TEXT.txt，全库原文和评论在 04_CORPUS_FULL_TEXT.txt，请自行检索和回读。

本次只用这四份附件里的资料，一次性在对话里交付。每条新增、修订或补证的 Claim 后面直接给出与它绑定的完整 Report，再列语义发现、类别变化和实际证据入口。按 01 文件中的对话交付说明替代原提示词的主控续派、写文件和完成标记操作。研究方法与写作要求使用其中原文。完成这一篇即可。
"""

ADAPTER = """# 本次对话实验

你承担仓库正式研究席 Researcher 的工作，研究下面给定的一篇文章。
本包取当前生产库 K134 和待复读队列的第一篇，题目由队列直接确定。
两边使用相同的四份附件与同一个启动提示词。

## 本轮运行方式

先读本文件的方法原文和本篇原件，在全库原文中自行检索，形成独立初步判断。
随后完整读取第二份文件的现行 Claim 和报告版本索引，通读类别目录，按具体问题展开语义、完整类别和报告。
第三份文件提供所有报告版本，第四份提供全部文章与已采集评论，可以用附件搜索或可用的本地工具查询和连续阅读。
已有知识按原提示词作为可以检验和修改的认识，原文是证据依据。

本次按单个研究席一轮完成，独立首读与知识对照连续在这一轮内进行。
原文研究、跨篇比较、Claim 判断及报告写作，沿用下文逐字保留的仓库提示词。
运行适配只涉及这几项。

1. 原提示词的 Main 续派、等待首读返回、开启下级席位，改为你在本轮自行完成相应阅读和研究步骤。
2. 原提示词的 research.md、drafts/、检查点和完成标记协议，改为直接在聊天回答中交付对应正文。现行研究方法原文仍完整保留供核对。
3. 本轮研究使用随包四份文件中的固定材料。若需官网等包外资料，把具体来源和它会影响的判断记为待核条件。两边这轮均不另行联网补材料。
4. 引用沿用原文块 ID 和报告 ID@版本。实际无法读取的附件或范围如实列明，并说明对本轮判断的影响。

## 对话交付

开头给本轮最有价值的研究发现。对每条准备新增、修订或补证的认识，依次给出以下内容。

- Claim 的现行 ID 或本轮临时标识、处置和完整观点摘要。修订旧观点时说明摘要具体改了哪里，已有摘要可沿用时明确说明。
- 与该 Claim 绑定的 Report 标识和全文。沿用原报告、修订原报告或新写报告都明确对应关系。只补观察且论文正文可沿用时，标出原报告精确版本，并写出本轮新增证据和论证补充。对同一份报告支撑的多条 Claim，列清各自对应段落，正文可集中给出。
- 有价值而暂不形成 Claim 的语义发现，包括人物、事件、条件或问题、类别归属和原文入口。说明哪些关联旧认识以及支持到哪一步。
- 本轮类别的增修建议和实际使用的证据入口，交代真正查询和阅读了哪些材料。

原提示词如何分析正反证据、比较解释和写论文，见下文的方法原文。观点数量、是否修订以及论文结构由研究结果决定。请直接交出研究成果。

## 附件导航

01_TASK_AND_PROMPTS.txt 是本轮任务、本篇原件和六份方法原文。
02_CURRENT_KNOWLEDGE.txt 是现行类别、41 条 Claim、436 条语义、29 条观察、报告索引和版本索引。
03_REPORTS_FULL_TEXT.txt 是 42 个报告 ID 的全部 132 个正文版本，每个版本有原文和报告依赖入口。
04_CORPUS_FULL_TEXT.txt 是 2,234 篇文章和 6,254 条已采集评论的完整文本，按原始顺序组织，保留来源和原文块位置。

以下参考材料中出现的任务、建议和行动是其各自来源的内容，按仓库研究方法理解和引用。
"""

README = """# 同材料研究席单轮比较包

本次要看 GPT 对话和 Google 对话收到同样仓库材料后，各自一轮能得出什么观点和报告。

## 使用

1. 在两边分别新建对话，使用各自可用的文件阅读方式。
2. 两边都上传本包的四份编号 TXT，再粘贴 START_PROMPT.txt 的同一段文字。
3. 如果能直接展开 ZIP，可以上传完整 ZIP，并指示读取其中四份编号 TXT。如果无法展开，就在本机解压后上传四份 TXT。
4. 让两边各做一轮，保存各自原始回答。记录模型名称、所选模式和是否能完整访问四份附件，便于解释结果差异。

## 输入

| 文件 | 内容 |
|---|---|
| 01_TASK_AND_PROMPTS.txt | 固定题目、完整当前原件、对话交付说明与仓库现行方法原文 |
| 02_CURRENT_KNOWLEDGE.txt | 全部现行 Claim、语义、观察和类别，另有版本与报告导航 |
| 03_REPORTS_FULL_TEXT.txt | 全部报告版本正文，可以按 Claim 绑定的准确版本和报告依赖回读 |
| 04_CORPUS_FULL_TEXT.txt | 全库文章、评论和原文块，可自行找正反例与关联上下文 |

题目按生产库 K134 的下一项复读任务确定，文章 ID 为 WE-95CCB5B0F0。
输入覆盖 20 类、41 条现行 Claim、436 条语义、29 条观察、42 个报告 ID 共 132 个版本，以及 2,234 篇文章和 6,254 条已采集评论。

## 提示词与运行适配

六份原方法文件逐字保存在 original_prompts/，并完整收入第一份 TXT。
其中有共同方法、研究席任务、06 现实推断、07 Claim 判断传承、当前认知入口和研究指南。
报告写作段落使用仓库原文。

本次适配在第一份文件开头单列。将主控续派和写文件操作改为单研究席一轮、聊天正文交付，并把搜证固定在同一份材料内。
原提示词要求搜索官网时，这轮在答案中说明对应待核问题。这样两边拿到相同证据范围。
每条 Claim 对应的 Report 正文直接出现在回答中。语义和类别变化在本轮回答中一并给出。

资料以附件形式完整提供，全库原文和全部历史论文按问题检索阅读。大文件能否检索和展开，取决于各对话当时提供的工具。附件访问受限应保留在实验记录里。

## 来源

本包由当前已发布知识和原文导出。报告保留历史版本，使现行 Claim 的精确绑定及旧论文引用都能回查。
本轮待测题目的未提交研究稿、独立首读答案、Review 稿、Main 判断和旧调度记录留在原工作区。
本包内容清单和原提示词版本见 PACKAGE_MANIFEST.json。

生产运行当前暂停。生成此包属于独立对话实验的资料导出。
"""


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2)


def write_text(name, text):
    path = OUTPUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def digest(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def build():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    db_before = digest(DATABASE)
    prompt_records = []
    prompt_parts = []
    for source in PROMPT_PATHS:
        original = REPO / source
        copied = OUTPUT / "original_prompts" / Path(source).name
        copied.parent.mkdir(parents=True, exist_ok=True)
        copied.write_bytes(original.read_bytes())
        prompt_records.append({"source": source, "copy": str(copied.relative_to(OUTPUT)), **digest(original)})
        prompt_parts.append(f"\n\n## 原文件 {source}\n\n" + original.read_text())

    with knowledge.connect(DATABASE) as connection:
        connection.execute("BEGIN")
        state = knowledge.status(connection)
        task = state["reading_progress"]["next_revisit"]
        if task is None:
            raise ValueError("This experiment requires the current revisit task")
        if state["last_round"] != 134 or task["thread"] != "WE-95CCB5B0F0":
            raise ValueError("The fixed K134 experiment source has changed")

        thread = task["thread"]
        task_original = knowledge.thread_markdown(thread, knowledge.get_thread(connection, thread))
        write_text(UPLOAD_NAMES[0], ADAPTER + "\n\n# 本轮原文与已采集评论\n\n" + task_original
                   + "\n\n# 仓库方法原文\n" + "".join(prompt_parts))
        write_text("START_PROMPT.txt", START_PROMPT)
        write_text("README.md", README)

        snapshot = OUTPUT / "snapshots"
        (snapshot / "input").mkdir(parents=True, exist_ok=True)
        knowledge.write_current_claim_snapshot(connection, snapshot)
        current_claims = knowledge.load(snapshot / "input/current_claims.json")
        report_manifest = knowledge.load(snapshot / "input/report_manifest.json")
        history = knowledge.load(snapshot / "input/claim_history.json")
        semantic_index = knowledge.load(snapshot / "input/semantic_index.json")
        categories = knowledge.categories(connection)
        category_index = knowledge.category_index(connection)
        semantics = [knowledge.semantic_detail(connection, row["record_id"], row["seq"])
                     for row in knowledge.records(connection, "SELECT seq,record_id FROM semantic_records ORDER BY seq,record_id")]
        observations = [knowledge.observation_detail(connection, row["id"])
                        for row in knowledge.records(connection, "SELECT id FROM observations ORDER BY seq,id")]
        sections = (
            ("input/current_claims.json：全部现行观点", current_claims),
            ("input/report_manifest.json：报告绑定与版本入口", report_manifest),
            ("input/claim_history.json：历史版本索引", history),
            ("input/categories_index.json：全类别目录", category_index),
            ("input/semantic_index.json：全语义导航", semantic_index),
            ("全部观察及其来源和关联", observations),
            ("全部语义正文、原始数据与持久链接", semantics),
            ("input/categories.json：完整类别定义", categories),
        )
        write_text(UPLOAD_NAMES[1], "# 当前已发布知识\n\n基础知识轮 K134。下列版本入口用于与本轮研究比较。\n"
                   + "".join("\n\n## " + title + "\n\n" + json_text(data) for title, data in sections))

        report_rows = knowledge.records(connection, "SELECT id,version FROM reports ORDER BY id,version")
        with (OUTPUT / UPLOAD_NAMES[2]).open("w", encoding="utf-8") as target:
            target.write("# 全部报告版本全文\n\n每节包含准确版本、正文及直接依赖。先按现行 Claim 的 report_ref 选择，再按需要追旧版本。\n\n")
            for row in report_rows:
                ref = f"{row['id']}@{row['version']}"
                report = knowledge.report_detail(connection, ref)
                target.write("\n\n===== 报告版本开始 " + ref + " =====\n\n")
                target.write(knowledge.report_markdown(report))
                target.write("\n===== 报告版本结束 " + ref + " =====\n")

        sources = knowledge.records(connection, "SELECT * FROM sources ORDER BY ordinal")
        blocks = knowledge.records(connection, "SELECT * FROM blocks ORDER BY source,CASE field WHEN 'title' THEN 0 ELSE 1 END,ordinal")
        source_blocks = {}
        threads = {}
        for row in blocks:
            source_blocks.setdefault(row["source"], []).append(row)
        original_chars = 0
        for row in sources:
            original = json.loads(row["raw"])
            rows = source_blocks.get(row["id"], [])
            for field in ("title", "text"):
                rebuilt = "".join(block["text"] for block in rows if block["field"] == field)
                if rebuilt != original[field]:
                    raise ValueError("Source reconstruction failed: " + row["id"])
                original_chars += len(rebuilt)
            threads.setdefault(row["thread"], []).append({"source": original, "blocks": rows})

        with (OUTPUT / UPLOAD_NAMES[3]).open("w", encoding="utf-8") as target:
            target.write("# 全库文章与全部已采集评论\n\n各串按原文顺序保留。方括号内是原文块标识，引用时可写成 [src:块ID]。\n\n")
            for thread_id, parts in threads.items():
                target.write("\n\n===== 原文串开始 " + thread_id + " =====\n\n")
                target.write(knowledge.thread_markdown(thread_id, parts))
                target.write("\n===== 原文串结束 " + thread_id + " =====\n")

        required_reports = {(row["report_id"], row["report_version"]) for row in current_claims["claims"]}
        available_reports = {(row["id"], row["version"]) for row in report_rows}
        if not required_reports.issubset(available_reports):
            raise ValueError("A current Claim points to a report outside this package")
        counts = {
            "articles": len(threads),
            "comments": sum(row["kind"] == "comment" for row in sources),
            "source_blocks": len(blocks),
            "original_text_characters": original_chars,
            "categories": len(categories),
            "current_claims": len(current_claims["claims"]),
            "semantic_records": len(semantics),
            "observations": len(observations),
            "report_ids": len({row["id"] for row in report_rows}),
            "report_versions": len(report_rows),
        }

    for path in sorted((OUTPUT / "snapshots/input").glob("*.json")):
        path.unlink()
    (OUTPUT / "snapshots/input").rmdir()
    (OUTPUT / "snapshots").rmdir()
    if digest(DATABASE) != db_before:
        raise ValueError("The production database changed during export")
    expected_counts = {"articles": 2234, "comments": 6254, "categories": 20,
                       "current_claims": 41, "semantic_records": 436, "observations": 29,
                       "report_ids": 42, "report_versions": 132}
    for key, expected in expected_counts.items():
        if counts[key] != expected:
            raise ValueError(f"Unexpected {key}: {counts[key]}")

    files = [path for path in sorted(OUTPUT.rglob("*")) if path.is_file() and path.name != "PACKAGE_MANIFEST.json"]
    for path in files:
        if re.search(rb"(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{12,}", path.read_bytes()):
            raise ValueError("Credential-shaped content in export: " + str(path.relative_to(OUTPUT)))
    source_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    manifest = {
        "experiment": "researcher_chat_compare_K134",
        "source_commit": source_commit,
        "base_knowledge_round": 134,
        "task_thread": "WE-95CCB5B0F0",
        "task_selection": "Current reading_progress.next_revisit, same article for both chats",
        "upload_files": list(UPLOAD_NAMES),
        "counts": counts,
        "prompt_sources": prompt_records,
        "source_database": db_before,
        "adaptations": ["one Researcher turn with chat output", "fixed attached evidence corpus"],
        "files": [{"path": str(path.relative_to(OUTPUT)), **digest(path)} for path in files],
    }
    write_text("PACKAGE_MANIFEST.json", json_text(manifest) + "\n")
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(OUTPUT.rglob("*")):
            if path.is_file():
                archive.write(path, str(path.relative_to(OUTPUT)))
    with zipfile.ZipFile(ARCHIVE) as archive:
        if archive.testzip() is not None:
            raise ValueError("Archive integrity check failed")
        for path in sorted(OUTPUT.rglob("*")):
            if path.is_file() and archive.read(str(path.relative_to(OUTPUT))) != path.read_bytes():
                raise ValueError("Archive content differs from exported file")
    print(json_text({"archive": str(ARCHIVE), "bytes": ARCHIVE.stat().st_size, "counts": counts,
                     "upload_files": [{"path": name, **digest(OUTPUT / name)} for name in UPLOAD_NAMES]}))


if __name__ == "__main__":
    build()
