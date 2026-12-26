> Co-Worker 分支约定：当前仓库为 `SOMEBODYJUN/co-work-anl`，本研究线为 `research/ppa`。下文 `origin/main` 是原 PPA 仓库的发布目标；在本仓库中执行发布时使用 `origin/research/ppa`。搬运和仓库维护任务按用户当前目标执行，不自动启动数学验收。来源、保全增量和按需拉取见 [PPA 分支说明](PPA-WORKSPACE.md)。

## 作者当前最高优先级（2026-12-26）

PPA 研究启动先读 [三个基础研究目标](research/ppa-studio/FOUNDATIONAL_GOALS.md)。当前并列最高目标为非单调性的度量本质与障碍、Post-Minty 充要刻画与非单调对偶、Weak Minty 加速与复杂度相变。三个目标各自保持开放直到分别取得与原问题量词相符的完整结果，完成一项后继续其余目标。一般研究从这些目标的当前 RUN 和未闭义务恢复，研究方法由实际探索选择。

**作者最新强制转向。** 停止双步长欧氏预解共轭 A1/A2/A5、TP4 和四维共振分支，不再将其作为目标一的可行主线。当前直接研究非零曲率黎曼度量下的 Levi-Civita 单调化、任意度量下的内在障碍，以及对应黎曼 PPA。必须纳入旋转、非标量线性化、鞍点和极限环；先做具体二维/三维场。报告直接写定义、定理、反例与算法后果，减少过程材料。主代理协调三个 Astra Max 研究席。

此前 MDPH 论文升级、成像扩展、DD2 验收和下列旧默认任务转为前阶段记录。其成果可作为当前三目标的证据或依赖。当前优先级及原始任务文本以目标文件为准。目标入库时三个数学问题均为 `open`，文献空白判断保留待核验状态。

## 探索性 BOSS 研究工作室

本分支同时支持 DD/PPA 的探索性数学研究。BOSS 与三个子代理的角色、RUN 公屏、`HYP-*` 条件假设和正式入库边界见 [PPA 探索性数学研究工作室](research/ppa-studio/README.md)，启动提示词见 [prompts/research-runtime.md](prompts/research-runtime.md)。当前分支没有通用 `work.py` 运行器，先按 RUN 目录手动运行。探索 RUN 不自动启动或勾选 DD2 验收清单；通过研究协议核验后，才回流 `CLAIMS.md`、`RESEARCH_STATE.md`、`FAILED_ROUTES.md` 和 `research/graph.json`。

# Repository research and writing

The earlier DD1–DD2 acceptance task was to finish every item in the [acceptance checklist](research/audit/DD2_ACCEPTANCE_CHECKLIST.md) under the author's [original protocol](research/topics/dd2/DD2_FINAL_ACCEPTANCE_PROTOCOL.md). When the author resumes that acceptance task, read the [DD2 explanation and self-check](research/audit/DD2_PRO_START_HERE.md). Then work on the first unchecked item. Record its answer, evidence and independent verification in the checklist, then check, commit and push that item before taking the next one. Open and partial work remains unchecked. Use the [audit entry](research/audit/DD2_FINAL_ACCEPTANCE.md) for prior evidence. Deliver the completed checklist from origin/main only after the final checker passes.

Read RESEARCH_PROTOCOL.md and relevant canonical definitions before mathematical changes. Keep exact claim versions, true residuals, graph-block versus complete-fiber scope, coverage and localization explicit. History is provenance, not a proof. Update canonical records when a substantive new checked claim is registered.

For author-directed mathematical paper outlines, use `$paper-skeleton-and-logical-architecture` at `.agents/skills/paper-skeleton-and-logical-architecture`, downloaded from VeryMath/AI4Math-Writing. Present the actual definitions, lemmas, assumptions, theorems and corollaries in the author's order. Apply new instructions cumulatively: preserve previously requested definitions and results unless the author explicitly removes them. Validate the final outline against each author instruction, not only against correct formulas. Maintain one current outline and one runnable verifier with its current output; do not create duplicate chapter drafts, review ledgers or revision reports for routine outline edits. Delete superseded process files rather than archiving additional copies.

Use `$academic-writing-skills` at `.agents/skills/academic-writing-skills` for Chinese/English mathematical exposition, LaTeX, proofs or referee review when its corresponding mode is needed. No mandatory multi-skill pipeline. Keep editorial/process reports under `发表成果整理` and reader-facing exposition in the manuscript. The active source for the author-directed DD paper is `发表成果整理/DD`, following `research/manuscripts/dd2/DD2_outline_and_pro_handoff.md`. The earlier `发表成果整理/RLEB` paper remains independent; `原始投稿包` is immutable input.

For prose editing, use `$humanizer` at `.agents/skills/humanizer` (MIT, https://github.com/blader/humanizer) alongside mathematical writing when requested. Apply its style checks only to prose; preserve scientific scope, notation and necessary qualifications. Do not promise an AI-detector score. For full-manuscript work requested with subagents, require independent mathematical and language reading of the exact final source before committing. Reuse current records instead of adding review-report copies.

For author-requested mathematical result-value scores, use `.agents/skills/math-result-evaluation`. Keep originality, intrinsic mathematical value and mathematical support separate, with weights 40/40/20 and no prose-quality contribution. Ground judgments in the submitted source and primary literature. Preserve independent review disagreements. These are project-specific ratings with unestablished expert calibration, not journal decisions or rankings of researchers.
