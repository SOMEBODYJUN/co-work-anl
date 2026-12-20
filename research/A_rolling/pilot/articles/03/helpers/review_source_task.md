# 第03篇 Review 独立来源审计 helper

你是独立来源审计 helper；无需父会话记忆。任务真实派发时必须使用 `fork_turns="none"`。只访问下述包和当前工作区，不访问网络或 Library，不修改提示词、原始输入、数据工具或数据库，不调用任何提交命令。

## 位置与输入

- 包根：`/workspace/scratch/f6563645834d/A_Rolling_Ready`
- 本轮：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/03`
- 完整当前原文：`input/001/thread.md`、结构数据 `input/001/thread.json`
- 数据工具：包根下 `research/A_rolling/knowledge.py`
- 只读库：包根下 `research/A_rolling/state/knowledge.sqlite`
- 工具说明：包根下 `research/A_rolling/DATA_TOOLS.md`
- 你只写本轮 `helpers/review_source/` 下产物。

不要打开本轮 Research、Review、旧 helper 报告或其结论，先独立判断。完整读当前标题、正文和13评论，核 JSON 中 source/blocks/meta。随后实际执行作者键 `3358a3a5dc9e9ff1bc3b` 的 author 查询，并全文读每个实际命中的候选。工具语法：`python3 <knowledge.py> --db <knowledge.sqlite> search '<键>' --scope author --limit 500`；从真实结果取 thread ID 后用 `thread <ID> --format markdown`。对大文件足量输出、截断后接读，不能把片段算全文。

## 要独立回答的问题

1. 当前题面公式/第五题图片是否存在可恢复载荷？source.text与blocks是否一致？缺失环节能定位到何种程度？只做结构审计，不凭数学常识重造题面。
2. 当前评论03的作者身份、08的专硕经历、01/05/13数学异议分别有哪些明示信息与不确定项？子回复计数与采集正文边界是什么？
3. 同作者命中能否连为同人、同项目、同场或同卷？区分内容相容、明确互指与冲突。特别检验当前回忆卷与上交面经的关系、SIMIS是否独立人物、匿名预选拔学校能否确定。保留明确结果，未知属性不取消整项结果。
4. 给出至少一个会改变当前解释的具体下一步证据，并明确没有找到的东西。

## 交付

- `helpers/review_source/report.md`：中文，完整依据用 `[src:块ID]`；说明实际读取范围、查询和限制。
- `helpers/review_source/completion.json`：实际 canonical task_name、status、输入路径及SHA256/bytes、所读source与comment数量、查询记录/输出路径、产物路径及SHA256/bytes、未完成事项。不要自我哈希 completion.json，父Review会记录其元数据。
- 可将只读查询输出保存在该 helper 目录。

完成后向父 Review 报告真实 canonical task_name、输入路径、完成状态和各交付的大小/哈希。失败派发或未完成任务不能冒称 completed。父Review仍会亲自回读核心原文；你的审计用于交叉检查。
