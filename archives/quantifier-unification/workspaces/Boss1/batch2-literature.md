# Batch 2：Fσ 正伪交、密度零反例与求和理想的文献界限

核验日期：2026-12-04（UTC）。本次只写本文，不写共享 registry、state 或 edge，不提交、不推送。

## 1. 可以直接采用的结论

1. 对标准真理想 `Fin⊆I⊊P(ω)`，若 `I=Fin(φ)`，其中 `φ` 为下半连续次测度，则每个可数 `I⁺`-有限交族有一个 **I-positive 且模有限** 的共同伪交。这是已知的 `Fσ ⇒ P⁺`，不是本研究的原创定理。
2. 因而正商偏序 `(I⁺,⊆_I)` 是 σ-closed；不能把这个结论写成裸包含偏序 `(I⁺,⊆)` 是 σ-closed。
3. 对密度零理想 `Z₀`，下降族 `A_n=2ⁿω` 所有有限交都有正自然密度，但每个模 `Z₀` 的共同下界都属于 `Z₀`。这给出明确的可数闭性失败，不依赖 forcing 扩张。
4. harmonic summable ideal 的 **mod-I 正伪交失败基数** 与文献 `p(I)` 的定义可以精确对齐；已经找到原文证明的界为 `p≤p(I)`。另找到作者原始 2011 幻灯报告 `p≤p(I)≤b`（对 Fσ P-ideals）以及明确的历史问题 `p(I_{1/n})=p?`。本次没有核实该问题到 2026 年的最终状态，不能写成“当前公开未解决”。

## 2. 定义和量词必须固定

采用 ZFC。`I` 是 `ω` 上包含所有有限集的真理想，`I⁺=P(ω)\I`。

```text
B⊆*A   ⇔ B\A∈Fin;
B⊆_I A ⇔ B\A∈I.
```

`(A_n:n<ω)` 有 `I⁺`-有限交性质，指每个有限非空 `u⊆ω` 都满足 `⋂_{i∈u}A_i∉I`。单个 `A_n∉I` 不够。

本批分开两种条件：

- `P⁺`：每个按实际包含下降的 `I`-positive 序列，有 `I`-positive 的模有限伪交。
- `P⁺(I)`：上述结论只要求模 `I` 伪交。它等价于正商偏序的 σ-closed，且一般严格弱于 `P⁺`。

Hrušák–Verner 的 Definition 1.5（印刷 p.446；PDF 第 2 页）用的是第一种。Filipów–Kowitz–Kwela 的 §2.6、Proposition 2.6（作者稿 pp.7–8）明确区分两种，并用 `Fin²` 说明严格性。对一般理想，不能由商 σ-closed 自动推出 `P⁺`。

## 3. Fσ 的精确先例及可直接复核的证明

### 3.1 已打开原文的最近直接先例

Michael Hrušák、Jonathan L. Verner，*Adding ultrafilters by definable quotients*，Rendiconti del Circolo Matematico di Palermo **60** (2011), 445–454，DOI `10.1007/s12215-011-0064-0`。

- Definition 1.2–1.3 与 Theorem 1.4：印刷 p.446；PDF 第 2 页。`Fσ` 理想恰为 `Fin(μ)`，归功 Mazur。
- **Observation 2.2 (Just–Krawczyk)**：印刷 **p.448；PDF 第 4 页**。结论为 `Fσ ⇒ P(ω)/I σ-closed`，并明确给出更强的 `P⁺`。正文证明选有限 `a_n⊆A_n`、`μ(a_n)≥n` 后取并。
- 原文参考文献 [10] 归到 Just–Krawczyk 1984，参考文献 [14] 归到 Mazur 1991。

作者机构 PDF（本次已全文打开）：

https://www.matmor.unam.mx/~michael/reprints_files/hrusak-verner.pdf

另一个已打开的一手研究论文稿：M. Hrušák、D. Meza-Alcántara、E. Thümmel、C. Uzcátegui，*Ramsey type properties of ideals*，作者稿 **Lemma 3.3，p.5/PDF 第 5 页**，再次完整证明 `Fσ ⇒ P⁺`，同样用有限块。最终期刊为 APAL **168** (2017), 2022–2049，DOI `10.1016/j.apal.2017.06.001`。本文编号/页码以实读作者稿为准，不冒称最终版页码。

