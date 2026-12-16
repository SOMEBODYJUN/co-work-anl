# Pro接续入口

当前状态：已完成 Boss3 接续、附件与远端字节对账；第一批三席正在审查 A、B、流程与历史决策。

本次起点：`4804115e2490ce3624576589a9e9ec8e4afb9519`。A 快照的 4,956 个项目文件均与 B 中同路径文件相同；B 额外有 11 件第二窗口首稿文件。远端在 B 快照之上只有导读/办公准备及三个登记文件变化，没有新增 A/B 研究正文，详见 `evidence/source_reconciliation.json`。

第一批实际席位：`/root/round1_a`、`/root/round1_b`、`/root/round1_workflow`，配置均为 `gpt-6.3-astra/max`。工具不允许显式模型覆盖与 `fork_turns=all` 同时使用，实际为 `none`；三席收到同一目标、历史原文入口与最新仓库位置，并分工阅读、互相挑战。这里保存的是运行记录，不表示下次这些席位仍在线。

下一步：读取三席报告和具体原文证据，决定 DocETL、GraphRAG、既有检索与 B 消费者的最小实接范围；用新批 ultra 做实现与真实材料试验，最后用新执行者复核接手。官方发行包正在独立临时环境安装，未完成之前不能称原引擎已运行。

本批正在 checkpoint，当前批提交号以其 `status=pushed` 回执为准。Token 始终在仓库外，不入材料与日志。

## 下次从这里继续

1. 用附带work.py打开`college-analyses`，先读根`AGENTS.md`。
2. 执行`start --save college-analysis --actor Boss3 --role boss --resume`并传入仓库外Token文件路径；完整命令见`PRO_START.md`。
3. 读取本目录`TASK.md`、本文件和`journal.md`。已有工作从最新断点接续；新环境仍使用Boss3身份。
4. 首次先读`research/delivery/B_pro_review_20261215/`中的导读、分析问题、状态及流程，回查关键实际证据。

## 每批工作后填写

- 已读与已核的具体文件/证据。
- 已完成的分析及其文件位置。
- 尚未解决的问题、分歧、所需输入。
- 下一项明确动作与验证方式。
- 最近一次已确认推送的提交号；当前checkpoint的提交号以工具回执为准，避免自引用。

当前没有预填研究结论。单凭目录、身份初始化或提示词创建不计审阅已完成。
