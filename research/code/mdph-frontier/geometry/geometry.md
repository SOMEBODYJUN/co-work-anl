# 未知解轨道的单步验算及其极限

这里研究欧氏距离的单步变化。可用信息只有当前点、候选点、对称群及一条已证实的误差约束。取等例只须符合这些信息，未必可由给定损失、算子全图或物理模型实现。以下为探索性推导，不作原创性判定。

## 1. 相容解集中的最坏变化

在有限维实内积空间中，设紧正交群 $G$ 保持非空闭集 $S$ 不变。给定 $x$ 和任意候选 $z$，记 $\Delta=d(z,S)^2-d(x,S)^2$。设存在一个 $p\in P_S(x)$ 使 $e=x-p$ 满足已知紧凸约束 $e\in C$。同一个 $p$ 必须满足全部约束。令

$$
h_u(p)=\max_{g\in G}\langle u,gp\rangle,\qquad
E=\{e\in C:\ h_x(x-e)=\langle x,x-e\rangle\}.
$$

$E$ 是半空间族与 $C$ 的交。若为空，数据矛盾，应停用证书。否则，所有相容 $S$ 中最坏的距离平方变化为

$$
W(z)=\max_{e\in E}\left[
\|z\|^2-\|x\|^2+2\langle x,p\rangle-2h_z(p)\right],
\qquad p=x-e. \tag{1}
$$

**证明。** 由于 $Gp\subseteq S$，用 $Gp$ 代替 $S$ 保持输入距离且只会增大输出距离。展开平方即得上界。反之，对每个 $e\in E$ 取 $S=G(x-e)$ 就取等。紧性保证最大值达到。因此 $W<0$ 是本信息模型下统一严格降距的充要条件。

**计算规模。** 若 $C$ 为 $\|e\|\le R,\ \langle s,e\rangle\ge m$，或下节的正则性球并令 $s=f$，则有两种降维。

- $U(1)$ 在 $\mathbb C^n$ 整体乘相位，实内积取 Hermite 内积的实部。$h_u(p)=|u^*p|$，输入约束为 $x^*p$ 实且非负。把 $e$ 投影到 $x,z,s$ 的复线性张成空间，相关内积不变，范数不增。以标量上界代替 $|z^*p|$ 并加二阶锥约束即可。未知误差至多有 6 个实坐标，$z=x-\alpha s$ 时至多 4 个。
- $SO(3)$ 左乘 $3\times n$ 实矩阵，使用 Frobenius 内积。对单位四元数 $q=(q_0,v)$，写 $R(q)=(q_0^2-\|v\|^2)I+2vv^\top+2q_0[v]_\times$，其中 $[v]_\times u=v\times u$。由 $\langle u,R(q)p\rangle=q^\top K_u(p)q$ 定义对称矩阵 $K_u(p)$，它关于 $p$ 线性。轴角表示给出全部旋转，故 $h_u(p)=\lambda_{\max}K_u(p)$。输入约束和输出上界分别是 $\langle x,p\rangle I_4\succeq K_x(p)$ 与 $tI_4\succeq K_z(p)$。将 $e$ 的每一行投影到 $x,z,s$ 所有行张成的空间，相关交叉矩阵不变，范数不增。至多 27 个误差坐标，射线情形至多 18 个。秩亏时也无需选定唯一旋转。

这些是精确优化表述。可行误差只给 $W$ 的下界，浮点求解器报出的负目标值不能直接用来放行候选步。

## 2. 无需锥规划的上界

令 $N_x$ 为轨道 $Gx$ 的法空间，$P$ 为投影到该空间的正交投影。对任意李代数生成元 $A$，对 $\langle x,\exp(tA)p\rangle$ 在零点求导即得 $\langle e,Ax\rangle=0$。故 $e\in N_x$。即使轨道降维，这个条件仍成立。

若已独立证明某个方向 $f\ne 0$ 满足

$$
\langle f,e\rangle\ge a\|e\|^2+b\|f\|^2,\qquad
a>0,\quad b>0,\quad 4ab\le1, \tag{2}
$$

则配方后和法空间相交得到球心 $c=Pc_0$，其中 $c_0=f/(2a)$，半径平方 $\rho^2=(1-4ab)\|c_0\|^2-\|c_0-c\|^2$。若半径平方为负，停止认证。对任意群元凸组合 $B$，令 $h=x-B^\top z$。由 $h_z(p)\ge\langle z,Bp\rangle$ 及球的支撑函数，

$$
W(z)\le U_B(z)=\|z\|^2-\|x\|^2+
2\langle h,x-c\rangle+2\rho\|Ph\|. \tag{3}
$$

$B$ 不必是群元，迭代仍输出原候选 $z$。可测试恒等元、当前点到候选点的刚体对齐，以及下节的零矩阵，取最小界。只需要已知向量的内积和低维正交投影。式 (2) 可来自模型的局部正则性，不能从历史残差比直接推断。候选 $z$ 可以来自 Anderson 加速或谱步长，无需假定 $z-x$ 与 $f$ 平行。

