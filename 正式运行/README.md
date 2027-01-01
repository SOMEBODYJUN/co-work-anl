# 升学研究正式运行

滚雪球与跨篇研究分别在两个独立 Project 运行，各 Chat 使用自己的检出和编号。它们使用同一版工程，通过 Git 交换已提交的知识，可以同时开工，也可以只运行其中一边。现有历史已接续至 K289，见[接管记录](verification/cutover/K289.md)。

第一次创建Project按[开工说明](两个Project_开工说明.md)操作；研究者按任意正整数编号加入，无需预先配置人数。

## 两个 Project 的入口

| Project | 开哪些 Chat | 启动说明与完整项目提示词 |
| --- | --- | --- |
| 滚雪球 Project | 滚雪球1至11，分别接续各队文章 | [滚雪球Project.md](滚雪球Project.md) |
| 跨篇研究 Project | 研究者按任意正整数编号加入，共同材料池、公屏交流与自主课题；研究协调者可选 | [研究Project.md](研究Project.md) |

研究蜂群使用已经形成的全量语义、推断及全库原件。其课题材料由实际问题决定，无需与滚雪球队同步处理同一批文章，也不以总协调者为启动条件。

## 上传什么、程序从哪里来

每个 Project 上传原有的 `work.py` 和 Token 文件即可。`work.py` 使用你原来上传的文件，负责打开和同步 Git 仓库；`run.py` 及其依赖、数据库与内部提示词随整个 `正式运行/` 目录取得，不需另行下载。

上传版 `work.py` 默认指向旧分支，所以两个 Project 都明确传 `--branch college-analyses`。每个编号使用独立的 `--repo` 路径。下面以滚雪球1为例，上传文件路径由执行会话按实际位置填写：

```sh
python3 work.py --repo ./college-rolling-1 open --branch college-analyses --path 正式运行 --sync --token-file ./githubtoken.txt
cd college-rolling-1
cat AGENTS.md
cd 正式运行
python3 run.py prepare --role 滚雪球1
python3 run.py verify
python3 run.py enter 滚雪球1
```

研究者1使用 `--repo ./college-research-1`，并把最后两处身份换成 `研究者1`。运行工具返回角色文件、材料和实际断点，真实模型会话由各 Chat 的宿主派发。

## 状态归属与交换

滚雪球N只写 `lanes/rolling-N/`，研究者N只写 `research/streams/researcher-N/` 和本位稿件目录。研究者可用任意正整数编号加入，不先预分给固定人数。每个 Chat 的 `prepare --role` 只初始化本人写入状态；它可以从共同材料池自由提题，也可在认领时取得一组原有材料入口开始调查。初始化不抢占整库。已在分库中的稿件、事件和认领保留。

用 `python3 run.py paths` 或 `enter` 返回的 `save_paths` 作为原 `work.py checkpoint` 的保存范围。本人推送后，其他 Chat 同步该分支，即可读取新知识。`research sync` 只将本地已取得的知识入队，跨 Chat 交换仍依靠 Git。先保存本人资产，再同步他人的提交，之后按本位入口接续。两个 Project 不写同一份活动数据库。

原 `research/state.sqlite` 保存历史及共享材料入口，研究者能接回其中确实由本人开展的旧工作。`research board` 为所有研究者提供公屏，`research say` 支持按主题发言和回复；原件可以复用，通过公屏协调实际研究问题与分工。各位发表成果合为只读查询视图，不同解释保留独立修订分支。公屏和成果经Git推送、同步后跨Chat可见。

## 程序与内部提示词在哪

以下路径均相对本目录。日常由 `run.py` 统一调用，内部模块随仓库一起取得。

| 程序 | 作用 |
| --- | --- |
| [run.py](run.py) | 初始化、核验、角色入口、状态、备份，以及两边工具的统一入口。 |
| [lanes.py](lanes.py) | 分配滚雪球队列、建立各队工作区、定位未完成阶段。 |
| [research/engine.py](research/engine.py) | 研究台认领、公屏、选题、实验、稿件、复核与发表。 |
| [research/catalog.py](research/catalog.py) | 跨队原件、语义、Claim、Report 的共同查询及追溯。 |
| [research/profiles.py](research/profiles.py) | 开放研究者身份、本人状态与保存范围、历史工作接续。 |
| [knowledge.py](rolling/research/A_rolling/knowledge.py) | 滚雪球原件与知识检索、轮次准备、引用和事务提交。 |
| [packet.py](rolling/research/A_rolling/packet.py) | 组装 Research、Review 的首读和续派材料。 |
| [refresh_context.py](rolling/research/A_rolling/refresh_context.py) | 启动及周期知识刷新。 |

| 内部提示词 | 所在文件 |
| --- | --- |
| 滚雪球 Main | [main_orchestrator.md](rolling/research/A_rolling/prompts/main_orchestrator.md) |
| 滚雪球 Research、Review | [researcher.md](rolling/research/A_rolling/prompts/researcher.md)、[reviewer.md](rolling/research/A_rolling/prompts/reviewer.md) |
| 滚雪球共同方法与专题综合 | [common.md](rolling/research/A_rolling/prompts/common.md)、[synthesis.md](rolling/research/A_rolling/prompts/synthesis.md) |
| 跨篇研究者、复核者、协调者 | [researcher.md](research/prompts/researcher.md)、[reviewer.md](research/prompts/reviewer.md)、[coordinator.md](research/prompts/coordinator.md) |

06、07 和研究指南等认知正文也在工程内，由各阶段材料按现有流程送给对应 Agent。

## 两边怎样工作

滚雪球从本队RUN_A.md与现成Research packet开始，逐篇完整理解正文与评论，独立Research、Review后提交和读回。06、07、研究指南与专题综合方法保留原文，角色提示词定点适配共同知识。各队仍能查全库原件，跨队语义和报告从统一查询入口读取。

研究者从[研究入口](research/README.md)认领材料入口或正式专题，首读后根据实际研究问题选择材料，未使用的材料可退回。先理解原件与已有认识，提出机制并查支持、反例与竞争解释；合适的问题运行可复算实验，将数据结果和语言反馈带回研究。独立复核完成后发表Claim与Report，后续新语义继续进入研究队列。

```sh
python3 run.py status
python3 run.py catalog search semantic 意愿
python3 run.py research board
python3 run.py catalog index
```

## 同步和备份

精简包不重复存放11个可再生分队库；当前基线是 K289。分队首次复制需要一定磁盘空间。已初始化的工作区按 `status` 和身份入口接续；更新正式方法时执行 `python3 run.py sync-methods`，只更新方法及运行代码，不覆盖各队的状态和稿件。

已有正在运行的工作区先保存并备份，迁移时保留活动数据库、认领和稿件，不用精简包内的初始 `research/state.sqlite` 覆盖它。同一队的轮目录同时只交一位Main写入。各Chat同步Git后，从 `common-index` 检索已取得的新发表成果；预先生成的 `context.md` 是组包时的快照。当前验收见[开放研究者验证](verification/开放研究者验证.md)，早一版见[分开运行验证](verification/独立Project验证.md)及[追加终验](verification/Astra终验补充.md)。

本Chat各席先保存当前阶段并暂停写入，再执行本检出的完整备份。单独备份本人研究分库可用 `research backup`，完整恢复应使用本检出的完整快照。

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
