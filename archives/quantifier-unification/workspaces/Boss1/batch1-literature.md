# Batch 1：`P(ω)/Fin` 中的伪交、稠密交与分配性

状态：资料收集与先例核验完成，未登记 registry 对象，未创建超边。

检索日期：2026-12-03（UTC）。本记录只保留公开来源、定义映射和仍需核对的事项。

## 1. 固定模型

令

```text
X=[ω]^ω
A ⪯ B  ⇔  A ⊆* B
```

其中 `A⊆*B` 表示 `A\B` 有限。这个预序的条件可以看成 `P(ω)/Fin` 的正元素。

若 `D⊆X` 向下闭，表示 `B∈D` 且 `A⪯B` 时 `A∈D`。若 `D` 稠密，表示每个 `B∈X` 都有 `A⪯B` 且 `A∈D`。

## 2. 伪交数 `𝔭` 和塔数 `𝔱`

Malliaris–Shelah 的 JAMS 长文第 1 节 Definition 1.1 给出：

- `𝒴⊆[ω]^ω` 有强有限交性质（sfip），如果每个非空有限子族的交都是无限的。
- 无限集 `A` 是 `𝒴` 的伪交，如果 `A⊆*Y` 对所有 `Y∈𝒴` 成立。
- `𝔭` 是具有 sfip 但没有无限伪交的最小族大小。
- `𝔱` 是按 `⊇*` 线性有序且没有无限伪交的塔的最小大小。

该文 Theorem 14.16 及其前言说明 `𝔭=𝔱`。这解决了集合论中长期存在的一个临界基数问题。

来源：

- Malliaris–Shelah，*Cofinality spectrum theorems in model theory, set theory, and general topology*，JAMS 29 (2016)，Definition 1.1 和 Section 14。公开 PDF https://math.uchicago.edu/~mem/Malliaris-Shelah-CST-new.pdf
- 研究公告：*General topology meets model theory, on p and t*，PNAS 110 (2013)，DOI 10.1073/pnas.1306114110。

## 3. 分配数 `𝔥`

关于 `𝔥` 存在两种常用的等价表述，需要在引用时注明采用的版本。

### `X=[ω]^ω` 的开稠密表述

Cambridge 的 *Katětov order on MAD families* 第 11 条定义 `𝔥` 为 `([ω]^ω,⊆*)` 中使一族开稠密集的交为空的最小大小。它同时定义：

```text
D 稠密 ⇔ 每个 A∈[ω]^ω 有 B∈D 且 B⊆*A
D 开 ⇔ A∈D 且 B⊆*A ⇒ B∈D
```

来源：https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/katetov-order-on-mad-families/DAC1592AE309C7ECA918C38326811270

### `P(ω)/Fin` 的 forcing 表述

Brendle 的 *Cardinal invariants of analytic quotients* 第 10 页把 `𝔥` 定义为使一族开稠密集的交不再稠密的最小规模，并说明它是 `P(ω)/Fin` 的分配数。该文还给出

```text
𝔥 = min{κ : P(ω)/Fin 不是 κ-分配的}
```

在文献中，“交为空”“交不稠密”“交具有空内核”会随底空间和开集约定出现。正式使用时必须保留原文定义并核对是否采用了等价转换。

来源：https://www.logic.univie.ac.at/2009/esi/pdf/brendle.pdf，第 10 页。

## 4. 已知不等式与一致性信息

Dow–Shelah 的 *On the bounding, splitting, and distributivity numbers of P(N)* 说明：

```text
ω₁ ≤ 𝔱 ≤ 𝔥 ≤ min{𝔟,𝔰}
```

结合 Malliaris–Shelah 的 `𝔭=𝔱`，得到

```text
ω₁ ≤ 𝔭=𝔱 ≤ 𝔥 ≤ min{𝔟,𝔰}.
```

Dow–Shelah 还构造模型，使这些不等式可以严格。因而伪交阈值和稠密开集交阈值是相关但不同的对象。

来源：https://webpages.charlotte.edu/~adow/F1276.pdf，第 1 页及第 1 节。

## 5. 与用户 A、B、C 定理的严格对应

用户的 A、B、C 在这个模型中对应：

- A 是每个 `D_n` 向下闭。
- C 是每个 `D_n` 稠密。
- B 是每条可数下降链有伪交。

从任意 `A_0∈[ω]^ω` 开始，递归取

```text
A_{n+1} ⊆* A_n,
A_{n+1} ∈ D_n.
```

若 `A` 是这个下降链的伪交，则 `A⊆*A_n`。由 A 的向下闭性得到 `A∈D_n`，所以 `A` 属于所有 `D_n`。从任意 `A_0` 开始构造，故可数族交稠密。

这正是 `P(ω)/Fin` 的可数分配性证明。它是已知结果，不应作为本研究的原创定理登记。

## 6. 三种见证必须分开

### 伪交

给定 `𝒴⊆[ω]^ω`，伪交是一个实际的无限集合 `A∈[ω]^ω`，满足 `A⊆*Y` 对所有 `Y∈𝒴`。它属于原来的条件空间，但满足的是模有限关系。

### 相容滤子

Rasiowa–Sikorski 或 Martin 公理给出一个滤子，同时命中许多稠密集。这个滤子是集合族，不能自动当成 `[ω]^ω` 中的单个 `A`。

### 完备化或扩张中的元素

forcing 的 generic 对象可能只存在于扩张模型中。把它解释为原模型中的集合，需要额外的闭性、伪交或回收论证。

## 7. κ-分配性

`P` 的 κ-分配性通常表示：对任意少于 κ 个稠密开集，其交仍然稠密。Cambridge 的 *Sequential and distributive forcings without choice* Definition 3.1 给出以指标集 `X` 表示的版本，并把不同规模的分配能力组织成 distributivity spectrum。

来源：https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/sequential-and-distributive-forcings-without-choice/3091B1B28B91617CE7207685AF8FAA76

对用户问题，这给出一个标准参数化：对固定 `P`，研究多少个要求可以被同一个条件同时满足。它回答的是稠密要求的共同条件问题，不能直接回答任意关系 `R` 的逐项可满足性。

## 8. 第一批可确认的结论

1. 用户 A、B、C 定理在 `[ω]^ω/⊆*` 中是标准可数分配性推导。
2. `𝔭` 研究强有限交到伪交，`𝔥` 研究稠密开集交，二者的见证类型和失败方式不同。
3. `𝔭=𝔱` 已经解决，但 `𝔭≤𝔥` 以及 `𝔥` 与 `𝔟、𝔰` 的关系并不把所有结构统一为一个临界值。
4. 对 `P(ω)/Fin`，再提出“存在一个临界基数”没有新意。潜在新问题必须转向具体理想 `𝓘`、具体约束类或新的等价关系。
5. 这批资料支持下一步研究 `P(ω)/𝓘` 的 `𝔭(𝓘)` 与 `𝔥(𝓘)`，但当前还没有支付任何具体理想上的新定理。

## 尚未支付的义务

- 逐条打开 `𝔭≤𝔥` 的原始证明，不能只引用综述中的不等式。
- 为一个指定 Borel 或 analytic ideal `𝓘` 确认现有 `𝔭(𝓘)`、`𝔥(𝓘)` 定义是否统一。
- 找到一个严格超出 `P(ω)/Fin` 标准理论的具体候选，或者给出精确否决。
- 只有在上述义务完成后，才准备 registry 对象或 `map/edges/` 超边。
