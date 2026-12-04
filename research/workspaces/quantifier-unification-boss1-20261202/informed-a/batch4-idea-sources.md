# Batch 4 informed-a：精确阈值路线、块回收障碍与第一手来源

日期：2026-12-04 UTC。RUN：`quantifier-unification-boss1-20261202`。读入基线：`43b81a8d58ba6870b8d60ced83fa24f7d82ab5e4`。本文件是 idea/source 工作笔记，不是冻结定理或原题完成声明；没有修改 state、registry 或 edge。

实际角色：`/root/idea_sources` 负责方案、来源及本笔记；其真实只读子代理 `/root/idea_sources/block_audit` 独立复核 Batch3 块反例，并给出下述固定块有限权重等价和慢阈值稀化证明。二者的数学内容需交给非作者准确版本复核；不把参与者列成独立审查者。

## 1. 先固定目标与已支付边界

`μ_h(A)=Σ_{n∈A}1/(n+1)`，`I_h={A:μ_h(A)<∞}`。`p(I_h)` 使用 `I_h⁺` 上有限交仍正、见证 `B∈I_h⁺`、每个误差 `B\A∈I_h` 的定义。经典 `p` 使用无限 SFIP 族及 mod-Fin 见证。两者不能互换。

已支付的是 `p≤p(I_h)≤b`；若 `p=b` 即条件等号。上下界是既有知识，本项目有自足上界重建。一般精确值仍未核定。本轮局部反例、权重等价或正式登记，即使全部通过，也不会回答 `p<b` 时的取值，更不会完成 `problem.md` §4 全部研究问题。

## 2. 首选、实质不同备选、最快证伪

### 2.1 首选：专门设计的 p 大小族与适应编码

目标是同时构造经典失败族 `F`、编码 `E` 和回收规则 `R`，而不是从任意经典塔出发宣布固定块法有效：

1. `|F|=p`，`F` 有 SFIP 且无无限 mod-Fin 伪交。
2. `E[F]` 连同所需辅助族在目标 `I_h⁺` 中有正有限交性质，总基数至多 `p`。
3. 对**任意**正 mod-`I_h` 共同下界 `B`，`R(B)` 是 `F` 的无限 mod-Fin 伪交。必须涵盖块质量趋零的 `B`。

这三点若在 ZFC 同时证明，才支付 `p(I_h)≤p`，与现有下界合成等号。若坚持固定有限块编码，则第 3 点可准确改写为：所选 `F` 不允许任何发散权重 `w∈[0,1]^ω` 满足 `Σ_{n∉A}w_n<∞` 对所有 `A∈F`。这是待证的额外组合性质，不能由“无普通伪交”推出。更灵活的编码可依赖输入族或分层重叠，但也必须显式证明正有限交和见证回收。

最快证伪试验：把拟用回收引理先套在 `I_w*`（`w→0,Σw=∞`），再套在 §5 的 CH 下 p 大小塔。若引理只读到 `Σw=∞`，即被 §3 反例击破；若只读到输入为 p 大小经典塔，§5 仍击破它。若回收依赖无限多个统一重块，则 §4 说明附加 mod-`I_h` 伪交要求也救不了该机制。局部失败不能反推所有适应编码不可能。

### 2.2 备选 A：从另一端证明 b 下界

直接目标：任意 `κ<b` 的 `I_h⁺`-FIP 族都有正 mod-`I_h` 共同下界。成功时结合已知上界得到 `p(I_h)=b`。这一方向与构造 p 大小失败族相反，不能把 `p=b` 的条件夹逼作为证明。

可执行切口是将每个要求的误差控制写为有限尾部数据，并检验 `<b` 的共同最终上界是否足以安排一个正的加权对角集。两项不可省略的支付是：所有有限交的质量发散确实被保留下来；对每个原集合的**总**误差有限，而非仅误差趋零或每块误差有限。若先构造分数质量，再离散为集合，还需一个同时适用全部 κ 个要求的离散化论证。

