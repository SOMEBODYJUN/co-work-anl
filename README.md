# A当前入口：共同研究接续版试运行

用户提交的新工程位于[正式运行](正式运行/README.md)，包含滚雪球队和跨篇研究台的统一入口。先读[精简包说明](正式运行/精简包说明.md)和[追加终验](正式运行/verification/Astra终验补充.md)：首次独立工作区由 `run.py prepare` 建队，已有现场保留活动状态并备份迁移。真实多队研究质量仍需在试运行中核对。

以下为此前工作区的历史入口。

2026年12月29日：用户要求先修提示词和交接，随后让本地豆包执行全库A。执行与恢复看[RUN_A.md](RUN_A.md)，停止以真实coverage.done为准。本次维护不推进K134生产库和K135未完成稿，不启动B。下面的暂停、一轮、2000篇均为历史任务范围。

---

# 当前：后续任务已接收，工作区持续接续

用户要求先理解并完整入库，留待之后执行。全部15工单、完整A/B指令、角色提示、教学、依赖和验收见 [下一阶段入口](plans/next_work_20261214/README.md)。先读 [CURRENT](plans/next_work_20261214/CURRENT.md) 和 [唯一活动任务表](plans/next_work_20261214/TASK_CLAIMS.csv)，再按 [Boss恢复入口](START-HERE.md) 接续。

当前B更晚成果与未完事项已保存，未来先复核继承；原包中的旧基线不覆盖新工作。下面保留项目背景与旧阶段说明，活动状态以CURRENT为准。

---

# College Analysis 升学研究工作室

用真实升学材料研究申请者、招生者、项目条件与选择过程。Work A 已完成本轮语言实验及留出验证，[报告和工具](research/A/20261212_language_study/REPORT.md) 可直接接手。Work B 已按用户授权开始，[实物和恢复断点](research/B/20261213_quant_study/RESUME.md) 随研究分批更新。

从 [Boss 工作入口](START-HERE.md) 启动、接续和分段保存。Boss1 接续 A，Boss2 接续 B。编号可以接不同方向，由当前任务决定。

## 先读，再继续

1. 全文读 [研究认知传承](research/knowledge_transfer/01_研究认知传承.md)，理解实际问题、成功操作和失败原因。
2. 读 [本次回读修正](verification/READING_REVIEW.md)。主文与旧报告中仍有历史叙述，使用前要核准后续更正和实际数据。
3. 读 [当前断点](HANDOFF.md)、[工作规则](AGENTS.md)、[当前决策](prompts/CURRENT_DECISIONS.md)，再进入对应工作室。原文、代码、失败结果都有直接入口。

## 研究与资产

| 入口 | 内容 |
| --- | --- |
| [A 工作室](studios/A/README.md) | 整体理解、支持性推断、跨篇关系与独立纠错；已有三轮实验和 V5-p2 实物。 |
| [B 工作室](studios/B/README.md) | 真实测量、变量与因子、数学关系及现实应用；已有冻结数据、脚本与正负结果。 |
| [C 工作室](studios/C/README.md) | 共享试验位置，保留已有局部对账；问题与安排由当轮研究决定。M 仍保留未来连接接口。 |
| [认知原件](research/knowledge_transfer/README.md) | 认知包全部七个文件，包含历轮修正、101项教训及历史选录。 |
| [当前数据说明](data/current/README_先读这里.md) | 冻结 SQLite、宽表、端点、时间与来源边界。正文、评论原样导出在 `data/sources/`。 |
| [综合研究报告](research/synthesis/20261211_full_report.md) | 既有研究及其适用范围；不是本轮重新完成的实验。 |
| [恢复入口](verification/RECOVERY.md) / [缺件](MISSING.md) | 实际命令和缺失原件。冻结文件在副本运行，不覆盖。 |

## 打开与核验

使用对话提供的 `work.py`；Token 文件放在仓库外。

```sh
python3 /path/to/work.py --repo ./college-analyses open \
  --branch college-analyses --token-file /path/to/token.txt --full
cd college-analyses
python3 scripts/verify_package.py
python3 scripts/inspect_source.py ZH-6EE06AADEA --thread
```

两份交接包的原始语料、数据库、历史对话、代码和实验资产均已恢复到本树。根说明、当前决策与清单按现状更新，原版本逐字节保存在 `verification/handoff_original/`。交接原件及平台快照的逐文件版本和 SHA 见 [FILE_MANIFEST.csv](FILE_MANIFEST.csv)。持续变化的个人 TASK/journal、RUN、登记和计算清单由 Git 与 RUN 的精确版本记录，不写入冻结资产清单。

用户已明确授权这两个包的全部内容公开发布，见 [发布记录](verification/PUBLICATION.md)。分支保留上一轮建立的新根，本次沿现有提交追加。读完材料、导入文件和程序校验各有记录；这些不代表新研究者的阅读能力或新方法已通过迁移验证。完成实质阶段及时提交，继续研究从实际问题选择操作与验证方式。

## A 正式滚雪球工作室

正式 A 研究从 [RUN_A.md](RUN_A.md) 接续。生产起点是 `research/A_rolling/state/knowledge.sqlite` 中已经提交的 K0，验证库 `research/A_rolling/validation/knowledge.sqlite` 只用于验收。正式流程按单篇文章执行 Research → Review → `round-commit` → 下一篇，目标文章数与停止条件见 `RUN_A.md`。
