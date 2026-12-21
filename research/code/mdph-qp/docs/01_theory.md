# MDPH-QP 的可验证松弛范围

对凸多面体 QP，固定度量下有两个不同的结论。

* **一阶项可以在线认证。** 只要有对角矩阵 $W\succeq0$ 满足 $A^\top WA\preceq P$，本步即可用一次截断和几个点积求出斜率下界。即使有冗余约束或解不唯一，程序也无需知道真解。
* **二阶项可能暂时为正，却不能支撑渐近加速。** 对下文的精确分裂，任何收敛的正松弛轨迹到了某一步以后，每条实际松弛线段投影到真解集的点都相同。此时强凹度与该线段的凹性余量均为零。这个结论适用于整个多面体解集，包含边界极限和退化乘子。

下文按距离剖面理论第 3、4 节的归一化取 $\lambda=1$。第 4 节的单步估计在这里直接推导。本章第 5 小节给出多面体情形的进一步结论。

## 1. 问题、状态与 PPPA 表示

求解

$$
\min_{u\in\mathbb R^n}\ \tfrac12 u^\top Pu+q^\top u,
\qquad Au\in C=[\ell,h]\subseteq\mathbb R^m .
$$

允许单侧无界区间及等式行。假定 $P=P^\top\succeq0$、$C$ 非空、存在 KKT 对 $(u_*,p_*)$，并记 $z_*=Au_*$。采用外法锥约定，即 $p\in N_C(z)$ 意味着 $z\in C$ 且 $p^\top(v-z)\le0$ 对所有 $v\in C$ 成立。故 $Pu_*+q+A^\top p_*=0$，$p_*\in N_C(z_*)$。

固定 $R=\operatorname{diag}(R_j)\succ0$ 和 $\sigma\ge0$，要求 $K=P+\sigma I+A^\top RA\succ0$。状态为 $x=(u,b)$，度量 $M=\operatorname{diag}(\sigma I,R)$。当 $\sigma=0$ 时只保留 $b$ 坐标，$\bar u$ 由下面的线性系统恢复。本文所有范数、距离与投影均在去掉零权坐标后的空间解释。完整一步为

$$
\begin{aligned}
z&=\Pi_C^R(b)=\operatorname{clip}(b,\ell,h), & p&=R(b-z),\\
K\bar u&=\sigma u-q+A^\top R(2z-b), & a&=A\bar u,\\
d&=u-\bar u, & e&=z-a,\\
y=Tx&=(\bar u,b-e), & v&=x-y=(d,e),\\
x^+&=x-\alpha v, & E&=\|v\|_M^2=\sigma\|d\|^2+\|e\|_R^2 .
\end{aligned}
$$

由 $R$ 对角且正定，截断即为加权投影。变量 $b$ 合并了约束值和缩放后的乘子，$b-e=a+R^{-1}p$。线性系统等价于

$$
P\bar u+q+A^\top p=\sigma d+A^\top Re,\qquad p\in N_C(z).
\tag{1}
$$

所以 $E=0$ 就得到 KKT 对 $(\bar u,p)$。反向代入也成立，因此 $S=\operatorname{Fix}T$ 恰为所有 $(u_*,z_*+R^{-1}p_*)$ 的集合，零权时取其 $b$ 像。即使 $E$ 很小，实际停止仍应核验原始和对偶残差，尤其是缩放强烈时。

**提升到预条件近端点法。** 令 $g=\delta_C$ 为示性函数，$g^*$ 为支持函数，定义

$$
\begin{aligned}
F(u,l)&=(Pu+q+A^\top l,\ \partial g^*(l)-Au),\\
B(u,l)&=(u,Au+R^{-1}l),\\
\widetilde M&=B^\top MB=
\begin{pmatrix}\sigma I+A^\top RA&A^\top\\ A&R^{-1}\end{pmatrix}.
\end{aligned}
$$

取 $X=(u,R(b-Au))$，$Y=(\bar u,p)$。由 $z\in\partial g^*(p)$ 和 (1)，

$$
BX=x,\quad BY=y,\quad
\widetilde M(X-Y)=(\sigma d+A^\top Re,e)\in F(Y).
$$

故两种表示的距离、真实解集和松弛更新相符。$\sigma=0$ 时 $\widetilde M$ 可以奇异，证明只需商空间上的范数，不要求 $T$ 可逆。

