> Co-Worker 分支约定：当前仓库为 `SOMEBODYJUN/co-work-anl`，本研究线为 `research/ppa`。下文 `origin/main` 是原 PPA 仓库的发布目标；在本仓库中执行发布时使用 `origin/research/ppa`。搬运和仓库维护任务按用户当前目标执行，不自动启动数学验收。来源、保全增量和按需拉取见 [PPA 分支说明](PPA-WORKSPACE.md)。

## 作者当前最高优先级（2026-12-27）

**Paper #3：多维／k-单纯形 Metric Distance Profiles 是仓库当前唯一首要研究主线。** 启动先读 [当前任务与精确目标](research/runs/RUN-20261227-multidimensional-mdph/SPEC.md)。研究H_{y,V}(τ)=d_S(y+Vτ)²−||Vτ||²与窗口内矩阵强凹性，建立k=2,3单纯形主不等式；二维统一EG+、OGDA+、惯性PPA、Halpern锚定PPA，并以真实弯曲解集验证严格参数增益；三维试探PDHG/ADMM/三算子分裂。必须同时有高压缩比统一与真新界，不能只做表示改写或切向解耦。三个全新gpt-6.3-astra/max席位并行探索与交叉反驳，主代理协调。报告直接给定理、证明与算例。

**作者后续写作授权。** 当前已进入先写文章并保存的阶段；[Paper #3唯一当前中文初稿](research/manuscripts/multidimensional_mdph/main_zh.md)与[两篇编号状态](research/manuscripts/PAPER_INDEX.md)为写作入口。保存稿件不自动提高数学Claim状态，不宣告大一统或投稿完成。后续修改沿同一稿继续，不新增重复章稿；初稿内不填未知作者元数据。此授权允许第三篇成稿保存，旧Weak Minty整篇仍按当前指定范围衔接。

**作者继续研究后的断点。** 四维和任意有限记忆已接续完成[C548–C550](research/topics/multidimensional_mdph/README.md)：非负/有符号多滞后、原生PDHG、两变量ADMM四组坐标松弛、同三重边际路径分离与有理有限证书器。当前稿已扩展，读[Gemini复核入口](research/manuscripts/multidimensional_mdph/GEMINI_HANDOFF.md)及RESEARCH_STATE后继续，不能回到“只已成稿、四维未做”的旧断点。下一工作以具体复核发现、近例全文比较或自然模型在线证书为准，不因任意k定义成立就宣称所有算法统一完毕。

此前 [基础三目标](research/ppa-studio/FOUNDATIONAL_GOALS.md)及 [Weak Minty C543-v2/C542](research/topics/weak_minty_complexity/README.md)、[内禀几何](research/topics/intrinsic_monotonization/README.md)、DD与成像成果保留。它们当前作为可引用资产，不继续旧研究任务，也不启动LaTeX成稿。欧氏双步长共轭A1/A2/A5、TP4及四维共振分支继续停止。新目标的全局价值与新颖性由实际结果和一手比较决定，不把作者愿景当作已证事实。

## 探索性 BOSS 研究工作室

本分支同时支持 DD/PPA 的探索性数学研究。BOSS 与三个子代理的角色、RUN 公屏、`HYP-*` 条件假设和正式入库边界见 [PPA 探索性数学研究工作室](research/ppa-studio/README.md)，启动提示词见 [prompts/research-runtime.md](prompts/research-runtime.md)。当前分支没有通用 `work.py` 运行器，先按 RUN 目录手动运行。探索 RUN 不自动启动或勾选 DD2 验收清单；通过研究协议核验后，才回流 `CLAIMS.md`、`RESEARCH_STATE.md`、`FAILED_ROUTES.md` 和 `research/graph.json`。

# Repository research and writing

The earlier DD1–DD2 acceptance task was to finish every item in the [acceptance checklist](research/audit/DD2_ACCEPTANCE_CHECKLIST.md) under the author's [original protocol](research/topics/dd2/DD2_FINAL_ACCEPTANCE_PROTOCOL.md). When the author resumes that acceptance task, read the [DD2 explanation and self-check](research/audit/DD2_PRO_START_HERE.md). Then work on the first unchecked item. Record its answer, evidence and independent verification in the checklist, then check, commit and push that item before taking the next one. Open and partial work remains unchecked. Use the [audit entry](research/audit/DD2_FINAL_ACCEPTANCE.md) for prior evidence. Deliver the completed checklist from origin/main only after the final checker passes.

Read RESEARCH_PROTOCOL.md and relevant canonical definitions before mathematical changes. Keep exact claim versions, true residuals, graph-block versus complete-fiber scope, coverage and localization explicit. History is provenance, not a proof. Update canonical records when a substantive new checked claim is registered.

For author-directed mathematical paper outlines, use `$paper-skeleton-and-logical-architecture` at `.agents/skills/paper-skeleton-and-logical-architecture`, downloaded from VeryMath/AI4Math-Writing. Present the actual definitions, lemmas, assumptions, theorems and corollaries in the author's order. Apply new instructions cumulatively: preserve previously requested definitions and results unless the author explicitly removes them. Validate the final outline against each author instruction, not only against correct formulas. Maintain one current outline and one runnable verifier with its current output; do not create duplicate chapter drafts, review ledgers or revision reports for routine outline edits. Delete superseded process files rather than archiving additional copies.

Use `$academic-writing-skills` at `.agents/skills/academic-writing-skills` for Chinese/English mathematical exposition, LaTeX, proofs or referee review when its corresponding mode is needed. No mandatory multi-skill pipeline. Keep editorial/process reports under `发表成果整理` and reader-facing exposition in the manuscript. The active source for the author-directed DD paper is `发表成果整理/DD`, following `research/manuscripts/dd2/DD2_outline_and_pro_handoff.md`. The earlier `发表成果整理/RLEB` paper remains independent; `原始投稿包` is immutable input.

For prose editing, use `$humanizer` at `.agents/skills/humanizer` (MIT, https://github.com/blader/humanizer) alongside mathematical writing when requested. Apply its style checks only to prose; preserve scientific scope, notation and necessary qualifications. Do not promise an AI-detector score. For full-manuscript work requested with subagents, require independent mathematical and language reading of the exact final source before committing. Reuse current records instead of adding review-report copies.

For author-requested mathematical result-value scores, use `.agents/skills/math-result-evaluation`. Keep originality, intrinsic mathematical value and mathematical support separate, with weights 40/40/20 and no prose-quality contribution. Ground judgments in the submitted source and primary literature. Preserve independent review disagreements. These are project-specific ratings with unestablished expert calibration, not journal decisions or rankings of researchers.
