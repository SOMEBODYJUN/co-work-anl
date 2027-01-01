# 升学研究正式运行

这是 A 唯一的正式运行目录。旧研究分支的已提交成果已接续至 K289，剩余篇章按来源分队并行运行。研究蜂群同时读取各队产物，发展和修订Claim、Report与可检验机制。共同知识目录将各队与研究台已发表认识双向接续。[接管记录](verification/cutover/K289.md)列出实际来源、校验和当前状态。

## 上传文件与首次启动

新 Project 只需上传原有的 `work.py` 和 Token 文件。这两个文件放在将要检出的仓库目录外。使用你已上传的 `work.py` 即可，它负责打开和同步 Git 仓库；本工程的 `run.py` 随整个 `正式运行/` 目录取得，无需单独下载或上传。`run.py` 依赖同目录代码、提示词和数据库，不能只取这个单文件运行。

| 文件 | 来源与用途 |
| --- | --- |
| 上传的 `work.py` | 原有 Git 启动工具；打开仓库、同步和提交。该上传版本默认分支为 `rebuild/research-v2`，本工程明确传 `--branch college-analyses`。 |
| 上传的 Token 文件 | 供 `work.py --token-file` 读取的 Git 凭据，保存在仓库外。 |
| `正式运行/run.py` | 仓库内现成的研究运行入口，负责初始化、状态查询、角色接续及工具调用。 |
| `正式运行/` 其他文件 | 与 `run.py` 一起取得的完整代码、角色提示词、原始材料、历史及状态。 |

下面假设两个上传文件在当前目录，分别名为 `work.py` 和 `githubtoken.txt`；执行会话按上传文件的实际路径替换。首次打开后先读仓库根 `AGENTS.md`，再进入本目录：

```sh
python3 work.py --repo ./college-analysis open --branch college-analyses --path 正式运行 --token-file ./githubtoken.txt
cd college-analysis
cat AGENTS.md
cd 正式运行
python3 run.py prepare
python3 run.py verify
python3 run.py status
```

初始化由同一工作区的主会话执行，各子 Agent 随后从该目录进入自己的身份。身份应共享同一份可写工作区；另开独立检出只共享已推送文件，不会自动共享 SQLite 认领和未提交稿。Python 命令准备和接续工作，实际模型会话由 Work 宿主派发。

## 可直接复制的启动语句

首次启动的主会话使用下面这一段。“总协调者”是主会话的组织身份；程序提供滚雪球、研究者和研究协调者三类入口。

```text
你是 A 的总协调者，负责组织滚雪球队与跨篇研究蜂群。找到本对话上传的原 work.py 和 Token 文件，用它们的实际路径执行 work.py open，明确指定 --repo ./college-analysis --branch college-analyses --path 正式运行 --token-file 实际Token路径。打开后先读仓库根 AGENTS.md，再读正式运行/README.md。在正式运行目录执行 run.py prepare、verify、status；核验通过后，根据实际可用独立会话能力，从现有断点组织两边研究。按下面的身份入口派工，各 Agent 共用此工作区。研究方法、完整认知和每阶段材料从入口返回的文件取得。按授权保存并推送阶段进展。
```

同一工作区内派发身份时，分别使用以下语句，编号按实际队伍替换。滚雪球为 1 至 11，研究者为 1 至 4；每队来源范围见其 `TASK.json`。

| 身份 | 给对应会话的启动语句 |
| --- | --- |
| 滚雪球1 | 你是滚雪球1。在已有的正式运行目录执行 `python3 run.py enter 滚雪球1`，阅读返回的 `main_read_now` 和当前阶段 `read_now`，按本队 Main 方法组织独立 Research、Review，从实际断点接续。 |
| 研究者1 | 你是研究者1。在已有的正式运行目录执行 `python3 run.py enter 研究者1`，阅读返回的 `read_now`；按研究入口接回本位已有任务或认领新题，按阶段取得材料，研究全量语义与推断，发展 Claim 与 Report。 |
| 研究协调者 | 你是研究协调者。在已有的正式运行目录执行 `python3 run.py enter 研究协调者`，阅读返回的 `read_now`，从公屏和实际状态组织研究、独立复核与发表，并接续各队已形成的认识。 |

Research 和 Review 由对应 Main 或协调席按阶段另派，首次材料和续派材料由程序组包；无需用户手工复制整个内部提示词。

## 程序与内部提示词在哪

以下路径均相对本目录。日常由 `run.py` 统一调用，内部模块随仓库一起取得。

| 程序 | 作用 |
| --- | --- |
| [run.py](run.py) | 初始化、核验、角色入口、状态、备份，以及两边工具的统一入口。 |
| [lanes.py](lanes.py) | 分配滚雪球队列、建立各队工作区、定位未完成阶段。 |
| [research/engine.py](research/engine.py) | 研究台认领、公屏、选题、实验、稿件、复核与发表。 |
| [research/catalog.py](research/catalog.py) | 跨队原件、语义、Claim、Report 的共同查询及追溯。 |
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
