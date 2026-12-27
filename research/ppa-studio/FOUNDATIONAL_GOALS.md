# PPA 研究目标与当前Paper #3

**当前优先级覆盖（2026-12-27）。** 作者现将 [Paper #3：多维／k-单纯形MDPH](../runs/RUN-20261227-multidimensional-mdph/SPEC.md)设为全仓当前唯一首要主线。下列三个目标保留其定义、证明与未闭义务，当前不并行恢复其旧任务。

作者于 2026-12-26 指定以下三个根本问题为 PPA 研究线的并列最高目标。状态均为 `open`。本文件是当前研究目标的权威入口，原始任务文本保存在各目标末尾。

| 研究目标 | 要解决的根本问题 | 当前状态 |
| --- | --- | --- |
| [非单调性的度量本质与障碍](#metric-geometry) | 何种非单调性可由允许的几何改变消除，何种障碍使其不可消除，以及这种分类的算法后果 | `open`，阶段成果保留，[内禀黎曼研究 RUN](../runs/RUN-20261226-intrinsic-monotonization/SPEC.md) |
| [Post-Minty 充要刻画与非单调对偶](#post-minty) | 预解动力收敛的准确几何或变分刻画，以及直接支持算法结论的非单调变分表示 | `open`，待开展原问题定义与一手文献核验 |
| [Weak Minty 加速与复杂度相变](#weak-minty-complexity) | 平方残差的可达最优阶、匹配下界与可能的临界条件，以及承载它们的多步或轨道层结构 | `open`，阶段成果保留，[加速极限 RUN](../runs/RUN-20261226-weak-minty-acceleration/SPEC.md) |

## 为什么保存在研究入口

作者要持续推进的对象是非单调性的本质、收敛的充要基础和算法复杂度极限。三个目标共同约束后续选题与算力分配，研究从当前证据、反例、失败路线和未闭证明义务续接。每次 RUN 的产出应明确推动其中哪个根本问题，以及相对最强适用先例增加了什么数学信息。

三个目标分别跟踪，解决其中一个后继续其余目标。整组完成须有三项各自的完整结果、独立反驳核验、确切适用范围和一手文献比较。完整结果可以是原问题在明定范围内的充要理论、锐障碍或匹配复杂度结论，结论必须准确对应原问题的量词。

现有 DD、MDPH、论文升级、成像和其他探索保留为可引用资产。此前默认的论文修补、DD2 验收和旧任务队列转为前阶段记录。当前一般研究启动由本文件的三个目标驱动。此前按任务逐项等待作者验收的队列继续保留其历史状态，后续普通启动从本文件接续。

## 已授权的研究方式与验收标准

- 保留三个原始问题的全部雄心和验收范围，允许独立并行探索、自我反驳、低维及计算检验与多轮续作。研究中可自行选择文献、定义、对象与方法。
- 各目标分别建立 RUN，写清当前问题版本、实际已知边界、允许假设、未闭义务和下一次最小可复核动作。计算中间结果、反例与失败路线随实质进展提交并推送。
- 任何充要、最大类或不可能性结论，都必须明确空间、完整图或允许子图、参数、初值、选支、收敛对象与局部或全局量词。比较算法等价时明确保持了哪些问题解、轨道、时间或计算资源。
- 复杂度比较固定相同的问题类、精度准则、oracle 和资源计数，明确维数、初始化归一化、随机性与输出规则。第 3 目标中的目标量是平方残差 \(\|F(x_k)\|^2\)，原始文本以 \(O(k^{-2})\) 和 \(O(k^{-1})\) 比较。
- 每个新定义和候选定理先接受显式反例攻击。用户给定的压力测试包括旋转、鞍点、极限环及 hypomonotone / Weak Minty 例。有限检验的作用与普遍证明分别记录。
- 阶段成果标明已证范围、仍需假设的范围和开放范围。新命题按 [RESEARCH_PROTOCOL.md](../../RESEARCH_PROTOCOL.md) 核验后登记 Claim 和超边。研究目标的登记状态是 `open`。
- 学术目标为 Mathematical Programming、SIOPT、MOR，复杂度问题也面向 COLT、NeurIPS。研究价值、新颖性和证明状态各自评价。

## 作者提供的文献判断与待核验依据

下列内容记录选题动机，状态为 `source-report`。当前任务文本中的新颖性和开放性断言需要逐篇读取一手原文后更新。

| 方向 | 作者提供的判断与检索线索 | 核验要求 |
| --- | --- | --- |
| 1 | 适当黎曼度量可以改变向量场单调性的说法见 Ferreira 等 2005、Udriste 2013 及后续论文。作者认为一般存在性、微分几何和拓扑障碍仍缺统一理论 | 核对准确文献和定义，检查一般性结果、等价问题及已知障碍的实际范围 |
| 2 | 作者提及 Visintin 2017 对非凸表示及伪单调、半单调 PDE 流的工作，以及 arXiv:2611.13916。作者认为优化和分裂中的一般充要理论仍有根本缺口 | 核对表示对象、有限性、图的恢复方式及算法结论，准确登记既有充要结果与缺口 |
| 3 | 作者提及 Lee & Kim 2021、EG+、CEG+ 及 Tran-Dinh 的 arXiv:2501.04585，并认为 Weak Minty 下平方残差的加速与紧下界尚未解决 | 核对每个版本的假设、符号、残差平方、期望或逐次保证、oracle、上下界模型与开放问题原文 |

## 研究 RUN 与计算工作流

按 [工作室规则](README.md) 和 [BOSS 启动提示词](../../prompts/research-runtime.md) 开始各目标的独立 RUN。启动时首先读取本文件与 [当前状态](../../RESEARCH_STATE.md)，沿已发布断点恢复。方法和新对象由研究自行产生，原始任务文本保持可追溯。

### 已核对的运行边界

本目标登记所依据的 PPA 基线为 `research/ppa` 的 `4f177f024552f3d675897a62f76712f2ac451493`。该树的研究协作通过 `research/runs/`、工作室规则和启动提示词进行。

仓库 `main` 的计算 Actions 位于 [.github/workflows/research-compute.yml](https://github.com/SOMEBODYJUN/co-work-anl/blob/62f0ca0ae9311aa24b54d9120f5878f69907a83d/.github/workflows/research-compute.yml)。读取的版本只处理显式登记的实验和计算请求，自动 push 触发分支为 `main`、`rebuild/research-v2`，手动触发也需要实验 ID、清单和明确执行预算。数学 RUN 产生可执行计算问题后，再按这些实际接口安排计算。研究启动提示词承担问题、派工与续接，计算 Actions 承担登记计算的执行和产物留存。

<a id="metric-geometry"></a>

## 目标一　非单调性的度量本质与障碍

- **研究状态**为 `open`。
- **问题**为给定原算子，刻画可由适当几何消除的非单调性、不可消除的精确障碍，以及分类对近端和分裂法的限制。
- **验收**要求明确允许的度量与几何等价关系，给出一般存在性或充要刻画、锐障碍、完整证明和实际算法后果。原始单值与多值问题都需要去向记录。研究中收紧范围时明示所剩义务。
- **当前断点**为作者强制转向内在黎曼单调化。A1/A2/A5、TP4、四维共振及欧氏预解共轭分支停止，旧价值裁决不再作为研究推荐。当前允许近端几何随 g 改变，要求真正非零曲率并直接检验 Levi-Civita 单调性；纳入旋转、鞍点、非标量线性化、Hopf/Van der Pol 极限环和 hypomonotone 场。三个 6.3 Astra Max 席位分别推进曲度量存在性、任意度量下的内在障碍和黎曼 PPA 后果，主代理协调。报告以精确定义、定理、反例及算法结论为正文。
- **已获范围与后续**见 [C533–C540](../topics/intrinsic_monotonization/README.md)：新增同域完备平坦/曲几何严格分离、唯一零点旋转场障碍、连续/固定步长曲率预算及一般非对称焦点局部判别。完备性、归一化和外部先例均明确。任意光滑场的全局分类、一般无限阶问题、多值图及可实施度量设计仍开放。

### 作者原始任务文本

```text
You are a research mathematician aiming to create a foundational, paradigm-shifting theory for Mathematical Programming, SIOPT, or Mathematics of Operations Research.

THE CORE UNSOLVED PROBLEM:
In Euclidean variational inequalities and nonmonotone operator inclusions (0 in F(x)), it is a well-known folklore remark that "a nonmonotone operator can sometimes become monotone under a suitable change of Riemannian metric," yet this has only ever been illustrated with isolated toy examples. There is NO general mathematical theory answering the fundamental inverse question:

  Given a (single-valued or set-valued) nonmonotone operator F on R^n,
  1. When is its nonmonotonicity merely an artifact of the flat Euclidean metric—i.e., when does there exist a position-dependent metric / geometry making F monotone (or algorithmically equivalent to monotone)?
  2. When NO such geometry exists, what is the exact, sharp mathematical obstruction (invariant) that separates "removable/apparent nonmonotonicity" from "intrinsic/irreducible nonmonotonicity"?
  3. How does this classification govern the fundamental limits of first-order proximal and splitting algorithms?

STRICT INSTRUCTIONS FOR SELF-DRIVEN DISCOVERY:
- Do NOT write a literature survey or incremental extension of existing Riemannian PPA papers.
- Do NOT assume any pre-specified proof technique; invent whatever primitive mathematical object, invariant, or duality framework is genuinely required.
- Ruthlessly falsify your own conjectures: test every candidate definition on concrete 2D/3D linear and nonlinear counterexamples (rotations, saddles, limit cycles, hypomonotone/weak-Minty operators) and discard anything trivial or false.
- Your goal is to grow a self-contained, sharp, publication-grade theory: exact definitions, necessary-and-sufficient characterization (or sharp obstruction theorems), rigorous proofs, and concrete algorithmic consequences that existing theory cannot obtain.
```

<a id="post-minty"></a>

## 目标二　Post-Minty 充要刻画与非单调对偶

- **研究状态**为 `open`。
- **问题**为近端或预解算法收敛的最大适用类是否存在准确几何或变分刻画，以及可直接支持算法保证的非单调变分和对偶表示。
- **验收**要求给出原始对象、准确等价或充要定理、表示演算、完整证明、既有类别的准确映射与新算法结论。最大类结论中明确相应算法和收敛量词。
- **当前断点**为已完成目标登记，待固定原题的算法与图量词，并核对最接近一手结果。

### 作者原始任务文本

```text
You are a research mathematician aiming to create a foundational, paradigm-shifting theory for Mathematical Programming, SIOPT, or Mathematics of Operations Research.

THE CORE UNSOLVED PROBLEM:
Minty's theorem (1962) and Fitzpatrick's theory (1988) gave maximal monotone operators a complete necessary-and-sufficient geometric and variational foundation. Beyond monotonicity, however, the modern optimization literature has fragmented into a zoo of incompatible, ad-hoc sufficient conditions (weak Minty, comonotonicity, co-hypomonotonicity, hypomonotonicity, star-monotonicity, semimonotonicity, metric distance profiles, etc.).

Attack the foundational question that unifies and ends this fragmentation:
  1. What is the exact necessary-and-sufficient geometric or variational characterization of the maximal class of (possibly nonmonotone) operators for which proximal / resolvent-based first-order algorithms converge?
  2. Does there exist a canonical variational/dual representation (a true post-Fitzpatrick calculus for nonmonotone operators) that does not degenerate to +infinity outside monotonicity and directly yields sharp algorithmic convergence guarantees?

STRICT INSTRUCTIONS FOR SELF-DRIVEN DISCOVERY:
- Do NOT invent yet another incremental "generalized monotonicity" parameter or tweak an existing weak-Minty inequality.
- Do NOT rely on a pre-prescribed ansatz; search from first principles for the true governing invariant of resolvent dynamics and operator graphs.
- Ruthlessly stress-test and try to break every conjecture with explicit low-dimensional counterexamples before promoting it to a theorem.
- Deliver a self-contained foundational framework: the primitive mathematical object, sharp equivalence/characterization theorems, complete proofs, and explicit demonstrations of how existing fragmented classes collapse into special cases.
```

<a id="weak-minty-complexity"></a>

## 目标三　Weak Minty 加速的相变极限与多步不变量

- **研究状态**为 `open`。
- **问题**为 Weak Minty 及更宽非单调类中，平方残差能否达到 \(O(k^{-2})\)，或存在匹配下界与相变，以及决定这些结论的多步、轨道层结构。
- **验收**要求精确问题类、共同 oracle 模型、新加速机制或匹配 minimax 下界、完整证明和紧常数。上界与下界各自接受 resisting oracle 和低维反例攻击，多步结构须直接支撑所声称的收敛与复杂度结论。
- **当前断点**为 [C541–C542](../topics/weak_minty_complexity/README.md)：显式跨度固定参数 minimax 阶与 ρL=−1 平台、完整预解步长平方预算和大步实现代价已独立重构；N 与临界参数的联合最优常数、最弱额外加速条件及外部优先性仍开放。

### 作者原始任务文本

```text
You are a research mathematician aiming to create a foundational, paradigm-shifting theory for Mathematical Programming, SIOPT, COLT, or NeurIPS.

THE CORE UNSOLVED PROBLEM:
For monotone and co-hypomonotone (comonotone) Lipschitz operators, anchored/Halpern-type first-order methods achieve an accelerated O(1/k^2) rate on the squared operator norm ||F(x_k)||^2. Under the strictly weaker Weak Minty Variational Inequality (rho < 0), however, all known methods stall at O(1/k), and sharp complexity lower bounds remain open. Meanwhile, almost all nonmonotone convergence proofs remain trapped inside myopic, 1-step Lyapunov contraction arguments that fail to capture multi-step oscillatory dynamics.

Attack the fundamental open problem:
  1. Under weak Minty (or broader nonmonotone classes), is O(1/k^2) acceleration fundamentally possible via a new multi-step/trajectory-level mechanism, OR does there exist a sharp information-theoretic phase transition separating O(1/k^2) from O(1/k) (and from impossibility)?
  2. What is the exact multi-step / trajectory-level mathematical invariant (replacing 1-step Fejer/Lyapunov inequalities) that certifies convergence and determines the sharp minimax complexity?

STRICT INSTRUCTIONS FOR SELF-DRIVEN DISCOVERY:
- Do NOT merely tweak step sizes of EG+ or Halpern; either construct a genuinely new multi-step invariant/algorithm that breaks O(1/k), OR prove a matching minimax lower bound establishing the exact phase-transition threshold.
- Actively try to falsify both hypotheses (upper bound vs. lower bound) on explicit worst-case resisting oracles before committing to a theorem.
- Produce exact, sharp statements with complete proofs and explicit tight constants.
```
