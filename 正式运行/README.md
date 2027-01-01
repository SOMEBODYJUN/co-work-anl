# 升学研究正式运行

这是 A 唯一的正式运行目录。旧研究分支的已提交成果已接续至 K289，剩余篇章按来源分队并行运行。研究蜂群同时读取各队产物，发展和修订Claim、Report与可检验机制。共同知识目录将各队与研究台已发表认识双向接续。[接管记录](verification/cutover/K289.md)列出实际来源、校验和当前状态。

## 选择角色

在本目录执行，对应入口会返回要读的文件与实际断点：

```sh
python3 run.py enter 滚雪球1
python3 run.py enter 研究者1
python3 run.py enter 研究协调者
```

新会话可以直接交代：

> 你是滚雪球1。从正式运行/README.md找到本人入口，按现有方法接续本队。

> 你是研究者1。从正式运行/README.md进入本人研究位，研究全量语义与推断，形成有依据的新认识并接续Claim和Report。

滚雪球编号覆盖已分配队列；研究者1至4分别进入研究位。每队的实际来源范围见TASK.json。

## 两边怎样工作

滚雪球从本队RUN_A.md与现成Research packet开始，逐篇完整理解正文与评论，独立Research、Review后提交和读回。06、07、研究指南与专题综合方法保留原文，角色提示词定点适配共同知识。各队仍能查全库原件，跨队语义和报告从统一查询入口读取。

研究者从[研究入口](research/README.md)认领材料入口或正式专题，首读后根据实际研究问题选择材料，未使用的材料可退回。先理解原件与已有认识，提出机制并查支持、反例与竞争解释；合适的问题运行可复算实验，将数据结果和语言反馈带回研究。独立复核完成后发表Claim与Report，后续新语义继续进入研究队列。

```sh
python3 run.py status
python3 run.py catalog search semantic 意愿
python3 run.py research board
python3 run.py catalog index
```

## 启动、同步和备份

精简包不重复存放11个可再生分队库；首次检出后运行 `python3 run.py prepare`，再运行 `python3 run.py verify`。当前基线是 K289。分队首次复制需要一定磁盘空间。已初始化的工作区可重复 prepare 接续；更新正式方法时执行 `python3 run.py sync-methods`，只更新方法及运行代码，不覆盖各队的状态和稿件。

已有正在运行的工作区先保存并备份，迁移时保留活动数据库、认领和稿件，不用精简包内的初始 `research/state.sqlite` 覆盖它。同一队的轮目录同时只交一位Main写入。各席在首读后从实时 `common-index` 检索新发表成果；预先生成的 `context.md` 是组包时的快照。最新的独立终验和修复见[追加终验](verification/Astra终验补充.md)。

各席先保存当前阶段并暂停写入，再执行完整工作区备份。单独备份研究台可用 `research backup`，完整恢复应使用统一工作区快照。

```sh
python3 run.py backup --out ../research-backup-01
python3 run.py restore --from ../research-backup-01 --out ../research-restored-01
```

备份保留各数据库、阶段文件及哈希清单。恢复到新目录后先 verify，再按角色 enter。原 SOURCE.json 保留上游方法的历史哈希，METHODS.json 记录本版正式方法。

## 审阅工程

| 要看什么 | 文件 |
| --- | --- |
| 实际分队与入口 | [workspace.json](workspace.json)、[run.py](run.py)、[lanes.py](lanes.py) |
| 滚雪球运行方法 | [RUN_A.md](rolling/RUN_A.md)、[原研究提示词](rolling/research/A_rolling/prompts/main_orchestrator.md) |
| 分队及提交接线 | [knowledge.py](rolling/research/A_rolling/knowledge.py)、[packet.py](rolling/research/A_rolling/packet.py) |
| 研究任务、实验、复核与发表 | [engine.py](research/engine.py)、[catalog.py](research/catalog.py)、[研究提示词](research/prompts/researcher.md) |
| 真实验证结果 | [本版验证](verification/共同研究接续版验证.md)；原始 [VALIDATION.md](verification/VALIDATION.md) |
| 来源与恢复依据 | [SOURCE.json](SOURCE.json)、[基线恢复报告](verification/source_recovery/RECOVERY.md) |

Python工具使用标准库。模型研究与独立派工由Work宿主承担，实验可以使用任务所需的本地计算工具。