**保护规则。** 令 $t_\pm=(1\pm\sqrt{1-4ab})/(2a)$。由 (2) 及 Cauchy 不等式知 $t_-\|f\|\le\|e\|\le t_+\|f\|$ 且 $\langle f,e\rangle\ge t_-\|f\|^2$。选择 $0<\eta<t_-^2$，若某个 $U_B\le-\eta\|f\|^2$ 即接受，否则可回退到 $x-t_-f$，由固定锚展开同样满足该降距条件。若每步均处于 (2) 的有效域，距离收缩因子至多为 $\sqrt{1-\eta/t_+^2}$。若还要求迭代点收敛，可限制 $\|z-x\|\le L\|f\|$，其中 $L\ge t_-$，由几何级数得到有限总长。若 $f=0$，(2) 已给出 $x\in S$。有额外可行域或流形约束时，应另证回退可行，且必须用实际输出点验算。

**只有半径和斜率时。** 令 $z=x-\alpha s,\ \alpha>0$，已知 $\|e\|\le R,\ \langle s,e\rangle\ge m$。相对锚点 $p$，重新投影的收益 $\|z-p\|^2-d(z,S)^2$ 至少为

$$
D_g=\left[2\langle z,(g-I)x\rangle-2R\|P(g^\top-I)z\|\right]_+,\quad g\in G.
$$

这是以 $gp$ 试探并代入 $e\in N_x$ 的结果。因此 $\Delta\le\alpha^2\|s\|^2-2\alpha m-D_g$。取 $U(1)$、$x=1$、$s=(13+16i)/75$、$R=1/4$、$m=13/375$ 和 $\alpha=3$，则 $z=(12-16i)/25$。取 $g=(3-4i)/5$ 得 $D_g=12/25$，固定锚上界从 $59/125$ 降到 $-1/125$。由 $e\in[1/5,1/4]$ 及式 (1) 知真正最坏值为 $-1/25$。这是单步证书分离，未证明某算法在此模型上产生所给方向。

## 3. 混合对齐与安全步长的边界

**混合可以优于任意预选的单个对齐。** 取 $a=5/8,\ b=48/125,\ f=x$，并分别取

$$
U(1):\quad x=(1,0),\quad z=(0,1/2),
\qquad
SO(3):\quad x=[I_3,0],\quad z=[0,I_3/2].
$$

令 $L=\|x\|^2$。两例中 $c=4x/5,\ \rho=4\sqrt L/25$，且 $B=0$ 可分别由两个相反相位、四个行列式为正的对角符号矩阵等权得到。式 (3) 给出 $U_0/L=-3/100$，由 $e=16x/25$ 的单轨道取等。相反，任取事先固定的 $g$，$h=x-g^\top z$ 都在 $N_x$ 中且 $\|h\|^2=5L/4$，故

$$
U_g/L=-7/20+4\sqrt5/25>0.
$$

这个单一对齐的最坏值也可达到。取 $e=c-\rho h/\|h\|$，$p$ 在首块为 $x$ 的正倍数，后块与 $x$ 支撑互斥，所以 $I$ 在输入处确为最优。严格差距并非放松输入约束造成。

**混合的严格改进有边界。** 若式 (1) 的某个最坏 $p_*$ 在输出处有唯一最优群元 $g_*$，则对每个允许的 $p$，沿 $p_*$ 到 $p$ 的线段，支撑函数右导数为 $\langle z,g_*(p-p_*)\rangle$。这可由紧性及最优群元的任一聚点仍最优得到。式 (1) 在最大点的方向导数非正，所以预选 $g_*$ 后对完整 $E$ 求最坏值已精确。式 (3) 还放松了 $E$，不一定精确。特别地，$U(1)$ 在 $|x^*z|>R\|z\|$ 时不会出现上述混合分离。

**已对齐的射线不能靠这条信息延长安全区间。** 给定且仅给定 (2) 和群不变性。若 $z=x-\alpha f,\ \alpha\ge t_-$ 且 $\langle x,z\rangle=h_x(z)$，则

$$
W(z)=\alpha(\alpha-2t_-)\|f\|^2.
$$

上界由固定锚展开得到。取 $e_*=t_-f$，则 $p_*=x-e_*$ 是 $x,z$ 的凸组合。因为两端相互最佳对齐，$I$ 同时把 $p_*$ 与两端最佳对齐。该轨道取等。故 $2t_-$ 相比常用 $2b$ 的改善来自解二次不等式。仅凭这条信息无法认证已对齐的 $\alpha\ge2t_-$ 严格降距。

## 4. 为什么常见对称梯度的投影增益会退化

令 $u=y+\tau v$，$v\ne 0$，$H=d(u,S)^2/\|v\|^2-\tau^2$。有界 $S$ 使 $H$ 至多线性增长，因展开平方后余下的是斜率一致有界的仿射函数族下确界。因此不存在 $\kappa>0$ 使 $H+\kappa\tau^2$ 在整条实线上凹，有限区间仍须另判。

