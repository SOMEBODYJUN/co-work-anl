# 微分几何复习稿：Boss-DG-B 页段 23–44（进行中）

本段目前覆盖物理页 23–25；原始页序见同目录 `source-transcript.md`。方括号内 `DG-B-p…` 为来源 ID。原稿蓝、红笔在文字中说明；以下蓝色 callout 是本次补证或纠错，不冒充原稿。原件没有对应旧 Markdown。

## 目录

1. 常曲率曲面、极小曲面与拓扑示意（第 23 页）
2. 全脐曲面的平面与球面证明（第 22–24 页接续）
3. 活动标架、指标升降与曲面的基本形式（第 23–25 页）
4. 自伴算子、法曲率极值与 Weingarten 映射（第 24–25 页）
5. 曲面基本定理的引入（第 25 页，续后页）
6. Gauss–Codazzi 相容性和曲率的内蕴性（第 26–28 页）
7. 测地线的三个表述（第 28 页，续后页）

## 1. 几何问题与示意

寻找常高斯曲率曲面：原稿画上窄下宽的封闭曲面示意；另记 $H=0$ 的极小曲面与四角翘起的曲面，旁注“同胚边界，故面积极小”。高斯—博内定理旁有球面与环面示意，下标 $0$ 与 $1$；紧接着列球面度量、欧氏度量及 $K<0$ 的双曲度量。逐幅图和原句见 [DG-B-p023-01–02]，两幅拓扑图不可用单个“曲率正负”替代。

> [!note] 蓝色·数学订正（DG-B-p023-01）
> 相同边界并不推出任意曲面的面积极小。极小曲面满足平均曲率 $H=0$，这是驻值的局部条件；面积最小还要比较允许的竞争曲面。原稿那句保留在转写中。

> [!note] 蓝色·图示说明（DG-B-p023-02）
> 球面、环面图下的 $0,1$ 可读作亏格标注；以两幅图、字形及高斯—博内的上下文为依据，待整稿核对老师在前段所用约定。球面和欧氏、双曲度量的简写也按原稿另列，避免把它们强行接成一个命题。

## 2. 全脐曲面的分类证明

第 22 页给出前提与 (1) 的开头；第 23 页蓝笔继续：若 $dn=0$，则 $n$ 恒定，$d(r\cdot n)=dr\cdot n=0$，故曲面落在法向量 $n$ 恒定的平面 $(r-r_0)\cdot n=0$。原稿红笔还提醒，二元函数的常值可以固定一个坐标后通过 $(u_1,v_1)\to(u_2,v_1)\to(u_2,v_2)$ 证明。[DG-B-p023-04]

若 $\mathrm{II}=c\mathrm I$，第 23 页令 $a=n_u+c r_u$、$b=n_v+c r_v$，展开 $dr\cdot(dn+c,dr)=0$。由 $r_u,r_v$ 的切向正交条件、混合偏导交换及 $n\cdot n=1$，推出 $a=b=0$；原笔逐项写出了 $r_u\cdot a$、$r_v\cdot b$、$r_u\cdot b$、$r_v\cdot a$ 的消失。[DG-B-p023-05] 第 24 页蓝笔对 $n_u=-cr_u,n_v=-cr_v$ 再作混合偏导，得到 $c_vr_u-c_ur_v=0$，因 $r_u,r_v$ 线性无关，所以 $c_u=c_v=0$。从而 $d(n+cr)=0$；若 $c\ne0$，存在常向量 $r_0$，使 $r-r_0=-n/c$，即 $|r-r_0|=1/|c|$。[DG-B-p024-04]

> [!note] 蓝色·前提与符号（DG-B-p023-05、DG-B-p024-04）
> 这里在连通的正则曲面参数域上讨论，$r_u,r_v$ 才处处线性无关；若 $c=0$ 则落在平面情形，球半径的式子只在 $c\ne0$ 时使用。$\mathrm{II}=c\mathrm I$ 的法向及第二基本形式号数须沿用第 22 页。

