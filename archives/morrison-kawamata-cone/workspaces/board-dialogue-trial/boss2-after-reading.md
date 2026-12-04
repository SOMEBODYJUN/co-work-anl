# Boss2 听后尝试：从真实商的范数到完整有效多截面代数

日期：2026-12-03（America/Los_Angeles）。身份：恢复 Boss2 材料的试验听者，不是原 Boss2 Main 的继续发布。

本次保持 `boss2-before-reading.md` 不变；其冻结 SHA-256 为 `d064c813812aa0adf981198e8806fd4518726b688af5222a52e5aaa55429ac62`。没有修改真实 journal、RUN、registry 或公屏，也没有提交 Git。

## 1. 我原来不知道什么，这次实际读到了什么

听前我选择的开放命题是 F₀：任意维射影 Q-factorial canonical、Cartier K∼0、q=0 的 X 上，每个有限实际有效 Cartier 列表的完整多截面代数有限生成。第一道压力测试是有效非大 nef D 和有效 ample H 的双分次 R_X(D,H)。听前我知道 Boss2 的 F⇒geography 与 F+实际覆盖⇒全模型包，却没有一条已写清的、把这个完整代数问题穿过一个实际有限商的接口。

本次先执行

```text
python work.py research board ultimate-boss2-20261129 --show
```

得到同存档公屏入口，读其 README，再分别全文读两篇完整 research-programme，没有以专题短报代替。两篇的实际 SHA 与指定版本一致：

| 报告 | SHA-256 |
|---|---|
| `board/reports/2026-12-03-boss1-research-programme.md` | `e32a73e3fa70c39be1d448a4eea21373bba0e5f0eef04d891c8d8b7f8d7fe3d2` |
| `board/reports/2026-12-03-boss4-research-programme.md` | `d900590bbe25a3762d03da0c1df151e96fc1a0975d746f537d511aa356e02b4b` |

Boss1 的三维双轴和四维同轴给数值效性，尚不是我的高维、完整多分次生成问题；其一般 operator 定理也保留有效 good models 和实际泛纤维覆盖两项前提。Boss4 的有理闭 movable 落室定理只在三维，而且我的第一道测试 D 已在原模型 nef，故它没有支付这道测试。低度曲线和零 Chern 体积尾另有价值，但我没有把其端点论证移作高维 abundance。

我实际选的是另一个接头：

- **Boss4 的正机制：** 实际数值平凡有限群 G 的商 q:X→Y 满足实际除子范数恒等式 q* q_*E=Σ_g g_*E。除子分歧给真实非零标准边界 Δ_Y，不能另选边界来套定理。
- **Boss1 的限制：** 数值不变、线丛不变、可线性化、实际下降及各次数字符不是同一件事。联合 theta 例中两个各自不交换的提升可以在总张量上相消。它提示我必须证明完整环上的群作用，不能用“格子对应”替代。

沿引用读原正文后，我完成下面的有限商代数引理和两个检验。它是从报告想到的用途；不主张这条标准代数后果的原创优先权，尚未由另一个作者审查。

## 2. 本次推导的准确结论

对正规整射影 Z，仍用听前的绝对性质 F：对每个有限实际有效 Cartier 列表，完整 N^s 分次 C-代数按其原乘法有限生成。

**引理（数值平凡有限商的 F 传递）。** 设 X 为复射影正规 Q-factorial 簇，G 是实际有限正则自同构群，Y=X/G、q:X→Y。假设：

1. G 在 N¹(X)_R 上作用平凡；
2. X 上每个数值平凡 Cartier 线丛都是挠线丛。

则 Y 为 Q-factorial，且
\[
                         F(X)\quad\Longleftrightarrow\quad F(Y).       \tag{1}
\]
引理不要求 Picard 数二、K 平凡或分歧。canonical 且 q(X)=0 的听前核心满足条件 2；要利用 Boss4 的非零边界路线，才另外需要其秩二与除子分歧条件。

还有比性质 F 更贴近当前测试的逐列表结论：给定实际有效 Cartier E₁,…,E_s 在 X 上，存在整数 m,k>0，令
\[
 D_i=km\,q_*E_i\quad\text{为 Y 上实际有效 Cartier 除子},
 \qquad a=km|G|,
\]
则 q*D_i∼aE_i 为实际整线性等价，而且
\[
 R_X(E_1,\ldots,E_s)\text{ 有限生成}
 \quad\Longleftrightarrow\quad
 R_Y(D_1,\ldots,D_s)\text{ 有限生成}.                         \tag{2}
\]
这不是仅比较 Hilbert 函数、数值支撑或一次 Veronese；下面恢复所有次数。

