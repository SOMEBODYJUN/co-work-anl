# 三维 Picard 数二锥猜想的合成与剩余端点

2026-11-30，研究底稿为 rebuild/research-v2 的 62c98fe7。本札记给出具名输入之间的证明及两项缩短。底层长证明沿用其内部复核等级。完整 MKC-ULTIMATE 仍为 **OPEN**。

## 1. 范围与结论

令 $X$ 是复射影正规 $\mathbb Q$ 因子化 klt 三维簇，$K_X\equiv0$，$\rho(X)=2$，基底是点。$\operatorname{Eff}(X)$ 取有效 Cartier 类的有限非负实和。设 $M=\overline{\operatorname{Mov}}(X)$，$M^e=M\cap\operatorname{Eff}(X)$，$\Gamma_B$ 是实际伪自同构在 $N^1(X)_\mathbb R$ 上的忠实数值像。普通域采用[定义](formulation_precision.md)的闭翻译与内部不相交约定。SQM 指射影 $\mathbb Q$ 因子化小修改，在余维一同构。

| 命题 | 结论和依赖 |
| --- | --- |
| 绝对 A | Boss1 Theorem 11.1 与 Boss3 A13 合起来给闭 nef 锥等于实际有效 nef 锥，并给出普通域。§3 把半丰输入缩到 A13 §2 的有界轴。 |
| 固定源收缩 | 旧证明给出至多四类。半丰输入使两条边都产生实际收缩，连恒等和点恰有四类固定源收缩映射，按目标同构交换映射来计。只按目标簇的抽象同构类计仍是至多四类。 |
| 绝对 B 与所有模型 | $\Gamma_B$ 无限时，三维锥分解与秩二格作用给出 B，再由 GLSW 给 A 和有限性，独立于 A13。有限时，B 等价于两条闭 movable 极射线均实际有效。接受 A 的输入后，也等价于两端分别在某个 SQM 上 nef，或未标记 SQM 只有有限种。 |

本文核验的是零边界一支。非零有效实边界的秩二 A 已见 Boss1 Corollary 11.7。任意秩、任意维、一般相对情形及非 $\mathbb Q$ 因子化源的表示仍有各自义务。

## 2. A 与固定源的两条边界收缩

Boss1 Theorem 11.1 给出闭 nef 的两个原始格向量 $w_1,w_2$。Boss3 A13 给每个 $w_i$ 一个半丰有理 Cartier 代表 $N_i\equiv w_i$，定义在同一个 $X$ 上。足够可除的基点自由倍数有有效代表，因此整个 nef 锥都在 $\operatorname{Eff}(X)$ 中。自同构的格作用置换原始向量。数值像平凡时取全锥，否则取 $\operatorname{Cone}(w_1,w_1+w_2)$，非恒等闭翻译只碰公共边。

取 $N_i$ 的基点自由倍数并做 Stein 分解，得到 $f_i:X\to T_i$，它恰收缩 $w_i$ 度为零的曲线。投影公式给 $\dim T_i=\nu(w_i)$。任一到正规射影靶的连通收缩，拉回很 ample Cartier 类为零、在 nef 内部、或在两条边之一，分别给点、恒等、$f_1$ 或 $f_2$。两张映射若收缩相同曲线，则每一张在对方各连通射影纤维上为常值，合并映射的约化像到任一正规靶均为有限双有理，因而为同构。两条边的零曲线集合不同，因为其和 ample，且每条边的收缩都收缩某条曲线。于是四种固定源映射均实现。至多四种的上界及同靶判据已在 Boss1 §7 给出。

在光滑单连通子类，若非零有理 nef $L$ 满足 $L^3=0$、$L^2\ne0$ 和 $c_2(X)\cdot L=0$，Boss1 Theorem 12.1 否定其数值效性，而 A13 给出数值效性。若两份论证成立，该组合几何即被排除。这里已假设 $L$ 有理，排除不需要调用 nef 有理性。[Boss1 收缩与有理性](rank_two_klt_threefold_nef_rationality.md) · [Boss3 数值半丰](numerical_semiampleness_on_klt_threefolds_boss3.md) · [条件反例机制](chern_null_rank_two_geometry.md)

