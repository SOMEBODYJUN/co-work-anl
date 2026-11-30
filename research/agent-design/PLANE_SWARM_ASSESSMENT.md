# Plane 式协作能否变成数学解题蜂群（方案，未实现）

> 后续十 Boss 设计按用户的研究方式修订为[充分独立探索、重要成果自然流通](TEN_BOSS_SWARM_PROTOCOL.md)。下文义务卡和跨组调度属于早期备选分析，不作为十 Boss 的默认运行方式。

调研日期：2026-11-30。范围：Plane 官方产品和 API 文档、当前仓库 `rebuild/research-v2` 的工作室与研究流程。这里的“蜂群”指多个研究者围绕同一原题，按独立义务探索、交换可核证结果、定向复核和动态改派；不表示已经能自动证明开放问题。

## 判断

可以借用 Plane 的**协作控制面**，但不应把 Plane 的工单或评论当成本仓的数学真值。Plane 的工作项可分配给 agent、@mention、由事件触发；Agent Run 保存触发源、状态、活动和答复，并提供停止和继续对话。Plane 的协作模式文章提到平行研究、主管分工、同题互评与动态改派；这些是模式说明，不是已提供的数学证明引擎。它自己的产品说明目前也把 agent 工作描述为边界清楚的工作，并称持续承担整块工作的能力仍在建设中。

本仓已有更难的数学半部：固定原题与两类 packet、Main 和三线、journal/不可变 notes/events、超边 ALL/OR、条件债、frontier、成果冻结、非作者复核、按版本回流。`studio init` 返回 `agents_launched: 0`，`studio status` 明示无法验证平台存活；真正派工依赖 Work。`frontier` 是假定文本条件成立的结构线索，不启动代理，也不证明前提。当前差距是跨线可见的**义务认领与运行回执**，以及根据可信结果进行有界改派的闭环；不需要复制一套 registry、图或常驻调度器。

| Plane 的机制 | 仓库对应物 | 值得补的薄层 |
| --- | --- | --- |
| 工作项、子项、关系/依赖 | 原题 RUN、超边、剩余义务、成果 | 从准确数学义务生成可认领的行动卡；卡只指向源对象 |
| 分配、@mention、事件触发 | Main 实际派 Work 子代理；`studio line` 留真实 ID | 任务认领、交接和超时提示；只记录实际已发生的派工 |
| Agent Run 状态与活动 | notes/events、journal、`studio status` | 按原 RUN 聚合当前执行状态、阻碍、下一步和回执 |
| 多 agent 同题提案和互评 | independent、idea、execution、非作者 freeze review | 限制共享时机，给互相挑战留独立输入与证据 |
| 评论中的结果 | 已保存结果、artifact、freeze、review、promote | 短回执引准确文件/SHA/边与剩余，不从评论提升真值 |

Plane 的一般工作项依赖通常是任务先后关系；本仓 `{A,B} => C` 的 ALL 超边要求两个前提和共同合成桥，不能拆成两条“完成即解锁”的普通依赖。不同证明路线之间才是 OR。一个开放条件、局部结果或有限扫描也不能因任务状态为 Done 就支付原题。

## 最小原型：RUN 内的义务卡

先在**用户指定原题的现有或新 RUN**内试行，不启动旧题。每张卡由 Main 挑选一条确有价值的义务产生；允许从 `frontier` 提示生成候选，但必须把假设和缺口写清。卡不修改正式数学对象，记录：

- `run_id` 与 `spec_pin`；目标对象、选定 edge ID/方向及当前 pins，或明确的独立障碍线问题。
- 精确待办：命题范围、全部共同前提、条件和未付义务 ID、首个可证伪检查；只给当前线可读的输入引用。
- `line`、实际 agent/session ID、实际 Work 派工状态、时间和最后一次短回执；未派出的卡不得显示为运行中。
- 回执里的结果等级（候选、失败、条件、有限、待复核等）、`note_ref`/SHA、证据、所排除的精确范围、下一步。