https://www.matmor.unam.mx/~michael/preprints_files/ramsey3.pdf

### 3.2 本批完整证明：可数有限交族给模有限正伪交

假设 `I=Fin(φ)={A:φ(A)<∞}`，`φ(∅)=0`，`φ` 单调、有限次可加，且

```text
φ(A)=lim_m φ(A∩[0,m));
φ({k})<∞  (k<ω);
φ(ω)=∞.
```

最后两个条件保证 `Fin⊆I` 和真性。标准理想定义已含这些要求；若允许单点次测度为无穷，则本结论的该证明不能原样使用。

令 `C_n=⋂_{i≤n}A_i`。由有限交正性 `φ(C_n)=∞`。递归选界 `m_n` 和有限集

```text
F_n⊆C_n\[0,m_n),  φ(F_n)>n,
m_{n+1}>max F_n.
```

可选性：`φ(C_n\[0,m_n))=∞`，否则用有限次可加性加上有限前缀的有限次测度将推出 `φ(C_n)<∞`；再由下半连续性得到所需有限块。

置 `B=⋃_n F_n`。对每个 `n`，`φ(B)≥φ(F_n)>n`，故 `φ(B)=∞`、`B∈I⁺`。固定 `i` 后，所有 `n≥i` 均有 `F_n⊆C_n⊆A_i`，所以

```text
B\A_i⊆⋃_{n<i}F_n∈Fin.
```

因此 `∀i B⊆*A_i`。这比模 `I` 伪交强，并且 `B` 是原 `ω` 内的实际集合。

### 3.3 商 σ-closed 的接口

若 `A_{n+1}⊆_I A_n` 且各 `A_n∈I⁺`，则对 `i≤n`，`A_n\A_i∈I`；因此 `C_n=⋂_{i≤n}A_i` 与 `A_n` 只差一个 `I`-small 集，从而 `C_n∈I⁺`。套用上证得到 `B⊆*C_n⊆A_n`，所以 `[B]_I` 是所有 `[A_n]_I` 的非零共同下界。

对照：裸包含序中 `A_n=ω\n` 是下降正集链，但实际共同交为空；即使 `I=Fin`，`(I⁺,⊆)` 也不 σ-closed。Forcing 等价不能把一种呈现的逐链闭性无条件搬到另一种呈现。

### 3.4 更早来源的精确核验限度

Winfried Just、Adam Krawczyk，*On certain Boolean algebras P(ω)/I*，Trans. AMS **285** (1984), 411–429，DOI `10.1090/S0002-9947-1984-0748847-1`。本次打开了作者 Adam Krawczyk 上传的原论文全文转写：**Lemma 1.2，印刷 p.415，证明 p.416**，对 I-regular 三列给出一个 `d`，满足上下界的模有限关系，并保留两侧 I-positive 差集；这是强于所需的饱和性插值先例。`P⁺` 的现代名称和有限块次测度形式不应伪称该文原文措辞。可安全直接引用 Observation 2.2 的准确归属。

https://www.researchgate.net/publication/243079836_On_certain_Boolean_algebras_I

Krzysztof Mazur，*Fσ-ideals and ω₁ω₁*-gaps in the Boolean algebras P(ω)/I*，Fundamenta Mathematicae **138** (1991), 103–111，DOI `10.4064/fm-138-2-103-111`。出版方目录已打开；多个已实读研究原文把表征定位到 **Lemma 1.2**。但是本次原始 PDF 下载失败，故 **未亲核 Mazur 的 Lemma 1.2 原文和其精确印刷页码**。正式来源目前用已实读 Hrušák–Verner Theorem 1.4；不把“1991 原文已逐页复核”写入证据。

https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/138/2/107241/f-ideals-and-1-1-gaps-in-the-boolean-algebras-i

## 4. 密度零理想：精确反例与证明

定义上自然密度