**能量恒等式。** 对任意 $s=(u_*,z_*+R^{-1}p_*)\in S$，用 $\Delta u=\bar u-u_*$、$\Delta p=p-p_*$，由 (1) 有

$$
\begin{aligned}
\langle v,y-s\rangle_M
 &=\langle\sigma d+A^\top Re,\Delta u\rangle+e^\top\Delta p\\
 &=\|\Delta u\|_P^2+\langle\Delta p,z-z_*\rangle\ \ge\ \|\Delta u\|_P^2 .
\end{aligned}
\tag{2}
$$

最后一步来自法锥单调性。将两个输入的 (1) 相减，逐项做相同展开即可得到

$$
\langle (I-T)x-(I-T)x',Tx-Tx'\rangle_M\ge0.
\tag{3}
$$

因此 $T$ 与 $r=I-T$ 都坚定非扩张，特别地连续且单调。$S$ 闭且凸。凸性也可由非扩张性直接看出，两个不动点连线上任意点的像同时位于以两个端点为心、半径分别为它到两个端点距离的闭球中，两球只交于该点。

## 2. 一阶斜率、强凹度和整条松弛线段

当 $E>0$，记 $D(x)=\inf_{s\in S}\|x-s\|_M$，定义

$$
H(\tau)=\frac{D(y+\tau v)^2}{E}-\tau^2
=\inf_{s\in S}\frac{\|y-s\|_M^2+2\tau\langle v,y-s\rangle_M}{E}.
$$

仿射函数的下确界为凹函数，所以 $\kappa=0$ 总是可取。因 $S$ 闭凸，最近点 $s_x=\Pi_S^M(x)$ 唯一，平方距离可微，故

$$
H'(1)=2\langle v,y-s_x\rangle_M/E.
$$

若在 **整个** $[1-\alpha,1]$ 上 $H(\tau)+\kappa\tau^2$ 凹，且 $H'(1)\ge 2\eta$，用 $\tau=1$ 处支撑线估计 $1-\alpha$ 处的值可得

$$
D(x^+)^2\le D(x)^2-\alpha\big[2(1+\eta)-\alpha(1-\kappa)\big]E.
\tag{4}
$$

若 $0\le\kappa<1$ 且 $1+\eta>0$，严格耗散的充分条件为 $0<\alpha<2(1+\eta)/(1-\kappa)$。当 $\alpha>2$ 时区间穿过 $-1$，只考察 $[0,1]$、端点曲率或两次迭代的活跃集无法验证该条件。

若对每个 $s\in S$ 都有 $\langle v,y-s\rangle_M\ge\eta E$，直接展开 $\|x-\alpha v-s\|_M^2$ 得到更适合程序的逐点估计

$$
\|x^+-s\|_M^2\le\|x-s\|_M^2-\alpha[2(1+\eta)-\alpha]E .
\tag{5}
$$

这里取 $\kappa=0$。若 $\eta>0$，允许的上界严格超过 2。即使在此区间内，增大 $\alpha$ 也不保证用时更短或残差更小，式 (5) 中的耗散系数在 $\alpha=1+\eta$ 处最大。

## 3. 只使用已有向量的证书

设预处理给出 $W=\operatorname{diag}(w_j)\succeq0$ 且 $A^\top WA\preceq P$。逐行计算

$$
c=a-\operatorname{clip}(a,\ell,h),\qquad
\eta_W=\frac{\sum_jw_j c_j^2}{E}\quad(E>0).
\tag{6}
$$

这是单步斜率下界。对每个 KKT 对都有

$$
\|\bar u-u_*\|_P^2\ge\|a-z_*\|_W^2\ge\|c\|_W^2,
$$

因为 $z_*\in C$ 且 $W$ 非负对角。由 (2) 得到 (5) 和 $H'(1)\ge2\eta_W$。分子只计算 $a$ **到可行盒的距离**。分母中的 $e=z-a$ 是本步分裂残差，一般 $z\ne\Pi_C(a)$，不能拿 $\|e\|_W^2$ 替换分子。若 $E=0$ 则不做除法。已有 $a,d,e$ 时，新增成本为 $O(n+m)$，无需再次乘 $A$、求解线性系统或投影到真解集。