## 3. 活动标架、张量记号和基本形式

活动标架从 $(r(u,v),r_u,r_v,n)$ 开始；坐标改写为 $u^1,u^2$，$r_\alpha=\partial r/\partial u^\alpha$。重复指标使用求和约定：矩阵乘法 $C_{ij}=\sum_k A_{ik}B_{kj}$，混合指标写成 $C^i{}_j=A^i{}_k B^k{}_j$，$k$ 是哑指标。[DG-B-p023-03、DG-B-p024-01]

曲面的第一、第二基本形式在原稿写为 $\mathrm I=g_{\alpha\beta}du^\alpha du^\beta$、$\mathrm{II}=b_{\alpha\beta}du^\alpha du^\beta$。以切向量与法向量作基，$r_{\alpha,\beta}$ 分成切向 Christoffel 项 $\Gamma^\gamma_{\alpha\beta}r_\gamma$ 与法向 $C_{\alpha\beta}n$；$n_\beta$ 分成切向 $D^\gamma_\beta r_\gamma$ 及 $D_\beta n$。度量矩阵的逆记 $g^{\alpha\beta}$，以 $g_{\alpha\beta}$ 降指标、以其逆升指标：$X_\alpha=g_{\alpha\beta}X^\beta$、$b^{\xi\eta}=g^{\alpha\eta}g^{\beta\xi}b_{\alpha\beta}$。[DG-B-p024-02–03]

内积给出 $V\to V^*$ 的映射 $v\mapsto g_v$，其中 $g_v(w)=(v,w)$；它在非退化（此处正定）情形为同构。原稿特意将 $X^\beta\mapsto X_\alpha$ 与 $v\mapsto g_v$ 并列，并以红笔提出“指标”问题。[DG-B-p025-01]

> [!note] 蓝色·公式订正（DG-B-p024-02）
> 从 $n\cdot n=1$ 得 $D_\beta=0$；从 $n\cdot r_\alpha=0$ 微分得 $D^\gamma_\beta=-g^{\gamma\alpha}b_{\alpha\beta}$（当 $C_{\alpha\beta}=b_{\alpha\beta}$）。原稿在 $D^\gamma_\beta$ 后另写类似“$-\mathrm{II}^{-1}$”的简写，不能把第二基本形式的逆矩阵直接当作这个混合张量；原字形留在转写和图中。

## 4. 自伴算子、主曲率与法曲率

原稿以正定对称双线性型 $f$ 与另一对称双线性型 $g$ 定义自伴算子 $A$：$g(v,w)=f(Av,w)$，并写出 $f(Av,w)=f(v,Aw)$。在基下 $f=XBY^T$、$g=XCY^T$，其中 $B$ 正定、$C$ 对称；原稿使用 $A=CB^{-1}$ 的行向量约定。[DG-B-p024-05]

> [!note] 蓝色·矩阵约定（DG-B-p024-05）
> 若改用通常的列坐标和 $f(v,w)=v^TBw$，则由 $g(v,w)=f(Av,w)$ 得 $C=A^TB$，而 $f$-自伴给出 $A=B^{-1}C$。两种写法取决于向量置于行还是列，不能混用。

曲面上令 $f=\mathrm I$、$g=\mathrm{II}$，自伴算子 $S$ 满足 $\mathrm{II}(v,w)=\mathrm I(Sv,w)$。非零切向 $v$ 的法曲率 $k_n(v)=\mathrm{II}(v,v)/\mathrm I(v,v)$。原稿以 $f$-正交归一的特征向量 $v_i$ 展开 $v=\sum_i x_i v_i$，得到 Rayleigh 商
$$
\frac{g(v,v)}{f(v,v)}=\frac{\sum_i\lambda_i x_i^2}{\sum_i x_i^2}.
$$
因此极值为特征值的最大、最小值；原稿记 $\max=\lambda_1$、$\min=\lambda_n$，最大方向在 $\ker(A-\lambda_1I)$。原红笔说明，在该正交归一基中 $B=I$，便于运算。[DG-B-p024-04、DG-B-p025-04–05]

