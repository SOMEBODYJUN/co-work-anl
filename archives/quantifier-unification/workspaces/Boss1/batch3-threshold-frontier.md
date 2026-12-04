# Batch 3：harmonic 正商阈值的来源追踪与下一条精确义务

日期：2026-12-04（UTC）。本文仅新增研究笔记，不修改已冻结 batch2、不写正式 state、registry 或 edge，不提交、不推送。

## 1. 本次确认的边界

固定

```text
μ_h(A)=Σ_{k∈A}1/(k+1),  I_h={A⊆ω:μ_h(A)<∞}。
p(I_h)=min{|A|:A⊆I_h⁺，所有有限交I_h-positive，
                    且不存在B∈I_h⁺使∀A∈A B\A∈I_h}。
```

这正是 Filipów–Kowitz–Kwela 的 §2.6–2.7 定义，不是 dual filter 内的 mod-Fin 伪交数，也不是由 Katětov-order 定义的 `p_K(I)`。

本轮可以支付的数学界为

```text
p ≤ p(I_h) ≤ b。
```

下界有已实读第一手研究论文中的完整证明。上界在作者原始2011幻灯中明确报告；本轮数学线已经另行重建自足证明并保存为 `batch3-threshold-construction.md`，本文逐步检查后未发现漏洞。故 **harmonic 上界证明已经支付，不再列数学欠项**。

目前没有核实无条件 `p(I_h)=p`、`p(I_h)=b` 或某种严格分离的有效一手定理。这里记录的是 **本次研究还未支付的等号/分离义务**，不作“2026整个学界仍未解决”的结论。

## 2. 第一手来源链：明确到所读版本

### 2.1 定义与下界：已有完整书面证明

Rafał Filipów、Krzysztof Kowitz、Adam Kwela，*Characterizing existence of certain ultrafilters*，APAL 173 (2022), article 103157，DOI `10.1016/j.apal.2022.103157`。

实读作者稿首页日期 2022-02-22：

- 作者稿 p.7，§2.6–2.7：`I⁺`-FIP、`I⁺` 的 mod-I 伪交和 `p(I)` 的精确定义。
- 作者稿 p.8，**Theorem 2.9**：每个 Fσ 理想满足 `p≤p(I)`；原文的 σ-centered 构造实际给出 mod-Fin 的正伪交。
- 这一节没有给出 harmonic 等号。

https://mat.ug.edu.pl/~akwela/papers/Characterizing_existence_of_certain_ultrafilters.pdf

### 2.2 harmonic 上界的最接近已核归属

Jana Flašková，*Some cardinal invariants related to analytic quotients*，June 2011，Budapest。已从作者机构主页的报告链接进入原始 PDF，非只依赖第三方文字转录：

- PDF第8页：采用全部有限交 I-positive、见证 mod-I 的 `p(I)`。
- PDF第18页：对 Fσ P-ideals 直接报告 `p≤p(I)≤b≤a(I)`。
- PDF第38–39页：**Question C** 明问 `p(I_{1/n})=p?`。
- PDF第39页：**Question D** 问某个 Fσ 理想能否一致地满足 `p(I)>p`。

https://home.zcu.cz/~blobner/research/Budapest11.pdf

来源导航：https://home.zcu.cz/~blobner/english/index.html

该页将界归结为结合 Farkas–Soukup 与 Brendle 的结果，但没有逐项指明 `p(I)≤b` 的原始证明者，也没有完整证明。因此可以归属为“Flašková2011已报告的界”，**不能把本轮矩形证明冒充她原来的证明，不能仅据此把上界独家归给Brendle或Farkas–Soukup**。

本次未追到同一上界的更早完整出版证明。这个剩余只是沿革/引用完整性，已不阻塞使用本轮自足证明。

### 2.3 一个相似但模型不同的完整证明

Balcar、Doucha、Hrušák，*Base Tree Property*，作者稿 **Proposition 4.1，pp.9–11**，证明

```text
t((c₀⁺\ℓ¹,≤*))=t。
```

其中 p.10 的中间步骤用一个无界函数族编码求和序列，得到该 **序列偏序** 的塔数不超过 `b`。该节的对象是全部 summable ideals 按反包含排列的偏序，不是固定 `P(ω)/I_h`；没有提供从任意 mod-I_h 正下界回收到该序列偏序下界的桥，不能据它给本题等号。

https://www.matmor.unam.mx/~michael/preprints_files/base_tree_property.pdf

### 2.4 2020 thesis 等号声称没有消除本题的核验义务

