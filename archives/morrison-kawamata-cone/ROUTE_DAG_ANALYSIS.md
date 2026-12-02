# MKC-ULTIMATE 路线 DAG 与有限验收

快照：`rebuild/research-v2`，`204865051e4654352f50c15019c4290448fc4d15`。

本札记回答一个具体问题：从现有超边出发，哪些假设一旦证成就能继续向 A、B、C 推进，哪些地方可以变成有限检查，哪些地方仍然需要全范围几何定理。

## 结论先行

仓库的图不是一条线。它包含四种不同层级。

| 层级 | 现在能做什么 | 代表性入口 |
| --- | --- | --- |
| 已闭合子类 | 在精确的维数、秩、边界或纤维类别内直接得到 A、B、C | 相对维数不超过二、算术泛纤维数值秩一、abelian 或 Q-abelian 泛纤维、非零边界秩二的若干分支 |
| 局部可有限检查路线 | 固定一个模型后，把剩余义务压到外端、统一极化度或有限核 | 零边界三维秩二、非零边界秩二高维端点、有限商桥 |
| 条件桥 | 先支付若干全称前提，再一次性推出所覆盖类别的 A、B、C | `MKC-KLT-GENERAL-RELATIVE-CONDITIONAL-DOMAINS` |
| 全范围主路线 | 处理任意维数、任意 Picard 数、绝对与相对、原题允许的源和目标 | 当前尚未闭合 |

因此，“把所有已有节点都接起来”不会自动得到主猜想。每条边都保留自己的量词和共同前提。`implies` 表示在这些前提下可以推出目标，`motivates` 表示研究方向或障碍，不能用作证明跳步。

## 从节点往上走的主干

```mermaid
flowchart TD
    G["MKC-ULTIMATE 全范围 A+B+C"]
    T["条件性相对桥"]
    COV["函数域泛纤维实际 movable 轨道覆盖"]
    GMM["所需维数的 effective good models"]
    FORM["Weil / Cartier / Stein / 目标类别表述桥"]
    G --> T
    T --> COV
    T --> GMM
    T --> FORM
```

唯一一条登记为“若前提全部成立，就能在其覆盖范围内同时交付 A、B、C 和两类不带标记有限性”的主路线是

`MKC-KLT-GENERAL-RELATIVE-CONDITIONAL-DOMAINS`
→ `mkc-general-klt-conditional-contribution`
→ `MKC-ULTIMATE` 的受限量词。

它要求两个数学输入共同成立。

1. 对函数域上的几何泛纤维，真实伪自同构的实际作用覆盖实际 movable 锥。
2. 对归约所需的纤维维数，存在有效实边界的 good minimal models，或能承担同一作用的模型地理定理。

它还需要把 Q-factorial 连通源、Stein 分解、非 Q-factorial 源的数值表示和原题的目标类别准确接回主任务。令基底为一点时，第一个输入已经包含一般绝对 movable 覆盖的核心难点。因此这条路线具有全范围潜力，当前不能化成有限菜单。

证据：

- `map/edges/mkc-ultimate-boss1-20261129/general_conditional_contribution.json`
- `archives/morrison-kawamata-cone/state/general_klt_relative_conditional_domains.md`
- `archives/morrison-kawamata-cone/state/weil_movable_representation_and_cartier_slices.md`

## 可以沿图继续扩展的路线

### 路线 R1：相对维数不超过二

```mermaid
flowchart LR
    A["generic realization + genuine ample rank"]
    B["vertical pure-shear exclusion"]
    C["relative dimension ≤ 2 theorem"]
    D["relative A+B+C"]
    A --> C
    B --> C
    C --> D
```

精确超边是

- `mkc-hyperedge-relative-generic-lift-and-shear-to-relative-two`
- `mkc-hyperedge-relative-relative-two-to-main`

前两项输入已经由 Boss2 的正文和复核记录支付，低维 good-model、曲线和曲面覆盖以及原基底 Stein 传递也在目标稿中保留。所得结论覆盖 Q-factorial 源、相对维数零、一、二，以及原题规定的实际锥、实际群和两类不带标记有限性。高相对维数仍需要新的输入。

这条路线适合作为有限验收任务。Boss 可以固定相对维数和源类别，逐项检查泛纤维覆盖、竖直核、实际锥和目标重建。它已经是可交付的子类结果，扩展方向是把低维的 generic realization 和 pure-shear 控制推广到更高算术泛纤维秩。

### 路线 R2：算术泛纤维数值秩一

```mermaid
flowchart LR
    A["generic realization + genuine ample rank"]
    B["vertical pure-shear exclusion"]
    C["arithmetic generic rank one"]
    D["relative A+B+C in arbitrary fibre dimension"]
    A --> C
    B --> C
    C --> D
```

精确超边是