> [!note] 蓝色·指标顺序（DG-B-p025-04）
> 列坐标下形算子矩阵为 $S=G^{-1}B_{\mathrm{II}}$；原稿写的“$\mathrm I^{-1}\mathrm{II}$”是形式记法，不表示微分形式本身可直接求逆。

原稿还写 Weingarten 映射与 $\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$，右栏以下一串 $r_X,n_Y$ 的内积继续推导，末尾等号留待第 26 页接续。[DG-B-p025-06]

## 5. 基本定理引入

原稿列“5.2 曲面第一基本形式”，提出由 $\mathrm I,\mathrm{II}$ 寻找唯一曲面；“5.3 曲面论基本定理”以 $P(x,y),Q(x,y)$ 寻找 $f(x,y)$ 且 $f_x=P,f_y=Q$ 作引入，旁注奇点和 Green 公式，完整结论与条件须接第 26 页。[DG-B-p025-03]

> [!note] 蓝色·必要相容条件（DG-B-p025-03）
> 若 $P,Q$ 是 $C^1$ 且存在 $C^2$ 势函数 $f$，则必须有 $P_y=Q_x$；局部逆命题须限定单连通或足够小的矩形邻域。曲面基本定理还需要 Gauss、Codazzi 等相容方程，不能只据这一页写成定理。

## 6. 活动标架与 Gauss–Codazzi 方程

第 26 页把一阶方程组 $\partial y^i/\partial x^a=f^i_a(x,y)$ 与曲面活动标架的微分系统类比，要求核对 $b,\Gamma,C$ 的变换及推导 $\widetilde\Gamma$。从已知的 $r_1,r_2,n$ 及其导数恢复 $r,n$，不同求导顺序须相容；原稿列 Riemann 曲率记号与 Gauss、Codazzi 方程，并提醒边界条件和指标化简。[DG-B-p026-01–02]

原稿接着写 $b_{11}b_{22}-b_{12}^2=R_{1212}$，旁列 Riemann 曲率的内蕴意义、Gauss 方程的内外联系与 Christoffel 符号的内蕴性。形算子 $W$ 的行列式
$$
K=\det W=\frac{\det\mathrm{II}}{\det\mathrm I}
=\frac{b_{11}b_{22}-b_{12}^2}{g_{11}g_{22}-g_{12}^2}
=\frac{R_{1212}}{\det\mathrm I}.
$$
原稿称“高斯绝妙定理”，指出高斯曲率可由第一基本形式求出，因而等距变换保持它。[DG-B-p027-01–02]

> [!note] 蓝色·条件与指标（DG-B-p027-01–02）
> $R_{1212}=b_{11}b_{22}-b_{12}^2$ 使用本稿第二基本形式与曲率张量的号数约定；其他教材可能取负号。只有局部等距才必然保持 $K$，同一个 $K$ 的函数本身不足以保证两曲面局部等距。

在等温坐标 $\mathrm I=\lambda^2(du^2+dv^2)$ 中，原稿记录 $K=-\lambda^{-2}\Delta\log\lambda$。无脐点曲面、$K=0$ 与等距变形的几行提问在保真稿保留原样，不能据未完句推出充要条件。[DG-B-p027-02–03]

> [!note] 蓝色·公式解释（DG-B-p027-02）
> 此式中的 $\Delta=\partial_u^2+\partial_v^2$ 是参数平面的欧氏 Laplace 算子，$\lambda>0$；它展示了 $K$ 可从度量系数内蕴计算。