Sonia Navarro Flores，*Topological Ramsey Spaces and Borel Ideals*，首页 January 2020，§4.6印刷pp.62–63/PDF第85–86页。Theorem4.23写Fσ/TRS理想有 `p_I=p`，但本批实读截图中的伪交定义写裸 `Y⊂X`，塔用 `⊂_I`；上界只用一句“正集都是无限集”。目前没有完成有效的定义更正及无条件上界桥，不能引用其字面声称支付本题。

https://cs.du.edu/dobrinen/Tesis_SoniaNavarroFlores.pdf

注意该PDF封面日期和导师主页写的PhD年份不同；这里只按所读PDF版本命名，不从文件名推断论文最终学位版本。

相关 Dobrinen–Navarro Flores 2022文章最终出版信息已核：AML61,1053–1090，DOI `10.1007/s00153-022-00823-9`。其公开 arXiv v1 是25页，未含 summable 词项；最终38页全文当前未取得，不能把v1当最终全文。作者合法SharedIt链接 `https://rdcu.be/cI4k2` 在本次读取中遇机器人验证墙，未绕过，故最终版内容保留未核。

https://link.springer.com/article/10.1007/s00153-022-00823-9

作者研究页另将 Dobrinen–Hrušák–Navarro Flores，*Ideals related to topological Ramsey spaces* 列在准备中；Dobrinen机构存放的 January2024 CV，PDF第11页 **In Progress/Preparation** 同样列该题。它们只证明该版本列有一项计划，不证明2026仍在准备，更不证明本题已解或未解。

https://cs.du.edu/dobrinen/research.html

https://math.nd.edu/assets/558766/fullsize/cvwithpublications_dobrinen_january2024.pdf

## 3. 对本轮上界证明的逐步复核

已实读 `batch3-threshold-construction.md`，核对以下承重点：

1. `ρ(i,j)=2ⁱ(2j+1)−1` 为双射，每行 `R_i` 的调和质量为无穷。
2. `T_n=⋃_{i≥n}R_i` 的要求迫使共同正伪交 `B` 在所有行尾仍有无限质量，并且在每个固定行中只有有限质量。
3. `Q(n,m)={ρ(i,j):n≤i<m,j<m}` 递增穷尽 `T_n`。`C_f=⋃_nQ(n,f(n))` 每个固定行只占有限个点，所以 `A_f=ω\C_f` 和全部尾行集具有 I_h⁺-FIP。
4. 可定义 `g_B(n)=min{m>n:μ_h(B∩Q(n,m))>1}`。该定义只用行尾质量∞，没有假设每行具有统一的正质量下界。
5. 对固定f，mod-I_h误差 `E_f=B∩C_f` 可和，故其行尾质量 `μ_h(E_f∩T_n)→0`。凡 `f(n)≥g_B(n)`，该行尾误差却大于1；因此 `f(n)<g_B(n)`最终成立。
6. 得到同一个 `g_B` 支配全部输入函数，和大小b的无界族矛盾。各f的最终起点允许不同，量词无问题；矩形可以重叠，证明未把重叠质量错误相加。

因此这份自足证明已足以复核 harmonic 上界；其中不等式是已知界，不主张全球原创性。

## 4. 为什么下一步恰在 p<b 的区域

若 `p=b`，已经支付的双边界立即给出 `p(I_h)=p=b`。因此下一步真正缺少的是在可能的 `p<b` 情形确定中间值。

当前矩形族证明把共同正伪交变成 **输入函数族的最终上界**。按照b的定义，在 `p<b` 时每个大小p的函数族均有最终上界。因此直接把大小b的无界族换成大小p的任意族，会失去最后的矛盾；不能把经典 `p=t` 当作修补这一步的理由。

一个可直接派工的准确数学目标是：

> 给定经典 `⊆*` 塔或SFIP失败族 `F`，`|F|=p`，构造 `A_F⊆I_h⁺`，`|A_F|≤p`，证明其所有有限交I_h-positive；并构造回收过程，使任何 `A_F` 的mod-I_h正共同下界产生原 `F` 的无限mod-Fin伪交。

若此目标在ZFC完成，结合下界即可得 `p(I_h)=p`。若该特定转换做不成，不等于等号假，也不等于独立性；必须另造具有精确模型说明的严格分离证据。

## 5. 朴素块提升的具体失败：待审的局部障碍

下面给出一个可逐式检查的反例，说明不能仅靠“每个正集无限”或“把索引集换为固定有限块的并”来支付回收桥。它不否定上一节对某个特定p大小族的更精细构造。

在索引空间ω上取 `F=I_h*={ω\S:S∈I_h}`。所有有限交的补集仍在I_h，故每个有限交无限。此族没有无限mod-Fin伪交：对任意无限P，稀疏选无限 `S⊆P` 使 `Σ_{n∈S}1/(n+1)<∞`，则 `ω\S∈F`，但 `P\(ω\S)=S` 无限。这里 `|F|=c`，没有声称它有p大小子族仍保持这一性质。