- `mkc-hyperedge-relative-generic-lift-and-shear-to-rank-one`
- `mkc-hyperedge-relative-rank-one-to-relative-main`

这条线已经把实际 effective movable 锥、nef 锥、普通域和两类目标有限性合在一个算术秩一子类内。它允许任意相对纤维维数，也允许较大的竖直类空间。

这里有一个可扩展的节点。若几何泛纤维 Picard 数为二，且 Galois 数值作用非平凡地交换两条 nef 外射线，那么不变数值空间可能降为一维。这个观察可以尝试把对象送入 R2。它需要单独证明算术限制像确实等于 Galois 不变空间，并核对原基底群的实际提升。若 Galois 作用平凡，算术秩仍为二，路线不会自动降阶。

### 路线 R3：零边界、三维、Picard 数二

这条路线有一条已支付的 A 分支和一个按数值群分叉的 B、C 分支。

```mermaid
flowchart TD
    N["闭 nef 两边有理"]
    S["有理 nef 类数值半丰"]
    A["绝对实际 A"]
    I["数值像无限"]
    F["数值像有限"]
    E["两条全局 movable 外射线有理且实际有效"]
    BC["该三维分支的 B+C"]
    N --> A
    S --> A
    A --> I
    A --> F
    F --> E --> BC
```

已登记的 A 超边是 `mkc-absolute-rank-two-threefold-actual-A`，输入是

- `MKC-KLT-THREEFOLD-RANK-TWO-NEF-RATIONALITY`
- `MKC-THREEFOLD-NUMERICAL-SEMIAMPLENESS`

无限数值像时，研究札记中的秩二格作用给出对数坐标平移，能够构造 movable 的普通域并接三维模型地理。这里仍需把该分支按正式边的版本单独登记，不能把研究札记当作已经发布的主边。

有限数值像时，B、C 的验收可以压成两个全局外端。三种替代证明入口是 OR 关系。

1. 直接证明两条外端都是有理且实际有效。
2. 分别在实际射影 SQM 上把两条外端变成 nef，再在这些模型上应用 A。
3. 先证明不带标记 SQM 有限，用有限个 nef 室覆盖 big movable 内部，再定位两条外端。

Boss4 已支付了“每个有理闭 movable 类能到某个 nef SQM”，并给出固定类的 flop 长度界。它没有支付全局外端的有理性，也没有自动给出 nef 模型上的实际非消失。因此这三条入口仍是开放义务。对一个固定 X，它们适合做定向任务。对任意 X 的全称命题，它们仍然是几何定理。

证据：

- `archives/morrison-kawamata-cone/state/rank_two_threefold_cone_synthesis.md`
- `archives/morrison-kawamata-cone/state/boss4_rational_movable_nef_models_threefolds.md`
- `map/edges/mkc-ultimate-boss4-20261201/rational-attainment-contribution.json`

### 路线 R4：非零边界、Picard 数二

已登记的 `mkc-nonzero-boundary-rank-two-contribution` 已经给出绝对实际 A+B 的全维版本，并在维数不超过五、高 Iitaka 维数和若干已有 nef-SQM 情形给出 C。

未覆盖的高维分支可以压成一个精确的 OR 验收。

```mermaid
flowchart LR
    P["非大 movable 反典范端点"]
    N["端点在某个实际 SQM 上 nef"]
    U["所有标记 SQM 的统一最小极化度上界"]
    C["该分支的模型有限性 C"]
    P --> N --> C
    P --> U --> C
```

`MKC-RANK-TWO-MINIMUM-POLARIZATION-ENDPOINT-CRITERION` 给出这两个入口与模型有限性的等价关系。`archives/morrison-kawamata-cone/state/bounded_polarization_marked_models_and_rank_two_endpoint.md` 说明，得到统一的先验上界后，固定体积范围内的标记模型可以有限枚举。文档也明确指出，逐个固定度数的有限性无法推出统一上界，端点附近的最小度数可能发散。

因此这里确实存在“有限穷举”策略，但枚举的前提是先证明一个统一 bound。Boss 可以先攻统一 bound，或者直接构造端点的 nef SQM。两条都失败而没有反例时，只能报告义务未支付。

证据：

- `archives/morrison-kawamata-cone/state/nonzero_boundary_rank_two_domains.md`
- `archives/morrison-kawamata-cone/state/bounded_polarization_marked_models_and_rank_two_endpoint.md`
- `map/edges/mkc-ultimate-boss1-20261129/nonzero_boundary_rank_two_contribution.json`

### 路线 R5：有限商桥

如果一个零边界、秩二的具体 X 存在数值平凡、实际正则且有分歧的有限群作用，那么 `mkc-boss4-ramified-quotient-contribution` 把它送入 R4 的非零边界商空间。

验收是对象级的有限检查。

