# Batch 4：正式边消费回执与归一化路线试验

RUN：`quantifier-unification-boss1-20261202`。消费执行者：`/root/block_mathematics`。本次消费发生在Main完成准确非作者复核后的串行promote/register之后，是对已进入本地canonical的关系进行的实际续研，不是把发布前作者理解追认成发布后消费。本线不运行studio、register、提交或推送，不修改已冻state、边、batch、artifact、acceptance或来源文件。

## 1. 实际执行和本地版本

本次实际运行并完整阅读输出：

```sh
python work.py research context QU-HARMONIC-EXACT-THRESHOLD-OBLIGATION-v1 --edge qu-batch4-weight-interface-guides-exact-threshold --hops 0
python work.py research context QU-BLOCK-UNIVERSAL-FAILURE-PRESERVATION-v1 --edge qu-batch4-block-obstruction-refutes-universal-preservation --hops 0
```

两个命令都成功。消费时本地HEAD为 `43b81a8d58ba6870b8d60ced83fa24f7d82ab5e4`；新登记和边已在本地工作树中，尚未据本线核验为已提交或已推送。两个context报告相同的 registry pin：

```text
e992a990beae0ab0f35bcc50def9f4cb987f87490da9e542e36865449b98f5ab
```

同一时点 `research/registry.json` 的文件字节SHA256为 `6586fe9b32cdd4689eb0c0471538d49c8ad23ee17e1cbfd4ec0d0186140625fd`。registry pin与文件字节SHA是不同种类的绑定，不混写。

两条边都是 `status=accepted`、`premises_mode=all`、`relation_mode=unconditional`、`binding_status=current`，`binding_errors=[]`。全部列出的对象及正文／证据绑定也均为current。`hops=0` 是导航范围，不删除已选边的ALL源。

## 2. 完整边与对象版本pin

| 边ID | declaration_pin |
| --- | --- |
| `qu-batch4-weight-interface-guides-exact-threshold` | `3a369aeb7e9c95ab0e7d26683b82960f3cfb2dd180886cd90d5c14d718432f24` |
| `qu-batch4-block-obstruction-refutes-universal-preservation` | `6f891762a6b171153f6ae904820cffa265ba2c24fda0e9b16811e71437ad39f0` |

| 对象ID | truth_status | registration_pin |
| --- | --- | --- |
| `QU-SUMMABLE-P-BOUNDS-v1` | proved | `6286fb86cf29a66ca04082da817b2696f2ef69c8a1449372da8b8a848b5a8e1b` |
| `QU-BLOCK-INFINITE-MASS-CRITERION-v1` | proved | `5d7ad4b45fe0a524f59b4d1f91395170060ceb2d43a0c29b869160c71bb9637f` |
| `QU-BLOCK-UNIVERSAL-OBSTRUCTION-v1` | proved | `c9ec3dbf751ef43c4fcb27ce9594a35e1e9d9f7affbd0d996bb07c2a7f1a5a78` |
| `QU-WEIGHTED-UNIVERSAL-RECOVERY-v1` | proved | `e18a8223b1715f23f39c896424b5fb9010d128f40497918f8a5e8de33b9a4edf` |
| `QU-HARMONIC-EXACT-THRESHOLD-OBLIGATION-v1` | open | `304463dd5f79258bdddf19a9f2b79ddaf79cbf0ad9835d574fba6218b0b53cb6` |
| `QU-BLOCK-UNIVERSAL-FAILURE-PRESERVATION-v1` | refuted | `273e8f94a3ff7a657327071924dce1c12c430b7c01b13cdef094e4af7f853e0e` |

供字节复查：refutes边文件SHA256为 `26c6d161dc098451903c10ad626f82ac1880bc25bfb62dd6a3557d1cceae9ebf`；contribution边文件SHA256为 `b43fda588f20e1a4770a2a68218c6b572b300af749089f8b18b85851165f8ca5`。两者不是上表的declaration_pin，不能互换。

## 3. 实读的全部承重正文与证据

本次重新完整打开并阅读以下五个文件，不只看标题或context摘要；SHA与context所列引用逐项相符。

| 实读文件 | SHA256 |
| --- | --- |
| `archives/quantifier-unification/state/batch4-block-obstruction.md` | `8535879e4e5c39377d9d384482bf59dd768e96a83d1edebb244054beb0503bd2` |
| `archives/quantifier-unification/state/batch3-harmonic-threshold-bounds.md` | `73443012df48b304858834c3404e694583757bb2d7b550d8fdf0fc9926863d69` |
| `archives/quantifier-unification/state/batch2-ideal-bridges.md` | `e583625ba2b78f030dec95bcf6bcd8d2df2f0989d0716a26f383900d0a2af935` |
| `archives/quantifier-unification/workspaces/Boss1/batch2-literature.md` | `447c438192158b8c5758a3dccd54f6d25acd34c78cdb4c793744fc7579acfd10` |
| `archives/quantifier-unification/workspaces/Boss1/batch3-threshold-construction.md` | `972482e7d54586c8ada61f01733440555df1ca4c6783cdf470ee4166ce726971` |

前四个新对象及开放目标的正文／证据均指向第一文件；已付区间对象的正文指向第二文件，evidence正好是后三文件。contribution边的直接evidence是前两文件；refutes边的直接evidence是第一文件。因此已覆盖所消费两条ALL关系实际列出的全部正文和证据，没有把导航之外的无关对象当作前提。