最快证伪：找 `κ<b` 正 FIP 族使所提尾部数据共同有界，但对角集依然失去正性或有某个不可和误差。仅指出 Bell 的 σ-centered 证明停在 p，不构成反例，也不能把 b 下界记为已付。

### 2.3 备选 B：严格分离模型

若两条 ZFC 等号路线没有推进，可选择一个明确的 `p<b` forcing 模型，逐项计算 `p(I_h)`，争取 `p<p(I_h)` 或别的精确值。需要完整的 ground model 假设、迭代与支撑、基数保持、失败族保存以及所有较小正 FIP 族的下界论证。下面第一手文献中的 **dual filter 内 mod-Fin 塔**、`add*`、`cov*`、`p_K` 均不能直接替代本题 `I_h⁺` 的 mod-`I_h` 阈值。

最快证伪：把拟用保存定理的见证域逐字写出；若它只保证 `I_h*` 内的 mod-Fin 下界不存在，就没有得到本题要求的正商下界不存在。

## 3. 固定块法到底留下哪个权重接口

### 3.1 普遍回收判据

固定非负实数序列 `w∈[0,∞)^ω`（每项有限），`Σw_n=∞`。以下性质等价于 `w_n` 不趋于零：

> 每个满足 `∀A∈F Σ_{n∉A}w_n<∞` 的集合族 F 都有无限 mod-Fin 伪交。

若 `w` 不趋零，选 `ε>0` 使 `P={n:w_n≥ε}` 无限。每个 `P\A` 必有限，所以 P 回收成功。若 `w→0`，令 `I_w={S:Σ_{n∈S}w_n<∞}`，取 `F=I_w*`。任意无限 P 都可递归选无限 `S⊂P` 使 `Σ_Sw≤Σ_k2^{-k}<∞`，于是 `ω\S∈F`，而 `P\(ω\S)=S` 无限。F 无普通伪交，但权重 w 兼容全族。

F 的 SFIP 不必另加：有限多个误差的并具有有限 w 质量，故每个有限交 w 质量无穷。此反例全族大小 c，不自行缩到 p。

### 3.2 固定有限块的精确等价

令 `H_n` 非空有限且两两不交，`μ_h(H_n)≥1`，`δ_n=max_{k∈H_n}1/(k+1)` 且 `Σδ_n<∞`，`U=⋃H_n`、`L(A)=⋃_{n∈A}H_n`。对任意族 F，有

```text
L[F] 有 I_h-正的 mod-I_h 伪交
  ⇔ 存在 w∈[0,1]^ω，使 Σw=∞ 且 ∀A∈F Σ_{n∉A}w_n<∞。
```

正向先设 F 非空：设 B 是伪交。取一个 `A_0∈F` 可知 `B\U⊂B\L(A_0)` 可和，所以 `B∩U` 正。设 `b_n=μ_h(B∩H_n)`，则 `Σb=∞`；取 `w_n=min(b_n,1)`。截断和仍发散：若无限项 b 大于 1，截断和显然发散；否则最终未截断。对每个 A 的误差只会减少。

反向：在每块 H_n 累加首次达到 w_n（w_n=0 时取空），得到有限 `B_n⊂H_n`，`w_n≤μ_h(B_n)≤w_n+δ_n`。块质量至少 1 保证达到阈值。并集 B 正；对每个 A，`μ_h(B\L(A))≤Σ_{n∉A}w_n+Σ_nδ_n<∞`。

因此真正欠项是排除**所有**兼容发散权重，而不是只排除 0/1 的无限普通伪交。从给定 B 改取 `B∩U` 的步骤使用 F 非空；若 F 为空，另取 `B=U`、`w_n=1`，两侧均成立，等价本身仍成立。

### 3.3 Batch3 §5的逐式复核