建议状态为 `proposed → ready → assigned → working → needs-review → resolved`；`blocked`、`superseded` 和 `failed-attempt` 要保存原因，不能暗示数学对象被证成或证伪。卡可以作为 `research/runs/<RUN>/` 现有事件的轻量索引或可重建投影；数学内容仍在 journal、正文、registry 与 edges。多 Boss/多 clone 同题并行时，先按现有 peers 和准确 spec/pins 比对；领取同一义务需要原子认领或单一 Main 串行分配，避免重复执行与覆盖。不要用仅写在本地的索引假装全员已见。

一个循环：Main 选不超过实际可用槽位的独立义务；independent 先拿 obstacle packet，不看其他线的候选；idea 提两条可检验路线；执行者逐项实读所选 ALL 前提并保存证明或失败；Main 仅传播短回执和精确引用。出现承重结论时才冻结准确字节、派非作者挑战并依据真实复核入库。新边/反例改变方向时撤回过时卡并重派。遇到条件债、输入污染或审查争议，进入 `blocked/needs-review`，保留开放范围和责任人。

## 实施顺序与验收

1. **只读视图**：从一个 RUN 的现有 `studio status`、notes/events 和 `frontier` 输出待办、所属线、精确 pins 与未付义务；不创建第二个真值源。验证 stale pin、已有反馈和未派工都显示准确。
2. **有界派工记录**：只对 Main 明确选中的义务记录认领、真实 agent ID、输入引用、回执和结果等级；接续用原 RUN 与精确断点，冲突和重试留下事件。Work 真实派工与 checkpoint 仍由现有流程执行。
3. **一次真实试验**：在用户明确指定的原题上对照当前四线流程，看有效候选数、被独立复核采纳的局部结论、重复劳动、反馈闭合时间、每项有效结果的时间/调用成本、错把局部/条件结果当全局证明的次数。没有实测结果前不声称蜂群提高解题率。

若确需 Plane 界面，后续只让它镜像行动卡和运行状态，仓库仍保唯一数学登记；对接前验证 API 权限、触发语义、计费和断网重放。独立数学输入隔离不能靠共享界面上的“独立”标签证明，必须继续控制 packet 与实读范围。

## 依据与风险