## 3. 证明：先取得实际的线性等价

Boss4 正文 §2 的局部范数证明给出 Y 的 Q-factorial 性：在有限纤维的半局部邻域，把楼下 Weil 除子拉到 X 并清 Cartier 指数，其局部方程的域范数使楼下一个正倍数 Cartier。因此可以选同一个 m，使所有 m q_*E_i 都 Cartier 且实际有效。

记 d=|G|。由原文 §3 的**实际**范数等式和条件 1，
\[
 q^*(m q_*E_i)=m\sum_g g_*E_i\equiv mdE_i .                  \tag{3}
\]
两边现在都是 Cartier 除子。条件 2 使其差的线丛挠；对这个有限列表选一个共同 k 杀掉这些挠类，便得
\[
                         q^*D_i\sim aE_i.                  \tag{4}
\]
对每个 i 固定实现 (4) 的有理函数。其各次乘幂给相容的多分次环同构：在 n 次乘以相应函数的 ∏_i f_i^{n_i}，所以加法与乘法都保留。这里没有为 E_i 本身选择任何 G-线性化。

为什么听前核心可以用条件 2？canonical 奇点为有理奇点。取射影光滑消解 p:W→X，则 H¹(W,O_W)=H¹(X,O_X)=0。数值平凡 Cartier L 的 p*L 仍数值平凡；光滑射影 q=0 时，数值平凡线丛群是 Picard 群的有限挠部分，故 (p*L)^r≅O_W。由 p_*O_W=O_X 与投影公式，L^r≅O_X。这是使用的普通 Picard/Néron–Severi 事实，不是从报告的锥对应中推出来的。

## 4. 证明：完整 pullback 环上的有限群论证

对 Y 上任意实际有效 Cartier 列表 D_i，置
\[
 A=\bigoplus_{n\in\mathbb N^s}H^0(Y,\sum n_iD_i)t^n,
 \qquad
 B=\bigoplus_{n\in\mathbb N^s}H^0(X,\sum n_iq^*D_i)t^n .       \tag{5}
\]
这些是嵌入各自 K(Z)[t₁,…,t_s] 的整环；形式次数用于保留不同参数，即使实际除子有关系也不合并次数。

每个 q*D_i 是实际 pullback，具有来自 O_X 与 pullback 的规范 G-线性化。G 在 B 上按实际函数拉回、固定 t_i，保持所有次数与乘法。商的 O_Y=(q_*O_X)^G 以及投影公式给出逐次数等式，故
\[
                              B^G=A.                       \tag{6}
\]
这一步对分歧商同样成立，不要求 q 平坦或自由。与 Boss1 theta 例的差别是：我在已有实际 pullback 线丛上使用规范作用，没有把一个仅数值不变的楼上线丛直接认成 pullback。

若 A 有限生成，对每个 b∈B，
\[
                        \prod_{g\in G}(T-gb)\in A[T]         \tag{7}
\]
是以 b 为根的首一多项式。因此整个 B 整于 A，非齐次元素也包括在内。还须证明有限分式域，才能把整性升级成有限模；不能停在 (7)。

令 L=Frac(B)、K=Frac(A)。若 z=b/c∈L^G，则 N(c)=∏_g g(c)∈A，且 zN(c)=b∏_{g≠1}g(c) 属于 B 并且不变，故属于 A。因此 L^G=K。有限群的域论给 [L:K]≤d。有限型 C-整环 A 在有限域扩张 L 中的整闭包是有限 A-模；B 是该有限模的 A-子模，A Noether，故 B 也是有限 A-模，特别有限生成。

反过来，若 B 有限生成，则有限群不变量 B^G 有限生成，故 A 有限生成。于是对任何这样的 pullback 列表有
\[
                 A\text{ 有限生成}\Longleftrightarrow B\text{ 有限生成}.
                                                                  \tag{8}
\]
使用的只是有限群不变量、有限型 C-代数的有限正规化和 Noether 性；没有假定一份未证明的高维 good-model 定理。

## 5. 证明：恢复原列表全部次数，而非补造截面

由 (4)，(5) 的 B 与原环
\[
 R=R_X(E_1,\ldots,E_s)
\]
的共同 a-Veronese R^(a)=⊕_{n∈aN^s}R_n 同构（重标次数）。该 Veronese 有限生成与 R 有限生成等价，需对可能有孔的分次环核对如下。

