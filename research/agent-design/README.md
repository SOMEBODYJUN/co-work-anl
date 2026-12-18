# 身份、任务与 RUN 接续

2026-12-18：新建RUN的共同输入包含 [现实推断操作](../knowledge_transfer/06_现实推断操作.md) 的完整正文与SHA，`research_runtime.packet` 为独立和完整两种profile均加入 `shared_reasoning_context`；实际派工时传入完整包。该背景不包括当前材料的其他读者答案，旧RUN保存的包不被静默替换。另一个控制面 `tools/college_research.py run plan` 保存同一正文，`run packet RUN seat` 输出席位输入包，回收 `run record-seat` 时用 `--context-sha` 标明收到的版本。两条入口都不自动启动模型，正文签收不等于获得推断能力。

身份和 checkpoint 复用同仓库数学研究分支的现成实现，准确来源与本项目适配见 `verification/WORKSPACE_ADAPTATION.json`。没有导入数学正文、旧 RUN 或其他 Boss 的材料。

## 从分配任务到保存

1. 每个 Boss 用 START-HERE 的命令在独立目录 start。读本人的 `archives/college-analysis/workspaces/BossN/TASK.md` 与 journal。用户可以直接说“Boss1 做A”“Boss2研究某个量化问题”；接手者将原目标、允许范围和要交的成果写到本人 TASK，再自行选方法。
2. 短任务直接在本人目录推进、保存。需要长期多通道时，在 `research/workspaces/<真实RUN>/spec.json` 写具体问题、精确文件SHA和必要背景；可参考 `spec-template.json`，模板不得直接运行。`collaboration_scope` 为 `archives/college-analysis`。
3. 真实 RUN 用以下命令初始化。它建立保存结构，返回 `agents_launched=0`，不自动派人：

```sh
python3 work.py research studio init <真实RUN> \
  --spec research/workspaces/<真实RUN>/spec.json \
  --expect-branch college-analyses \
  --expect-remote https://github.com/SOMEBODYJUN/co-work-anl.git
python3 work.py research studio status <真实RUN> --session-tag <当前会话标签>
```

目录槽 `main`、`independent`、`informed-a`、`informed-b` 可按问题使用；不是固定人数、固定顺序或既定对照。需要任意数量的按需记录时也有 `research init --mode open`，但不得把未分配任务的模板变为研究。可用 `research studio --help`、`research studio line --help` 查看真实参数。

4. 每路写自己的 journal。真实调用后用 `studio line` 保存 agent ID、模型/推理、会话标签、输入读取记录及下一步。独立通道只能读约定输入；共享目录本身不提供平台级访问隔离。
5. 用 `research peers <RUN>`、`research board <RUN> --show` 查同题入口，必要时显式初始化同题共享记录。保存到 Git 后另一 Boss 先 sync 再读。本人修改本人 RUN，避免两个人同时写同一份控制状态。

## 保存与恢复

```sh
python3 work.py checkpoint archives/college-analysis/workspaces/Boss1 \
  research/runs/<真实RUN> research/workspaces/<真实RUN> \
  -m 'Boss1：具体成果、限制与下一步'
python3 work.py sync
python3 work.py visit Boss2 --path journal.md
```

准确路径随任务填写，不直接执行含尖括号的例子。checkpoint 正常推送、核对远端可达性，并保留冲突时的本地提交；续接已有 Boss 使用 --resume，续接已有 RUN 使用 status/resume，不新建身份假装接续。

冻结原数据、数据库、历史研究和提示词保持原样。当前 `research/registry.json` 为空，不表示数据包缺失；它只留给以后确有需要的研究成果登记，不预先把全部语义和统计资产改造成数学命题图。`research/experiments.json` 同样为空，表示未启动正式实验。

现成高级命令可保存冻结成果、版本复核与明确登记；是否使用依真实任务决定。状态或结构通过只能说明记录/字节相容，不能自动证明语义、统计或因果正确。核心工作仍由研究者阅读、推断、检索、计算和解释。