活动标架的导数拆成
$$
r_{\alpha,\beta}=\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
\qquad n_\beta=D^\gamma_\beta r_\gamma+D_\beta n.
$$
原稿逐项求系数：投影到 $n$ 得 $b_{\alpha\beta}=r_{\alpha,\beta}\cdot n$，传统记 $L=b_{11},M=b_{12},N=b_{22}$；$n\cdot n=1$ 给 $D_\beta=0$；对 $n\cdot r_\xi=0$ 求导并投影切向，再以 $g^{\xi\gamma}$ 升指标，得 $D^\gamma_\beta=-b_{\beta\xi}g^{\xi\gamma}=-b^\gamma_\beta$。[DG-B-p027-04–05、DG-B-p028-03]

> [!note] 蓝色·原笔符号订正（DG-B-p027-05）
> 第 27 页一行把 $b_{\beta\xi}$ 与 $n_\beta\cdot r_\xi$ 并列，少了负号；由 $\partial_\beta(n\cdot r_\xi)=0$ 得 $n_\beta\cdot r_\xi=-n\cdot r_{\xi,\beta}=-b_{\xi\beta}$。第 27 页还把 $\partial_\beta(n\cdot n)$ 写成 $n_\beta\cdot n$，严格说前者为后者的两倍，零的结论仍成立。

第 28 页另以逆矩阵 $g^{ij}$ 展开降指标 $v_i=g_{ij}v^j$ 和升指标 $v^i=g^{ij}v_j$，红笔提示标记度量 $g$ 及 $b^\gamma_\beta$ 的指标位置。[DG-B-p028-03–04]

高斯曲率的例子与对比按原稿保留：$\mathrm{II}\neq0$ 和局部等距的简记、圆柱和平面、圆锥与可展开面、正恒曲率球面和负恒曲率的双曲几何；还列 Gauss–Bonnet 公式和沿测地线的平行移动。[DG-B-p028-01]

> [!note] 蓝色·局部范围（DG-B-p028-01）
> 圆柱仅在局部与平面等距；完整圆锥离开顶点可局部展平，顶点处不满足光滑曲面假设。$K=0$ 不能推出 $\mathrm{II}=0$，圆柱就是反例。原稿的并列提示不读成全局等距断言。

## 7. 测地线的引入

原稿 6.1 列三个角度：测地曲率为零、局部最短、切向量沿曲线平行移动。旁图标明点 $p$、切面、法向 $n$、方向和夹角，底式 $k_n=k\cos\theta$。图示的完整形状见 `images/p028/r31.jpg`。[DG-B-p028-02]

> [!note] 蓝色·适用范围（DG-B-p028-02）
> 测地线在适当短的区间局部最短；长段可以不再全局最短。$k_n=k\cos\theta$ 的角 $\theta$ 应是曲率向量与曲面法向的夹角，图上另有 $\beta$，须结合第 29 页的定义核对。

## 8. 测地曲率、测地线方程

第 29 页接 $k_n=k\cos\theta$，写 $k_g=k\sin\theta$ 为曲线在曲面中的弯曲程度。正交参数网格图用曲线 $C$ 的切线夹角 $\theta(s)$ 说明方向；随后举一条坐标曲线的测地曲率公式 $k_{g1}=-(2\sqrt G)^{-1}\partial_v\log E$，并以 $k_g=0$ 引出测地线，球面图示经线与纬线的区别。[DG-B-p029-01–03]

> [!note] 蓝色·坐标曲线公式（DG-B-p029-02）
> 该公式还依赖正交坐标、曲线方向和法向的约定，$E=g_{11}$、$G=g_{22}$；若换曲线取向，符号会变。原笔没有给完整前提，此处只把它作为本页的例式。

测地线用弧长 $s$ 参数满足 $u^{\gamma\prime\prime}+\Gamma^\gamma_{\alpha\beta}u^{\alpha\prime}u^{\beta\prime}=0$。这是二阶常微分方程，给定一点与切向量有局部解；原稿把一阶线性系统的初值问题并列作类比，并画出可能的交会示意。[DG-B-p030-01–02]

> [!note] 蓝色·局部最短与自交（DG-B-p029-02、p030-02）
> 充分短的测地线段局部极短，测地线方程本身不保证延拓后的全程极短，也不排除不同参数时刻在整条曲面上相交。原笔“最短路时不一定”与“三个圆点”的速记不充当相反的定理。