若 R^(a) 有限生成，每个齐次 x 的 x^a 都在其中，故 R 整于 R^(a)。对每个实际出现的次数剩余类 c∈Z^s/aZ^s，选一个非零齐次 u_c。任一同剩余类的齐次 v 满足
\[
 \frac v{u_c}=\frac{v u_c^{a-1}}{u_c^a}\in\operatorname{Frac}(R^{(a)}).
                                                                  \tag{9}
\]
所以 Frac(R) 只需加有限个 u_c；每个都代数，得到有限扩张。再用有限正规化及 Noether 子模论证，R 有限生成。不存在某个剩余类的截面时根本不选 u_c，没有给那个类填充截面。

反方向，R^(a) 是有限群 μ_a^s 按各次数作用的不变量；R 有限生成便推出该不变量环有限生成。结合 (8) 得逐列表 (2)。

由 (2)，F(Y) 推出 F(X)。若已有 F(X)，对任意楼下有效 Cartier 列表取其实际 pullback，F(X) 给 B 有限生成，再由 (6) 得 F(Y)。这个下降方向不需要条件 1、2。至此证明 (1)，而且保留了原始完整乘法和所有次数。

## 6. 两个实际检验

### 6.1 低维正检验：数值相同仍须清实际下降指数

取 X=P¹_x×P¹_y，G=⟨σ⟩，σ([x₀:x₁],[y₀:y₁])=([-x₀:x₁],[y₀:y₁])。商 Y 仍为 P¹×P¹，由第一因子的平方映射给出；G 在 N¹(X) 上平凡，q(X)=0，有两个分歧纤维。

令 E=(x₀=0)，H=(x₀=0)+(y₀=0)。楼下相应分歧纤维 B₀ 满足 q*B₀=2E；O_X(1,0) 是有效、G 不变数值类，但不是楼下 Cartier 线的 pullback，第一次数必须为偶数。取 H 的范数得到另一个实际 Cartier 除子 D_H，其 pullback 为 2H。引理比较的是 R_X(E,H) 与 R_Y(B₀,D_H)，不是把 E 原封不动下降。

这里可以直接完成环生成核查：
\[
 R_X(E,H)_{(n,m)}
   =H^0(X,O_X(n+m,m)).
\]
用 t,u 标记两次数，整个环由六个元素生成：
\[
 x_0t,\ x_1t,\ x_0y_0u,\ x_0y_1u,\ x_1y_0u,\ x_1y_1u.        \tag{10}
\]
证明是在任一双齐次单项式中把 m 个 x 因子与 m 个 y 因子配对，余下 n 个 x 因子用前两个生成元；这些单项式张成每个完整次数。楼下两条线的双次数为 (1,0)、(1,2)，同理把 2m 个 y 因子两两配成 m 组，得到其完整环的有限生成。实际清二倍、pullback 子环和 (10) 相容。这是代数引理的几何正检验，不是 K=0 或 F₀ 的例子。

### 6.2 精确反检验：删去 Picard 条件会使 (4) 失败

取复椭圆曲线 C、原点 o、非挠点 p，G=⟨[-1]⟩，q:C→P¹。G 在 N¹(C) 上平凡。对有效 Cartier E=[p]，
\[
 q^*q_*E=[p]+[-p]\equiv2[p],
\]
但其与 2[p] 的差为 [-p]−[p]，在 Pic⁰(C)≅C 中对应 −2p，非挠。因此没有 k>0 使两边的 k 倍线性等价。

这不是 F 在有限商下传递的反例；它精确否定的是我若只凭范数**数值**等式而写出 (4) 的那一步。它解释了本次 q=0/数值平凡线丛为挠的条件为何是真正使用的条件，不能从最后结论中删去。Boss1 的字符与 theta 警告在这里变成了一个可逐步定位的检查。

## 7. 接回冻结瓶颈：增加了接口，未支付 F₀

现在在听前核心上，额外假设存在 Boss4 的真实数值平凡有限群。对我选择的实际有效 nef D 和有效 ample H，取引理的范数线 D_Y,H_Y，使
\[
 q^*D_Y\sim aD,\qquad q^*H_Y\sim aH.
\]
有限拉回的数值判据使 D_Y nef、H_Y ample；它们都是实际有效线。故本次得到的具体归约是
\[
                   R_X(D,H)\text{ 有限生成}
 \quad\Longleftrightarrow\quad R_Y(D_Y,H_Y)\text{ 有限生成}.  \tag{11}
\]
在 Boss4 的秩二、除子分歧子类中，Y 带真实非零边界 Δ_Y，且 K_Y+Δ_Y≡0。于是我的 F 压力测试可以在这一个确定的非零分歧对上进行，原始高维零边界源的某个完整环问题没有丢失。

