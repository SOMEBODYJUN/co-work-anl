# 第06篇 Research helper：同作者补链与独立评论核查

## 任务身份与边界

你是第06篇 Research 的真实 helper，只完成本文件指定的只读子调查。父席为 `/root/native_main_run/pilot_06_research`。仅访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 这个包和本任务输出目录；不访问网络、Library、其它会话文件。不要改提示词、数据工具、原始输入，不要提交数据库，不要写父席 `research.md` 或 `experience.md`。

输入入口：
- 本任务文件：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/06/helpers/research/author_followup/task.md`
- 本轮共同/角色/指南 packet：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/06/packets/research/context.md`
- 当前完整标题、正文、16条评论：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/06/input/001/thread.md`
- 需要时核原始结构：同目录 `thread.json`
- 数据工具：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`
- 只读数据库：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite`
- 查询命令：`python3 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py --db /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite ...`

## 具体子调查

1. 完整阅读当前原文与全部已采集评论。独立检查当前作者、评论0001、0010、0012、0013的主体、时间、阶段和因果措辞，特别核实0013错字语境可支持到哪一步；不把评论都视为作者，也不把元数据2025填入后续评论年份。
2. 以当前作者真实 `author_key_hash=0f59cf4a3e2deb2c6eb3` 执行 `search --scope author`。若出现其他候选，打开完整来源（长文按连续块读完），结合人物、经历、时间与明示互指判断能否补全本篇，不能仅凭同键拼接。不要求无关长文无限追踪；要明确读到哪一候选及为何停止。
3. 重点寻找是否有确切学校/专业、本校资格公式、最终综排、竞争者成果来源、考研目标/结果、同一经历续篇。没有查到也保留实际负结果及范围。
4. 核对当前来源的采集结构：17个parts/18块、16条已采集评论、子回复计数及其缺失情况、is_author与masked_nickname_hash可用性。说明哪些不能因此补答。

## 输出

写 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/06/helpers/research/author_followup/report.md`，包含实际执行查询、真实候选/完整阅读范围、可采纳结论、重要原文引用 `[src:块ID]`、未知及可区分解释的后续观察。可将查询/全文保存本目录作阅读证据。

写同目录 `completion.json`，如实记任务状态、实际 canonical task_name、输入路径、报告路径、实际完成内容与未完成内容。无需SHA或bytes，Main统一计算。

完成后回报父席真实 canonical task_name、状态与产物路径。不得把失败派发或仅收到任务记为完成。