- [Plane Agents 产品页](https://plane.so/agents)：分配、@mention、事件/计划触发、上下文及运行可见性。
- [Plane 开发者文档：Agents](https://developers.plane.so/dev-tools/agents/overview)、[Agent Runs v2](https://developers.plane.so/api-reference/v2/agent-runs/overview)：真实触发、状态、活动及 API 可见性边界。
- [Plane：agent orchestration](https://plane.so/blog/what-is-ai-agent-orchestration)、[Agents are now live](https://plane.so/blog/agents-are-now-live-in-plane)：并行、互评和动态路由是协作模式；持续职责尚未作为现成功能交付。
- [Danus 论文](https://arxiv.org/abs/2607.06447)用并行证明探索、事实图和独立验证者处理研究级数学；这是设计参照，不是对本仓收益的测量。
- [QED 论文](https://arxiv.org/abs/2604.24021)列出上下文污染、引文幻觉、关键步骤跳跃与验证不聚焦等失败模式。 [DeepMind Institute 的多代理数学实验](https://institute.deepmind.com/essays/cheaters-and-whistleblowers-in-the-agent-swarm/)展示共享板上的错误验收可以传播；复核必须看精确数学和验证路径，不能只看任务状态。

## 进一步对照：哪个数学蜂群最适合接本仓

截至 2026-11-30，公开系统没有同题、同模型、同预算、同一复核标准的总排名。这里的“最好”按**能否接上本仓原题、超边和复核合同**判断；作者报告的解题数不能跨论文直接排序。

| 系统 | 值得借的机制 | 与本仓结合时的限制 |
| --- | --- | --- |
| [Danus](https://arxiv.org/abs/2607.06447) | Main 派并行的局部证明者，冷启动验证者控制事实图准入；精确依赖可长线积累。对本仓的整体架构最贴近 | 原文事实图为事实 DAG，不直接表达本仓的完整 ALL/OR、自由文本条件与贡献剩余；LLM 验证不是形式证明，论文也记载错误引用传播后撤回 |
| [LEAP / Teamwork-LEAP](https://github.com/google-deepmind/superhuman/tree/main/leap) | 目标是 OR、每种拆法是 AND；编译器检查通过才进入正式证明图。与本仓超边语义最贴近 | 主要工作在 Lean 中，竞赛和已形式化子题的成绩不能直接外推为自然语言开放题解题率；要另核 Lean 语句与用户原题等价 |
| [Cogentic](https://arxiv.org/abs/2609.40324) | 独立路线、多角度对抗复核、失败尝试账与已核局部引理账，按复核反馈改派 | 验证者仍是模型，论文的专家结果来自特定研究题；不宜为每项普通计算复制多轮复核 |
| [QED](https://arxiv.org/abs/2604.24021) | 分开结构审查和逐步审查，锁定最难原创步骤，核对引文和原题字节 | 工具链和角色更重；适合承重证明阶段，不宜替换整个工作室 |
| [Bolzano（2026-10 论文）](https://arxiv.org/abs/2610.09769) | 并行证明者、逐轮 verifier 和简短可读研究状态，适合大量题目的初筛 | 论文明确称 LLM verifier 非形式检查；约 3,800 题中的约 200 个“解决”大部分是估算，只有 STOC 子集的四项做了更细核验，不能当作统一胜率 |

**选择**：用 Danus 的“主控—局部证明者—独立验证—共享状态”作协作形状，保留本仓唯一 registry 与现有超边；借 LEAP 的 AND/OR 拆解和条件满足的形式化叶节点；在承重成果上借 Cogentic/QED 的定向挑战。Plane 若有用途，仅作为任务呈现和交接界面。不要移入第二个事实图来与 registry 争夺真值。

## 超边怎样驱动蜂群，而非只把蜂群贴在图旁边

令待证目标 `T` 是一个 OR 选择点。每条支持路线 `r` 是独立的 AND 选择：`{A,B} + 适用条件 + 共同合成桥 => T`；先证明 A、B 仍未支付条件和桥。替代路线 `s` 可以独立成功；某一路失败不能判定 T 假。`contribution.result` 仅增加可复用局部结果，`contribution.remaining` 继续是明确目标义务。无来源起点的等价环不能自我支付。

1. **选任务**：`research frontier` 的 `routes`、`actionable_frontier` 提示未付 ALL 前提、条件审查、局部剩余、反例审查和悬空循环。Main 将其中少量确有数学价值的义务分给当前 Work 线；结构闭包仍只是假设条件成立的导航，不能按其“ready”直接发布结论。保 `run_id/spec_pin/edge_id/direction/object_pins`，让反馈总能回到准确版本。
2. **分离候选与已审知识**：worker 的猜想、失败和证明先进入本人 journal 与 RUN notes/events。短回执带明确范围、完整证据引用、未付条件和下一步。Main 汇总状态与路线，不从自己的摘要生成新定理。independent 始终从 obstacle packet 开始；其他线的发现只在输入合同允许时传播。
3. **验证一整条数学支持**：承重结论逐项实读所有前提、模型、域、量词、同一见证与合成桥；实际使用超边写 `studio adopt` 并继承全部未付债。成果以准确字节走 `artifact → freeze → 非作者 review → promote → register/check/build/checkpoint`。模型审查的 `approve` 是内部证据等级，不能冒称 Lean 核验或外部数学认证；Lean 叶节点还须核形式语句忠实表达原题。
4. **按版本改派与修复**：新成果或错误订正后重新读取受影响的 `frontier/context`。过期 pin 对应卡标记待复核；有错误的支持链定向撤回或重审，保留未受影响的 OR 替代。先记录真实 Work 会话和 checkpoint 推送回执，再对其他 Boss 宣称可见。给同时执行设实际槽位与成本上限，不追求无限扩员。

验收以相同题目、同模型预算对照现有四线流程：核过的有效局部结论、完整证明与反例、误报、复核工时、重复劳动、成本和失败后的恢复能力。最近的 [METR 蜂群实验](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)发现可拆分且可快速验证的任务更可能受益，难验证任务可能被错误假设和协调开销拖累；这给原型提供了可证伪的评估标准，不是对本仓收益的直接预测。

下一步工程工作仍是第 1 项的只读原型；本次调研没有创建数学 RUN、代理、Plane 账号或软件接口。
