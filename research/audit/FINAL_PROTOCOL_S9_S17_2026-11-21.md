# 原协议 §9–§17 最终数学验收审计（2026-11-21）

## 审计范围和状态约定

本文件严格按用户原协议第四至第七部分的题号展开，并补答第八部分 28 问和第九部分 10 项交付物。审计对象固定为当前 PPA 仓库的 DD1–DD2 规范正文、Claim 版本和失败路线。

状态含义沿用 RESEARCH_PROTOCOL.md：

- Proved：规范正文可逐步重构，假设和量词已核对。
- Sharp：已有声明对象类的取等或反例。
- Recovered：严格恢复既有结果或其明确特例。
- Conditional：需要明确附加条件。
- Partial：有可靠中间结果，但主目标未闭合。
- Open：存在明确未解决义务。
- Refuted：有精确反例。
- Invalid：原表述缺少必要条件。

主要证据是 pppa_recovery.md、dual_eb.md、relaxation.md、inexact.md、splitting.md、C404–C406、P0 先行性审计、P2/P3 审计和其他固定步审计。机器验证不替代证明，selected relation 不替代 full graph。

证据定位：

- [约化与 shadow recovery](../topics/dd2/pppa_recovery.md)
- [双残差和联合几何](../topics/dd2/dual_eb.md)
- [方向松弛](../topics/dd2/relaxation.md)
- [非精确 DD2](../topics/dd2/inexact.md)
- [CP/DR 与其他分裂](../topics/dd2/splitting.md)
- [P0 先行性审计](DD2_P0_PRIOR_ART_2026-11-21.md)
- [P2/P3 审计](DD2_PRO_COMPLETION_2026-11-20.md)
- [其他固定步审计](DD2_OTHER_SPLITTING_AUDIT_2026-11-21.md)
- [C404](../../CLAIMS.md#c404)、[C405](../../CLAIMS.md#c405)、[C406](../../CLAIMS.md#c406)

---

# §9 约化前向表示

<a id="dd2-closed-range-factorization-acceptance"></a>
## §9.1 P=CC* 分解

**状态：Proved。**

固定实 Hilbert 空间 \(\mathcal H\) 和有界自伴半正定 \(P\ne0\)。[Alcantara v1 §2.2，式 (2)–(3)](https://arxiv.org/pdf/2611.20523v1#page=5) 的有效分解要求 \(C\) 从 Hilbert 约化空间有界同构到 \(\operatorname{ran}P\)，并且 \(P=CC^*\)。在这个意义下，闭值域是充要条件。

若 \(\mathcal R=\operatorname{ran}P\) 闭，自伴性给 \(\mathcal R=(\ker P)^\perp\)，所以 \(\mathcal H=\mathcal R\oplus\ker P\)。任取 \(r=Px\in\mathcal R\)，分解 \(x\) 后有 \(r=P\Pi_{\mathcal R}x\)。因此 \(P_{\mathcal R}=P|_{\mathcal R}:\mathcal R\to\mathcal R\) 满射，且在 \(\mathcal R\) 上核为零。由有界逆定理和正算子的谱定理，\(P_{\mathcal R}^{1/2}\) 及其逆均有界。令 \(C=\iota_{\mathcal R}P_{\mathcal R}^{1/2}\)，则 \(C^*=P_{\mathcal R}^{1/2}\Pi_{\mathcal R}\) 从 \(\mathcal H\) 满射到 \(\mathcal R\)，直接相乘得 \(CC^*x=Px\) 对每个 \(x\in\mathcal H\) 成立。反向，若 \(C\) 有界同构到 \(\operatorname{ran}P\)，其像按原范数完备，从而闭。

**复核。** 有限维闭值域自动成立。无限维以 \(\ell^2\) 上的 \(Pe_n=n^{-2}e_n\) 检验边界：其值域稠密而不闭，\((1/n)_n\) 不属值域，且 \(\|P^{1/2}e_n\|=1/n\)。普通平方根仍给代数分解，\(P^{1/2}\) 在其像上的逆却无界，不能提供闭值域版的统一恢复常数。分解只用原空间和 \(P\)，不依赖原算子是否 admissible。\(P=0\) 可用零维因子，论文排除此退化情形。

<a id="dd2-reduced-space-acceptance"></a>
## §9.2 约化空间

**状态：Proved。**

取 [§9.1](#dd2-closed-range-factorization-acceptance) 的闭值域 \(\mathcal R=\operatorname{ran}P=(\ker P)^\perp\)，配原空间限制的 Hilbert 内积。物理输入 \(x\) 的约化变量是 \(z=C^*x=P_{\mathcal R}^{1/2}\Pi_{\mathcal R}x\)，物理影子 \(y\) 的约化变量是 \(w=C^*y\)。因此 \(z\) 决定物理值域分量 \(\Pi_{\mathcal R}x=P_{\mathcal R}^{-1/2}z\)，同一 \(z\) 的所有原像相差 \(\ker P\) 的向量。

也可从商空间看同一结构：给 \(\mathcal H/\ker P\) 装上范数 \(\|[x]\|_P=\sqrt{\langle Px,x\rangle}\)，则 \([x]\mapsto C^*x\) 定义良好、满射且等距，故该范数下商空间完备。选定物理目标 \(S^*\subseteq\operatorname{zer}A\) 时，其约化像是 \(S=C^*S^*\)，并且 \(\inf_{p\in S^*}\|x-p\|_P=d(z,S)\)。全零集的像是 \(Z_r=C^*(\operatorname{zer}A)\)，可严格包含 \(S\)。

**复核。** 对照 [Alcantara v1 §2.2 式 (2)–(4) 与 §4.1 式 (18)](https://arxiv.org/pdf/2611.20523v1)，核对约化变量含 \(P_{\mathcal R}^{1/2}\) 权重、值域分量的反解与核坐标的不可识别性。若 \(P=\operatorname{diag}(4,0)\)，则 \(z=2x_1\)，而物理正交投影的可见坐标为 \(x_1\)。这验证两个坐标的区别。闭目标和原 lift 可达性留在各自的条件中。

<a id="dd2-reduced-forward-graph-acceptance"></a>
## §9.3 图关系

**状态：Proved。**

令 \(A:\mathcal H\rightrightarrows\mathcal H\)、\(A_{\mathcal R}(y)=A(y)\cap\mathcal R\)、\(\mathscr H(z)=(P+A)^{-1}Cz\)、\(G=(C^*A^{-1}C)^{-1}:\mathcal R\rightrightarrows\mathcal R\)。任意 \(z,w\in\mathcal R\)，写 \(q=z-w\)。由 \(CC^*=P\)，\(y\in\mathscr H(z)\) 且 \(C^*y=w\) 等价于 \(Cz-Py=Cq\in A_{\mathcal R}(y)\) 且 \(C^*y=w\)。对 \(y\) 取存在量词即得到 \(w\in C^*A^{-1}C(q)\)，也就是 \(q\in G(w)\)。所以完整约化影子满足
\[
C^*\mathscr H(z)=J_G(z),\qquad
F(z):=z-C^*\mathscr H(z)=\{q:z-q\in G^{-1}(q)\}=J_{G^{-1}}(z).
\]
这些是逐输入的集合值等式，空纤维也保留。这里 \(J_{G^{-1}}\) 是逆算子的预解式，与取 \(J_G\) 的逆关系是不同运算。任意物理输入 \(x\) 若满足 \(C^*x=z\)，则 \(Px=Cz\)，因此 \(\mathscr H(z)\) 恰为该输入下的全部原近端输出。

原松弛步 \(x^+=x+\alpha(y-x)\) 作用 \(C^*\) 后是 \(z^+=z-\alpha q\)、\(q\in F(z)\)。反之，每个完整约化图值都至少有一个物理影子 lift，对任意当前物理输入的同一约化像皆可用该 lift 实现。原图证明本身不要求单值、单调或全域非空，算法须对采用的全部输入另外保证覆盖和留域。若声明允许子图，须只使用其实际提供的 lift。

**复核。** 逐式对照 [Alcantara v1 §4.1，命题 4.1–4.2，式 (18)–(27)](https://arxiv.org/pdf/2611.20523v1#page=12)，分别核原方程、约化输出的完整图和前向图的逆关系。原文 §4 的轨道定理另采用全域覆盖；本文的逐输入等式先成立，再检验轨道条件。

<a id="dd2-reduced-domain-fibers-acceptance"></a>
## §9.4 单值、多值与局部定义

**状态：Proved。**

由[完整图恒等式](#dd2-reduced-forward-graph-acceptance)，\(\operatorname{dom}F=\operatorname{dom}J_G=\operatorname{dom}\mathscr H=\{z:Cz\in\operatorname{ran}(P+A)\}\)。对任意这个定义域中的输入，\(F(z)\) 单值当且仅当物理影子纤维包含在同一个 \(\ker P\) 仿射陪集中；若纤维有两点的差不在核内，前向图就有不同约化值。局部定义等价于整个工作窗包含在上述定义域内。轨道无穷续接还需后继输入留在其有效域中。

物理影子多值但前向图单值的情形由 [C404 的交替核分量例](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery) 给出。原并行复合 \(G\) 的单值性是另一项性质：取 \(P=C=I\) 及 \(A=N_{\{0\}}\)，有 \(F=I\) 但 \(G(0)=\mathcal H\)；在实线上取 \(P=C=I\) 及 \(A(y)=y^2-y\)，则 \(G=A\) 单值，\(z>0\) 时完整影子有两个根 \(\pm\sqrt z\)，故 \(F(z)\) 多值，\(z<0\) 无根。若取 \(A(y)=\tanh y-y\)，原近端方程为 \(z=\tanh y\)，恰在开区间 \((-1,1)\) 有唯一解，给出严格局部而非全域的例子。

**复核。** 对照 [Alcantara v1 Definition 2.4 与式 (4)、(19)](https://arxiv.org/pdf/2611.20523v1)，分别核对物理 admissibility 的全域和单值两个要求，以及本文的逐输入像集判据。三个一维原方程中分别核对全部输出及空纤维。

<a id="dd2-reduced-zero-set-acceptance"></a>
## §9.5 零集关系

**状态：Proved。**

在[完整图恒等式](#dd2-reduced-forward-graph-acceptance)中令 \(q=0\)。对任意 \(z\in\mathcal R\)，由 \(C0=0\) 得
\[
0\in F(z)\iff 0\in G(z)\iff \exists y\in\mathcal H\ \big(C^*y=z,\ 0\in A(y)\big).
\]
值域限制保零因为 \(0\in\mathcal R\)。因此 \(\operatorname{zer}F=\operatorname{zer}G=C^*(\operatorname{zer}A)\) 是集合等式。原零点 \(y\) 自动属于 \(\mathscr H(C^*y)\)，因为 \(C(C^*y)=Py\in(P+A)y\)。反过来，在约化零点处仅当影子满足 \(C^*y=z\)（等价于选择 \(q=0\)）时，它才是原零 lift。

选定目标 \(S^*\subseteq\operatorname{zer}A\) 时，\(S=C^*S^*\) 只保证包含于完整约化零集。例如实线上 \(P=I\)、\(A(u)=u^2-1\)、\(S^*=\{1\}\) 时，\(S=\{1\}\subsetneq\{-1,1\}\)。对同投影的原零点，[交替核分量例](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)给出两个不同原零点在约化中无法区分的情况。若把完整图削成允许子图，可能删去某个零点的全部零边，因而子图零集只能在保留这些 lift 时与完整零集相同。

**复核。** 对照 [Alcantara v1 Proposition 4.2，式 (26)–(27)](https://arxiv.org/pdf/2611.20523v1#page=12)，直接从 \(q=0\) 的原方程核对双向包含。两个有限维模型分别检验选定目标的严格包含与核方向投影误识别。

<a id="dd2-projected-closedness-acceptance"></a>
## §9.6 投影目标闭性

**状态：Proved。**

闭物理目标的约化像未必闭。取 \(P=\operatorname{diag}(1,0)\)、\(A(u,v)=(1-uv,0)\)，物理全零集是闭双曲线 \(Z=\{uv=1\}\)，而 \(C^*Z=\mathbb R\setminus\{0\}\)。任意约化输入 \(z\) 有物理影子 \((z-1,0)\)，因此全域覆盖仍无法排除这个反例。当 \(z\to0\) 沿非零值趋近时，其零点原像 \((z,1/z)\) 逃离一切有界集。

充分条件是对每条范数收敛的约化目标列 \(z_j\to z\)、\(z_j\in C^*S^*\)，存在一列有界物理目标原像 \(x_j\in S^*\)、\(C^*x_j=z_j\)。有限维闭目标下，可从有界 \(x_j\) 抽强收敛子列。Hilbert 空间中，若 \(S^*\) 弱序列闭，可抽弱收敛子列。两种情况下极限 \(x\) 都在目标内，有界线性映射的相应连续性给 \(C^*x=z\)。如果采用原文的有界影子恢复，则所有零点原像也是对应输入的影子，故它是获取上述有界零 lift 的充分条件；单条轨道影子有界只控制该轨道。

**复核。** 直接算出反例的原零集、约化零集和全域影子，为每条收敛目标列核验足够的 lift 量词。对照 [C404 的闭性与有界恢复条件](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)，区分目标闭性、最近点存在和轨道极限识别。

<a id="dd2-reduced-nearest-anchor-acceptance"></a>
## §9.7 最近点

**状态：Proved。**

任何非空有限维闭集在每个输入有最近点：距离极小化列有界，可抽取在目标内收敛的子列。Hilbert 空间中，弱序列闭性使对应的弱聚点留在目标，范数的弱下半连续性给最近点。非空范数闭凸集弱闭，且由中点恒等式知最近点唯一，因此存在通常的单值投影。非凸情况下投影可以多值，例如 \(\{-1,1\}\) 在输入 0 处的最近点有两个。

一般 Hilbert 范数闭集无法保证最近点存在。令 \(S=\{(1+1/n)e_n:n\ge1\}\subset\ell^2\)，其不同点之间距离至少 \(\sqrt2\)，故为范数闭集。输入 0 的距离下确界是 1 且不取到。这个障碍即使在 \(P=I\) 的约化中也原样保留。若不具备上述闭性或凸性条件，须在实际测试窗直接核对相应输入的最近点是否存在。

对只使用平方能量的论证，可以改用近似锚 \(p_j\in S\)，但要同时要求 \(\|x-p_j\|\to t=d(x,S)\) 和 \(\liminf_j\langle x-y,y-p_j\rangle\ge\Phi(t)\)。每个 \(j\) 由平方展开得 \(s^2+a^2\le\|x-p_j\|^2-2\langle x-y,y-p_j\rangle\)，取上极限得到原能量界。仅有极小化列而没有第二个条件不足以传递方向缺陷。

**复核。** 对照 [C404 的最近锚与近似锚条件](../topics/dd2/pppa_recovery.md)，直接核对闭不取距例的点间距、极小化序列及上极限方向。最近锚的存在、唯一性和原目标闭性分别成立于各自前提。

<a id="dd2-reduced-anchor-defect-acceptance"></a>
## §9.8 缺陷传递

**状态：Proved。**

令 \(S^*\subseteq\operatorname{zer}A\) 非空，\(S=C^*S^*\)。对实际物理边 \((x,y)\) 取 \(z=C^*x,w=C^*y,q=z-w\)。约化最近锚 \(p\in P_S(z)\) 的每个原像 \(x_*\in S^*\) 都是物理 \(P\)-最近锚，反之亦然，因为 \(\|x-x_*\|_P=\|z-C^*x_*\|\)。若对应原边满足
\[
\langle P(x-y),y-x_*\rangle\ge\Phi(d_P(x,S^*)),
\]
则约化边满足同一 \(\Phi\)，因为
\[
\langle q,w-p\rangle=\langle P(x-y),y-x_*\rangle.
\]
因此有符号的 \(\Phi\) 逐边原样传递，等式也给出逆向。对于同一 \((z,q,p)\)，换用该纤维内的其他物理影子或最近锚原像不会改变内积。若原始假设只在某些物理输入、影子或锚上证实，要保证完整约化图上的条件，须让每个受检 \(q\) 至少有一条满足条件的原边及匹配最近锚。单一物理选择只证明其实际诱导的边。

若入口用普通原范数的输出缺陷 \(\langle a,y-x_*\rangle\ge-D_0(\|y-x_*\|)\)，其中 \(a=Cq\) 且 \(D_0\) 非减，在匹配原锚处加上 \(\|y-x_*\|\le K\|z-p\|\) 的恢复界，就得到约化下界 \(-D_0(Kd(z,S))\)。这个额外估计用于控制核方向；通常不能用物理欧氏最近锚直接替代 \(P\)-最近锚。

**复核。** 从内积的伴随定义重算等距传递，核对有符号原函数、最近锚原像的存在量词及全图 lift。对照 [C404 的原 P-锚与物理范数入口](../topics/dd2/pppa_recovery.md) 和 [Alcantara v1 Lemma 4.3](https://arxiv.org/pdf/2611.20523v1#page=13)，后者的二次型前向传递有自己的全锚与矩阵条件。

<a id="dd2-reduced-residual-transfer-acceptance"></a>
## §9.9 正则性传递

**状态：Proved。**

精确真残差关系为
\[
r_G(w)=\inf_{C^*y=w}r^C_{A_{\mathcal R}}(y),
\quad
m_Cr_G(w)\le\inf_{C^*y=w}r_{A_{\mathcal R}}(y)\le M_Cr_G(w).
\]
其中 \(r^C_{A_{\mathcal R}}(y)=\inf_{v\in A_{\mathcal R}(y)}\|C^{-1}v\|\)，\(m_C=1/\|C^{-1}\|\)、\(M_C=\|C\|\)，空纤维下确界为无穷。公式来自 \(G(w)=\{C^{-1}v:C^*y=w,\ v\in A_{\mathcal R}(y)\}\) 的完整并集，以及 \(m_C\|q\|\le\|Cq\|\le M_C\|q\|\)。

设原误差模 \(\psi\) 连续非减。若 \(d_P(y,S^*)\le\psi(r_{A_{\mathcal R}}(y))\) 在整个相关物理纤维上成立，则每个图值 \(q\in G(w)\) 有某个 lift 提供 \(d(w,S)\le\psi(M_C\|q\|)\)。对全部 \(q\) 取下确界并用连续性，得 \(d(w,S)\le\psi(M_Cr_G(w))\)。若入口是全纤维的普通范数界 \(d(y,S^*)\le\psi(r_{A_{\mathcal R}}(y))\)，则距目标投影时再乘 \(M_C\)。如入口只在物理小窗内验证，需要使全部小约化图值有落在该窗内的 lift；大图值可在足够小的目标窗中由正阈值界自动控制。

逆向从约化输出误差界只能直接恢复物理 \(P\)-距离的相应误差界，使用 \(r_G(C^*y)\le r_{A_{\mathcal R}}(y)/m_C\)。恢复普通物理距离需要额外控制核方向。对输入算子 \(F\) 则利用 \(|d(z,S)-d(w,S)|\le\|q\|\) 后在相应完整图值取下确界。这里模函数一般多出线性位移项。

**复核。** 用完整纤维并集重算双边常数及正向和逆向残差的位置。核对[全纤维公式及局部 lift 条件](../topics/dd2/pppa_recovery.md#dd2-pppa-gauges)，以[远端 lift 反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-reduced-regularity-counterexample)复核“物理局部”不能自动代入“完整约化”。

<a id="dd2-reduced-projection-kernel-obstructions"></a>
## §9.10 投影、核空间与非满射障碍

**状态：Proved。**

在闭值域情形，仍有三个独立的失效机制。

- [闭双曲线](#dd2-projected-closedness-acceptance)在全域物理影子覆盖下有非闭的目标约化像，零 lift 沿核方向无界。
- [两个物理零 lift](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-reduced-convergence-shadow-counterexample)诱导同一个约化零点，几何收敛的约化轨道无法区分交替选择的两个核坐标。[完整约化真残差的远端 lift](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-reduced-regularity-counterexample)还表明，控制选定或近端的物理原像不保证控制全部约化图值。
- [局部定义的算子](#dd2-reduced-domain-fibers-acceptance)可取 \(P=C=I\)、\(A(y)=\tanh y-y\)，此时 \(P+A=\tanh\) 不满，完整前向图的输入域恰为 \((-1,1)\)。有界同构的坐标分解不推出近端覆盖。

若放弃闭值域，\(C^*\) 本身可能不满。取 \(\mathcal H=\ell^2\)、\(Pe_n=n^{-2}e_n\)、\(C=P^{1/2}\)，并用 \(\overline{\operatorname{ran}P}=\ell^2\) 当作候选约化空间。对 \(A=0\)，任意原空间输入的物理方程 \(Py=Px\) 有唯一解 \(y=x\)。但 \(z=(1/n)_n\) 在候选空间内，不在 \(\operatorname{ran} C^*\)，且 \(Cz\notin\operatorname{ran}P\)，故 \((P+A)^{-1}Cz\) 为空。若将约化空间改为实际像集，其继承范数下不完备；直接套用闭值域的 Hilbert 与恢复合同会改变对象。

**复核。** 分别核对目标像、同投影原像、完整残差下确界、\(\operatorname{ran}(P+A)\) 和 \(\operatorname{ran}C^*\) 的失效位置。非闭值域例的物理方程处处唯一，不能借此推断任意候选约化输入有物理 lift。

<a id="dd2-general-reduced-modulus-acceptance"></a>
## §9.11 一般非线性误差模

**状态：Proved。**

设 \(\psi:[0,\infty)\to[0,\infty)\) 连续非减、\(\psi(0)=0\)。[§9.9](#dd2-reduced-residual-transfer-acceptance) 的物理到约化输出推导保留整个函数，只按原范数和残差的常数作换算，形式为 \(c_1\psi(c_2\rho)\)。若该输出界记为 \(d(w,S)\le\psi_G(r_G(w))\)，则对任意完整近端边 \(q=z-w\)，
\[
d(z,S)\le d(w,S)+\|q\|\le\psi_G(\|q\|)+\|q\|.
\]
在完整 \(q\in F(z)\) 上取逼近下确界的图值列并用连续性，得 \(d(z,S)\le(\psi_G+\mathrm{id})(r_F(z))\)。从输入界反推输出界时，交换距离三角不等式的两个点，在完整 \(q\in G(w)\) 上取下确界，也多出 \(\mathrm{id}\) 项。局部版本要求小图值的另一端进入对应工作窗，大图值由正残差阈值处的模常数控制。

\(+\mathrm{id}\) 一般不能省略：取实线 \(G(w)=aw\)、\(a>0\)，则 \(F(z)=az/(1+a)\)，对应的最优线性常数分别为 \(1/a\) 和 \(1/a+1\)。取 \(G(w)=-aw\)、\(0<a<1\)，两个最优常数分别为 \(1/a\) 和 \(1/a-1\)，这次输出方向需要额外的 1。对局部 Hölder 模 \(K\rho^\beta\)、\(0<\beta<1\)，在 \(0\le\rho\le\eta\) 可用 \(\rho\le\eta^{1-\beta}\rho^\beta\) 吸收线性项。一般函数则用换算后的模重新评价 \((I+\psi)^{-1}\)、缺陷吸收和长度可积性。

**复核。** 双向以同一实际图边取完整残差下确界，检查连续性、近原像与局部残差阈值。两个单值线性算子直接实现输入或输出方向的准确位移常数，证明非线性传递并不等于把原函数逐字照搬到不同位置。

<a id="dd2-alcantara-quadratic-recovery-acceptance"></a>
## §9.12 Alcantara 二次参数版本

**状态：Equivalent / Recovered。**

在同一完整物理图上，设对指定的每个原零锚 \(x_*\) 与值域图点 \((y,Cq)\) 有
\[
\langle q,C^*(y-x_*)\rangle\ge
\langle y-x_*,U(y-x_*)\rangle+\langle q,C^*VCq\rangle .
\]
若 \(U\succeq\tau P\)，记 \(H=I_{\mathcal R}+C^*VC\)、\(d=z-C^*x_*\)。由于 \(C^*(y-x_*)=d-q\)，展开得
\[
(1+2\tau)\langle q,d\rangle\ge
\tau\|d\|^2+\langle q,(H+\tau I_{\mathcal R})q\rangle
+\|(U-\tau P)^{1/2}(y-x_*)\|^2.
\]
这逐式恢复 [Alcantara v1 Lemma 4.3，式 (28)](https://arxiv.org/pdf/2611.20523v1#page=13)。当 \(\tau>-1/2\)，除以 \(1+2\tau\) 并舍去非负末项，即得约化二次模 \(U_r=\tau I_{\mathcal R}/(1+2\tau)\)、\(V_r=(H+\tau I_{\mathcal R})/(1+2\tau)\)。正定对象是这个约化组合，而不是单独的 \(C^*VC\)。

若 \(U_r\succeq-\varepsilon I\)、\(V_r\succeq\eta I\)、\(\eta>0\)，沿边用 \(\langle q,V_rq\rangle\ge\beta \|q\|^2\) 和 \(0<\alpha\le2\beta\)。令 \(t=d(z,S),u=d(z-\alpha q,S),s=\|q\|\)、\(\delta=\alpha(2\beta-\alpha)\)。对匹配的最近锚展开，或用距离趋于 \(t\) 的全锚列取极限，得 \(u^2\le(1+2\alpha\varepsilon)t^2-\delta s^2\)。输入误差界 \(t\le\chi s\) 给净余量 \(\delta-2\alpha\varepsilon\chi^2\)。输出误差界 \(d(z-q,S)\le\widehat\chi s\) 则给 \(u\le b s\)、\(b=\widehat\chi+|1-\alpha|\)。与同一步平方估计合并，得 \((b^2+\delta)u^2\le b^2(1+2\alpha\varepsilon)t^2\)，净余量为 \(\delta-2\alpha\varepsilon b^2\)。这正是[命题 3.4 的两条二次余量](DD2_P0_PRIOR_ART_2026-11-21.md)；原轨道结论还使用全锚、图覆盖、局部窗和统一余量。

**复核。** 按原论文 Definition 2.1 核对 \(U\) 二次项的加号，修正先行性审计中的抄录错误。核对 \(\tau=-\sigma\) 时 \(\operatorname{Corollary}\ 4.13\) 的 \(0\le\sigma<1/2\)、\(H-\sigma I\) 正定与公式 (36)–(37)。弱极限识别和物理影子恢复则分别使用原定理的零值 demiclosedness、零纤维或恢复假设，不能由二次代数等式直接得到。

§9 逐题证据与量词索引：§9.1–§9.3 使用 `../topics/dd2/pppa_recovery.md` 开头定义和式 (1)，量词是闭值域下的每个允许图值。§9.4–§9.7 使用同文件“锚定条件与最近点”段，量词分别是选定影子、非空局部关系和存在最近锚。§9.8–§9.11 使用式 (2)–(4) 及 gauges 表，完整结论要求每个允许 q 都有 lift，selected relation 只给存在性。§9.12 使用同文件对 Lemma 4.3、Theorems 4.10–4.12 的映射，附加矩阵正定、闭图和 recovery 条件不能省略。

<a id="dd2-alcantara-source-acceptance"></a>
## §9.SOURCE Alcantara 原文定位

以 [Alcantara，arXiv:2611.20523v1](https://arxiv.org/abs/2611.20523v1) 为本节版本。逐式读取的 [PDF 副本](https://arxiv.cnoctave.top/pdf/2611.20523) 首页页边标为 `arXiv:2611.20523v1`。以下公式号及页码按该版本的印刷页码。

| 原文位置 | 原文对象与前提 | 本仓库定位 |
| --- | --- | --- |
| §2.1 定义 2.1(ii)，第 4 页 | 原图相对 \((U,V)\)-半单调使用两个二次项之和，量化所有所选零锚。 | [二次参数恢复](#dd2-alcantara-quadratic-recovery-acceptance)，修正旧审计中的符号抄录。 |
| §2.2 式 (2)–(3) 与定义 2.4，第 5 页 | \(P\) 有界自伴半正定、非零且值域闭。\(C\) 注入 \(\mathcal H\)，\(C^*\) 满射到 \(\mathcal R\)。admissibility 表示完整物理预解式全域单值。 | [分解](#dd2-closed-range-factorization-acceptance)、[定义域及单值性](#dd2-reduced-domain-fibers-acceptance)。 |
| §2.2 式 (4) 与定义 2.5，第 5 页 | 原文以 \(\Phi=(P+A)^{-1}C\) 记影子恢复。本仓库以 \(\mathscr H\) 表示它，以免和 DD2 的锚定函数混用。原文另设有界恢复及相对指定锚的一点 Lipschitz 恢复。 | [物理恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。 |
| §4 开头及 §4.1 命题 4.1，式 (17)–(23)，第 11–12 页 | 轨道部分假设物理完整预解式全域。\(z=C^*x\)，\(q=z-C^*y\)，\(Cq\in Ay\)。原文的 \(\lambda_k\) 在本节记作松弛 \(\alpha_k\)。 | [完整前向图](#dd2-reduced-forward-graph-acceptance)的逐输入等式和实际松弛更新。 |
| §4.1 命题 4.2 与式 (27)，第 12–13 页 | 原文 \(A_C=(C^*A^{-1}C)^{-1}\) 是本仓库的 \(G\)。式 (25) 的前向式为 \(J_{A_C^{-1}}\)，按原命题和证明将逆置于算子上。\(A_{\mathcal R}=A\cap\mathcal R\) 逐原图值限制。 | [并行复合与域](#dd2-reduced-forward-graph-acceptance)、[完整零集](#dd2-reduced-zero-set-acceptance)。 |
| §4.2 引理 4.3，式 (28)，第 13 页；§4.5 推论 4.13，式 (36)–(37) | 原二次传递包含 \(H=I+C^*VC\) 和半正定剩余项。线性结论有新的矩阵、残差评价位置与统一松弛余量条件。 | [原二次参数恢复](#dd2-alcantara-quadratic-recovery-acceptance)。 |

**复核。** 对照原 PDF 中的空间声明、各算子的输入输出类型和原命题证明。并行复合与完整预解式的代数等式和 §4 的全域轨道条件分别保留。此来源复核固定 v1，不将其他版本的文字或编号混入该表。

<a id="dd2-reduced-domain-audit"></a>
## §9.DOMAINS 定义域、图和值域核验

| 关系 | 对象与量词 |
| --- | --- |
| \(P=CC^*\) | \(P:\mathcal H\to\mathcal H\)，\(C:\mathcal R\to\mathcal H\)，\(C^*:\mathcal H\to\mathcal R\)。恒等式对每个物理向量成立。\(C^{-1}\) 只定义在 \(\mathcal R=\operatorname{ran}P\) 上。 |
| \(\mathscr H(z)=(P+A)^{-1}Cz\) | 输入 \(z\in\mathcal R\)、输出 \(y\in\mathcal H\)。\(P+A\) 的逆是集合值关系，允许为空。与 \((P+A_{\mathcal R})^{-1}C\) 相同，因为 \(Cz-Py\in\mathcal R\)。 |
| \(G=(C^*A^{-1}C)^{-1}\) | \(G:\mathcal R\rightrightarrows\mathcal R\)。\(q\in G(w)\) 对应至少一个完整物理原图点 \((y,Cq)\) 且 \(C^*y=w\)，图值并集包含所有物理原像的贡献。 |
| \(J_G=C^*\mathscr H\)、\(F=I-J_G=J_{G^{-1}}\) | 均为 \(\mathcal R\) 上逐输入的完整集合值等式，保留空值。对任何当前物理输入 \(C^*x=z\)，\(F(z)\) 中每个值都有该输入可用的完整近端 lift。正松弛将物理更新精确投影到 \(z-\alpha q\)。 |
| \(\mathscr H_{\mathrm{ad}}(z)\subseteq\mathscr H(z)\) | 在声明的工作窗内，每个允许输入须至少有一个选定影子。由选择诱导的约化图可能只是完整图的子图。完整真残差仍对 \(F,G\) 的完整纤维取下确界。 |
| 局部 DD2 与极限识别 | 对每条所声称覆盖的边核对工作窗、最近锚和真模评价位置。要从局部物理误差证据推出完整约化界，所有小图值须有在物理窗内的 lift。迭代留域、点极限识别和影子恢复在各自额外条件下再得出。 |

**复核。** 逐项对照[完整关系证明](#dd2-reduced-forward-graph-acceptance)、[原文类型和位置](#dd2-alcantara-source-acceptance)及[完整残差纤维](#dd2-reduced-residual-transfer-acceptance)。在实线完整 \(G(w)=\{w,w^3\}\) 上只选线性支时，所选向量给线性估计，但完整残差为 \(\min(|w|,|w|^3)\)。该反例核实允许边的证书不能直接转成完整真模证书。闭值域的图恒等式在 Hilbert 空间成立，使用特定有限维 DD2 定理时仍须保留其维数和最近锚前件。

---

# §10 Shadow recovery

<a id="dd2-shadow-limit-zero-lift-acceptance"></a>
1. **Projected convergence and zero lift，Proved。** 若 \(z^k\to z_\infty\)、\(q^k\to0\) 依范数，则约化影子 \(w^k=z^k-q^k\) 也趋向 \(z_\infty\)。由 \(P_{\mathcal R}^{-1/2}\) 有界，物理迭代和物理影子的值域分量趋向同一 \(P_{\mathcal R}^{-1/2}z_\infty\)。有两条原零点识别路径：若 \(S\subseteq C^*Z\) 闭且 \(d(z^k,S)\to0\)，距离函数的连续性给 \(z_\infty\in S\)；若 \(F\) 零值 demiclosed，则从 \(q^k\in F(z^k)\) 与 \(q^k\to0\) 得 \(z_\infty\in\operatorname{zer}F=C^*Z\)，这条路径对 \(z^k\rightharpoonup z_\infty\) 也成立。已识别的 \(z_\infty\) 对应非空的原零切片 \(Z\cap(C^*)^{-1}(z_\infty)\)，与之对应的原零点可能有多个。

   **复核。** 对照[完整约化零集等式](#dd2-reduced-zero-set-acceptance)与[物理恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)，独立核对强收敛时的投影反解、零值 demiclosedness 的输入与图值极限，以及原零 lift 的存在。另核同一正文恢复反例 3：约化序列趋向非闭投影目标的边界时，光有距离趋零和图值趋零不能识别任何原零 lift。
<a id="dd2-bounded-lift-not-convergence"></a>
2. 对定义在全部约化输入上的物理影子映射 \(\mathscr H\)，有界恢复的量词为每个有界输入集 \(B\)，\(\bigcup_{z\in B}\mathscr H(z)\) 有界。取 \(P=\operatorname{diag}(1,0)\)、\(A(u,v)=(u,v^2-1)\)，完整影子为 \(\{(z/2,1),(z/2,-1)\}\)，故满足这一全域性质。原单位步的约化迭代 \(z^{k+1}=z^k/2\) 强收敛，交替选择核坐标得到两个不同的物理范数聚点。两个聚点都属于同一正确零纤维，因此有界性甚至和原连续性、约化有限长一起也只排除无界逃逸，不能保证完整影子收敛。

   **复核。** 对每个有界输入集检查两根的公共上界，直接验证原单位步、约化几何率及实际影子的两个不同聚点。
<a id="dd2-demiclosedness-not-uniqueness"></a>
3. 原算子 \(A_{\mathcal R}\) 在零值 demiclosed 的定义是：若 \(y_j\rightharpoonup y\)、\(a_j\to0\) 依范数且 \(a_j\in A_{\mathcal R}(y_j)\)，则 \(y\in Z\)。该性质逐条识别各个子序列的极限，结论不比较两个不同极限。对 [§10.2 的原图](#dd2-bounded-lift-not-convergence)，有限维连续性给这一性质，约化 \(F(z)=z/2\) 也具有该性质。但是 \((0,1)\) 和 \((0,-1)\) 都是约化零点 0 的物理零 lift，交替影子的两个聚点均正确而不唯一。

   **复核。** 分别核对原算子和约化算子的零值闭性、同一投影的两条零边和交替选择的实际聚点。
<a id="dd2-shadow-cluster-fiber-acceptance"></a>
4. 设实际选择满足 \(q^k\to0\) 依范数、\(z^k\rightharpoonup z_\infty\)，并令 \(y^{k_j}\rightharpoonup y\) 为任一影子弱收敛子列。由 \(C^*y^{k_j}=z^{k_j}-q^{k_j}\) 及 \(C^*\) 弱连续，有 \(C^*y=z_\infty\)。同一子列上 \(Cq^{k_j}\in A_{\mathcal R}(y^{k_j})\) 且 \(Cq^{k_j}\to0\)，所以 \(A_{\mathcal R}\) 零值 demiclosed 给 \(y\in Z=\operatorname{zer}A\)。因此每个弱聚点在 \(Z\cap(C^*)^{-1}(z_\infty)\)。若实际影子有界，Hilbert 空间的弱序列紧性还保证至少一个这样的聚点。识别一个已有聚点不需要全域的有界恢复。

   **复核。** 沿任意弱收敛的物理子列同时取伴随映射和原图值的极限，核对投影与原零点识别来自同一子列，并分开聚点存在与所有聚点的归属。
<a id="dd2-nonunique-shadow-fiber-acceptance"></a>
5. 在 [§10.4](#dd2-shadow-cluster-fiber-acceptance) 条件及实际影子有界时，正确原零纤维包含非空的全部弱聚点集。任何包含该纤维的弱开集最终包含全部影子：若有无穷多个点在开集外，从这条有界子列可抽出弱收敛子列，其极限仍在弱闭补集内，与聚点识别冲突。有限维时还得到影子到该纤维的范数距离趋零：否则用一个正距离下界抽出强收敛子列，极限落在纤维内导致矛盾。一般 Hilbert 空间中有限维的距离升级失败，正文恢复反例 2 甚至在唯一原零点时，影子核分量 \(\|e_{k+1}\|=1\) 恒定。[§10.2](#dd2-bounded-lift-not-convergence) 排除了非唯一纤维下自动选出同一个弱极限。

   **复核。** 用有界子列分别证明弱邻域结论和有限维范数趋距，复核非唯一核分量交替和无限维单位基反例各自阻挡的升级。
<a id="dd2-strong-shadow-convergence-acceptance"></a>
6. 在 [§10.4](#dd2-shadow-cluster-fiber-acceptance) 的投影与原图识别条件下，若实际影子相对范数紧且正确零纤维唯一 \(x_\infty\)，每条子列都能抽出强收敛到 \(x_\infty\) 的子列，故全序列范数趋向 \(x_\infty\)。有限维有界影子自动具备这种紧性。在任意 Hilbert 空间，另一充分条件是沿实际尾轨对固定原零 lift 有 \(\|y^k-x_\infty\|\le\omega(\|z^k-z_\infty\|)\)，其中 \(\omega(t)\to0\) 当 \(t\downarrow0\) 且约化点强收敛。对全影子生效的该条件可给该窗内所有选择，沿已选尾轨验证的只给该选择。恢复反例 2 保有唯一有界影子、唯一零点及零值 demiclosed，仍因核坐标单位基不具范数紧性而只有弱收敛。

   **复核。** 用任意子列抽取与一点恢复给出两条独立的强收敛证明，逐条区分沿轨条件与所有影子条件，并复核 Hilbert 单位基反例。
<a id="dd2-shadow-lipschitz-length-acceptance"></a>
7. 对沿轨的实际影子 \(y^k\)，若尾段相邻对满足 \(\|y^{k+1}-y^k\|\le K\|z^{k+1}-z^k\|\)，则物理影子尾长至多 \(K L_k\)，其中 \(L_k=\sum_{j\ge k}\|z^{j+1}-z^j\|\)。对整个图的任意两点有 Lipschitz 界足以推出上述相邻对条件。仅对固定零 lift 的一点 Lipschitz 界不能保证有限长度。[C404 的锚定 Lipschitz 反例](../topics/dd2/pppa_recovery.md#dd2-pppa-length)在可见平面的 \(G(w)=\|w\|^{1/2}Qw\) 上满足 \(t_k\sim2/k\)、实际可见步为 \(t_{k+1}^{3/2}\)，因而约化全长有限；唯一物理影子用交替的核值 \((-1)^kt_{k+1}\)，且整体依范数到原零点的距离至多 \(\sqrt2\|z^k\|\)。相邻核值的差却至少是 \(t_{k+1}+t_{k+2}\)，因此物理影子全长发散。一点界另可在 \(\sum_k L_k<\infty\) 时通过三角估计支付物理长度。

   **复核。** 对真实约化和物理轨道分别求和，核对原反例的全域唯一影子、锚定上界以及交替核分量导致的实际调和步长。

<a id="dd2-shadow-holder-length-acceptance"></a>
8. 若沿实际相邻影子有 \(\|y^{k+1}-y^k\|\le\omega(\|z^{k+1}-z^k\|)\)，则 \(\sum_{j\ge k}\omega(\|z^{j+1}-z^j\|)\) 有限足以给物理影子有限长度。对于 \(0<\beta<1\)，约化步长可和通常不保证其 \(\beta\) 次幂可和，且该障碍即使在真正的二点 Hölder 恢复中仍可出现。

   固定任意 \(0<\beta<1\)，取 \(m\ge1/(1-\beta)\) 和可见标量算子 \(G(u)=|u|^{m-1}u\)。完整单位步近端 \(T=(I+G)^{-1}\) 单值非扩张。从 \(z_0>0\) 作 \(z_{k+1}=T(z_k)\)，令 \(u_k=z_{k+1}>0\)、\(h_k=u_k-u_{k+1}=u_{k+1}^m\)。于是 \(u_k\downarrow0\)、\(\sum h_k<\infty\)，而倒幂差 \(z_{k+1}^{1-m}-z_k^{1-m}\to m-1\)，故 \(h_k\asymp k^{-m/(m-1)}\)、\(\sum h_k^\beta=\infty\)。

   设 \(f(u_k)=(-1)^kh_k^\beta,f(0)=0\)，节点间线性插值，并在 \([0,u_0]\) 外延用端点值。两个不同节点 \(u_i,u_j\)（\(i<j\)）的函数值差至多 \(2h_i^\beta\le2|u_i-u_j|^\beta\)，其中利用了 \(h_j\le h_i\)。同一插值区间上由斜率得 \(|f(u)-f(v)|\le2|u-v|^\beta\)；两个不同区间之间可将距离分成两端部分区间和中间节点段，得 Hölder 常数至多 \(2\cdot3^{1-\beta}\)。用端点截断可把该界延伸到整个实线。

   取物理 \(P=\operatorname{diag}(1,0)\)、\(A(u,v)=(G(u),v-f(u))\)。完整影子是唯一的 \((T(z),f(T(z)))\)，从任意有界可见窗的两点之间满足 \(\beta\)-Hölder 界。原零点唯一，沿指定轨道物理影子也收敛，但相邻核值差为 \(h_k^\beta+h_{k+1}^\beta\)，实际长度发散。可见近端的真模为 \(\rho^{1/m}\)，在每步 \(t=a+s\)、锚积 \(as\)，用真实半径映射作目标时能量支在 \(r+z=1\) 取等。

   **复核。** 核对可见逆算子的全域性、倒幂渐近、插值对任意两点的 Hölder 界、物理影子全根及实际核增量级数。

<a id="dd2-shadow-tail-transfer-acceptance"></a>
9. 从约化点到 \(z_\infty\) 的误差满足 \(\|z^k-z_\infty\|\le L_k\le C\Theta(t_k)\) 时，若相对于固定原零 lift \(x_\infty\)，沿实际尾轨有 \(\|y^k-x_\infty\|\le\omega(\|z^k-z_\infty\|)\)，其中 \(\omega\) 非减且在零连续消失，则直接得到 \(\|y^k-x_\infty\|\le\omega(L_k)\le\omega(C\Theta(t_k))\)。一点 Lipschitz 给 \(K L_k\)，一点 Hölder 给 \(K L_k^\beta\)，两者都控制物理点误差。相邻影子若另有二点 Lipschitz 界，实际影子长度尾也至多 \(K L_k\)；二点一般模则给模化增量的尾和。对固定区间 \(0<a\le\alpha_k\le b<2\) 的物理松弛更新，误差满足 \(e_{k+1}\le\theta e_k+b\omega(L_k)\)，其中 \(\theta=\max\{|1-a|,|1-b|\}<1\)，从而以几何卷积给物理迭代误差。若只有任意尾模，保持这个卷积的表达。

   **复核。** 验证一点代入、二点求和及松弛误差递推，分别比较约化尾长、物理点误差与物理长度，核对恢复界作用于同一实际选择。

<a id="dd2-shadow-structural-recovery-acceptance"></a>
10. 在 [§9.12](#dd2-alcantara-quadratic-recovery-acceptance) 的同一原图上，若 \(W=U-\tau P\succeq0\)、\(H+\tau I_{\mathcal R}\succeq\eta I_{\mathcal R}\)（\(\eta>0\)），且 \(\langle Wn,n\rangle\ge\mu\|n\|^2\) 对 \(n\in\ker P\) 成立（\(\mu>0\)），则可从矩阵条件验证一点 Lipschitz 恢复。确切地，令 \(d=z-C^*x_*\)。对原二次不等式用 Young 估计得到 \(\|\sqrt W(y-x_*)\|^2+\eta\|q\|^2/2\le B\|d\|^2\)，其中 \(B=(-\tau)_++(1+2\tau)^2/(2\eta)\)。故 \(\|q\|\le\sqrt{2B/\eta}\|d\|\)。写 \(y-x_*=r+n\)、\(r\in\mathcal R,n\in\ker P\)，则 \(r=P_{\mathcal R}^{-1/2}(d-q)\) 控制值域分量，核分量满足 \(\sqrt\mu\|n\|\le\|\sqrt W(y-x_*)\|+\|\sqrt W r\|\)。合并得 \(\|y-x_*\|\le K\|z-C^*x_*\|\)。这重构 [Alcantara v1 Theorem 4.11](https://arxiv.org/pdf/2611.20523v1) 的结构条件。两点原图不等式可把同一推导用于差分而给二点 Lipschitz；原论文的 CP/DR 还可从分块原方程另外验证核恢复。

   **复核。** 对照 Alcantara v1 Theorem 4.11，逐式核对 Young 常数、值域反解、核方向下界与两点版本所需的全图量词。

<a id="dd2-shadow-finite-dimensional-recovery-acceptance"></a>
11. 有限维中弱与强序列收敛一致，因此 \(A_{\mathcal R}\) 在零值的图闭性可替代零值 demiclosedness，实际有界影子自动相对范数紧。已知 \(z^k\to z_\infty\) 时，若影子映射在 \(z_\infty\) 的一个邻域内对全部输出有共同界，尾轨自动有界；更弱的逐轨有界性也足够做实际子列识别。若正确原零纤维唯一，紧性和零值闭性便给物理影子范数收敛。若映射对每个约化输入均局部有界，有界输入集的紧闭包可取有限覆盖，因此得到全局的有界集恢复性质。该证明仍需要相应点附近的定义域覆盖，并须分别核对零纤维唯一性及期望的长度或速率界。[有限维双根影子](#dd2-bounded-lift-not-convergence)保留这些前件中唯一性的必要区分。

   **复核。** 检查有限维中强弱序列拓扑一致、尾轨局部有界的量词、紧闭包覆盖及多物理零 lift 的实际反例。

<a id="dd2-shadow-weaker-orbit-mechanisms-acceptance"></a>
12. 可将全域有界恢复和全原图的零值 demiclosedness 分别减弱为实际影子序列有界、仅沿实际图点序列 \((y^k,Cq^k)\) 的零值弱序列闭性。若 \(z^k\rightharpoonup z_\infty,q^k\to0\)，则 [§10.4](#dd2-shadow-cluster-fiber-acceptance) 的证明仍将所有弱聚点识别为正确零纤维的点。若纤维唯一，实际影子弱收敛；若纤维不唯一，也可通过如下逐轨条件取得弱收敛：对正确纤维中的每个点 \(p\)，\(\|y^k-p\|\) 有有限极限，例如实际影子对该纤维是 Fejér 单调时。若两个弱聚点为 \(u,v\)，则 \(\|y^k-u\|^2-\|y^k-v\|^2\) 有极限。沿两条弱收敛子列，其极限分别为 \(-\|u-v\|^2\) 与 \(+\|u-v\|^2\)，故 \(u=v\)。有界性再给整列弱收敛。这一轨道条件可以替代纤维唯一性，不控制未使用的物理 lift，也不单独给出范数收敛。

   **复核。** 核对减弱后的逐轨量词，以平方距离差筛除两个弱聚点，再用有界子列论证整列弱收敛，保留范数收敛的额外前件。


§10 逐题证据与量词索引：§10.1–§10.2 对所有强收敛约化轨道使用 `../topics/dd2/pppa_recovery.md` 的“投影识别”段。§10.3–§10.5 的量词是 \(q^k\to0\)、所选影子序列有界并且每个弱聚点满足零值 demiclosedness，有限维时才可用外半连续和紧性替代，非唯一 fiber 只给聚点。§10.6–§10.9 使用该文件的“一点恢复”“物理长度”段，二点估计需对轨道相邻输入成立。§10.10–§10.12 使用 Theorems 4.11–4.12 及有限维专门化，任何强恢复均是附加条件下的 conditional 结论。

---

# §11 双重残差和正则性传递

1. **状态：Proved。** 原残差在 \(A_{\mathcal R}(y)\)，约化输出残差在 G(w)，约化输入残差在 F(z)，位置不同。证据：`../topics/dd2/dual_eb.md` 的残差位置表。
2. **状态：Proved。** 图对应由 \(q\in F(z)\Longleftrightarrow q\in G(z-q)\Longleftrightarrow\exists y\) 给出。证据：`../topics/dd2/pppa_recovery.md` 式 (1)。
3. **状态：Conditional。** 原 P-距离误差界到 G 的传递在完整 fiber lift 下成立。证据：`../topics/dd2/pppa_recovery.md` 式 (3) 及 gauges 表，量词是每个允许 q 都有 lift。
4. **状态：Refuted（无条件版本）。** 反向普通范数传递没有无条件结论，远 kernel lift 是反例。证据：`../topics/dd2/pppa_recovery.md` 逆向障碍 1–4。
5. **状态：Conditional。** 线性 gauge 付出 \(m_C,M_C\)，Hölder 可局部吸收线性项，一般 gauge 需要 \(\chi=(I+\psi)^{-1}\)。证据：`../topics/dd2/pppa_recovery.md` gauges 表及 C401。
6. **状态：Conditional / Sharp for stated geometry。** C403 的共同 s 联合几何可以严格强于分开的三角估计，但两个弱界并列本身不产生新机制。证据：`../topics/dd2/dual_eb.md` 的共同 s 极值与取等构形。
7. **状态：Proved（实例存在）。** 约化强而原空间弱的实例和 \(G(y)=\{y,y^3\}\) 已给出。证据：`../topics/dd2/pppa_recovery.md` 逆向障碍 3–4。
8. **状态：Conditional。** 联合补偿判据需要同一边、同一 s、锚缺陷、输出 gauge 和完整允许边 coverage。证据：`../topics/dd2/dual_eb.md` 的 full-coverage 条件。
9. **状态：Recovered / Conditional。** 线性 \(\psi\) 与二次缺陷恢复 DD1，\((U,V)\) 特例恢复 Alcantara Proposition 3.4。证据：C403、C404，量词限于匹配的 full-graph 或 selected-relation 版本。
10. **状态：Proved（逻辑分层）。** 图恒等式是代数层，闭图、fiber 有界、目标闭性和 demiclosedness 负责极限层。证据：`../topics/dd2/pppa_recovery.md` 式 (1)、(6)。

---

# §12 完整算法分析

1. **状态：Conditional。** Fejér/quasi-Fejér 只有在全锚统一条件下成立，最近锚只给距离递推。证据：`../topics/dd2/relaxation.md` 全锚与最近锚分节。
2. **状态：Conditional。** 实际有限长度由 C401 势或同一步严格耗散给出。证据：C401 与 `../topics/dd2/core.md#dd2-general-gauge`，需要严格余量和可积势。
3. **状态：Proved conditionally。** 带统一正耗散系数的严格平方耗散给残差平方可和。若系数只逐步为正，结论仍是带权平方和，不能自动改成无权平方和。证据：`../topics/dd2/relaxation.md` 的望远镜不等式，量词是整条留域轨道。
4. **状态：Conditional。** 一般非线性残差可和需要积分势和误差债务。证据：C401、C406，未覆盖任意振荡 gauge。
5. **状态：Proved conditionally。** 在统一正耗散系数下，best-iterate 由平方和给 \(O(N^{-1/2})\) 范数级率。系数退化时只能给加权 best-iterate 结论。证据：`../topics/dd2/relaxation.md` 的残差平方望远镜，需非空真残差和统一初始预算。
6. **状态：Conditional。** ergodic 率需要望远镜权重，通常为 \(O(1/N)\)。证据：`../topics/dd2/relaxation.md` 的加权向量平均，权重和及目标量词需另列。
7. **状态：Conditional。** pointwise 率需幂次递推或一般比较函数。证据：C399、C401，单纯平方和不推出 pointwise 率。
8. **状态：Conditional。** 复杂度界需要显式工作域、势和残差评价成本。证据：C401 的前缀预算，算法成本尚未统一定义。
9. **状态：Sharp for stated subclasses。** C399/C400 给 stated subclasses 的 sharp rates。证据：C399 幂次取等与 C400 反向预算，不能升级到全算子类。
10. **状态：Conditional。** 有界性来自留域预算，极限识别还需要闭性或 demiclosedness。证据：`../topics/dd2/core.md` 的留域引理、`../topics/dd2/pppa_recovery.md` 式 (6)。
11. **状态：Conditional。** Q-linear 来自固定 A，R 型非线性率来自比较函数，超线性需要额外 \(A(t)/t\to0\) 结构。证据：C399/C400，超线性只对距离递推且需实际取值满足相应上界。
12. **状态：Conditional。** 无统一 A 时仍可使用同一步势和局部留域。证据：C401 的逐边势条件和 `../topics/dd2/core.md#dd2-trajectory`。

---

# §13 自适应松弛和非精确

1. **状态：Conditional。** 真实区域为
   \[
   \alpha_k<2(\underline\beta_k-\omega_D(t_k)).
   \]
   证据：C407 与 `../topics/dd2/adaptive_parameter_audit.md`，量词是每一允许边且需可观测方向余量。
2. **状态：Proved conditionally。** 一般 \(\Phi\) 通过平方展开和 \(D(t)\) 进入能量。证据：`../topics/dd2/relaxation.md` 的方向松弛能量展开。
3. **状态：Conditional。** 逐边规则由方向下界、缺陷和 \(\chi(t)\) 计算。证据：C407，方向下界和缺陷必须在当前边上可认证。
4. **状态：Conditional。** \(\alpha_k\to0\) 或接近边界会使净耗散消失。证据：`../topics/dd2/relaxation.md` 余量项及 C406 临界旋转反例，不能断言每条序列必然失败。
5. **状态：Conditional。** 统一正下界只在点收敛和全锚结论中额外需要。证据：C402/C407 的松弛尾界，具体算法还需识别假设。
6. **状态：Conditional。** 超松弛需要方向余量和输出锚根式门。证据：`../topics/dd2/relaxation.md` 的 \(\gamma=2\beta-\alpha\) 能量及 C402。
7. **状态：Proved conditionally。** 松弛后必须重建比较函数，不能复用精确步 A。证据：C402 的同一步势，松弛参数改变实际位移。
8. **状态：Conditional。** 有正余量和势债务时有限长度保留。证据：C401/C406，需误差债务可和并保持留域。
9. **状态：Conditional。** 绝对误差需 \(\Delta_\Theta+\eta\) 可和，相对误差可由 \(\eta\le\theta(\tau-a)\) 认证。证据：C406 与 `../topics/dd2/inexact.md`，两种误差量词分开。
10. **状态：Conditional。** 速率与 shadow recovery 需要误差尾和二点恢复。证据：C406 与 `../topics/dd2/pppa_recovery.md` 物理长度段。
11. **状态：Refuted（自动升级版本）。** C406 给出欧氏可和但点不收敛、相对误差趋零但长度发散和临界旋转反例。证据：`../topics/dd2/inexact.md` 反例小节。
12. **状态：Partial / Open。** C407 的逐边区域比固定松弛细，但最宽性仍 Open。证据：C407，尚无所有可见量词下的最宽性证明。

---

# §14 CP、DR 和其他分裂

1. **状态：Conditional。** 原始问题由 \(A,B,L\) 及原始–对偶块定义。证据：`../topics/dd2/splitting.md` 的 S1，空间量词为有限维实 Hilbert (X,Y)。
2. **状态：Conditional。** DD2 可施加在约化状态、组合图或 \(C^*\) 投影关系。证据：`../topics/dd2/splitting.md` S1–S2 及 `pppa_recovery.md` 式 (1)，需选择具体 graph coverage。
3. **状态：Conditional。** 非线性次单调性由分量图和块完成平方验证。证据：`../topics/dd2/splitting.md` S4–S10，量词是相应完整图点。
4. **状态：Proved as audit requirement。** 非线性正则性必须针对组合真残差，不可拼接选择残差。证据：`../topics/dd2/splitting.md` S6–S7 取完整图值 infimum。
5. **状态：Conditional。** 补偿函数由谱门、组件 gauge 和共同 s 计算。证据：`../topics/dd2/splitting.md` S8 及 C403，跨组件 coupling 仍需独立验证。
6. **状态：Conditional。** 子问题良定需要 resolvent 非空或有限前缀 continuation。证据：`../topics/dd2/splitting.md` S1 和适用边界。
7. **状态：Conditional。** 约化长度由 C401/C402 条件传递。证据：`../topics/dd2/splitting.md` S8，需固定步或重建松弛势。
8. **状态：Conditional。** 原始/对偶收敛需要 recovery 和 fiber 条件。证据：`../topics/dd2/pppa_recovery.md` 投影识别和物理收敛段。
9. **状态：Conditional。** 完整 shadow recovery 需要二点 recovery 或 Theorem 4.11–4.12 条件。证据：`../topics/dd2/pppa_recovery.md` 物理长度段与 `splitting.md` S2–S3。
10. **状态：Sharp / Conditional。** 固定 CP/DR 子类有残差和慢速例，泛化算法没有统一率。证据：`../topics/dd2/splitting.md` CP/DR 临界例与慢轨道。
11. **状态：Partial / Open。** 与已有算法定理的严格弱假设关系尚未对全部类别证明。证据：`../topics/dd2/splitting.md` 适用边界与 `DD2_OTHER_SPLITTING_AUDIT_2026-11-21.md`。
12. **状态：Proved for fixed-step subclasses / Open for extensions。** FBF 系数为 \((1-\ell)/(1+\ell)\)，外梯度系数为 \((1-\ell)/2\)，FRB 需交叉项 Lyapunov 且普通欧氏下降可失败。统一松弛、异步、时变图和非分离多算子 Open。证据：`../topics/dd2/splitting.md` 其他分裂实际步证书及 `DD2_OTHER_SPLITTING_AUDIT_2026-11-21.md`。

---

# §15 文献和已有理论

- Luke–Tam 与 Lauster–Luke 已有比较曲线、输入步和部分有限长度机制，DD2 恢复其固定单值或全锚特例。
- 旧 RLEB 是 DD2 在线性输出 gauge 和固定收缩因子下的 recovered subcase。
- Alcantara v1 的普通 PPA、约化前向和 shadow 条件在 C404 约化范围内 conditional recovered。
- Hölder metric subregularity 的 \(q>1/2\) 有限长度端点已有先例，DD2 不宣称首次。
- KL 只能在具体能量和下降条件下提供有限长度接口，不能自动扩展为 RL/GPPA 总定理。
- gauge 机制和 C401 对一般函数给出内部证明链，但全球严格新颖性仍未穷尽。
- FBF、EG、FRB 和 CP/DR 只完成固定步、明确图覆盖的子类。

逐式证据位于 DD2_P0_PRIOR_ART_2026-11-21.md 与 research/LITERATURE.md。未读版本不升级为 Paper Fact。

### §15.1–§15.10 十项迁移问题

1. **状态：Recovered conditionally。** 原论文真正证明的是各自固定版本中明确写出的比较曲线、半单调 PPA、约化前向、Hölder PPA 或 KL/有限长度结论。证据：`DD2_P0_PRIOR_ART_2026-11-21.md` 的 Paper fact 小节和 `research/LITERATURE.md`。量词按原文版本保留。
2. **状态：Proved for the read versions / Partial globally。** 已读文献的空间、图、目标、残差和局部或全域量词已登记。仅有摘要或未读版本保留 deferred，不能升级为 Paper fact。证据：`research/LITERATURE.md` 的版本与访问边界记录。
3. **状态：Conditional。** C400–C406、C404 和 C405 分别恢复 Lauster–Luke 的比较迭代特例、Alcantara 的普通 PPA/约化/分裂特例、Hölder PPA 的幂次门。证据：P0 审计逐式换参以及本文件 §9–§14。
4. **状态：Partial / Conditional。** 恢复通常只覆盖固定步、闭值域、完整 lift、匹配的 full-graph 或 selected-relation 版本。原论文中未被 DD2 假设重建的紧性、自映射、局部覆盖或矩阵正性保持为附加条件。证据：P0 §2.3、`pppa_recovery.md` 证据边界。
5. **状态：Proved as scope separation。** 不能自动恢复的假设包括 CAT(κ) 或 p-一致凸几何、bounded compactness、自映射留域、Alcantara 的零值 demiclosedness、完整 shadow fiber 和分裂算法的 resolvent 非空性。证据：P0 的严格边界段与 `splitting.md` 适用边界。
6. **状态：Partial / Open globally。** 已证明的是若干匹配特例的恢复和几何模块的扩展，尚未证明对每一篇文献都严格削弱假设或严格增强结论。证据：C410、C404–C405 的 Counterevidence / Scope 字段。
7. **状态：Conditional。** 不可比较关系由量词和对象差异产生，例如 DD2 的最近锚/允许边与文献的全锚/全图、自映射和紧性要求不能直接互含。证据：P0 §2.3 与 `research/LITERATURE.md` 的接口表。
8. **状态：Partial。** 真实算子分离已在远 kernel、非唯一 fiber、非单调慢轨道以及 FRB 欧氏势反例中给出，但“严格包含全部旧算子类”尚未证明。证据：`pppa_recovery.md` 逆向障碍、`splitting.md` 慢轨道和 `DD2_OTHER_SPLITTING_AUDIT_2026-11-21.md`。
9. **状态：Proved for the audited modules。** 相同机制是锚定平方能量、误差界和比较迭代，不同机制是共同 s 的四点约束、值域退化 fiber、真实物理恢复和非精确误差债务。证据：本文件 §11–§14 与 `dual_eb.md`、`pppa_recovery.md`。
10. **状态：Open as a global priority claim。** 现有记录只能排除已读版本中的直接等价误读，不能据有限检索宣称不存在更早等价结果。证据：P0 的检索边界声明和 `research/LITERATURE.md` 的未读来源清单。

---

# §16 新颖性八维评价

A. 新公式：Partial / Conditional globally。旧负缺陷二次式和共同 s 几何在已读范围内是 Recovered；C414 的有符号 Phi 精确根区间和正 Phi 边界是本轮修订，全球先行性未穷尽，不能标作无条件原创或已知等价。

B. 新定理：Partial / Conditional。C400–C406、C408、C412 在精确范围内有独立推导，但全球先行性和全理论统一尚未闭合。

C. 新刻画：Sharp for stated geometric classes。平面分段、联合包络和幂次临界有取等。全算子类必要充分性 Open。

D. 新算子类：Conditional / Partial。非单调、多值、非凸和非孤立例已存在，严格包含关系须固定共同对象和量词后比较。

E. 新收敛机制：Partial。一般势和物理 recovery 给出非固定 A 机制，已有文献部分重合。

F. 新算法应用：Conditional。CP/DR、FBF、EG、FRB 和固定网络子类已闭合，统一算法应用未闭合。

G. 新方法：Conditional / Partial。四点共同 s 约束在声明的几何模块中已核对严格强于分开三角估计，是否普遍超越传统 Lyapunov 尚未证明。

H. 新临界现象：Sharp for stated subclasses。二次缺陷、Hölder 端点、低 L 支和物理长度分离均有构造。

§16 逐项证据索引：A–B 由 C399–C414、`DD2_P0_PRIOR_ART_2026-11-21.md` 和对应正文给出公式重构及先行性边界，C414 特别裁决有符号 \(\Phi\) 的正部公式不能作为普遍精确包络。C 的平面联合包络与幂次取等见 C399/C400/C403。D–F 的算子类、恢复和算法范围见 C404/C405/C412 及 `pppa_recovery.md`、`splitting.md`。G 的共同 s 严格增益见 `dual_eb.md` 的同边比较，仍限于声明几何类。H 的临界反例见 C399/C400/C405/C406。所有判断保留各 Claim 的 full-graph、selected-relation、工作窗和 recovery 量词。

---

# §17 独立反例和数学审查

1. **状态：Proved conditionally。** 对象良定：在写明闭值域、目标和图非空的定理中 Passed。证据：`../topics/dd2/pppa_recovery.md` 开头设定与各 splitting 的非空 resolvent 假设。
2. **状态：Proved as audit。** 量词：已区分 full graph、allowed edge、selected relation、nearest anchor 和 all anchors。证据：本文件 §9.3、§9.8、§11.8 及 `RESEARCH_PROTOCOL.md`。
3. **状态：Proved as audit。** 隐含假设：闭值域、目标闭性、lift、fiber、demiclosedness 和留域均已列出。证据：本文件 §9–§10 和 `pppa_recovery.md` 证据边界。
4. **状态：Partial / Open。** 边界：\(L=1/2\)、临界缺陷、非孤立目标、非唯一 fiber、\(\alpha_k\to0\) 已攻击。一般振荡 gauge 仍 Open。证据：C400/C401/C406 与 `pppa_recovery.md` 反例。
5. **状态：Proved as convention。** 空图：空值真残差取 \(+\infty\)，算法非空必须独立假设。证据：`pppa_recovery.md` 真残差定义和 `splitting.md` S1。
6. **状态：Recovered conditionally。** 导入条件：Alcantara、Lauster–Luke 和 Hölder PPA 的已用版本在 P0/C404 中定位。证据：`DD2_P0_PRIOR_ART_2026-11-21.md`、C404，仍需按版本量词。
7. **状态：Proved as requirement。** 局部沿轨：需要有限前缀留域，不能把局部条件自动全局化。证据：C401 留域预算及 `pppa_recovery.md` 接入 DD2 段。
8. **状态：Proved as audit。** 循环证明：约化恒等式、下降、恢复和零值识别已分层。证据：`pppa_recovery.md` 式 (1)、(6) 和物理收敛段。
9. **状态：Proved as atlas entries。** 低维反例：平面旋转、FRB、两锚、远 kernel 和 G(y)=\{y,y^3\} 已记录。证据：`pppa_recovery.md` 逆向障碍、`splitting.md` FRB 段和 `inexact.md`。
10. **状态：Partial。** 非单调、多值、非孤立目标：已有多类实例，完全 fiber 分类仍 Partial。证据：C404–C405 与 `pppa_recovery.md` 反例集合。
11. **状态：Proved as separation。** 必要/充分：C400/C401/C403 明确分开比较层必要性、几何充要和算子级充分。证据：C400、C401、C403 的状态字段和反向障碍。
12. **状态：Sharp for stated subclasses / Open globally。** 最优性：固定几何和幂次子类有 sharpness，全类 Open。证据：C399/C400 与本文件 §16C。
13. **状态：Proved as reproducibility check。** 计算：verify_outline、validate_assets、build_graph 和两套可视化可复现，不能代替证明。证据：本轮命令输出及 `research/validate_assets.py`、`research/build_graph.py`。
14. **状态：Partial。** 独立路线：几何、能量、矩阵、fiber 和反例路线分别存在，完整总定理尚未双路线闭合。证据：core、dual_eb、pppa_recovery、splitting 的相互独立证明路径。
15. **状态：Open（fatal objections remain）。** fatal objection：一般弯曲闭凸低 L、弱 kernel coverage、统一异步算法和全球新颖性仍阻止无条件 canonical master theorem。证据：C411、C404、C412 与本文件 §16B/D/F。

---

# 第八部分 28 个深层问题

## DD 理论本身

1. DD1/DD2 共同结构是锚定缺陷、输出 gauge、步长和共同 s 的同一步几何预算。Proved for stated classes。
2. 可定义同尺度补偿泛函，\(\chi=(I+\psi)^{-1}\) 和 \(\Theta\) 是其势接口。作为普遍对象仍 Partial。
3. \(\chi\) 给出逆函数方向，统一对偶描述仍 Open。
4. 固定对象类可定义最大缺陷或最小方向余量。Sharp only for subclasses。
5. 最优性依赖 \(\Phi,\psi\)、coverage 和算子类。Proved。
6. DD1 分段来自步长支和能量支的切换。Recovered。
7. 新相变包括低 L anchor switch、\(q=1/2\) 和同时临界常数。Sharp for examples。
8. 一般函数能完整刻画二维尺度模型，不能完整刻画所有 PPA。Partial。

## 收敛机制

9. 固定收缩可削弱到比较迭代和势下降。Proved conditionally。
10. 有限长度只需可和势，不需固定比例。Proved by C401。
11. 一般函数最优有限长度判据尚未完成。Open。
12. 残差平方可和不蕴含残差可和。Refuted。
13. \(\Phi,\psi\) 通过 \(\chi,\Theta\) 给非线性率。Conditional。
14. 对数和非幂次机制可纳入势，但振荡模需单调包络。Partial。
15. 放弃有限长度仍保留距离、平方和、best iterate 和识别。Conditional。

## 算法迁移

16. PPPA 在闭值域、完整 lift、目标闭和 recovery 条件下继承 DD2。Conditional。
17. 降维可能丢失 kernel fiber、原范数残差和目标闭性。Proved by examples。
18. 原/约化函数指标可通过 \(m_C,M_C\) 和 recovery 双向传递。Conditional。
19. **状态：Conditional。** 最弱 recovery 是有界 lift、闭图和正确 fiber 聚点识别。它只保证物理弱聚点。强 recovery 或有限维紧性才可升级为强收敛。证据：`../topics/dd2/pppa_recovery.md` 投影识别段。
20. primal-dual 组合规律来自块完成平方和共同 s。Conditional。
21. 已有固定步分裂 calculus 组件，统一 calculus Open。
22. 尚未证明具体应用严格超过全部现有算法定理。Partial。

## 理论边界

23. DD1 两段、幂次临界和部分低 L 已 Sharp。
24. 一般 gauge、弯曲闭凸、异步网络临界边界 Open。
25. 自动 finite length、自动 shadow 收敛、Hölder 自动 finite length 已 Refuted。
26. 一些缺口可能是技术问题，也可能暴露命题错误，尚不能判定。Open。
27. **状态：Proved for stated modules。** 局部锥、共同 s、二点 recovery 是已确认的改善约束。证据：C400/C403、`pppa_recovery.md` 物理长度段。
28. **状态：Proved as obstruction diagnosis。** 核心障碍是图残差、目标锚、kernel fiber 和物理步长不由单一距离控制。证据：`pppa_recovery.md` 逆向障碍、shadow finite-length 反例与 C406。

§8 逐题证据与量词索引：题 1–8 的共同结构、补偿泛函、逆映射和分段机制以 C400/C401/C403 及 `../topics/dd2/core.md` 为证据，量词限于声明的几何类、连续非减模和允许边 coverage。题 9–15 的收敛、势、残差和非幂次机制以 C399/C401/C406 及 `../topics/dd2/inexact.md` 为证据，严格区分逐边递推、整条留域轨道和误差债务。题 16–22 的 PPPA、fiber、recovery 与 splitting calculus 以 `../topics/dd2/pppa_recovery.md`、`../topics/dd2/splitting.md`、C404/C405/C412 为证据，完整强收敛和物理长度保留相应附加条件。题 23–28 的锐边、反例和阻碍以 C400/C399/C406/C411、`pppa_recovery.md` 和 `DD2_OTHER_SPLITTING_AUDIT_2026-11-21.md` 为证据，未闭对象明确标为 Open 或 Partial。

---

<a id="dd2-protocol-deliverables"></a>
# 第九部分交付物

1. **状态：Conditional / Partial。** Canonical Theorem Statements：C400–C406、C408、C410–C412 和对应正文。证据：`CLAIMS.md` 对应记录及 `research/topics/dd2/`，通用未闭版本保持 Open。
2. **状态：Partial。** 完整证明：core、relaxation、dual_eb、pppa_recovery、inexact、splitting。通用未闭版本保留 Partial/Open。证据：各正文 proof 段和本文件 §17，尚无单一无条件 master proof。
3. **状态：已生成依赖图。** Dependency Graph：research/graph.json、research/HYPERGRAPH.md 和 README Claim Map。构建程序确认已录入的节点、边和锚点结构，承重数学依赖仍按命题逐项审查。
4. **状态：Proved as indexed asset。** Counterexample Atlas：FAILED_ROUTES、C399/C400、pppa_recovery、inexact、splitting。证据：相关文件中的编号反例及 `FAILED_ROUTES.md`。
5. **状态：Partial。** Literature Matrix：research/LITERATURE.md 和 P0 逐式审计。证据：`research/LITERATURE.md` 与 `DD2_P0_PRIOR_ART_2026-11-21.md`，全球优先性仍 Open。
6. **状态：Partial。** Operator-Class Map：CLAIMS、README、C312/C315/C400/C404/C405。证据：对应 Claim 的对象和量词，严格全包含关系尚未全部判定。
7. **状态：Conditional / Partial。** Functional Compensation Map：core、dual_eb、relaxation、adaptive_parameter_audit。证据：C401/C402/C403 和相关正文，任意 gauge 的逆向必要性 Open。
8. **状态：Conditional。** Algorithm Transfer Dossier：pppa_recovery、splitting、DD2_OTHER_SPLITTING_AUDIT、C404/C405/C412。证据：固定步 CP/DR、FBF、外梯度和 FRB 子类，变图/异步仍 Open。
9. **状态：Proved as reproducibility scripts。** Reproducible Experiments：research/code/dd2/verify_outline.py、validate_assets.py、build_graph.py 和离线构建脚本。证据：本轮已运行并记录输出，脚本只作证据不替代数学证明。
10. **状态：Proved as indexed frontier。** Research Frontier Report：RESEARCH_STATE、FAILED_ROUTES、DD2_TASK_ACCEPTANCE_MATRIX 和本审计的 Open/Partial 列表。证据：对应文件及本文件“最终状态”段。

---

# 最终六问

## 第一问：现在到底证明了什么

**状态：Conditional / Partial。**

已证明或条件性证明的核心内容包括：闭值域 \(P=CC^*\) 下的约化图恒等式，P-内积缺陷的等距传递，完整 fiber 真残差的 \(m_C,M_C\) 关系，目标闭性与 demiclosedness 下的 projection identification，唯一 fiber 下的物理弱收敛，以及有限维性或强 recovery 下的物理强收敛。还包括 C401 一般势的有限长度，C402 方向自适应松弛，C403 联合双残差几何，C405 固定 CP/DR 子类，C406 非精确图误差债务，以及 FBF、外梯度和 FRB 的固定步局部证书。

这些结果的状态是 Proved、Recovered、Sharp 或 Conditional，不能合并成一个无条件 master theorem。

## 第二问：究竟理解了什么

**状态：Proved for the separated mechanisms。**

次单调缺陷控制的是输入锚与输出方向之间的内积，正则性控制的是输出距离与真实图残差，下降模控制的是距离序列，有限长度势控制的是实际位移，recovery 控制的是约化 shadow 到原空间的 lift。它们位于不同空间和不同量词，不能由单一线性常数替代。

最关键的机制分离是：平方可和只给渐近正则性，有限长度需要额外势或幂次可积性，约化强收敛需要 fiber 与物理 recovery，物理长度需要二点 recovery。

## 第三问：究竟推广了什么

**状态：Partial / Conditional。**

相对于旧 RLEB、Luke–Tam、Alcantara 和 Hölder PPA，仓库已经严格恢复线性、全锚、固定步和 Hölder 特例，并在明确的最近锚、函数缺陷、共同 s 联合几何、低 L 固定图和物理 recovery 范围内给出扩展。哪些关系严格包含、哪些不可比较，取决于共同对象和 full-graph 量词。全球严格新颖性没有被有限审计宣称。

## 第四问：能处理什么算法

**状态：Conditional。**

普通 PPA、闭值域预条件 PPA、特定 CP/DR、固定步 FBF、外梯度、FRB 和带明确拓扑与 cocoercivity 的网络前向—后向子类已有条件性定理。变图、异步、统一松弛、非分离多算子、一般近似 resolvent 和没有 fiber recovery 的原始 shadow 仍属于 Open 或 Partial。

## 第五问：边界在哪里

**状态：Proved for stated boundaries / Open globally。**

已经尖锐的边界包括 DD1 两段门、平面共同 s 包络、幂次临界常数、\(q=1/2\) 端点、低 L 锚切换、平方可和与实际长度的分离、FRB 欧氏势失败和非唯一 fiber 反例。尚无完整算子构造的边界包括一般弯曲闭凸低 L 链、任意 gauge 的反向必要性和所有分布式变图模型。

## 第六问：下一阶段最有价值的问题

**状态：Open research frontier, with prioritized obligations。**

优先级最高的是构造或否定一般弯曲闭凸零集上的低 L 固定图链，其次是弱 kernel 控制下的完整 fiber coverage 判据，再其次是给出一个同时满足非零 \(U\)、非单调、非线性慢速和完整 shadow recovery 的 CP/DR 实例。每个问题都可以直接攻击当前阻塞的 theorem version，而不是继续增加形式相似的充分条件。

最终六问证据链：第一问对应 §9–§14 的定理和各自状态，第二问对应 §10–§12 的机制分层，第三问对应 §15–§16 的文献与新颖性索引，第四问对应 §14 及 C405/C412 的固定步算法条件，第五问对应 §17 与反例索引， 第六问对应本文件列出的 Open/Partial 义务及 C411/C404/C412 的边界。每一问都保留对象、量词、工作窗和附加 recovery 条件。

---

# 最终状态

§9–§17 的每个题号已有逐项状态和可定位证据。约化图恒等式、条件性 shadow recovery、双残差传递、固定步算法证书、误差债务和既有理论恢复已经形成证明链。一般弯曲闭凸低 L、弱 kernel full coverage、统一异步/变图算法、全局严格新颖性和若干物理 recovery 结论仍有明确 open obligation，因此不能把当前理论宣布为无条件统一总定理。