在目标ω中递归选两两不交有限块 `H_n`，全部位于充分远的尾部，满足

```text
1≤μ_h(H_n)≤2，且 max_{k∈H_n}1/(k+1)≤2^{−n}。
```

这可以做到，因为任意尾部的调和和发散且单点权重趋零。在每块中取有限 `B_n⊆H_n`，用累加首次超过阈值选取，使

```text
1/(n+1) ≤ μ_h(B_n) ≤ 1/(n+1)+2^{−n}。
```

令 `B=⋃_nB_n`，则 `μ_h(B)=∞`。把索引集A提升为

```text
L(A)=⋃_{n∈A}H_n。
```

`L[F]` 的每个有限交仍正，因为其索引交无限且每个H_n质量至少1。然而若 `A=ω\S∈F`，则

```text
μ_h(B\L(A))=Σ_{n∈S}μ_h(B_n)
            ≤Σ_{n∈S}1/(n+1)+Σ_n2^{−n}<∞。
```

所以同一个正B是整个 `L[F]` 的mod-I_h伪交，虽然原索引族无无限mod-Fin伪交。**块提升并不普遍保留“无伪交”**；必须支付一个专门的见证回收定理，才能将经典p阈值搬到本题。

上述局部障碍是本轮重建论证，尚未正式freeze或独立复核，不声称首创。

## 6. 检索覆盖及明确未覆盖部分

本次进行了两种搜索引擎的交叉检索，并用研究全文索引补充正文可能未入题目/摘要的情况。使用的核心检索组合包括：

```text
"p(I)" + summable / Fσ / P-ideals / Brendle
"pseudointersection number" + "summable ideal" / equality
"pseudointersection" + summable + bounding / consistent / 2025 / 2026
"tower number" + "summable ideal"
"Ideals related to topological Ramsey spaces"
```

较新邻近来源的实读/排除结果：

| 来源版本 | 实际覆盖 | 本题可用界限 |
| --- | --- | --- |
| Kowitz–Kwela，作者稿2024-12-22，2025出版 *Ultrafilters and the Katětov order* | 已打开作者全文；§2.3区分P⁺和hatP⁺；全文检索没有“pseudointersection number” | 没有取得harmonic阈值等号证明，不能因它讨论P-like性质就移用 |
| Kowitz–Tryba，2025-11-02在线/AML65(2026),151–175，*Homogeneity, P-like properties of ideals and orders between ideals* | 已打开出版方全文；§2.4区分P⁺/hatP⁺；正文中未见pseudointersection词项 | 可核对记号，未提供本题p(I_h)值 |
| Šupina，2023 *Pseudointersection numbers, ideal slaloms, topological spaces, and cardinal inequalities* | 已核作者目录、摘要及所用p_K/cov*类型；正式全文本次未取得 | 同名不变量不能据标题当成本题答案；不宣称已核其全文 |
| Balcar–Doucha–Hrušák，*Base Tree Property* | 已实读§4.2/Proposition4.1全文证明 | 是求和序列/全部求和理想的偏序，模型不同 |
| Dobrinen–Navarro Flores，2022最终版 | 只取得公开出版信息、参考文献和arXiv v1，最终全文受限 | 未核最终新增内容，不用它否定或确认thesis等号 |

上述第一、第二来源：

https://mat.ug.edu.pl/~akwela/papers/Ultrafilters_and_the_Katetov_order.pdf

https://link.springer.com/article/10.1007/s00153-025-00994-1

Šupina作者目录：https://umv.science.upjs.sk/supina/papers.html

搜索中出现第三方开放问题聚合页和自动摘要，没有把它们用作“截至2026仍开放”的证据。搜索引擎没有返回新定理不构成证明；网页的抓取时间、文件上传时间和论文实际版本日期也不混同。

## 7. 可执行交接

下一轮数学工作只支付第4节的见证回收桥，或者给出这一精确桥的反例；先核第5节的朴素块提升障碍，避免重复无效推导。文献工作则优先取得Dobrinen–Navarro Flores的2022最终全文，或可公开读取的 *Ideals related to topological Ramsey spaces* 准确稿本，定位Fσ/求和理想的定义与上界论证。

停止条件清楚：取得有效的ZFC等号证明、具有完整假设的严格分离模型，或者把具体拟用桥证伪并保留已付区间。没有其中任一项时，研究状态就是“精确阈值未核定”，不能升级成任何一般等号或当前公开开放性声明。