该节 `1≤μ_h(H_n)≤2`、`δ_n≤2^{-n}` 可递归实现，因为每个尾部调和和发散且原子趋零。每块累加到 `1/(n+1)`，超额≤δ_n，得到

```text
1/(n+1)≤μ_h(B_n)≤1/(n+1)+2^{-n}。
```

若 `F=I_h*`，有限交的索引集合是 co-summable，故无限；每块质量≥1，所以提升后有限交正。`B=⋃B_n` 正；对 `A=ω\S`、`S∈I_h`，误差和≤`Σ_{n∈S}1/(n+1)+Σ_n2^{-n}<∞`。原族无普通伪交由上一小节稀疏选取论证。独立复核未发现漏洞；该族大小 c 的限制继续保留。

## 4. 任意正见证都能稀化到块质量趋零

更强局部障碍：对任何非空有限且两两不交的块 H_n 及任何正 `B⊂U`，存在正 `C⊂B` 满足 `μ_h(C∩H_n)→0`。无需统一块质量下界，也无需可和 δ_n；调和原子趋零和块不交有限已保证 δ_n→0。

证明：设阶段 j 的阈值 `a_j=1/[2(j+1)]`。只使用超过已用块且 `δ_n≤a_j` 的新尾块。令 `v_n=μ_h(B∩H_n)`，尾和仍发散，故 `Σmin(v_n,a_j)=∞`：若无限 v_n≥a_j 显然，否则最终不截断。选有限新块集 E_j，使截断和≥1。在每块中，若 v_n≤a_j 取全部 B∩H_n，否则累加首次到 a_j；所得有限 u_{j,n} 的质量在 `min(v_n,a_j)` 与 `2a_j` 之间。阶段并 `u_j` 质量≥1，每块质量≤`1/(j+1)`。各阶段使用分离有限块，令 `C=⋃_ju_j`。则 C 总质量无穷，而各早期阶段只用有限多块，故块质量趋零。

如果 B 已是任意（甚至不可数）要求族的正 mod-I_h 伪交，C⊂B 自动保留全部要求。因此没有任何仅由这类伪交要求组成的辅助族，能够使**所有**正共同下界都具有无限多个统一正质量块。重块判据是足够回收条件，不能被这样统一强迫。它不排除选择别的 B、特制输入族或完全不同的回收机制。

同一阶段法还有有限交正性的版本：可数 D_j 若每个 `U∩⋂_{i≤j}D_i` 正，阶段 j 从该交取点，所得 C 正且 `C\D_i` 有限、块质量仍趋零。这个可数版本不能外推成 `<b` 或 p 大小定理。

## 5. 连“任意 p 大小塔”也不能统一使用固定块法

第一手先例 Farkas–Soukup 的 §4 明确指出 CH 下每个 tall analytic P-ideal 的 dual 含普通塔；以下给出针对调和理想的自足重建，防止只引用一句存在性而不核接口。

假设 CH，枚举所有无限子集 `X_α (α<ω_1)`。递归构造 `S_α∈I_h`，模有限包含所有较早的 S_β，并包含 X_α 的一个无限 summable 子集 Y_α。这是可行的：α 可数；把已有集合枚举为 S_j（有限个时可重复），逐个选 k_j 使 `μ_h(S_j\k_j)<2^{-j}`，则 `S'=⋃_j(S_j\k_j)` 可和且模有限包含每个 S_j；空前驱时取 S'=∅。再并入稀疏 Y_α 仍在 I_h。这也自足验证这里需要的 P-ideal 性质。设 `T_α=ω\S_α`。它模有限下降，有限交 co-summable，因此有 SFIP。任意无限 P 等于某个 X_α，`P\T_α⊃Y_α` 无限，故整塔无无限 mod-Fin 伪交。

该塔大小 ω_1=p（CH 下经典 p=ω_1）。但权重 `w_n=1/(n+1)` 对所有 T_α 满足 `Σ_{n∉T_α}w_n=μ_h(S_α)<∞`。由 §3.2，使用 Batch3 固定块的提升仍有正 mod-I_h 伪交。

