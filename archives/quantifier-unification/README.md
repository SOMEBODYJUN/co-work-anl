# Quantifier Unification

## 研究范围与阶段判断

本存档研究一个固定解空间中的共同见证问题。给定集合或结构 `X`、指标集 `I` 和关系 `R(i,x)`，比较

```text
∀ i ∈ I, ∃ x ∈ X, R(i,x)
```

与

```text
∃ x ∈ X, ∀ i ∈ I, R(i,x).
```

本题不能把任意关系下的量词交换当作待发现定理。`X={0,1}`、`D_0={0}`、`D_1={1}` 已给出最小反例。可研究的非平凡版本必须限制可允许的解集、给出有限交或小交假设，或者要求偏序、拓扑、代数结构把局部解粘合成原空间中的同一见证。

截至本次开题核验，用户给出的 A、B、C 偏序定理属于已有的稠密集交框架。其标准邻域包括 Rasiowa–Sikorski 引理、Martin 公理、κ-分配性、拓扑紧致性、Helly 型定理，以及 `P(ω)/Fin` 上的伪交数 `𝔭` 和分配数 `𝔥`。因此本存档不登记“发现一般量词交换定理”，而登记一个经过收窄的研究问题：

> 对固定的解集类 `𝒞` 和结构 `X`，精确刻画有限交/小交可满足性何时提升为整体共同见证，确定其临界基数，并区分共同元素、伪交、滤子和逆极限元素。

首个具体候选是 `X=[ω]^ω` 的模有限序以及 `P(ω)/𝓘` 的理想商。正式结果必须逐项核对是否只是已有的 `𝔭`、`𝔥`、κ-分配性或紧致性结论的重述。

## 当前判定

该方向值得保留为研究工作室，但目标需要从“寻找所有结构”改为“选择一个结构与约束类，做精确刻画或构造严格边界”。当前没有足够证据宣称已经有原创定理，也没有证据表明这个宽泛问题整体未被解决。

## 仓库层次定位

本题工作在 Git 分支 `rebuild/research-v2` 上。`research/` 是研究运行、唯一登记和流程工具的目录，`archives/quantifier-unification/` 是本题的正式数学存档，`research/workspaces/quantifier-unification-boss1-20261202/` 保存本次 RUN 的 Main、idea、执行和独立线断点，`map/edges/` 只保存已经核验的数学关系。当前本题尚未有正式 registry 对象或超边，原因是仍处于开题评估阶段。

这里的 `Main` 是研究工作室中的路线和发布角色，不是超边，也不是另一个 Git 分支。成熟结果才会从存档正文经过登记、复核和边绑定进入 `research/registry.json` 与 `map/edges/`。

## 入口文件

- [原题与出发定理](problem.md)
- [定义、已知理论和区分项](definitions.md)
- [首轮研究评估](state/preliminary-assessment.md)
- [Batch 1 固定域共同见证接口](state/batch1-fixed-domain-interfaces.md)
- [Boss1 研究工作室启动词](prompts/Boss1-main.md)
- [Boss1 工作区](workspaces/Boss1/README.md)
