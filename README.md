# 数学研究仓库

## 打开仓库

新 Project 使用同一份 [work.py](https://raw.githubusercontent.com/SOMEBODYJUN/co-work-anl/rebuild/research-v2/work.py) 和仓库外的 Token 文件。也可以直接复制 [Project 提示词](prompts/project.md)。

新目录必须明确指定 `--branch`。以下两条命令分别打开数学研究和 Codex Sandbox。

```sh
python work.py --repo ./co-work-anl open --branch rebuild/research-v2 --token-file /path/to/token.txt
python work.py --repo ./co-work-codex open --branch codex-sandbox --token-file /path/to/token.txt
```

`open` 先检出根规则、提示词和入口脚本，输出本地目录、分支、提交和规则文件。读过 `AGENTS.md` 后，可以用 `git ls-tree` 查找暂未检出的文件，用 `--path <仓库内文件或目录>` 按需取文件，可重复指定。已有检出省略 `--branch` 时沿用当前分支，加 `--sync` 从远端更新。需要完整检出当前分支时用 `--full`。

普通任务可以用 `python work.py checkpoint <实际改动的路径> -m '说明本次进展'` 保存和推送，不需要绑定 Boss。写提示词和交接稿时读 [提示词和交接稿](prompts/writing.md)。

笔记任务用同一个启动文件打开 `work/notes`，随后读返回目录的 `AGENTS.md` 和 `START-HERE.md`。

```sh
python work.py --repo ./co-work-notes open --branch work/notes --token-file /path/to/token.txt
```

## 续作和新分支

| 当前任务 | 入口 |
| --- | --- |
| 继续本地已有任务 | 用原目录执行 `open`，沿用该目录的分支和本地草稿。 |
| 在新目录继续远端任务 | 用 `open --branch <已有分支>` 打开该任务的分支。 |
| 从现有分支开新任务 | 用 `open --branch <新分支> --from <来源分支>`，并给 `--repo` 一个新目录。 |

以下命令从当前数学工作分支开一个独立任务。

```sh
python work.py --repo ./new-task open --branch work/new-task --from rebuild/research-v2 --token-file /path/to/token.txt
```

`--from` 只创建本地分支。以后在原目录用 `open` 继续即可。准备发布时，先按 [项目分支规则](AGENTS.md#项目分支)核对目录，再用 `checkpoint --create-branch <改动路径>` 做首次发布。此用法需要分支内有当前版本的 checkpoint 工具。发布后，`open --sync` 同步该任务的远端分支。

通用启动脚本从 `rebuild/research-v2` 下载。数学日常工作也从该分支开始，`main` 保留研究基线。PPA 续作使用 `research/ppa`，早期导入记录可从该分支历史中的 [1a00471a4](https://github.com/SOMEBODYJUN/co-work-anl/commit/1a00471a40d394f19b523e28f55c1f43b970aea6) 查看。

## 研究写入与接续

先读原 Boss 工作区的 README、日志和对应的 RUN。需要写研究工作室时，使用已有 Boss 和存档绑定。例如接续锥猜想时，在已打开的数学研究目录中先补齐所需存档，再运行研究启动命令。

```sh
python work.py open --path archives/morrison-kawamata-cone/README.md --path archives/morrison-kawamata-cone/workspaces/Boss2
python work.py start --actor Boss2 --save morrison-kawamata-cone --resume
```

在检出目录内可直接使用该目录里的 `work.py`。用户明确要求新开研究时，可以选择新存档和独立 RUN；新存档用 `start --create-archive`。Boss 编号沿用仓库里的身份，题目和日期保存在研究记录中。

start 返回 `archive_scope`。个人工作区在该存档的 `workspaces/BossN/`，RUN 草稿在 `research/workspaces/<RUN>/`。在[原题 spec 模板](research/agent-design/spec-template.json)把 `collaboration_scope` 填为实际 `archive_scope`，再创建工作室。原题已经位于 `archives/` 时，还须匹配原文所在的最深存档。本 RUN 经复核登记的正式正文放在该存档的 `state/`。

```sh
python work.py research studio init <RUN> --spec research/workspaces/<RUN>/spec.json --expect-branch rebuild/research-v2
```

接续旧研究时，继续原 RUN。新 Boss 可以沿同一原题研究，使用自己的 RUN。

例如 [Boss3 从空目录开同一个六人题](archives/customer-attraction/subarchives/six-providers/README.md)。

超边可以跨存档引用。工作者须核对定义、模型、参数和迁移证明，按当前 RUN 的存档回写新结论。

```sh
python work.py --repo <clone> research studio status <RUN> --session-tag <本次会话标签>
```

RUN ID 和原始题目可从仓库的 [research/runs/](research/runs/) 查到。首次下载中断时，重跑同一条 `start` 即可。

Main 用 Work 派工，查看超边和短回执，负责选路线和发布。idea 子代理提出可检验路线，执行子代理用 `research search/show/context/frontier` 按需读依赖、正文和证据。工作者从研究笔记和精确引用恢复，接近上下文上限时换 fresh 子代理。推导、失败、反馈和断点先保存，成熟数学再更新对象、证据和超边。

数学核心保留在 `archives/`、`tools/evidence/`、`research/registry.json` 和 `map/edges/`。迁移后仍有数学作用的阶段证据统一放在 `tools/evidence/canonical/`，并由绑定清单和 SHA-256 固定；它们是现行证据，不是历史下载包。

常用入口：

- `work.py`：同步、启动、工作区、研究、计算、GitHub 资源和 checkpoint。
- `prompts/research-runtime.md`：Main、独立障碍线、idea 和执行线的运行词。
- `research/registry.json`：唯一当前对象、材料和正式超边登记。
- `map/edges/`：可复用的完整联合前提、替代证明、条件和未付义务。

研究目标由用户指定。

## 论文评价

按需运行 `python work.py research evaluate --paper <稿件路径>`，再按任务包审查并生成报告。用法见 [数学论文评价](tools/PAPER_EVALUATION.md)。