这在 CH 下否定“每个 p 大小塔都可通过该固定块提升保留无伪交”的普遍命题，未否定 `p(I_h)=p`，也未排除专门选取输入族。尤其不能把这种 dual-filter 塔自身当成本题失败族：它甚至有共同 mod-I_h 下界 ω。

## 6. 本轮实际打开的第一手版本与可用界限

“打开全文”表示取得该版本完整 PDF/全文页；“实读范围”列出实际逐行核过的承重部分，不声称每页通读。下列网址均为本轮亲自打开；搜索结果时间不作为论文版本时间。

| 来源与实际版本 | 本轮实读范围 | 能支持什么、不能支持什么 |
| --- | --- | --- |
| Filipów–Kowitz–Kwela, *Characterizing existence of certain ultrafilters*, 作者稿首页 2022-02-22，31页 | §2.6–2.7，PDF pp7–8，Theorem2.9全文证明 | p(I) 定义与本题一致；Fσ 下界 p≤p(I)，证明实际给正 mod-Fin 见证；无 harmonic 等号 |
| Flašková, *Some cardinal invariants related to analytic quotients*, June2011 Budapest，40页 | PDF p8定义、p18区间、pp38–39 Question C/D，p40参考文献 | 2011已报告区间并提出 harmonic 等号问题；不说明2026仍开放，不给本轮矩形构造的原创归属 |
| Navarro Flores, *Topological Ramsey Spaces and Borel Ideals*, 封面January2020，93页 | §4.6印刷pp62–63／PDF pp85–86；本轮另亲看两页截图 | Theorem4.23有等号字面声称，但定义中见证写裸包含，不能直接支付本题mod-I等号；详见下段 |
| Dobrinen–Navarro Flores, arXiv:1911.09225v1，2019-11-21，25页 | 首页版本、摘要及全文检索summable | 这只是v1；出版页确认AML61,1053–1090(2022)、DOI10.1007/s00153-022-00823-9；最终38页全文未取得 |
| Kowitz–Kwela, *Ultrafilters and the Katětov order*, 作者稿首页2024-12-22，20页 | 首页、§2预备定义、全文词项检索pseudointersection | 邻近P-like/ultrafilter定义；未找到该词项不构成全文排除定理，更不证明本题开放 |
| Kowitz–Tryba, *Homogeneity, P-like properties of ideals and orders between ideals*, 出版方开放全文，2025-11-02 online，AML65,151–175(2026) | §2.4定义、其后引用范围、全文词项检索pseudointersection | 明确区别P⁺的mod-Fin和hatP⁺的mod-I；不是本题无条件等号证据 |
| Šupina, *Ideal pseudointersection numbers*, 73页幻灯，首页2020-01-26 | 首页、pp31–47相应p_K/p_KB/p_1-1定义与Fσ陈述 | 搜索显示“8个月前”不是真版本日期；该幻灯的p_K等不等于本题p(I) |
| Šupina, *Pseudointersection numbers, ideal slaloms, topological spaces, and cardinal inequalities*, AML62,87–112(2023)，2022-07-01 online | 出版页摘要与作者目录；SharedIt只返回空短页 | 正式全文本轮仍未取得，不能声称全文核过；摘要对象p_K/cov*不得移用 |
| Farkas–Soukup, *More on cardinal invariants of analytic P-ideals*, 作者全文15页；DML核CMUC50(2),281–295(2009) | §1对象、§4 pp7–8全文，含CH说明、Lemma4.1与Theorem4.2 | 支付dual内普通塔的先例与§5条件反例来源；不是固定正商p(I_h)的等号 |
| Brendle–Farkas–Verner, arXiv:1605.04735v1，2016-05-16，46页 | §1–2定义、§4 Theorem4.2及Lemma4.7/Cor4.8–4.9，pp15–18 | <b生成滤子meager；σ-centered保存结论的见证域是dual内部，不能当成正商阈值 |