```text
d̄(B)=limsup_{m→∞}|B∩[0,m)|/m,
Z₀={B⊆ω:d̄(B)=0}.
```

因为计数比非负，这与“自然密度存在且等于零”的理想相同。`Z₀`-positive 是 `d̄(B)>0`，不要求自然密度存在。

取 `A_n={k:2ⁿ|k}`（`0` 是否纳入无影响）。`A_{n+1}⊆A_n`、`d(A_n)=2⁻ⁿ`，每个非空有限 `u` 有

```text
⋂_{n∈u}A_n=A_max(u),  d(⋂_{n∈u}A_n)=2^{-max(u)}>0.
```

若 `B\A_n∈Z₀` 对所有 `n`，则由逐前缀计数不等式

```text
|B∩[0,m)|≤|(B\A_n)∩[0,m)|+|A_n∩[0,m)|,
```

得 `d̄(B)≤d̄(B\A_n)+d(A_n)=2⁻ⁿ`。令 `n→∞`，`d̄(B)=0`，所以 `B∈Z₀`。因此没有正的 mod-`Z₀` 共同下界，更没有正的 mod-Fin 伪交，`(Z₀⁺,⊆_{Z₀})` 不 σ-closed。

这个具体倍数族的逐式证明由本批直接核算；本次没有找到并逐页确认“同一个 2ⁿ 倍数例”的最早出版出处，不主张例子的原创性或历史首创。

按 §5 中 `p(I)` 的定义可进一步得 **`p(Z₀)=ω`**：上例给 `≤ω`，任意有限 `I⁺`-有限交族的实际有限交就是正共同下界，故不能有限失败。

本反例只否定“所有有限交正 ⇒ 正共同下界”的可数推广。它没有证明该族对应的主下集都是稠密，也没有仅靠不 σ-closed 就否定一切可数稠密开集交结论。

## 5. harmonic summable ideal：定义对齐、已付界与未付义务

设 `I_h={A⊆ω:Σ_{k∈A}1/(k+1)<∞}`，这是标准 harmonic summable ideal。使用 `1/k` 并从正整数起算仅差索引平移。

### 5.1 精确匹配的 p(I) 定义与一手书面证明

Rafał Filipów、Krzysztof Kowitz、Adam Kwela，*Characterizing existence of certain ultrafilters*，APAL **173** (2022), article 103157，DOI `10.1016/j.apal.2022.103157`。本次实读作者稿（首页日期 2022-02-22）：

- §2.6、§2.7、Proposition 2.7：作者稿 **p.7**；伪交是 `B∈I⁺` 且 `B\A∈I` 对所有 `A∈A`；输入是全部有限交 I-positive。
- 约定 `p(I)=min({失败族大小}∪{c⁺})`，所以若根本无失败族（如 maximal ideal）值为 `c⁺`。
- **Theorem 2.9，作者稿 p.8**：每个 Fσ ideal 有 `p≤p(I)`。证明用 σ-centered 有限条件 forcing 与 Bell 定理，实际得到更强的 `B\A` 有限。

https://mat.ug.edu.pl/~akwela/papers/Characterizing_existence_of_certain_ultrafilters.pdf

故本题要求的 mod-I 失败基数就是此 `p(I_h)`，可以引用 `p≤p(I_h)`。这不是“输入只 SFIP 为无限”或“伪交只要求无限”的其他同名不变量。

### 5.2 作者原始 2011 幻灯中的明确问题

Jana Flašková，*Some cardinal invariants related to analytic quotients*，Infinite and finite sets，Budapest，June 2011。已从作者主页链接打开原始幻灯 PDF，并截图核对：

- PDF 第 **8 页**：`p(I)` 的输入和模 I 伪交定义，与上节一致。
- PDF 第 **18 页**：对 Fσ P-ideals 报告 `p≤p(I)≤b≤a(I)`；其中上界 `p(I)≤b` 在该页只有报告，没有完整证明。
- PDF 第 **38–39 页，Question C**：明确问 `p(I_{1/n})=p?`。
- PDF 第 **39 页，Question D**：问是否存在 Fσ ideal I 使 `p(I)>p` 一致。