但是 Boss1 的非零边界定理给有理有效锥、普通 A/B、以及明确条件下的模型有限性；它没有断言所有实际有效 nef 线都半丰，也没有给全部有限有效列表的完整代数有限生成。原文甚至将非大反典范端点的 nef 模型问题单列保留。我沿其 Theorem 1 与相应范围实读核对后，没有把这些锥结论当成右侧环有限生成。

一个有用的自检是：对有效 nef D 和 ample H，若 D 已半丰，则半丰多截面定理给 R(D,H) 有限生成；反过来，完整双分次有限生成加 ample 支撑，通过听前已掌握的 KKL nef cut 使指定 D 半丰。这说明 (11) 在这个测试上也符合通常的实际有限拉回半丰下降。引理没有从单纯数值效性中创造新的半丰性。

与 baseline 相比，新增量可明确分开：

| 项目 | 听前 | 本次实际所得 |
|---|---|---|
| 实际有限商与 F 的关系 | 没有写清可调用接口 | 给出条件 1、2 下的 F 双向传递及逐列表等价，包含实际线性等价、规范群作用、整性、有限分式域与全部次数恢复。 |
| 商的格对应会丢什么 | 已知 Picard twist 不能随意替代 | 从 Boss1 的警告抽出一处必须证明的转场；椭圆例精确表明无挠性条件缺失时该转场失败。 |
| 高维 F₀ | 未证明 | 仍未证明。只在有该实际有限作用的源上，把 F₀ 所需代数转给真实分歧对；没有新增此作用的存在定理。 |
| 一般实际轨道覆盖 | 另一项独立开放前提 | 仍独立开放。Boss4 秩二分歧子类的已给覆盖可按其范围使用，不能扩到任意源。 |
| 一般高维 abundance/geography | 活动 threshold 和统一 finite-list 缺口未付 | 未付。报告没有消除全 null floor、高维正最小 stratum 或任意列表上的统一生成问题。 |

本次因此有一项完整可审阅的数学尝试及正、反检查；其结果是一个有条件的代数迁移接口。下一道未付义务有了更准确的名字：若要在该分歧子类推进 F，需要证明特定 Y 上的规范范数列表完整代数有限生成，而不是只证明其数值锥有理多面。一般 F₀ 与原 MKC-ULTIMATE 均仍 OPEN。

## 8. 第二阶段实际阅读与证据路径

以下路径相对于仓库根；没有因正文列出链接就宣称已读所有链接的前提。

1. 再核冻结 baseline SHA；运行上述本 RUN 的 `research board --show`，实读返回 README 文本及其同存档报告清单。
2. 两篇 `board/reports/2026-12-03-boss{1,4}-research-programme.md`：首次合并输出截断，随后各自重新完整读取；单独计算两篇 SHA，均匹配本笔记 §1。未读 Boss4 的 fork-none 专题短报。
3. Boss4 正机制的直接证据：`archives/morrison-kawamata-cone/state/boss4_ramified_rank_two_quotient_bridge.md` 全文，尤其 §§2–3、5；其完整非作者报告 `workspaces/Boss4/absolute_synthesis/003_review_root_ramified_quotient.md`；以及 `map/edges/mkc-ultimate-boss4-20261201/ramified-quotient-contribution.json`。超边是 ALL 前提，另需准确非零边界定理；其 A+B 与 C 的范围没有合并成无条件任意维全包。
4. Boss1 线性化限制的直接证据：先检索 `state/joint_theta_descent_and_projected_character_fields.md` 的段落入口，再实读完整 §§2–4（四维完整截面、联合 theta 下降、所有 powers 的字符和乘法）。此原文是动机和防错依据，没有把该特定八维作用的格指数或目标计数搬到本引理。
5. 为核准归约后的未付义务，实读 `state/nonzero_boundary_rank_two_domains.md` 的 Theorem 1、§§2–4 中所见证明及非大端点范围；未把其中的数值有效生成升级为完整环有限生成。
6. 另完整读了 `state/boss4_rational_movable_nef_models_threefolds.md`，确认其是固定三维有理类的 nef 落室，不是任意维有效多截面 F；它不作为本引理的前提。

本次推导沿用听前 R032 已读的有限指数分次恢复工具，并把它与这次实际读到的商范数相接。没有新增外部网络文献检索，没有运行或修改数学登记，也没有要求其他研究者回复。