## 9. Gram 矩阵恢复标架系数

非正交基中，已知向量 $V$ 与基 $e_i$ 的内积，令 $G_{ij}=e_i\cdot e_j$，就有 $(V\cdot e_i)_i=G(\lambda^i)_i$，因此 $(\lambda^i)_i=G^{-1}(V\cdot e_i)_i$。这个方法同样用于 $e_1'(t)$ 的坐标 $A_1^i$，也用于求活动标架中 $n_\beta$ 和 $r_{\alpha,\beta}$ 的切向系数。[DG-B-p029-04–05、p030-03–04]

第 30 页以 $n_\beta\cdot r_\alpha=-b_{\beta\alpha}$ 得 $D^\alpha_\beta=-g^{\alpha\eta}b_{\beta\eta}$，与第 28 页一致。$n_\beta=-b_\beta^{\ \alpha}r_\alpha$ 是 Weingarten 方程。[DG-B-p030-03–04]

> [!note] 蓝色·原笔末行符号（DG-B-p030-04）
> 原稿页底写 $n_\beta=\sum b_\beta^\alpha r_\alpha$，缺少负号；它上面的 $D^\alpha_\beta=-g^{\alpha\eta}b_{\beta\eta}$ 已明确负号，所以复习公式采用负号，保真稿仍录原行。

第 31 页的 lemma 令 $e_i=r_i$、$G_{ij}=e_i\cdot e_j$，对称混合偏导 $\partial_je_i=\partial_ie_j$。把 $A_{kij}=\partial_je_i\cdot e_k$ 作未知量，三项度量导数组合为
$$
A_{kij}=\frac12(\partial_jG_{ik}+\partial_iG_{jk}-\partial_kG_{ij}),
\quad \Gamma^m_{ij}=\sum_k g^{mk}A_{kij}.
$$
第 32 页列 $A=GC$、$C=G^{-1}A$，说明 Christoffel 系数完全由第一基本形式确定，不必直接知道嵌入的 $r_{ij}$。[DG-B-p031-02–03、p032-02]

> [!note] 蓝色·公式条件（DG-B-p031-02–03）
> 若 $e_i(u)$ 是任意变化标架，$\partial_je_i=\partial_ie_j$ 未必成立；该对称性在坐标标架 $e_i=\partial_i r$ 且 $r$ 足够光滑时才成立。本页 lemma 笔记的对称计算应在此条件下使用。

第 32 页下半复习升降指标：$V_i=g_{i\eta}V^\eta$，$V^i=g^{i\eta}V_\eta$。这里 $G^{-1}=(g^{ij})$，上标的 $V^i$ 是切向量分量，下标的 $V_i$ 是内积诱导的协变分量；它是第 24–25 页的线性同构在本页再现。[DG-B-p032-02]

## 10. 变分法入门

原稿从无限维空间的方向导数 $\left.\frac d{dt}F(f+tu)\right|_{t=0}$ 进入泛函驻值；固定两端的变分 $y+\varepsilon\eta$ 满足 $\eta(x_1)=\eta(x_2)=0$。对 $J(y)=\int_{x_1}^{x_2}L(x,y,y')dx$ 求一阶变分并分部积分，得到 Euler–Lagrange 方程 $\partial_y L-d(\partial_{y'}L)/dx=0$。[DG-B-p031-01、p032-01]

> [!note] 蓝色·端点条件（DG-B-p032-01）
> 固定端点要求扰动 $\eta$ 在端点为零，不要求原函数 $y(x_1),y(x_2)$ 都等于零；原笔有这样的并列简写，转写保留，推导时取正确的变分条件。

## 11. 曲线长度变分与极小曲面