https://home.zcu.cz/~blobner/research/Budapest11.pdf

作者主页对该报告的链接可验证来源：

https://home.zcu.cz/~blobner/english/index.html

据此可以准确登记 **“2011 作者原文提出的问题 + 当前核验义务”**。目前不能将“本次未搜到后续解答”提升为“2026 仍开放”；若正式登记 `p≤p(I_h)≤b`，下界已有完整原文证明，上界还须追到证明或自己补全并独立复核。若 `p=b`，该报告的界会迫使等号，但本次不把该条件推论误写为无条件 ZFC 等号。

### 5.3 一个不能直接采用的 p_I=p 来源

Sonia Navarro Flores，*Topological Ramsey Spaces and Borel Ideals*，博士论文，January 2020，§4.6 印刷 **pp.62–63/PDF 第85–86页**，Theorem 4.23 写 Fσ 或 TRS ideal 有 `p_I=p`，Question 4.27 问 summable ideal 的 `p_I=t_I`。

https://cs.du.edu/dobrinen/Tesis_SoniaNavarroFlores.pdf

本次已截图核查而非仅信搜索摘录。这里存在需澄清的文字问题：印刷 p.62 把伪交写为 `Y⊂X`，没有 `*` 或 `I`；tower 却用 `⊂_I`，并写 `p_I<t_I`。按裸包含的字面定义，正集尾链立刻给可数失败，与下一页 Theorem 4.23 冲突。其上界证明仅称“每个 I-positive 集无限”，也没有展示把经典 p 的失败族变成全部有限交 I-positive、并回收 mod-I 见证的桥。故当前只把此作为 **定义/排印及证明需核验线索**，不能靠它给本题无条件等号盖章。

相关 Dobrinen–Navarro Flores 论文 *Ramsey degrees of ultrafilters, pseudointersection numbers, and the tools of topological Ramsey spaces*，arXiv:1911.09225 的已打开 v1 中没有 summable 词项；它证明指定 Ramsey forcing 类别的结果，不能由论文标题替代本理想的适用性检查。

https://arxiv.org/pdf/1911.09225

## 6. 原创性与登记资格是两个判断

`problem.md` 的限制是不可把标准 A/B/C 模式登记成**原创结果**。它不蕴含“已知结论不得作为知识对象存在”。本仓 `research/agent-design/README.md` 的中间结果表允许可复用局部引理、精确反例、开放义务进入正式正文；`HYPEREDGE_WORKFLOW.md` §7 要求完整 `sources`、精确 `body/evidence`、范围和复核。没有要求每个知识对象都是原创。

可准备的对象/边：

```text
[Fσ 标准理想 + Mazur 次测度表征]
     ⇒ [可数 I⁺-有限交族具有 I⁺ 的 mod-Fin 伪交]
     ⇒ [正商 (I⁺,⊆_I) σ-closed]

[Z₀ 定义 + 2ⁿω 的密度计算]
     ⇒ [可数正有限交族无正 mod-Z₀ 下界]
     ⇒ [该正商不 σ-closed；p(Z₀)=ω]
```

应标 `known / attributed` 的来源属性，并明确本批贡献是适用性核对、完整证明与研究图连接；`proved` 只表示相应数学正文已经支付，不能暗示新颖性。需要登记时依正常的准确字节 freeze、非作者复核、promote/register 流程；本文自身没有完成正式登记。

## 7. 下次可接续的明确义务

1. 获取 Mazur 1991 原始 PDF，核 Lemma 1.2 的原词、条件和页码；不阻塞本批用已实读 2011 证明登记已知结果。
2. 对 `p(I_h)` 固定 §5.1 的 mod-I 正伪交定义；追回 2011 `p(I_h)≤b` 的完整证明，并查 Question C 后续进展。
3. 澄清 2020 thesis §4.6 的符号及 Theorem 4.23 上界证明；不能凭这一个有歧义的来源宣布 `p(I_h)=p`。
4. 两条本批有限/可数结果已可送独立核验；一般临界基数等号保留为未付义务，不称已证明，也不靠搜索空结果称公开未解。