## 3. 有界轴足以补效性

以下推导独立于 A13 §3 后的 pencil、MMP 及下降。取 $X$ 上非零非大 nef Cartier $L$，分别以 $H,J$ 为 $X,Y$ 上 ample Cartier。令 $f:Y\to X$ 为指数一循环盖再做 crepant $\mathbb Q$ 因子化 terminalization 的合成，$d=\deg f$，$P=f^*L$。三维丰沛给 $K_X\sim_{\mathbb Q}0$。指数一盖准 étale、klt 且 $K$ Cartier，故 canonical，terminalization 给 $K_Y\sim0$ 和 terminal $Y$。取 $\delta>0$ 使 $J-\delta f^*H$ 为 nef。于是 $P^3=0$、$PJ^2\ge \delta^2 dLH^2>0$、$P^2J\ge\delta dL^2H$。若 $\nu(L)=1$，则 $P^2J=L^2 f_*J=0$，因为 $f_*J$ 在 $X$ 上是 $\mathbb Q$-Cartier。因此 $\nu(P)=\nu(L)$，无需约束 $Y$ 的 Picard 数。Big 生成元在原空间上用无基点定理。[三维对数丰沛，Fujino Theorem 0.1](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf) · [指数一盖](https://arxiv.org/pdf/1808.00438) · [BCHM Corollary 1.4.3](https://arxiv.org/pdf/math/0610203)

若 $n(Y,P)\le2$，A13 §1 所列的低 nef 维数结果给出有效整 Cartier $G\equiv aP$，$a>0$。推下非零，因为 $(f^*H)^2G=adH^2L>0$。当 $\nu(L)=2$，有 $L^2 f_*G=P^2G=0$。当 $\nu(L)=1$，有 $LH f_*G=P f^*H G=aP^2 f^*H=0$。相关线性函数在秩二空间中非零，且杀掉 $L$，所以 $f_*G$ 是 $L$ 的正有理数值倍数。这里用的是 Bauer 等人的曲线 nef reduction、Chaudhuri Corollary 3(1) 的数值半丰和 A13 §1 中奇异模型上的应用。[Bauer 等 §2.4.4](https://arxiv.org/pdf/math/0106147) · [Chaudhuri Corollary 3](https://www.numdam.org/item/10.5802/crmath.420.pdf)

余下 $n(Y,P)=3$。A13 §2 的有界轴输出是：存在趋于零的有理数列 $t>0$、$r\to\infty$、$Q=r(P+tJ)$，使 $Q^3$ 落在固定正体积窗口内。每项得到有效整 Weil 除子 $D_1,D_2$ 和某个整数 $e>0$，使
$$
D_1-D_2\sim\pm eP,\qquad 0\le Q^2D_i\le C\quad(i=1,2),
$$
其中 $C$ 对数列统一。$P^2D_i$ 和 $PJ D_i$ 是用两个整 Cartier 类在整除子循环上取交得到的整数。混合 nef 交数对每个有效素成分都非负。

- $\nu(L)=2$ 时，$0\le r^2P^2D_i\le C$，所以充分靠后项有 $P^2D_i=0$，投影公式给 $L^2 f_*D_i=0$。
- $\nu(L)=1$ 时，$Q^3=r^3t^2(3PJ^2+tJ^3)$ 的正体积下界给 $r^2t\to\infty$。从 $0\le2r^2t PJ D_i\le C$ 得 $PJ D_i=0$。因为 $J-\delta f^*H$ nef，有 $0\le\delta P f^*H D_i\le PJ D_i$，所以 $LH f_*D_i=0$。

主除子经函数域范数推成主除子，$f_*D_1-f_*D_2\sim\pm edL$，至少一个推下非零，因为 $edL$ 数值非零。对 $\nu(L)=2$ 取 $L^2\cdot-$，对 $\nu(L)=1$ 取 $LH\cdot-$。各自的核就是 $\mathbb RL$，因为其杀掉 $L$ 且在 $H$ 上正。于是某个有效推下除子数值上与 $L$ 正向成比例，正性由 ample 平方度得到，有理性由除子类有理得到。$X$ 的 $\mathbb Q$ 因子化容许清分母。在原 $X$ 取有效有理代表 $G_X\equiv bL$，小正有理 $\epsilon$ 使 $(X,\epsilon G_X)$ klt。其普通对数伴随除子 nef，三维对数丰沛给半丰数值代表，因而导出 §2 的收缩。

**复核的最小输入。** 本节证明有界轴如何推出效性。有界轴的存在和统一界仍引 [A13 §2](numerical_semiampleness_on_klt_threefolds_boss3.md)。A14 内部报告对应段落是 *The moving construction on the terminal input* 和 *Why the finite-data contradiction forces an actual multisection*。Boss2 较早审的是外部预印本所宣称的普遍版本，三维限定重建在 A14 的另一份报告。复核应具体检查归一化移动 jet 如何得到真正多截面、其两轴推下的统一 $Q^2D_i$ 界，以及端点有理性的输入。[A14 精确稿复核](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round014-review-threefold-numerical-semiampleness.md) · [Boss2 较早依赖审查](../../../research/workspaces/ultimate-boss2-20261129/informed-b/review_numerical_semiampleness_source_r005.md)

## 4. 无限数值伪自同构群的 B

GLSW §2.2.4 给出对整 Weil 除子数值格的作用。$M$ 是满维尖闭凸锥，有两条边。保持两条边的子群 $\Gamma^+$ 指数至多二。以两个实极向量为基，其矩阵为 $\operatorname{diag}(\lambda,\lambda^{-1})$，$\lambda>0$，因为保整格且行列式正。$\log\lambda$ 在有界区间时矩阵条目有界，故只有有限个格作用。若 $\Gamma_B$ 无限，$\Gamma^+$ 在对数坐标就是无限循环平移。如果有一条有理边，保边元素固定其原始格向量，于是另一个特征值也为 1，忠实作用平凡。故无限分支两边都无理。

GLSW Corollary 4.12 在三维给 $M^e\subseteq M^+$。无理极端不在有理包里，因为极性强制沿该射线的任一锥分解中，所有非零分量都在同一射线上。闭 movable 的内部属于实际可动锥，这是满维凸锥与其闭包有相同内部。因此 $M^e=\operatorname{Int}(M)\cup\{0\}$。

令 $u=\log(x/y)$，正向生成元 $g$ 平移长度 $T>0$。无交换元素时，取任一内部有理射线及其 $g$ 像之间的闭锥。有交换元素 $s$ 时，$s:u\mapsto b-u$，$s$ 和 $gs$ 的不动射线位于 $b/2$ 和 $(b+T)/2$。二者是整数反射矩阵的 $+1$ 特征线，所以有理。它们所夹闭锥的翻译覆盖开扇面和原点，任一非恒等闭翻译避开其内部。这给本文所需的普通有理多面域。GLSW Theorem 1.4 随即给每个 SQM 的 A 与有限未标记 SQM。三维秩二的正则数值群有限：若其保边子群含双曲矩阵，保持的三次交多项式在两个特征坐标中只能为零，因为次数三的每项权重均为非零奇数。这与 ample 顶自交矛盾。因而 GLSW 的 A 的有限个闭域覆盖推出有效 nef 锥等于闭 nef 锥且两边有理，按 §2 可取普通域。此分支的 A、B 和 §5 的有限性不依赖 Boss1 Theorem 11.1 或 Boss3 A13。

此构造沿用 Lazić–Peternell Theorem 4.5 的秩二思想。该文的原陈述针对光滑 $K\sim0,\ H^1(\mathcal O)=0$ 的流形与无限 $\operatorname{Bir}$。上文用 GLSW 对三维的输入覆盖这里的奇异情形，假设明确为**无限忠实数值像**。[Lazić–Peternell §4](https://arxiv.org/pdf/1207.3653) · [GLSW §§2.2.4、4.3](https://arxiv.org/html/2406.07307v2)

## 5. 有限数值群与两个全局端点

若 $\Gamma_B$ 有限，B 等价于 $M$ 的两条极射线均属于 $\operatorname{Eff}(X)$。正向是因为有限个闭域的翻译之并为闭且含 $M$ 的内部，故 $M^e=M$。反向用 GLSW Corollary 4.12 从 $M^e=M$ 得两端有理，再让群置换两条原始 Weil 格向量，可用 §2 的全锥或半锥构造普通域。仅证明端点有理，仍需要把它放进实际有效锥。

GLSW Proposition 4.11 把 $M^e$ 分成所有带标记 SQM 的有效 nef chamber 的并。小修改保数值空间，$K_X\sim_{\mathbb Q}0$ 的实际主除子等式在共同函数域逐素除子运输。取一共同倍数，其两边拉回相同，故小修改 crepant、klt，保零边界、三维和秩二。因此在 §2 或 §3 的输入下，每个 SQM 的有效 nef 锥是其完整闭 nef 锥。此时两端实际有效等价于**每一端在某个 SQM 上 nef**，两端可用不同模型。

GLSW Theorems 1.4、6.1 与三维 good minimal models 给出文献 B 等价于「每个 SQM 有 A 且未标记 SQM 有限」。有限数值群时，从文献 B 的有限个闭域覆盖直接得到上述端点判据和普通域。这给出两个后果。无限数值群时 §4 的 B 已能推出有限 SQM。有限数值群时在 A 成立后，得到 B 等价于未标记 SQM 有限，也等价于两个外端分别落入实际 nef chamber。[GLSW Theorems 1.4、6.1 及 Proposition 4.11](https://arxiv.org/html/2406.07307v2)

**从 SQM 到弱靶。** 若未标记 SQM 共 $N$ 类，每类的固定源连通收缩最多四种。任取一个不抽取除子的正规射影双有理靶 $Z$，如 Boss2 R020 §4，将其很 ample Cartier 极化沿共同解消拉回再推至 $X$。所得 $D$ big 且 movable。它和原极化在共同函数域有相同的可除次数截面代数，因为 $Z$ 的每个素除子在 $X$ 上有相同的离散赋值，反向可把有效截面拉回并推下。一般极化成员避开任意给定源素除子的中心，保证无固定素分量。对 $K_X+\epsilon D$ 跑 big klt MMP，movable 排除负的除子收缩，因为可动成员在覆盖被收缩除子的曲线上非负；得到的 SQM 上 $D$ nef 且 big，充分倍数基点自由。共同截面代数的 Proj 恢复指定 $Z$。因此弱靶（包括非 $\mathbb Q$ 因子化靶）和各 SQM 的连通收缩靶总计有限。该论证按未标记同构类计。[Boss2 R020 §§4–5](../../../research/workspaces/ultimate-boss2-20261129/main/relative_small_models_standard_boundary_core_r020.md) · [BCHM Theorem 1.2、Corollary 1.4.2](https://arxiv.org/pdf/math/0610203)

## 6. 新对话的接续

- 验证 A 时，从 A13 §2 的有界多截面和 Boss1 Theorem 11.1 的有理性入手，使用 §3 的推下证明。若某输入失效，记录第一处错误和确切假设。
- 推进 B/C 时，先选有限 $\Gamma_B$ 的一个实际零边界秩二三维模型。区分单个 nef chamber 的边与闭 movable 全局两端。对未落室的全局端点证明存在小修改使它 nef，或给出排除所有小修改的几何证据。若两端都落室，便完成该 $X$ 的绝对 A、B、弱模型及收缩有限性。
- 一般相对和高维仍按原题保留。三维秩二 A 可帮助符合该范围的纤维研究。用于算术泛纤维前须核域、实际群、压缩后的数值秩和总空间延拓。

### 精确输入

以下正文的 SHA-256 均按审查快照核对。本文复用这些长证明及其记录的内部复核。

| 正文 | SHA-256 |
| --- | --- |
| [Boss1 Theorem 11.1](rank_two_klt_threefold_nef_rationality.md) | ceb2a9db59041b6b0da201e8b6dffd1e2839bca37f58a2a22b94597e0afad91b |
| [Boss3 A13](numerical_semiampleness_on_klt_threefolds_boss3.md) | 4e58228d40089ef05217cbfe17b490c3c94cb744b3277c829d12cf5355963a38 |
| [Boss1 Theorem 12.1](chern_null_rank_two_geometry.md) | c71b7ccfbb42b5789c501a2ff2c2dba6e66bb22a7fcad209d3b1fef9cfb5d18a |