第一手 URL：

- https://mat.ug.edu.pl/~akwela/papers/Characterizing_existence_of_certain_ultrafilters.pdf
- https://home.zcu.cz/~blobner/research/Budapest11.pdf
- https://cs.du.edu/dobrinen/Tesis_SoniaNavarroFlores.pdf
- https://arxiv.org/abs/1911.09225 及 https://arxiv.org/pdf/1911.09225
- https://link.springer.com/article/10.1007/s00153-022-00823-9
- https://mat.ug.edu.pl/~akwela/papers/Ultrafilters_and_the_Katetov_order.pdf
- https://link.springer.com/article/10.1007/s00153-025-00994-1
- https://www.winterschool.eu/files/1249-Ideal_pseudointersection_numbers.pdf
- https://link.springer.com/article/10.1007/s00153-022-00832-8
- https://umv.science.upjs.sk/supina/papers.html
- https://math.bme.hu/~bfarkas/more-card-inv-anal-p-id.pdf
- https://dml.cz/handle/10338.dmlcz/133434
- https://arxiv.org/pdf/1605.04735

Navarro Flores版本的定义问题本轮有更直接的检查：若真按裸包含理解，`{ω\n:n∈ω}` 有 I⁺-FIP 但没有任何非空实际交，故 `p_I≤ω`，与该页声称 Fσ 时 `p_I=p` 冲突。因此应把这里视为必须澄清的符号/定义接口，既不能未经更正就引作等号证明，也不能仅凭此判整篇论文或作者意图错误。即使改成mod-I，所给上界一句“正集无限”还欠有限交正性与见证回收。

访问失败：作者2019/2022页面给出的 `https://rdcu.be/cI4k2` 本轮工具报告不可访问；Šupina作者目录给的 `https://rdcu.be/cQPbX` 只返回3行空短页，未取得正文。没有登录、绕过访问墙或把第三方全文当第一手最终版。

补充先例的实际警示：Brendle–Farkas–Verner Theorem4.2使 `p<b` 时任何 p 大小族生成的滤子都meager。因此不能简单要求首选输入族是nonmeager来回收等号；那会避开恰需解决的区域。Meager也不自动推出可被某个summable dual包含，本笔记未声称这种未证转换。

## 7. 查询覆盖与实际剩余

本轮使用两种web搜索引擎。system1先以730/1460日新近窗口核近期来源，随后以3650日窗口补充；窗口只是搜索过滤，不修改实际论文日期。主要原样查询为：

```text
"p(I)" "summable" pseudointersection
"harmonic ideal" "pseudointersection"
"Ideals related to topological Ramsey spaces"
"pseudointersection" "Fσ" "ideal" equality
"Ramsey degrees of ultrafilters" Dobrinen Navarro pdf 2022
"pseudointersection" "summable ideal" "b"
"p(I)" "Fσ" "b" ideal
"Ideals related to topological Ramsey spaces" pdf
"pseudointersection" "summable" "tower" -site:academia.edu -site:researchgate.net
"p(I" "Fσ" ideal -site:academia.edu
"pseudointersection numbers, ideal slaloms" pdf
"More on cardinal invariants of analytic P-ideals" pdf
"Towers in filters, cardinal invariants" pdf arxiv
site:math.bme.hu/~bfarkas "towers"
site:umv.science.upjs.sk/supina "Pseudointersection numbers"
```

没有取得可支付本题无条件精确值的新一手证明。没有检索命中不是学界开放性证据；不确认任何局部引理原创性。实质下一步为：(i)非作者核本轮局部接口的准确冻结版本；(ii)专门设计p大小输入族及适应编码，并先运行§2.1所列反例试验；(iii)取得2022最终全文或准确公开的 *Ideals related to topological Ramsey spaces* 稿本，澄清同名定义；(iv)若换走b下界或forcing线，完整支付其额外量词及模型义务。