本次读取已有来源核验记录，不声称重新下载其中的外部论文或重新完成原创性检索。Batch2文献笔记中“上界证明尚欠”的历史时点由Batch3完整构造支付；不能把旧笔记的当时待办当作当前数学缺口。

## 4. ALL源的模型对应和实际采用范围

所有源使用同一底集ω、同一 `μ_h(E)=Σ_{k∈E}1/(k+1)` 和同一 `I_h={E:μ_h(E)<∞}`。正见证必须调和质量∞，每个误差只要求调和质量有限。索引族的SFIP和mod-Fin伪交只出现在源空间；不能把“每个正集无限”当作目标mod-`I_h`见证自动产生索引mod-Fin见证。

contribution边的四个ALL源共同使用如下：

1. **已付区间**保留 `𝔭≤p(I_h)≤𝔟` 和 `𝔭=𝔟` 时条件等号。Batch3下界明确调用Bell定理及proper Fσ表示；上界用尾行／矩形构造。没有把Bell下界误当新定理，也没有把输入无界数𝔟改成𝔭。
2. **M**把“任意无限索引均提升为正”准确限定为 `liminf a_n>0`。不把较弱的 `Σa_n=∞` 当成同一条件。
3. **O**只需总块质量∞，所以覆盖M的全部块域；它给出的失败源族大小恰为𝔠，正目标伪交来自实际块子集。这个大小不能自动改成𝔭。
4. **R及T**区分固定权重的普遍回收：nonvanishing权重给Fin回收，趋零权重存在相容族反例；任意已有块内正伪交仍能在向下遗传误差条件下稀化到趋零块质量。因此不能靠增加这类要求迫使全部正见证nonvanishing。

W1是本批同一准确正文中实际采用的新桥：在M的块域内，任意允许实权重可以先截断，再在余块通过平方和给出的**统一可和网格**实现为正目标见证。其误差估计同时适用于不可数F；它并不假设原始 `Σδ_n<∞`。这保证下节归一化试验是在已支付接口上进行。

refutes边的两个ALL源分别支付块类和反例：M给 `liminf a_n>0⇒Σa_n=∞`，O在同一块序列和同一提升L下给出F和B，直接否定U的全称结论。其scope仅是普遍固定块保留桥，不涉及一般精确等号。

## 5. context语义与完整remaining

精确阈值目标E在context中仍为open；其 `support_options` 是空数组，contribution边列入 `research_leads`，没有成为E的一条完整证明。refutes边列入 `refutations`，没有被当成证明U的正向支持。

本次采用contribution的局部result，不移除原边remaining。准确原文为：

> 仍需决定同一定义p(I_h)的一般精确值；在𝔭<𝔟情形完成有效ZFC等号或完整模型的严格分离。若采用固定正块提升，须证明某个专用𝔭大小SFIP失败族没有任何满足0≤w_n≤a_n、Σw_n=∞且全部补索引误差可和的实权重；本批未完成。

本次归一化推论只去掉该专用权重问题中与块设计有关的无效自由度，不支付这段完整remaining。

## 6. 已发布接口上的实际续研：归一化试验结论

完整证明保存在同工作区 `batch4-next-route-trial.md`。本次在上述准确已发布接口上重新核验其候选定理C：

```text
Norm(F) ⇔ ∃v∈[0,1]^ω：Σ_nv_n=∞，
                        ∀A∈F Σ_{n∉A}v_n<∞。

∀F⊆P(ω)，∀保无限正性块H、K，
      Pos(H,F) ⇔ Norm(F) ⇔ Pos(K,F)。
```

正向由W1得到w，再取 `v=min(w,1)`，发散性和全部误差同时保留；反向对任意H取有限正下界c，把v的有限初段置零、尾部乘c/4，再由W1实现。F为空、含空集、非SFIP、块初段质量不足、块不自然排列和见证在块并外均已单独核对。两组块之间不需有任何相交或顺序关系。

因此，对固定F，**即使块设计依赖F**，也不能在这类保无限正性Boolean并块编码中翻转“有正伪交”的真值。Norm消除了继续微调块大小、位置、原子分布或排列的路线；它没有判定任何所需的𝔭大小族是否满足Norm。此推论当前仍是未另行独立复核／登记的工作区候选，直接来自已发布W1，不主张原创。

## 7. 下一条可执行义务

给定一个**明确构造并验证大小为𝔭、具有SFIP且无Fin伪交**的候选族F，直接检验下列与块无关的义务，不再同时调整块：

```text
NORM-P-SFIP-EXCLUSION：
∀v∈[0,1]^ω，
 [v_n→0 且 Σ_nv_n=∞]
 ⇒ [∃A∈F，Σ_{n∉A}v_n=∞]。
```

只检验趋零v就足够：若F无Fin伪交，R已经排除了任何nonvanishing的Norm见证。若能为这个明确F证明上式，则 `¬Norm(F)`，候选C会为任何保无限正性块给出大小至多𝔭的正有限交失败族，结合既有下界才可得到等号。若反而构造出一个趋零发散v满足全部补索引误差有限，则该F在**所有**当前块设计下均失败，应换F或退出该并块编码类，而不是继续调块。

当前尚未给出满足排除式的𝔭大小F，也未构造严格分离模型；这就是下次实际研究的缺口。普通𝔭塔的“无Fin伪交”不能代替上面的发散质量排除证明。一般精确阈值、原创性检索、论文评价及外审仍未由本次消费支付。