第 33 页将曲线写成 $u^a(s)$，取变化 $u^a(s,t)=u^a(s)+tV^a(s)$，对长度 $L(C)=\int\sqrt{g_{\alpha\beta}\dot u^\alpha\dot u^\beta}\,ds$ 作变分，回到第 30 页的测地线方程。原稿特别说它是“最短线”的必要不充分条件；它是驻长条件，短段的极小性另需讨论。[DG-B-p033-01]

图像曲面 $z=u(x,y)$ 的面积泛函是 $A(u)=\iint_\Omega\sqrt{1+u_x^2+u_y^2}\,dxdy$。取边界为零的 $\eta$，$u_\varepsilon=u+\varepsilon\eta$，分部积分后得到
$$ (1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0. $$
这与平均曲率 $H=0$ 等价；原笔的“部分积分（补）”表示中间步骤尚未写出，不当作原件已有完整证明。[DG-B-p034-01–02]

> [!note] 蓝色·共形曲率式（DG-B-p034-02）
> $g=e^{2u}g_0$ 且目标曲率为常数 $\lambda$ 时，若以通常的正号 Laplace 算子 $\Delta_{g_0}=\operatorname{div}\nabla$，则 $K_g=e^{-2u}(K_0-\Delta_{g_0}u)$，即 $\Delta_{g_0}u-K_0+\lambda e^{2u}=0$；原笔简记 $\Delta u$，须按背景度量读。

第 35 页以力学的初值问题、路径作用量和电磁场方程作变分与微分方程的例子，分别记录 $m x''=-\nabla V$、Maxwell 各分量。第 36 页把沿曲面运动的约束力与测地线作类比：若力纯法向且速度与力垂直，则速率不变，切向加速度为零，在弧长仿射参数下满足测地线方程。[DG-B-p035-01–02、p036-01]

> [!note] 蓝色·受力类比（DG-B-p036-01）
> $\Gamma^\delta_{\alpha\beta}\neq0$ 本身不是坐标不变的“受到力”判据；在平直平面用曲线坐标也可有非零 Christoffel 符号。切向加速度须把 $\ddot u^\delta+\Gamma^\delta_{\alpha\beta}\dot u^\alpha\dot u^\beta$ 合在一起，且法向约束力还包含第二基本形式项。

## 12. 第二基本形式的升指标与 Gauss 相容式

第 33–34 页逐个升指标：对称度量矩阵 $G=(g_{ij})$、第二基本形式矩阵 $B=(b_{ij})$，升第一个指标为 $G^{-1}B$，升第二个为 $BG^{-1}$，两个都升为 $G^{-1}BG^{-1}$。例如 $b^{\mu\nu}=g^{\mu\eta}b_{\eta\zeta}g^{\zeta\nu}$；先后顺序在这个矩阵乘法中可明确检查。[DG-B-p033-02、p034-03]

活动标架 $F=(r_1,r_2,n)$ 满足 $\partial_\beta F=F A_\beta$，其中上左块为 Christoffel 系数，下左块为 $b_{\alpha\beta}$，上右块为 $-b^\delta_\beta$。交换两个偏导得零曲率矩阵条件 $\partial_\gamma A_\beta-\partial_\beta A_\gamma+[A_\gamma,A_\beta]=0$；比较分块得 Gauss 与 Codazzi 相容式。第 36 页只详细展开左上 $(1,1)$ 元素，写为 $R^1{}_{1\beta\gamma}=b^1_\gamma b_{1\beta}-b^1_\beta b_{1\gamma}$，其下标化要用 $g_{i\eta}$。[DG-B-p035-03–04、p036-02]

> [!note] 蓝色·曲率分量（DG-B-p036-02）
> 四下标 Riemann 张量的第一个下标由度量下降：$R_{i\alpha\beta\gamma}=g_{i\eta}R^\eta{}_{\alpha\beta\gamma}$。原稿页底的速记不能写成普遍的 $K=G R^1{}_{1\beta\gamma}$；二维 $K=R_{1212}/\det G$，须选正确的四个下标和号数约定。

## 13. 相容的一阶系统及坐标线

右栏第 37–38 页将标架积分抽象为 $Y_t=A(t,s)Y$、$Y_s=B(t,s)Y$。两方向交换给 $A_s-B_t+AB-BA=0$（按 $Y_t=AY,Y_s=BY$ 的列向量约定）；在 $s=s_0$ 解 $t$ 方程后，沿 $s$ 解第二方程。令 $F=Y_t-AY$，相容条件使 $F_s=BF$ 且 $F(t,s_0)=0$，唯一性便给 $F=0$。[DG-B-p037-03、p038-02–03]

> [!note] 蓝色·作用方向（DG-B-p038-02）
> 第 35 页采用行标架矩阵 $F_{\mathrm{frame},\beta}=F_{\mathrm{frame}}A_\beta$；这里右栏另用列向量 $Y_t=AY$。两个零曲率等式的乘法次序须各自按约定计算，不能直接把矩阵 $A$ 原封不动搬过去。

第 39 页在正交参数 $\mathrm I=E,du^2+G,dv^2$ 中，让 $u$ 坐标线为测地线；由测地曲率的例式 $k_{u}=-(2\sqrt G)^{-1}\partial_v\log E=0$，推得 $E=E(u)$。取 $\widetilde u=\int_{u_0}^u\sqrt{E(u)}du,\widetilde v=v$，则 $\mathrm I=d\widetilde u^2+\widetilde G(\widetilde u,\widetilde v)d\widetilde v^2$。固定 $\widetilde v$ 的 $\widetilde u$ 增量就是该坐标线的长度。[DG-B-p039-01–02]

第 40 页由此比较同一坐标带内两端点的曲线长度：$L(\widetilde C)=\int\sqrt{\dot{\widetilde u}^{,2}+\widetilde G\dot{\widetilde v}^{,2}}dt\ge\int|\dot{\widetilde u}|dt\ge|\widetilde u(q)-\widetilde u(p)|$。所以足够小的测地坐标邻域内，坐标测地线段达到最短。[DG-B-p040-01]

> [!note] 蓝色·范围（DG-B-p040-01）
> 不经过限制的两点可能没有全局最短测地线（例如去掉一点的平面中绕缺口的路径）；上面长度比较只在该坐标带且端点与坐标曲线相配时成立。原稿红笔绕点图与局部不等式须分开理解。

正交参数中 $\Gamma^1_{11}=E_u/(2E)$。第 40 页右栏继续以 $\mathrm I=v^2du^2+c^2dv^2$ 计算 Christoffel 符号，下一页须承接 $\Gamma^1_{12}$ 的值。[DG-B-p039-03、p040-03]

## 14. 沿曲线的 Darboux 标架

取单位切向 $e_1=r'(s)$、曲面法向 $e_3=n(s)$，并以 $e_2=e_3\times e_1$。沿曲线的 $e_1'$ 投影到法向得法曲率 $k_n=\langle r''(s),n\rangle$；切面内的投影是有向测地曲率 $k_g$，曲面法向的转动给测地挠率 $\tau_g$。第 39 页底三阶矩阵速记和第 40 页的三个内积/三重积共同给出这组量。[DG-B-p039-04、p040-02]

> [!note] 蓝色·有向三重积（DG-B-p040-02）
> 若 $(a,b,c)=a\cdot(b\times c)$，$e_2=n\times r'$，则 $k_g=r''\cdot(n\times r')=(r',r'',n)$；$\tau_g$ 的正负依所取 Darboux 矩阵约定，原稿的三重积保持原样。

第 37 页左栏的受力、惯性质量与时空间隔例子，以及第 38 页左栏的浅色曲线草图，是课堂旁例；保真稿逐图定位，不用它们推断这里的 Gauss–Codazzi 结论。[DG-B-p037-01–02、p038-01]

## 15. 正交度量的联络计算与常曲率模型

第 40–41 页的例子 $ds^2=v^2du^2+c^2dv^2$（在 $v\ne0,c\ne0$ 的坐标域）给 $\Gamma^1_{12}=\Gamma^1_{21}=1/v$、$\Gamma^2_{11}=-v/c^2$，其他该例所需系数为零。于是测地线方程
$$u''+2(v'/v)u'=0,\qquad v''-(v/c^2)(u')^2=0,$$
第一式可积分为 $(v^2u')'=0$。令 $\rho=cv,\theta=u/c$，度量变为 $d\rho^2+\rho^2d\theta^2$；在局部可展成欧氏平面，平面直线的极坐标方程可以写成 $\rho\sin(\theta-\theta_0)=P$。$\rho$ 取正与角度范围需按所在坐标片选定。[DG-B-p040-03、p041-03–04、p042-03–04]

测地平行坐标在一条基准曲线附近可写为 $ds^2=du^2+G(u,v)dv^2$，取基准曲线 $u=0$ 的弧长坐标且其为测地线时，有 $G(0,v)=1$、$G_u(0,v)=0$；记 $h=\sqrt G$，则 $K=-h_{uu}/h$。当 $K$ 为常数，$h_{uu}+Kh=0$，在这些**平行坐标初值**下解为 $h=\cos(\sqrt K,u)$（正曲率）、$1$（零曲率）、$\cosh(\sqrt{-K},u)$（负曲率），各式仅在坐标可用的局部读。[DG-B-p041-01–02、p042-01]

> [!note] 蓝色·两种初值（DG-B-p041-01、p042-01）
> 原稿第 42 页另列 $h=\sin(\sqrt K,u)/\sqrt K$、$u$、$\sinh(\sqrt{-K},u)/\sqrt{-K}$ 对应的三种度量；这些满足测地**极坐标**的 $h(0)=0,h_u(0)=1$，与上页测地**平行坐标** $h(0)=1,h_u(0)=0$ 不同，故复习时按初值分开，不把两列混作同一解。原图零曲率中列 $du^2+dv^2$，若统一采用极坐标则应为 $du^2+u^2dv^2$。

第 42 页末又记等温坐标 $ds^2=\lambda(u,v)(du^2+dv^2)$，这是另一种局部正交坐标形式；这里没有在原笔中给出从上述平行坐标到等温坐标的具体变换。[DG-B-p042-04]

## 16. 指数映射、法坐标与测地极坐标

对 $p\in S$、$v\in T_pS$，取初始条件 $\gamma_v(0)=p,\dot\gamma_v(0)=v$ 的测地线，在定义域内设 $\exp_p(v)=\gamma_v(1)$。固定 $p$ 的零向量附近，指数映射给局部坐标；线 $t\mapsto\exp_p(tv)$ 是从 $p$ 发出的径向测地线。第 42–43 页的切平面图、两条从 $p$ 出发的弧以及球面径线图合起来说明这一点。[DG-B-p042-02、p043-01–02]

> [!note] 蓝色·法坐标的消失系数（DG-B-p043-02）
> 法坐标在**中心 $p$** 有 $\Gamma^a_{ij}(p)=0$，不保证邻近每点均为零；这也不是曲率为零。原笔把此结论写在指数映射径线图后，第 43 页右栏的完整测地线分量式提供计算语境。

以 $p$ 的正交切向基给 $v^1=s\cos\theta,v^2=s\sin\theta$，经 $\exp_p$ 得测地极坐标。定 $s$ 的像是以 $p$ 为中心的小测地圆；射线 $\theta=\text{常数}$ 是径向测地线。在指数映射为微分同胚的小邻域，Gauss 引理使小测地圆与这些径向测地线正交，$s$ 是从中心沿射线量的弧长。第 44 页图中多条射线与围住它们的圆弧交会，对应页末的“正交”。[DG-B-p044-01–03]

第 44 页四条课堂提纲仅首项“指数映射（测地极坐标）”和最后的图文线索较清楚；第二、三项留在保真稿的疑字状态。下一页第 45 页另起双曲度量的主题，不能把其 $K=-1$ 模型倒填入本页。[DG-B-p044-02–03]
