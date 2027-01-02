# 独立 Chat 的生产入口

**收到盲评交接摘要的首次试玩者**请直接用[独立试玩入口](runtime/FIRST-PLAY.md)，跳过下面常规的任务发现流程。普通 `start` 会列出题名，`context` 和普通 `claim` 还会显示作者要求和上游报告。独立性来自真正的新执行者，窄输出不能消除既有知识。

你接手的是一个人和菠萝犬一起探索中国古墓的 Minecraft Java 世界。丰富的历史、地域和虚构世界要让玩家想再往前走、愿意带着发现回到地表。时代大致在上世纪末。具体年份、设计分类、墓葬题材和谜题都还可以研究。已冻结的是菠萝的外观。别从历史原型恢复旧队列。

**现在就做有价值的工作。** 按本次用户目标自主选题、读创、组合、深化、制作、试玩和返工。没有常驻调度服务。每个 Chat 本身负责思考、选取工具和继续行动。只有已推送到共享分支的知识、成果、断点和派工能被另一台机器取回。

## 进入同一个项目

独立 Chat 各用一个检出。将 `WORK_PY`、`TOKEN_FILE` 指向**本次可用的仓库外文件**，`CHECKOUT` 指向本 Chat 的工作目录。只在项目已授权的范围操作。

```bash
CA=/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem
if test -f "$CA"; then export GIT_SSL_CAINFO="$CA"; fi
export AGENT_WORK_PY="$(realpath "$WORK_PY")"
python "$AGENT_WORK_PY" --repo "$CHECKOUT" open --token-file "$TOKEN_FILE" \
  --remote https://github.com/SOMEBODYJUN/co-work-anl.git --branch work/ai-workstation \
  --path minecraft --path experiments/cloud-game-route/deliverables/pineapple-cloud-probe.mrpack
cd "$CHECKOUT"
cat AGENTS.md
git status -sb
cat README.md minecraft/HANDOFF.md minecraft/README.md
agent_run() { python agent_work.py "$@"; }
agent_run start
```

默认命令先核对远端，写入操作还会提交、推送、读回。只有 `mode=pushed` 才确认该次跨 Chat 写入。遇到分叉、离线、待保存改动或目标变化，先按[异常处理](OPERATING.md)核对，不能把本地显示当成远端认领。

**同一 Chat 内多人共用一个工作区且由根代理统一提交时**，改用 `agent_run() { python agent_work.py --local --worker "$WORKER" "$@"; }`。每位执行者设不同且稳定的本机 `WORKER`。运行 `agent_run start`。此模式不拉取、不推送，文件锁只约束同一检出，不能让多个独立 Chat 在各自本地抢同一单。共同工作区需要明确唯一整合者，统一复核并提交 `public_files`。切勿提交 `.state`。

## 获得上下文并行动

1. 对照本次任务、[项目范围](PROGRAM.md)、[要求来历](REQUIREMENT-MAP.md)、[验收](ACCEPTANCE.md)、[工作方法](methods/README.md)与 `start` 的 `focus` 和版本。先处理当前纠正。遇到明确改向先更新目标，再重审在途工作。确认是否在正式独立验收中。验收时选题与组织由新执行者决定，不能接受研发者私下给出的答案。
2. 先看 `agent_run start --status ready` 和 `agent_run context 工作号`。读实际前置产物、失败记录和未解问题，核对冻结项与工程状态。`agent_run search '意图或对象' --repo` 能找现行成果和旧设计的出处。相近概念要换词并看正文。关联不全就查上游、下游或 `agent_run impact 工作号`。换目标后可用 `search --history` 和 [adopt](OPERATING.md#换目标后复用旧知识) 逐条检验旧知识是否仍适用。
3. 有合适工作就 `agent_run claim 工作号`。没有就直接从材料、旧设计、试玩中的矛盾或体验目标提出新问题，用 `add` 建单并认领。**不要等待用户派单。** 同题多种研究可以并行，说明各自可观察的区别。允许按授权派生子代理，让他们拿到共同目标、上下文目录、可见材料、前置结果及自己的工作号，按实际能力分批执行。不要假定有人在后台工作。
4. 阅读和制作都在领取后开始。`claim` 返回 `draft` 和应读的 `method`。在这个私有目录里写自己的正文和拟交付文件。读书用 `read → observe`，可跨章 `extend`。工程用 `stage` 生成单独工作树，交回指定源码和资源，独立核验后由整合者 `integrate`。不要让迟到的旧稿覆盖主检出。完整命令见[运行手册](OPERATING.md)。
5. 过程中 `checkpoint` 保存发现、取舍、实际失败和未完稿。暂离用 `release` 交棒，受阻用 `fail` 交代原因和解阻条件。提交时说明发现、做过的验证及仍缺什么。再处理实际暴露的问题，或从已形成的设计创造下一项工作。队列空了也要独立检查整体体验。
6. 设备、会话和资源边界要如实交接。新 Chat 仅靠仓库可以继续查知识、改设计和做工程，不能读取前一个 Chat 的附件。缺一本书只阻塞需要它的工作。原件首次到达即可用 `register-set` 批量登记，其他获授权的会话重新绑定同一份字节即可续读。公开只提交原创材料、版本、定位和观察。

## 正式验收从这里开始

新执行者独立组织完整墓葬内容簇，先核实授权资料和工程，再动手。用工作号关联自主研究、设计合流、实际制作、整合、客户端试玩、发现问题、修改、再次试玩与独立评价。目标是玩家能从世界进入、在相互影响的空间、物件、实体、机制、犬、视听反馈中作选择并体验后果。具体故事、数量和解法由生产者决定。

记录真实执行者的起点、工具调用结果、输入产物、未满足条件与下一步。工程和试玩须有实际可取回的成果，评审要复现关键行为。`recorded` 只表示该次工作已入库。整体结论需要[验收页](ACCEPTANCE.md)的游戏品质与生产流程两方面的证据，并让新执行者用不同题材验证可复用性。发现关键机制缺失时保留失败并回流研发，修复后重验，不能让研发者代做。
