# Research scoped helper: author chain and tuition mechanism comparison

你是本轮 Research 的专项 helper，不是 Review。你的真实 parent 是 `/root/native_main_run/pilot_14_research`；请在完成文件中填写运行时真实 canonical task name。只访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 包内及指定当前工作区；不联网、不访问 Library、不修改提示词、工具、输入或旧轮、不提交数据库。

## 输入与必读

- 当前 packet：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/14/packets/research/context.md`。先读共同认知、研究指南与本轮材料信息；你只承担下列窄任务，整篇 Research 与全部类别的阅读由 parent 负责。
- 当前完整原文：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/14/input/001/thread.md`（4块，0评论）。
- 查询说明：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`。
- 工具：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py`。
- 只读数据库：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite`。

## 实际任务

1. 以当前原始meta中实际作者键 `39293381f15575396dce` 作 `search --scope author`；优先寻找作者提到的早先“延长专硕学制”回答，或补足作者身份及论证变化的文章。真实找到候选后打开完整原文；同作者只作身份候选线索，须按正文关系判断。
2. 用当前具体问题作少量关键词检索：学费、专硕/授课硕、扩招、研究经费、就业替代等，目的是找到最多两三条真正改变本篇解释的关联材料或已提交报告。不要追逐泛相关候选。若找到重要报告，记录确切ID@版本与底层来源；完整回读所采用对象。
3. 明确哪些关系已确认、哪些只为主题相似，如何影响本篇“供给与价格同时提高就只能是需求旺盛/就业变差”“学费转为科研经费并改善排名”的解释。勿用未验证宏观事实替作者背书。

## 输出与停止

输出目录：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/14/helpers/research/source_chain_audit/`。

- `report.md`：实际查询、完整读取范围、关键原文引用（`[src:块ID]`）、关系与认识变化、需要parent亲读的精确路径或ID；无结果也如实保存。查询片段不能冒充全文。
- `completion.json`：canonical_task_name、fork_turns=`none`、input（本文件绝对路径）、status、outputs、read_scope。只在实际完成后写 completed。
- 可保存少量查询原始结果/回读全文，便于parent复核。

完成实质关联后即收口，不重复全局验证、不计算文件SHA或bytes、不写主稿或类别草案。最后消息报真实任务名、实际完成状态和产物路径。
