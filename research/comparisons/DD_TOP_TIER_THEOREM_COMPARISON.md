# DD 与非单调近端点法的定理比较

<a id="track-4-1"></a>
## 4.1 哪些轨道收敛，哪些轨道有有限长度

在全域、全图的普通近端法中，DD1 的严格强正则支已由 Alcantara 的自由权重覆盖。[临界 Chambolle–Pock 例](#critical-cp) 给出了不同的适用范围。固定原分解、两个单位步长和单位松弛时，两个子问题都有唯一全局极小点，原始与对偶变量均收敛，二者的总路长却各自发散。在这组参数下，下表中 Evens 等人的斜弱 Minty 松弛规则与 Alcantara 命题 3.4 的两个判据都得不到一致正余量。单凭无限长度无法作这种区分，[三次旋转例](#infinite-length)也满足表中的多项收敛定理。

记 $Z=\operatorname{zer}T$，$r_T(y)=\inf_{v\in T(y)}\lVert v\rVert$，空纤维取 $+\infty$。普通近端步为 $y\in J_{\lambda T}(x)=(I+\lambda T)^{-1}(x)$，只保证 $r_T(y)\le\lVert x-y\rVert/\lambda$。预条件近端点法（PPPA）写成

$$
P(x^k-\bar x^k)\in T(\bar x^k),\qquad
x^{k+1}=x^k+\alpha_k(\bar x^k-x^k).
$$

$\bar x^k$ 是影子点。固定 $P=\lambda^{-1}I$ 后改变松弛 $\alpha_k$，近端方程仍用同一个 $\lambda$。下文的变步长指方程中的 $\lambda_k$ 随步改变。长度一律指所注明状态的 $\sum_k\lVert x^{k+1}-x^k\rVert$，与参数和、位移平方和分开。

### 假设、残差与零集

对非空 $S^\star\subseteq Z$，斜弱 Minty 条件指对全部 $(y,v)\in\operatorname{gph}T$ 和 $p\in S^\star$ 有 $\langle v,y-p\rangle\ge\langle v,Vv\rangle$。相对 $(U,V)$ 半单调性在右端再加 $\langle y-p,U(y-p)\rangle$。以下对闭值域的 $P\succeq0$ 取 $P=CC^*$，$C$ 将约化空间一一映到 $\operatorname{ran}P$。记 $H=I+C^*VC$，$H\succ0$ 表示一致正定，$\Pi$ 为到 $\operatorname{ran}P$ 的正交投影。“投影覆盖”指 $C^*S^\star=C^*Z$，等价于 $\Pi S^\star=\Pi Z$。

| 定理与原文 | 单调性与比较点 | 正则性及残差位置 | 零集几何 |
| --- | --- | --- | --- |
| [Luke–Tam，2025 在线版](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)，定义 2、假设 2、定理 2 | 欧氏空间。$\lambda T$ 在局部图块 $U\times W$ 上极大次单调。任意两图点满足 $\langle\Delta y,\Delta v\rangle\ge-\tau\lVert\Delta y+\Delta v\rVert^2$，$v\in\lambda T(y)$ | 式 (27) 在各零点附近对 $y\in D$ 要求 $d(y,Z\cap D)\le\rho r_T(y)$。假设 2(d)(ii) 要求截取图覆盖及 $2\tau(1+\rho/\lambda)^2<1$ | $Z\cap D$ 非空闭，未要求凸。另有 $D$ 上自映射与假设 2(c) 的输出邻域条件 |
| Evens–Pas–Latafat–Patrinos（下称 EPLP），[2025 刊本](https://doi.org/10.1007/s10107-024-02182-0)，[作者稿](https://lirias.kuleuven.be/retrieve/907fd395-7988-4835-bf52-e7411f90d0d9)假设 I、定理 2.4、2.13 | 有限维。$T$ 外半连续，预解式满域，对 $S^\star$ 斜弱 Minty，固定对称 $V$ 可不定，$H\succ0$ | 定理 2.4 无需误差界，控制 $P(x^k-\bar x^k)\in T(\bar x^k)$。定理 2.13 加 $T$ 在各零点对零的线性次正则性和单值连续预解式 | 定理 2.4(v) 要求投影覆盖。定理 2.13 明设 $S^\star=Z$ 且 $Z$ 非空闭凸 |
| [EPLP，Douglas–Rachford（DR）](https://arxiv.org/pdf/2305.03605#page=15)，假设 II、定理 3.3、3.6 | 有限维。$A,B$ 外半连续，$J_{\gamma A},J_{\gamma B}$ 满域。原始–对偶算子对 $S^\star$ 斜弱 Minty，$V=\beta_P I\oplus\beta_D I$，两系数负部之积小于 $1/4$ | 定理 3.3 控制两个近端输出之差，无需线性误差界。定理 3.6 用分段多面体性并要求单值连续预解式 | 定理 3.3(v) 要求投影覆盖。定理 3.6 要求全零点作锚、原始–对偶零集非空闭凸 |
| [Evens–Latafat–Patrinos（ELP），2025，Chambolle–Pock（CP）](https://ftp.esat.kuleuven.be/pub/stadius/ida/reports/25-126.pdf#page=10)，假设 II、定理 3.1 | 有限维。$A,B$ 外半连续，$J_{\gamma A},J_{\tau B^{-1}}$ 满域。原始–对偶全图对 $S^\star$ 斜弱 Minty，分块 $V$ 和参数见式 (8)–(10) | 不要求误差界。定理 3.1(i) 给影子点的所选图值趋零 | $S^\star$ 非空。(iv) 要求投影覆盖，未另设原零集凸 |
| [Alcantara，2026，v2，§3](https://arxiv.org/html/2611.20523v2#S3)，定义 2.1(ii)、命题 3.1、3.4 | 实 Hilbert 空间。前向算子 $\mathcal A$ 的全图相对 $(U,V)$ 半单调，$V\succeq\eta I$，$\eta>0$。3.1 要 $U\succeq0$，3.4 允许 $U\succeq-\varepsilon I$ | 3.1(ii) 无需误差界。3.4 要求同一球内 $\mathcal A$ 非空，且 (a) 输入 $\mathcal A$ 或 (b) 输出 $G=(\mathcal A^{-1}-I)^{-1}$ 有线性次正则性 | 3.1 允许部分零点作锚，(ii) 的弱收敛用全零集。3.4 用全零集，未另设凸性 |
| [Alcantara v2，§§4–5](https://arxiv.org/html/2611.20523v2#S4)，命题 4.2、4.5，定理 4.10、4.12，推论 4.13 | 固定有界自伴 $P\succeq0$，闭值域、满域预解式。可对 $T(y)\cap\operatorname{ran}P$ 检验相对半单调性。4.10 用 $U\succeq0,H\succ0$，4.12 用 $U\succeq\tau P,\tau>0$ 和 $H+\tau I$ 一致正定 | 局部线性推论 4.13 用 $U\succeq-\sigma P$，$0\le\sigma<1/2$，$H-\sigma I$ 一致正定，约化前向图或 $G=(C^*T^{-1}C)^{-1}$ 的线性界及式 (36)–(37) | 4.5(ii)、4.10、4.13 要求投影覆盖。4.12 的约化零集是单点。原零纤维的唯一性需另查 |
| [Brito–Lara–Yuan（BLY），2026，v1](https://arxiv.org/html/2611.23997v1#S4)，定义 2.8、定理 3.1、4.7、4.12，推论 4.13 | $\langle v,y-p\rangle\ge\mu\lVert y-p\rVert^2$。$\mu=0$ 时一个零锚配合 (Z1)–(Z4) 之一给满射，4.12 的弱收敛要求每个零点作锚和零处序列半闭性 | 算法 1 式 (9) 取 $\xi_{k+1}\in T(x^{k+1})$。弱收敛无需线性界。$\mu>0$ 时由 Cauchy–Schwarz 得 $\lVert y-p\rVert\le r_T(y)/\mu$ | 4.12 未单列凸性。4.13 的满射和全零锚蕴含 $Z$ 闭凸（推论 3.6）。$\mu>0$ 时零点唯一 |
| 本文 [DD1](../topics/dd2/dd1_recovery.md#dd1-assumption-source) 与 [DD2](../topics/dd2/core.md#dd2-exact-contract) | 每个允许的近端对可各选一个输入最近点 $p\in P_S(x)$，使 $\langle x-y,y-p\rangle\ge\Phi(d(x,S))$ | 在实际输出上用完整纤维的 $d(y,S)\le\psi(r_T(y))$。DD1 取 $\psi(s)=\ell s$，DD2 允许一般模，含 Hölder 模 | $S\subseteq Z$ 非空闭。局部覆盖、输出位置、零输入驻定和留域分别核验。子关系的结论限于允许选择 |
| 本文 [固定度量](../topics/dd2/top_tier_track2.md#track-2-1) 与 [临界 CP](../topics/dd2/top_tier_track2_split.md#track-2-2) | $P=M\succ0$ 用 $M$ 内积及最近点，或检验所有两步段的式 (13)。退化时转到约化图。CP 由式 (3)–(4) 的分量曲率推出估计 | 正定时用 $d_M(y,S)\le L\inf_{v\in T(y)}\lVert v\rVert_{M^{-1}}$。退化时用完整 $r_G$，包括所有原像。临界 CP 的约化最小 $L=1/2$ | 定理 2 用闭凸目标，定理 3 只需闭目标。约化时相应条件落在 $C^*S$ 上，须查其闭性 |

### 算法、变参数与实际长度

EPLP 的公式编号依 [arXiv:2305.03605v2](https://arxiv.org/pdf/2305.03605)，其中式 (2.12) 对应[鲁汶作者稿](https://lirias.kuleuven.be/4210208)式 (2.9)。下表把原文迭代的松弛统一记为 $\alpha_k$。写 $\mathcal D_k(b)=\alpha_k(2b-\alpha_k)$。凡称松弛有严格余量，均指 $0<\alpha_k<2b_k$ 且 $\liminf_k\mathcal D_k(b_k)>0$。表中无限长度的可能性由下文构造证明。R 线性收敛时，相邻两项到极限的距离之和控制该步位移，故相应状态的长度有限。

| 定理 | 算法与收敛变量 | 参数范围 | 实际位移和 |
| --- | --- | --- | --- |
| Luke–Tam 定理 2 | 普通 PPA 的局部 R 线性估计。采用满足图窗和留域条件的轨道，见下方同球反例 | 式 (2) 写一般 $\lambda_k$，定理 2 固定 $\lambda$ | 线性估计适用时有限 |
| EPLP 定理 2.4、2.13 | PPPA。2.4(v) 在投影覆盖和连续单值预解式下给完整影子收敛。原迭代还取 $\alpha_k$ 一致落在 $(0,2)$ 内。2.13 给投影序列最终 R 线性 | 固定 $P$。式 (2.12) 取 $d_k=x^k-\bar x^k$，$b_k=1+\langle Pd_k,VPd_k\rangle/\langle d_k,Pd_k\rangle$，在非零分母步要求严格余量 | 2.4 的原轨道可有无限长度，2.13 的投影轨道有限 |
| EPLP 定理 3.3、3.6 | DR 状态 $s^k$ 在 (v) 下收敛。单值连续分量预解式还给原始–对偶解。3.6 给 $s^k$ 的 R 线性收敛 | 固定 $\gamma$ 满足式 (3.3)，$b_k=1+\beta_P/\gamma+\gamma\beta_D$，可变松弛须有严格余量 | 3.3 的状态序列可有无限长度，3.6 有限 |
| ELP 定理 3.1 | CP。投影覆盖给投影收敛，单值连续分量预解式给完整影子收敛，$\alpha_k$ 一致落在 $(0,2)$ 内时原迭代也收敛 | 固定 $\gamma,\tau$ 按步长规则 I，含部分 $\gamma\tau\lVert K\rVert^2=1$。松弛规则 I 用式 (12)–(13) 的 $b_k=1+\bar\eta$，须有严格余量 | 原始–对偶轨道可有无限长度 |
| Alcantara 命题 3.1、3.4 | $z^{k+1}=z^k-\alpha_kq^k$，$q^k\in\mathcal A(z^k)$。3.1(ii) 加零处半闭和全零锚给弱收敛。3.4 给局部强收敛和线性界 | $\langle q^k,Vq^k\rangle\ge\beta_k\lVert q^k\rVert^2$，$0<\alpha_k\le2\beta_k$。3.1(ii) 另需 $\liminf_k\mathcal D_k(\beta_k)>0$。3.4 要 $\beta_k\ge\eta$ 及式 (10) 的 $\inf_k\Delta_k>0$ | 3.1(ii) 的位移和可发散，3.4(ii) 有限 |
| Alcantara 定理 4.10、4.12、5.1，推论 4.13 | 退化 PPPA、CP、DR。4.10 用值域受限图零处半闭及有界恢复得投影弱收敛，极限零纤维唯一时影子也弱收敛。4.12、4.13 在各自的 Lipschitz 恢复条件下给影子速率 | 固定 $P$，4.10 用式 (29) 及 $\liminf_k\mathcal D_k(\beta_k)>0$。4.12 按残差方向限制松弛上界，强收敛用 $\sum\alpha_k=\infty$，线性率用 $\liminf\alpha_k>0$。传至原迭代另用式 (34) 的 $0<\underline\alpha\le\alpha_k\le\bar\alpha<2$ | 4.10 的位移和可发散。线性分支仅对已取得该速率的状态保证有限 |
| BLY 定理 4.7、4.12，推论 4.13，注 4.14(ii) | 普通非精确 PPA。4.12、4.13 弱收敛，有限维即强收敛。[定理 5.5](https://arxiv.org/html/2611.23997v1#S5) 在鞍点模型中求解联合包含 | 近端步长 $c_k$ 可变。弱收敛取 $\inf c_k>0$、误差容限可和。注 4.14(ii) 在相对范数紧和相应闭性下允许 $\sum c_k^2=\infty$。强星单调时 4.7(b) 用 $\sum c_k=\infty$，容限可和或 $\varepsilon_k/c_k\to0$ | 4.13 的精确迭代也可有无限长度。4.7 精确步且 $\inf c_k>0$ 时有限 |
| 本文 DD1、DD2 与 [原算子选参](../topics/dd2/parameter_selection.md#dd-parameter-raw-angle) | 普通 PPA。DD1 一致严格支给 R 线性。DD2 三段补偿给单步目标，比较级数或耦合长度势另给有限长及点收敛 | 基本判据固定 $\lambda$。共同角度与误差界、覆盖和初值条件下，可逐步任选 $\lambda_k\ge\lambda_*(r)$，$0<r<1$ | 上述线性或长度分支有限。单步距离下降本身不够 |
| 本文 2.1 定理 2、3，命题 4、5，2.2 及 [CP／DR 表示](../topics/dd2/splitting.md#dd2-splitting-scope) | 正定时原变量强收敛。退化时先得约化及投影强收敛，原变量另需恢复。2.2 的 CP 直接恢复原始与对偶变量 | 固定 $M$、$\alpha_k=1$。2.2 取 $K=I,\gamma=\tau=1$，$u-v$ 也是 DR 状态。未在临界定理中逐步更换度量 | 闭凸一步 $L<1/2$ 时有限。$L\ge1/2$ 可只控制最近点总位移。一般闭集两步控制隔步弦长。CP 例的原、对偶、约化长度均发散 |

### 留域、凸性与原变量恢复

**局部留域。** Luke–Tam 定理 2 的式 (30) 给 $a^2+s^2\le(1+2\tau)t^2$，其中 $t,a$ 分别是输入、输出到目标的距离，$s$ 是位移。若沿同一有效图窗取输入最近零点，且输出处有 $a\le(\rho/\lambda)s$，则 $t\le a+s$ 给

$$
a^2\le\left[1+2\tau-(1+\rho/\lambda)^{-2}\right]t^2,\qquad s\le\sqrt{1+2\tau}\,t .
$$

这足以使持续受检的轨道有限长且 R 线性收敛。同半径球内的逐点续接另有反例。[C340](../topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) 取 $D=\mathbb R^2$、$\lambda=1$、$T(a,b)=(-b/2,b)$，验证了假设 2 的全部条件。任取 $\delta>0$，输入 $\delta(19/20,1/4)$ 在原点的 $\delta$ 球内，唯一输出 $\delta(81/80,1/8)$ 在闭球外。因而不能直接用印刷定理的同球存在句保证下一步。

**哪些集合必闭凸。** [BLY 推论 3.6](https://arxiv.org/html/2611.23997v1#S3) 表明，全零锚星单调且某个 $I+cT$ 满射就足以使 $Z$ 闭凸。由同一思路，EPLP、ELP 的斜弱 Minty 条件和 Alcantara 推论 4.4 的相对半单调条件，在满域、投影覆盖和 $H\succ0$ 下都使 $C^*Z$ 闭凸。取 $z\in\overline{\operatorname{conv}}(C^*S^\star)$，选 $C^*x=z$ 及影子 $y$，令 $q=z-C^*y$。由 $Cq\in T(y)$ 和 $U\succeq0$，对每个 $p\in S^\star$ 有

$$
\langle q,z-C^*p\rangle
=\lVert q\rVert^2+\langle Cq,y-p\rangle\ge\langle q,Hq\rangle.
$$

对 $C^*p$ 取凸组合再逼近 $z$，得 $q=0$，故 $z=C^*y\in C^*Z$。Alcantara 命题 3.1 在全零锚及满域下也有同一结论，直接对 $\langle q,z-p\rangle\ge\eta\lVert q\rVert^2$ 取凸组合和极限即可。退化时仅凭投影零集闭凸无法推出原零集闭凸。

**退化度量。** [Alcantara v2 例 4.7、§4.6](https://arxiv.org/html/2611.20523v2#S4) 指出，EPLP 定理 2.4(iii),(v) 的抽象投影识别还缺条件。取 $P=\operatorname{diag}(1,0)$、$T(u,v)=(u/(1+v^2),0)$，令影子的第二坐标为 $k+1$，单位松弛下第一坐标乘 $1-1/(2+(k+1)^2)$。正初值给正的投影极限，投影零集却为 $\{0\}$。推论 4.15 加预解式局部有界等条件修复此步。[定理 5.1 和 §5.2](https://arxiv.org/html/2611.20523v2#S5) 用 CP／DR 的全图分块不等式和式 (43) 证明相对零锚的 Lipschitz 恢复，故上述反例不损及这些分裂结论。此时在投影覆盖等前提下，完整影子的收敛也可免除分量预解式连续性。

[本文 2.1 式 (16)–(20)](../topics/dd2/top_tier_track2.md#track-2-1-quotient) 对 $z^k=C^*x^k$ 的完整约化轨道逐步恢复。约化图为 $G(w)=\{q:\exists y,\ C^*y=w,\ Cq\in T(y)\}$。若 $z^k\to z^\infty$，所有原变量选择都收敛到解，等价于存在 $x^\infty\in Z$、$C^*x^\infty=z^\infty$ 使

$$
\sup\{\lVert y-x^\infty\rVert:C^*y=z^{k+1},\ C(z^k-z^{k+1})\in T(y)\}\longrightarrow0 .
$$

这里用了完整关系中各步可独立选原像的事实。若局部限制依赖核分量，须重新验证可拼接性。

<a id="infinite-length"></a>
## 已有收敛定理也容许无限长度

以下构造是对表中定理的适用性检验。在 $\mathbb R^2$ 令 $R$ 为逆时针直角旋转，$q(w)=\lVert w\rVert^2Rw$。取 $0\le b<1/2$，以

$$
y=w-bq(w),\qquad A(y)=q(w)
$$

定义原算子。任意实数 $d$ 下，$w\mapsto w+dq(w)$ 把半径 $r$ 变为 $r\sqrt{1+d^2r^4}$，同时转过 $\arctan(dr^2)$。半径严格增加且趋于无穷，故这是同胚。分别取 $d=-b$ 和 $d=1-b$，可知 $A$ 连续且 $J_A$ 满域、单值、连续。零点只有 $0$，全图满足 $\langle A(y),y\rangle=-b\lVert A(y)\rVert^2$。

从 $x^0\ne0$ 出发，写 $x^k=w_k+(1-b)q(w_k)$，则 $x^{k+1}=J_Ax^k=w_k-bq(w_k)$。记 $r_k=\lVert x^k\rVert$，$a_k=\lVert w_k\rVert$，有

$$
r_k^2-r_{k+1}^2=(1-2b)a_k^6,\qquad
r_{k+1}^2=a_k^2+b^2a_k^6,\qquad
\lVert x^{k+1}-x^k\rVert=a_k^3 .
$$

所以 $a_k\to0$，$r_k\sim r_{k+1}\sim a_k$。将第一式乘 $(r_k^2+r_{k+1}^2)/(r_k^4r_{k+1}^4)$，得 $r_{k+1}^{-4}-r_k^{-4}\to2(1-2b)$。求平均后

$$
x^k\to0,\qquad
\lVert x^{k+1}-x^k\rVert\sim[2(1-2b)k]^{-3/4}.
$$

位移平方可和，位移不可和。下列应用都取单位松弛。

- **普通 PPA。** EPLP 推论 2.5 取 $\gamma=1,\rho=-b$，有 $1>b$。Alcantara 命题 3.1(ii) 取 $\mathcal A=I-J_A$，由 $\langle q(w),x\rangle=(1-b)\lVert q(w)\rVert^2$ 可取 $U=0,V=(1-b)I,\beta_k=1-b$。两者的余量均为 $1-2b>0$，全零锚和零处半闭性成立。取 $b=0$ 时，$A$ 还满足 [BLY 定理 3.1 的 (Z3)](https://arxiv.org/html/2611.23997v1#S3)，因为有限维连续单值映射有非空闭凸值并把有界集映成相对紧集。推论 4.13 取 $c_k=1,\varepsilon_k=0$。$b>0$ 时星单调性失败。
- **CP 和 DR。** 取 $B\equiv0,K=I,\gamma=\tau=1$。原始–对偶算子 $T(u,v)=(Au+v,B^{-1}v-u)$ 仅在 $v=0$ 非空，$T(u,0)=\{A(u)\}\times\mathbb R^2$，唯一零点为 $(0,0)$。故全图斜弱 Minty 可取 $V=(-bI)\oplus0$。两算子外半连续，$J_B=I,J_{B^{-1}}=0$。EPLP 假设 II 的负部乘积为零，式 (3.3) 化为 $\gamma>b$。ELP 假设 II 中 $K$ 满秩，式 (9) 给 $\delta=1$，图 1、式 (11) 允许 $\gamma>b,\ 0<\tau\le1/\gamma$。式 (13) 在此给 $\bar\eta=-b$。两定理的松弛余量均为 $1-2b$。取 $Cq=(q,-q)$，则 $H=(1-b)I$，也满足 Alcantara 定理 5.1 的式 (43)（$U=0,\sigma=0$）。连续单值的恢复映射 $z\mapsto(J_Az,0)$ 在有界集上有界，受限图零处半闭且极限零纤维唯一，故定理 4.10 适用。
- **实际状态。** 从 $(x^0,0)$ 出发，CP 每步为 $(x^{k+1},0)$。DR 取 $s^k=x^k$，两次输出为 $x^{k+1}$ 和 $2x^{k+1}-x^k$，故 $s^{k+1}=x^{k+1}$。两种算法的状态长度都发散。CP 的所选图值是 $(q,-q)$，其范数为 $\sqrt2\lVert q\rVert$，真残差仅为 $\lVert q\rVert$。这个例子只用算子包含。

<a id="strict-inclusion"></a>
## DD1 的严格强正则支由自由权重覆盖

[Track 1.1](../topics/dd2/top_tier_track1.md#track-1-1) 取固定 $\lambda>0$、$J=J_{\lambda T}$、$S=Z$ 非空闭，$J$ 处处非空。对 $y\in J(x)$，记 $t=d(x,S)$、$a=d(y,S)$、$s=\lVert x-y\rVert$。要求每个输入及其全部输出满足 $a\le\ell r_T(y)$，且某个输入最近点 $p$ 给 $\langle x-y,y-p\rangle\ge-\sigma t^2$，包括 $t=0$ 时驻定。设 $0<L=\ell/\lambda<1/2$。Alcantara 注 3.5 采用来自局部成对次单调性的系数。仅对照收缩因子时，代入 $\beta=1,\varepsilon=\sigma$ 得严格条件 $2\sigma L^2<1$。最近锚估计不自动给出这组权重下的全零锚条件。命题 3.4(b) 允许另选权重。

取 $\mathcal A=I-J$，则 $q=x-y\in\mathcal A(x)$ 等价于 $q\in G(y)=\lambda T(y)$。对任意 $v\in T(y)$ 取 $x=y+\lambda v$，故输出误差界对整个 $G$ 成立，可取 $\widehat\chi=L$。由 $s^2-\sigma t^2\le\langle q,x-p\rangle\le st$ 得 $s\le Bt$，其中 $B=(1+\sqrt{1+4\sigma})/2$。若 $0\le\sigma<(1-L)/L^2$，则 $D=1-L^2B^2>0$。取

$$
U=-\varepsilon I=-\frac{B(B+1)}D I,\qquad
V=\beta I=\frac{1+L^2B}D I .
$$

由 $\varepsilon=\beta B^2+B$，对每个 $w\in Z$ 有 $\langle q,x-w\rangle\ge-B\lVert x-w\rVert^2\ge\beta s^2-\varepsilon\lVert x-w\rVert^2$。取 $\eta=\beta_k=\beta>1$，单位松弛给 $\Delta_k=2\beta-1-2\varepsilon L^2=1$。故命题 3.4(b) 的全部前件成立，所得线性结论仍限于充分小的初始球。若只检验局部输入或删去部分输出，则 $x=y+\lambda v$ 可能未受检，全零锚估计也须重证。

**等号反例。** 令 $B=1/L>2$，$S=\mathbb R_+e_1$，$b=(\sqrt{(B-1)^2-1},1)$，$c=-b/(B-1)$。给 $\operatorname{gph}P_S$ 加入全部 $(\xi c,\xi b)$，$\xi>0$，得到 $\operatorname{gph}J$，取 $T=(J^{-1}-I)/\lambda$。投影支锚积为零，新增支的最近输入锚为 $0$，$q=Bx$，$t=a=\xi$，$\langle q,y\rangle=-B(B-1)t^2$。输出 $y\notin S$ 的该原像唯一，迫使每个原点邻域的 $\widehat\chi\ge L$。从任意小的 $x^0=\xi c$ 选此步，任意允许权重在锚 $0$ 上都给 $\varepsilon\ge\beta_0 B^2-B$。故 $\Delta_0\le 2\beta_0-1-2(\beta_0B^2-B)L^2=2L-1<0$。这只排除等号时对全类全部选择的统一保证。

<a id="critical-cp"></a>
## 固定分解和单位松弛下的临界分离

[Track 2.1 定理 2、3](../topics/dd2/top_tier_track2.md#track-2-1-convex) 令 $T_{\mathrm{DD}}(L)=(1-L)/L^2$（$L<1/2$）或 $1/(2L^2)$（$L\ge1/2$）。对一步缺陷比 $\xi(t)=[-\Phi(t)]_+/t^2$ 或两步式 (13) 的 $D_\eta(t)/t^2$，要求每个 $0<u\le R$ 有

$$
g_R(u)=\inf_{u\le t\le R}\bigl(T_{\mathrm{DD}}(L)-\xi(t)\bigr)>0.
$$

闭凸一步的 $L\ge1/2$ 支及一般闭集的两步定理还要求 $\int_0^R g_R(u)^{-1/2}\,du<\infty$。闭凸一步的 $L<1/2$ 支在有限维无需此积分，在 Hilbert 空间另需目标在闭仿射包中含相对球。两步定理保证 $\sum_k\lVert x^{k+2}-x^k\rVert_M<\infty$，与一步长度有别。

取 [Track 2.2 的标量模型](../topics/dd2/top_tier_track2_split.md#track-2-2-example)

$$
f(u)=-u^2/3,\qquad h(v)=(v^2-|v|+\log(1+|v|))/4,\qquad
T(u,v)=(-2u/3+v,h'(v)-u).
$$

这是 $\min_u f(u)+h^*(u)$ 的原始–对偶包含。取 $A=f'$、$B^{-1}=h'$、$K=I$、$\gamma=\tau=\alpha_k=1$，故 $P=CC^*,\, Cq=(q,-q)$，令 $z=u-v$。两个近端目标的二阶导分别为 $1/3$ 和 $1+h''\ge5/4$，故各有唯一全局极小点。CP 更新满足 $u^+=3z,\ v^++h'(v^+)=5z$，并且 $T(u^+,v^+)=Cq$，其中 $w=u^+-v^+$，$q=z-w$。原零点只有 $(0,0)$，原始目标的唯一极小点为 $0$。

写 $t=|z|>0$，$a=|w|$，$b=|v^+|$。由 $5t=5b/4+b^2/(4(1+b))$ 得 $3t<b<4t$，$w$ 与 $z$ 异号，$a=b-3t$，且

$$
t-a=\frac{b^2}{5(1+b)}\sim\frac{16}5t^2,\qquad
\frac{a}{|q|}=\frac a{t+a}\longrightarrow\frac12 .
$$

所有约化图点都由此更新产生，故 $\lvert w\rvert\le r_G(w)/2$ 且 $L=1/2$ 最小。缺陷比 $-\langle q,w\rangle/t^2=a(t+a)/t^2$ 趋于 $2=T_{\mathrm{DD}}(1/2)$。[式 (10)](../topics/dd2/top_tier_track2_split.md#track-2-2) 给出的余量下界为 $\frac9{20}\frac{3t}{1+3t}$，满足积分条件。因而 $z^k\to0$，由两分量公式恢复 $(u^k,v^k)\to(0,0)$。若 $z^0\ne0$，相邻倒数之差趋于 $16/5$，故 $t_k\sim5/(16k)$。两分量交替变号，原始–对偶步长渐近于 $25/(8k)$，约化步长渐近于 $5/(8k)$。

下面保持同一算子、同一状态坐标及同一参数。

1. **EPLP 定理 2.4、3.3 与 ELP 定理 3.1。** 对任意对称 $V$，斜弱 Minty 在实际图点上要求 $-a(t+a)\ge(C^*VC)(t+a)^2$，故 $C^*VC\le-1/2$。在 PPPA 中 $\langle d_k,Pd_k\rangle=q^2$，式 (2.12) 给 $b_k=1+C^*VC\le1/2$。在 DR 与 CP 的分块权重下 $C^*VC=\beta_P+\beta_D$，也正是 CP 式 (13) 在单一奇异值、临界步长下的 $\bar\eta$。三者均无法满足 $1<2b_k$。
2. **Alcantara 命题 3.4(a),(b)。** 在约化前向图 $\mathcal A=I-(I+G)^{-1}$ 上，$\chi\ge\lim t/(t+a)=1/2$，$\widehat\chi\ge\lim a/(t+a)=1/2$。相对半单调性迫使 $\beta_k\le[t(t+a)+\varepsilon t^2]/(t+a)^2$，所以 $\limsup_k\beta_k\le(2+\varepsilon)/4$。两种误差界在式 (10) 中均给 $\limsup_k\Delta_k\le0$。
3. **Alcantara 命题 3.1。** 取 $\varepsilon=0$，即得 $\limsup_k(2\beta_k-1)\le0$，排除 (ii) 的严格余量。若 $U\succeq\mu I,\mu>0$，上式分子还要减 $\mu t^2$，与 $\beta_k\ge1/2$ 矛盾，故 (v) 的强正定分支也不适用。取 $U=0,V=I/2,\beta_k=1/2$ 仍满足 (i) 的 Fejér 不等式，因为 $t(t+a)\ge(t+a)^2/2$。

[Alcantara 引理 4.3 式 (28)](https://arxiv.org/html/2611.20523v2#S4) 将值域受限图的 $U\succeq\tau P$ 转成前向权重 $\tau I/(1+2\tau)$ 和 $(H+\tau I)/(1+2\tau)$。取 $\tau=0$、$\tau>0$、$\tau=-\sigma\in(-1/2,0]$ 时，定理 4.10、4.12 和推论 4.13 所用的前向条件分别落在刚排除的 3.1(ii)、3.1(v)、3.4 中。此处的 $\tau$ 是引理中的下界系数。定理 5.1 单独给出的是恢复估计，未被上述计算排除。

把同一约化迭代写成 $w\in J_G(z)$，还可直接与普通 PPA 比较。$\langle q,w\rangle=-a(t+a)<0$ 排除了 BLY 的星单调性。因 $(w,q)\to(0,0)$，Luke–Tam 定义 2 在任一原点图窗内与 $(0,0)$ 比较都要求 $\tau\ge\lim a(t+a)/t^2=2$，违反假设 2(d)(ii)。这两项判断只针对 $G$ 和单位近端步长。BLY 推论 3.12 对负的径向二次下界另给小步长满射性，注 3.13 明确指出该结论不保证点收敛。

<a id="models"></a>
## 原算子的变步长与 Hölder 误差界

**变步长。** [Track 3.1 定理 1、2](../topics/dd2/top_tier_track3_angles.md#track-3-1) 在双线性耦合模型上对每个 $\lambda>0$ 证明完整近端方程有根。取文中式 (10) 的光滑模型，$\alpha=1,a=5,\kappa=7$，要求每步距离至少减半。由联合估计，任取

$$
\lambda_k\ge (9+2\sqrt{39})/25\approx0.860
$$

即可，且这是保证全部输出达到目标的最小统一下界。仅用共同二次缺陷及线性误差界时，式 (9) 要求 $\lambda_k\ge3\ell\approx1.449$。保留一般目标角度时，式 (8) 给 $5\ell/2\approx1.207$，其中 $\ell=(1+\sqrt2)/5$。此处逐步更换联合近端方程的参数，未给变参数 CP 定理。

**Hölder 模型。** [Track 3.2 式 (1)–(7)](../topics/dd2/top_tier_track3_holder.md#track-3-2) 取一致线性观测的饱和损失，$T=\nabla f$，$S=Z=\{x:Ax=b\}$，$5/2\le p<3$，$m=p-1$。在 $D=\mathbb R^n$ 取完整普通 PPA，固定 $0<\lambda<1/L_f$，其中 $L_f$ 取该节给出的梯度 Lipschitz 常数。记 $t_k=d(x^k,S)$。在任一固定距离管内 $r_T(y)\asymp d(y,S)^m$。沿单位法向趋近任一解时，$d(y,S)/r_T(y)\to\infty$。又因 $x=y+\lambda T(y)$ 有 $d(x,S)\ge d(y,S)$，$\mathcal A=I-J_{\lambda T}$ 为单值且 $r_{\mathcal A}(x)=\lambda r_T(y)$。故原图、输入前向图和输出 $\lambda T$ 的局部线性界均失败。这排除了 Luke–Tam 假设 2(c)、EPLP 定理 2.13 和 Alcantara 命题 3.4 在相应普通 PPA 表示中的线性前件。

另一方面，$T(y)\perp\ker A$，故对每个 $p_*\in S$，式 (3) 给 $\langle T(y),y-p_*\rangle\ge0$。有限维连续性给 (Z3) 和零处半闭性，零误差时 BLY 推论 4.13 已保证点收敛。这里能进一步比较的是长度估计。只用 $\Phi=0$ 和同一 $\psi(\xi)=(\xi/c)^{1/m}$ 时，[式 (9)–(12)](../topics/dd2/top_tier_track3_holder.md#track-3-2-potential) 证明三段判据允许的每个比较级数都逐项不小于同一个发散级数，后者的项为 $\Theta(j^{-1/(2m-2)})$。同一组数据的耦合长度势却给

$$
\sum_{j\ge k}\lVert x^{j+1}-x^j\rVert
\le 2P(t_k),\qquad
P(t)=\frac{2^m t^{2-m}}{\lambda c(2-m)} .
$$

[保留正锚积](../topics/dd2/top_tier_track3_holder.md#track-3-2-signed) 还可用第三支。模型本身满足幂型 Kurdyka–Łojasiewicz 梯度不等式，且直接估计给出 $O(t_k)$ 的实际尾长，非解初值有 $t_k=\Theta(k^{-1/(p-2)})$。比较级数的限制只针对上述零缺陷数据。