进一步设 $S$ 是单轨道，所考察的区间上投影 $p=p(\tau)$ 光滑，写 $p'=A_b p$，其中相位情形 $A_b p=ibp$，旋转情形 $A_bp=b\times p$ 逐列作用。记 $a^\top l=\langle v,A_ap\rangle$，相位下令 $M=\langle u,p\rangle$，旋转下令 $M=\langle u,p\rangle I-pu^\top$。输入最优性使 $pu^\top$ 在旋转情形对称。对 $\langle u,A_ap\rangle=0$ 求导得到 $Mb=l$。若 $M\succeq\gamma I$，$\gamma>0$，则由距离平方微分，

$$
-H''/2=\langle v,p'\rangle/\|v\|^2
=l^\top M^{-1}l/\|v\|^2.
$$

群不变可微目标在 $y$ 的欧氏梯度 $v$ 满足 $\langle v,A_au\rangle=0$，因为 $\langle v,A_ay\rangle=\langle v,A_av\rangle=0$。于是 $\|l\|\le\|v\|d(u,S)$，上式至多为 $d(u,S)^2/\gamma$。在具有统一正间隙的收缩管内，持续正曲率不能由这种水平更新提供。此论证不覆盖任意预条件方向、投影切换、多轨道并集或间隙消失处。非线性回缩后的输出要重新检验。

## 5. 秩亏 De Saxcé 接触中的局部等价与假根

此节另设 $W=W^\top\succeq0$ 为 Delassus 矩阵，$q\in\operatorname{ran}W$，$w=Wr+q$，$C_i(w)=(\mu_i\|w_{it}\|,0,0)$，$\mu_i>0$，$F=w+C(w)$。$K$ 是各摩擦锥 $\|r_{it}\|\le\mu_i r_{in}$ 的乘积。完整解集 $S$ 满足 $r\in K,\ F\in K^*,\ \langle F,r\rangle=0$。只在 $r\in\operatorname{int}K$ 时，解条件等价于 $F=0$，也等价于 $w=0$。

若 $\|W^\dagger w\|<d(r,\partial K)$ 且 $r$ 为内点，则

$$
d(r,S)=\|W^\dagger w\|.
$$

事实上 $r-W^\dagger w$ 为内点解，也是到仿射平面 $Wr+q=0$ 的正交投影。边界解不可能更近。若整段均满足此条件，则 $-H''/2=\|\Pi_{\ker W}v\|^2/\|v\|^2$，由仿射距离直接展开可得。这给出了核向运动的对照方法，但大系统中求伪逆作用可能昂贵。

另令 $P_W=\Pi_{\operatorname{ran}W}$。由 $w\in\operatorname{ran}W$ 和 $2|w_{in}|\|w_{it}\|\le\|w_i\|^2$，

$$
\langle w,P_W F\rangle\ge(1-\max_i\mu_i/2)\|w\|^2.
$$

因此最大摩擦系数小于 2 时，内点可剔除核向分量而保持零点。常数 2 对上述半正定矩阵类是严格边界。令 $W$ 投影到 $d=(-1,1,0)$ 张成的直线，$p=(1,0,0)$，$q=-Wp$，$\mu=2$，$r=p+\epsilon d$，$0<\epsilon<1/2$。此时 $r$ 在锥内，$w=\epsilon d$，$F=\epsilon(1,1,0)$ 非零，但 $P_W F=0$。这只检验代数模型，没有验证具体多刚体构型可实现该矩阵。滑动、锥顶及不相容 $q$ 均不在上述替代的适用范围内。

## 复核与文献边界

运行同目录的 python3 verify_geometry.py，输出见 verify_geometry.out。Python 3.12.16 标准库有理数运算，不取随机样本。函数 rc_score 计算式 (3) 的有理数部分与根号内的量，certifies 用平方比较。调用者须保证传入的群作用、切向基和式 (2) 有效。脚本复核两群的显式取等例、已对齐阈值、三倍松弛及摩擦假根，未实现一般锥规划，也未计时。实验上应与直接消除规范自由度及同预算的谱步长、Anderson 加速比较，并单列证书拒绝率和计算开销。

- [Candès、Li、Soltanolkotabi，Phase Retrieval via Wirtinger Flow](https://arxiv.org/pdf/1407.1065)，条件 7.9、式 (7.10) 与随后引理的证明给出相位对齐的局部正则性及固定锚估计。本文式 (2) 取其中两项系数的抽象形式，不借用其随机模型保证。
- [Saunderson、Parrilo、Willsky，Semidefinite descriptions of the convex hull of rotation matrices](https://arxiv.org/pdf/1403.4914)，第 2.1 节式 (11) 附近叙述了旋转矩阵线性优化与四元数特征值法。这一计算原语已有先例。
- [Acary、Brémond、Huber，On solving contact problems with Coulomb friction](https://tripop.inrialpes.fr/people/acary/publications/Acary_Bremond_Huber.pdf)，第 11 页式 (25)–(31) 给出修正速度、锥与 Delassus 矩阵的约定。第 5 节另加了值域与严格内点假设。