1. 构造实际正则群 G。
2. 检查 G 数值平凡和商的分歧。
3. 核对有限拉回是否保持实际有效、nef、movable 锥和标记 SQM。
4. 对商空间应用 R4 的 A+B，以及适用维数的 C。

这条桥能收掉一批具体零边界对象，不能把所有零边界对象自动送入非零边界路线。

## “有限穷举”真正适用的范围

有限检查必须先固定模型、维数、Picard 数、边界和实际群。验收表可以写成下面的顺序。

| 检查 | 通过后的下一跳 | 当前状态 |
| --- | --- | --- |
| 相对维数 ≤2 | 直接得到该相对子类 A+B+C | 已闭合 |
| 算术泛纤维数值秩 1 | 直接得到任意相对维数的该子类 A+B+C | 已闭合 |
| 非零边界秩二且已有 nef-SQM 或高 Iitaka | 得到该子类 C | 已闭合 |
| 非零边界秩二的统一最小极化度 bound | 有限标记 SQM，再得到该残余 C | bound 未证 |
| 零边界三维秩二且数值像无限 | 走秩二格平移和三维模型地理 | 研究路线，需正式收口 |
| 零边界三维秩二且数值像有限 | 检查两条全局 movable 外端 | 外端有理性未证 |
| 条件路线的泛纤维实际覆盖 | 与 good models 一起推出相对 A+B+C | 全范围未证 |
| 条件路线的 good models | 与泛纤维实际覆盖一起推出相对 A+B+C | 任意维未证 |

这张表给 Boss 的派工边界。一个任务必须返回三项内容。

- 若命题成立，明确写出下一条超边和它支付的 A、B 或 C。
- 若命题不成立，给出满足原量词的反例或精确障碍。
- 若暂时没有证明，也要记录第一处未支付的假设和适用范围，不能把“未找到证明”写成路线失败。

## 失败判定

仓库已经登记的 obstruction 主要阻止路线偷换目标。

| 障碍 | 它排除的做法 | 对原题的含义 |
| --- | --- | --- |
| `MKC-OBSTRUCTION-CLOSED-NEF` | 用整个闭 nef 锥替代实际有效 nef 锥 | 继续研究 actual effective 版本 |
| `MKC-RELATIVE-RATIONAL-HULL-ORDINARY-DOMAIN-OBSTRUCTION` | 用闭 rational hull 代替 actual effective cone | 必须在同一个实际锥上证明域 |
| `MKC-OBSTRUCTION-QUOTIENT-ONLY` | 只有商空间基本域就直接提升 | 还要证明有限核和满维有理提升 |
| `MKC-NONQFACTORIAL-CARTIER-ACTION-OBSTRUCTION` | 让非 Q-factorial 源上的完整 PsAut 直接作用在 Cartier N¹ | 先采用 Weil 数值空间或限制到 Cartier 稳定子，并保留表述桥 |
| `MKC-RANK-TWO-NONQFACTORIAL-WALL-TARGET-OBSTRUCTION` | 把端点附近逐度数有限误读成全部模型有限 | 需要统一极化度 bound 或端点 nef-SQM |

这些障碍没有给出符合 `MKC-ULTIMATE` 全量词的反例。路线可以被判定为“确实失败”的条件，是出现同一模型类别、同一量词下的反例，或证明某个必要前提与现有已证定理矛盾。运行时间长、没有新提交或没有找到反例，都只能记为“义务未支付”。

## 建议的 Boss 分工

当前最合理的是三条互相独立、输出可接图的线。

1. **有限端点线**。攻 R3 的有限数值像分支，优先证明外端有理性，备选是两端的 nef-SQM。成功后交付一个明确的绝对 B+C 子类，并尝试经范数下降支付对应相对三维泛纤维覆盖。
2. **高维端点线**。攻 R4 的统一最小极化度 bound，或直接构造残余反典范端点的 nef-SQM。成功后交付非零边界秩二残余 C。
3. **全范围条件线**。把函数域实际 movable 覆盖和 effective good models 分开攻。每条返回都要绑定到 `mkc-general-klt-conditional-contribution` 的 ALL 前提。它不能用低维子类的成功替代全称命题。

Boss4 适合做第一条和第二条之间的合成者。它可以读取已有结果并选择一条 OR 入口，但每次选择都要写出“假设成立后的下一跳”。这样超边 map 才会从索引变成验收图。

## 最终判断

当前只有一条已经登记、在逻辑上能覆盖全范围 A+B+C 的条件性主路线。局部路线远不止一条，而且有几条已经在严格子类内闭合。零边界三维秩二和非零边界秩二高维端点都适合有限验收，Boss4 已经把其中一个有理类层面的步骤做成了可复用工具。一般函数域泛纤维覆盖和任意维 good models 仍然需要全范围数学输入。只要把这些输入或等价的替代输入补齐，现有条件桥就能逐步向主猜想推进。