**因子风险和资产持仓限制。** 若 $P=\operatorname{diag}(D_i)+FF^\top$、$D_i\ge0$，$A$ 包含一个单位阵行块，对该块取 $w_i=D_i$，其余取零。此时 $P-A^\top WA=FF^\top\succeq0$。增加预算、行业敞口和其他线性限制不影响证书。纯低秩且无对角余量时该选法给零。若 $P$ 有核，任一正权行必须消去 $\ker P$，因为对 $t\in\ker P$ 有 $\sum_j w_j(A_jt)^2\le0$。所以低秩本身不产生证书。

**一般稀疏矩阵。** 对完整对称矩阵 $P$ 计算

$$
D_i=2P_{ii}-\sum_l|P_{il}|.
$$

若有负数，这条构造整体回退 $W=0$。在已知 $P\succeq0$ 的前提下零权总是有效。将负值单独截为零可能破坏矩阵序。若全部非负，由 $2|t_it_l|\le t_i^2+t_l^2$ 得 $P\succeq\operatorname{diag}(D_i)$。令

$$
s_j=\sum_i|A_{ji}|,\qquad
c_i^{\mathrm{col}}=\sum_j s_j|A_{ji}|,\qquad
w_j=\min_{i:A_{ji}\ne0}\frac{D_i}{c_i^{\mathrm{col}}}.
$$

空行权重为零，参与最小值的列分母必为正。逐行加权 Cauchy 不等式给出

$$
\sum_j w_j(A_jt)^2
\le\sum_i t_i^2\sum_j w_js_j|A_{ji}|
\le\sum_i D_it_i^2.
$$

预处理只需线性扫描稀疏非零元，复杂度 $O(n+m+\operatorname{nnz}(P)+\operatorname{nnz}(A))$。对称矩阵若只存一个三角，须补入另一个三角的贡献。对角占优判据失败不能据此推断非凸。

**何时确实能超过 2。** 设所有约束为等式，$\sigma=0$，且 $P\succeq\mu A^\top RA$，$\mu>0$。取 $W=\mu R$，则 $c=-e$ 且每个非终止步都有 $\eta_W=\mu$。例如大规模网络流量平衡问题中，$A$ 为节点与边的有向关联矩阵，$P=\operatorname{diag}(D_i)$、$D_i\ge D_{\min}>0$。对最大节点度 $\Delta>0$，上面的稀疏构造有 $c_i^{\mathrm{col}}\le 2\Delta$，故 $w_j\ge D_{\min}/(2\Delta)$ 对非空行成立。若 $R=\rho I$，每步可取 $\eta\ge D_{\min}/(2\Delta\rho)$。关联矩阵带来的乘子不唯一不影响估计。加入不等式或 $\sigma>0$ 后仍可用 (6)，统一正下界需另证。

**为什么不能对所有输入承诺正斜率。** 即使 $P\succ0$、$A=I$，取 $C=\{0\}$、$q=0$、$R=I$、$\sigma>0$、$b=\sigma u\ne0$。此时 $\bar u=0$、$e=0$、$S=\{0\}$、$E=\sigma\|u\|^2>0$，而 $H'(1)=0$、$\kappa=0$。对任意 $\alpha>2$，平方距离恰好增加 $\alpha(\alpha-2)E$。强凸性也无法消除这个障碍。

## 4. 变松弛的收敛及其边界

对固定度量和精确线性求解，取 $\alpha_{-1}=1.6$，每个非终止步使用

$$
\alpha_k=\min\{3.2,\ 1.6+\eta_{W,k},\ \alpha_{k-1}+0.20\}.
\tag{7}
$$

常数控制回退幅度和升速，属于算法选择。式 (7) 严格超过 2 当且仅当 $\eta_{W,k}>0.4$ 且 $\alpha_{k-1}>1.8$。一般的充分上界 $2(1+\eta_{W,k})$ 可在更小的正斜率下超过 2。由归纳 $\alpha_k\ge1.6$ 且 $2(1+\eta_{W,k})-\alpha_k\ge0.4+\eta_{W,k}$，从而 (5) 给出

$$
\|x^{k+1}-s\|_M^2\le\|x^k-s\|_M^2-0.64 E_k
\qquad(s\in S).
\tag{8}
$$

因此迭代有界，$\sum_k E_k<\infty$，且 $\min_{0\le k<N}\sqrt{E_k}\le D(x^0)/(0.8\sqrt N)$。由 $r$ 连续，每个聚点都是不动点。取其中一个聚点为 (8) 中的 $s$，距离单调且有趋零子列，故整列收敛到该点。线性求解和投影连续，恢复的 $\bar u,z,p$ 也收敛到相应 KKT 三元组。$\sigma=0$ 时这一步依赖 $K\succ0$ 和显式恢复，不能仅由半范数收敛推出。

**局部线性率。** 若 $D(x)\le L\|r(x)\|_M$，取 $L\ge1$，则 (8) 推出 $D(x^+)\le\sqrt{1-0.64/L^2}\,D(x)$。这里 $L$ 是输入点的误差界常数。若用 $D(y)\le L_y\|r(x)\|_M$ 的约定，则 $L=1+L_y$ 即可。对固定多面体问题，$r$ 在有限个闭多面体片上仿射。只需考虑包含极限 $s$ 的片，每片 $Q_i$ 上 $r(x)=B_ix+c_i$。对非空线性系统 $x\in Q_i, B_ix+c_i=0$ 使用 Hoffman 误差界，片内不等式违背量为零，因此到该片零点集的距离至多为某常数乘 $\|r(x)\|_M$。取有限个常数的最大值即得局部 $L$。再由 (3) 得 $\|r(x)\|_M\le D(x)$，故步长可由几何级数控制，状态最终 R 线性收敛。该论证不提供已知的数值 $L$，也不保证维度无关的速度。

**数值边界。** 若线性系统残差 $\epsilon=K\bar u-(\sigma u-q+A^\top R(2z-b))$ 非零，(2) 右边需额外减去 $\langle\epsilon,\bar u-u_*\rangle$。仅凭残差较小无法把未修正的 (6) 当作严格浮点证书。若已知 $P-A^\top WA\succeq\gamma I$、$\gamma>0$，配方可将 (6) 分子保守改为 $\|c\|_W^2-\|\epsilon\|^2/(4\gamma)$，该值可能为负，不可随意截为零。它是可选的误差分析，式 (7) 至 (8) 针对精确步。动态改动 $R$、换分裂、采用未经验证的外推方向、以及不可行或无 KKT 点的问题，均须单独分析。

## 5. 多面体的更强障碍

**命题。** 设 $T$ 在固定的有限维内积空间连续、有限分片仿射，$r=I-T$ 单调，$S=\operatorname{Fix}T$ 非空闭凸。若 $x^{k+1}=x^k-\alpha_k r(x^k)$、$\alpha_k>0$ 且 $x^k\to s\in S$，则存在 $k_0$，使得对所有 $k\ge k_0$ 和 $t\in[0,1]$，

$$
\Pi_S^M\big((1-t)x^k+t x^{k+1}\big)=s.
\tag{9}
$$

故每个非零步在 $[1-\alpha_k,1]$ 上的剖面 $H$ 都是仿射函数，最大强凹度为零，支撑线与实际剖面的差也为零。

**证明。** 取有限闭多面体分片。所有不含 $s$ 的片在 $s$ 的一个小邻域内都不出现。故任取该邻域内的 $x$，存在同时包含 $s,x$ 的凸片，其上 $r$ 仿射，得到

$$
r(s+t(x-s))=t\,r(x),\qquad 0\le t\le1.
$$

任取 $z'\in S$，由单调性 $\langle t r(x),s+t(x-s)-z'\rangle_M\ge0$。除以 $t>0$ 并令 $t\downarrow0$，得到 $\langle r(x),z'-s\rangle_M\le0$。这说明 $r(x)$ 属于在 $s$ 处按 $M$ 内积定义的闭凸法锥 $N_S^M(s)$。对充分大的 $k$，全体后续残差均属于该锥。由于松弛系数为正，

$$
x^k-s=\lim_{N\to\infty}\sum_{j=k}^N\alpha_j r(x^j)\in N_S^M(s).
$$

同理 $x^{k+1}-s$ 在锥内，连接两点的整条线段平移 $-s$ 后亦在锥内，投影刻画遂给出 (9)。把最近点固定为 $s$ 代入 $H$ 的定义，二次项恰好消去。证毕。

本问题的 $T$ 由盒投影、固定矩阵求解和仿射变换组成，满足上述分片假设，(3) 和 (8) 给出余下条件。证明无需严格互补、有限步识别活跃集、孤立解或满行秩。对于仿射解集 $S=s_0+V$，甚至无需等到收敛，由 (2) 对 $s_0+t w$、$w\in V$、任意实数 $t$ 成立即知 $v\perp_M V$，故每步 $H$ 在整条实线上仿射。

**不能将“最终”删去。** 取 $P=\operatorname{diag}(0,1)$、$q=0$、$R=I$、$\sigma=1$，

$$
A=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\quad
C=[0,\infty)\times(-\infty,1],\quad
u=(0.4,0.2),\quad b=(-0.1,0.7).
$$

代入得 $z=(0,0.7)$、$\bar u=u$、$a=(0.2,0.6)$、$e=(-0.2,0.1)$、$b-e=(0.1,0.6)$。真解集是 $S=\{(t,0,t,t):0\le t\le1\}$。在 $-2.2\le\tau\le1$ 内，$y+\tau v$ 的投影参数为 $(1.1-0.1\tau)/3$，始终在相对内部。沿解集方向 $w=(1,0,1,1)$ 的能量占比为

$$
-\tfrac12 H''(\tau)=\frac{\langle v,w\rangle^2}{\|w\|^2\|v\|^2}
=\frac{0.01}{3\cdot0.05}=\frac1{15}.
$$

所以瞬时正曲率确实可能出现。能否利用它取决于整条线段对 **真不动点集** 的投影。当前可行盒的自由坐标、一次截断的导数或风险矩阵的低秩子空间都不能代替这个投影。尤其当 $S$ 是单点时，任意非零方向的 $H$ 都是仿射函数。

## 6. 两个需分开的扩展

### 无原始近端项时的谱界

若 $\sigma=0$，$P\succ0$ 且 $A$ 满行秩，可对所有输入得到统一的一阶下界。令 $G=R^{1/2}AP^{-1}A^\top R^{1/2}$，已知 $0<g_- I\preceq G\preceq g_+I$。在坐标 $R^{1/2}b$ 中，$2T-I$ 是先进行盒反射，再应用仿射变换，后者的线性部分为

$$
2R^{1/2}A(P+A^\top RA)^{-1}A^\top R^{1/2}-I
=(G-I)(G+I)^{-1}.
$$

盒反射非扩张，故 $2T-I$ 的 Lipschitz 常数至多为 $\beta=\max_{g\in\{g_-,g_+\}}|(g-1)/(g+1)|<1$。对任意 $s\in S$，有

$$
4\langle v,y-s\rangle_M
=\|x-s\|_M^2-\|(2T-I)x-s\|_M^2
\ge(1-\beta^2)\|x-s\|_M^2,
\quad
2\|v\|_M\le(1+\beta)\|x-s\|_M.
$$

所以可取 $\eta=(1-\beta)/(1+\beta)=\min(g_-,1/g_+)>0$。该界适用于例如 $A=I$ 的盒限制因子风险问题，也可把全部持仓约束归入一个可精确投影的闭凸集再取 $A=I$，此时投影开销需重算。若把预算和行业约束以额外行叠在 $I$ 下方，满行秩条件失效。此谱界是备选分析，主控制器 (7) 使用 (6)。

### 非凸二次型

即使 $P$ 不定而 $K\succ0$，(1) 和 (2) 中的等号仍成立，二次型 $\Delta u^\top P\Delta u$ 却可能为负。此时 (3)、(5) 的非负斜率、(8) 和基于单调性的 (9) 均不能由本章假设推出。不能以 $W=0$ 给不定 QP 兜底。KKT 点也可能是极大点或鞍点。

若已独立验证某个非凸分支的闭解集、迭代所在区域、到该集合的投影斜率下界及 **整段** 强凹度，则 (4) 的支撑线证明仍可使用。投影多值时采用 $H'_-(1)$，凹剖面的左导数至少为任一在 $1$ 处实现下确界的仿射函数的斜率。要从单步耗散推广到线性收敛仍需区域不变性、统一正耗散和误差界。局部识别到一个面或发现低秩因子均不足以完成这些验证。
