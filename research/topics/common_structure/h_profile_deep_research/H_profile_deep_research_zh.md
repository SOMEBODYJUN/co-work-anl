# 距离剖面 (H_{y,v}) 的两条研究路线

## 研究范围与结论先行

本文围绕
\[
q_{y,v}(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},
\qquad H_{y,v}(\tau)=q_{y,v}(\tau)-\tau^2
\]
审计松弛 PPA、反射预解式以及预条件和显式迭代。结论分成三层。

1. 对单个近端图点，松弛公式是严格成立的。若 \(H\) 在相关线段上满足
   (-H''/2\ge\kappa)，则
   \[
   d_S(x^+)^2+\alpha[2-\alpha(1-\kappa)]\|x-y\|^2
   \le d_S(x)^2-\alpha\lambda\|v\|^2H'_{-}(\lambda).
   \]
   因而 (2/(1-\kappa)) 是几何耗散项变号的临界值。它本身不是无条件的全局收敛区间。
2. 算子侧余单调性可以和剖面曲率合并，但合并方式是通过同一个左导数，而不是把两个上界机械相加。若 (H'_{-}(\lambda)\ge 2\eta)，则一个严格可核验的充分区间为
   \[
   0<\alpha<\frac{2(1+\eta/\lambda)}{1-\kappa}.
   \]
   该条件需要投影锚是零点并且余单调不等式对该锚成立。
3. \(H^M\) 在 \(M\succeq0\) 时自然落在商空间上。它能统一退化预条件 PPA、PDHG、DRS 等的**表示**，但核空间恢复、预解式可定义性和复合映射的跨步兼容性不能由一条曲线自动给出。对显式梯度、EG、FBF、OGDA，一条单步 \(H\) 曲线通常缺少第二个算子评估或历史状态，存在本质障碍。

文中把“能写成同一剖面”与“由此得到新算法定理”严格分开。所有引用均列出可核验的正式出版物或公开预印本，未把检索到的开放问题写成已知结果。

---

## 1. 共同记号与三个无损恒等式

设 (S\subset\mathbb R^n) 非空闭，(v\ne0)，并令
\[
q(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},
\qquad H(\tau)=q(\tau)-\tau^2.
\]
展开距离平方得到
\[
H(\tau)=\inf_{p\in S}
\frac{\|y-p\|^2+2\tau\langle v,y-p\rangle}{\|v\|^2}.
\]
因此 \(H\) 是仿射函数族的下包络，必为有限凹函数，并且 (H(\tau)\ge-\tau^2)。若 \(S\) 闭凸，投影 (P_S) 单值，且 \(q\) 是凸函数。二阶可导点满足
\[
0\le \frac12q''(\tau)\le1,
\qquad -\frac12H''(\tau)+\frac12q''(\tau)=1.
\]
对仿射子空间，
\[
-\frac12H''(\tau)=\frac{\|P_{T_S}v\|^2}{\|v\|^2},
\qquad
\frac12q''(\tau)=\frac{\|P_{N_S}v\|^2}{\|v\|^2}.
\]
所以这里的 \(\kappa\) 是**沿当前图方向的切向分量下界**，不是只由集合 \(S\) 单独决定的曲率常数。

令 (x=y+\lambda v)，记
\[
 a=d_S(y),\qquad t=d_S(x),\qquad s=\lambda\|v\|,
 \qquad m=H'_{-}(\lambda).
\]
再令
\[
 \bar m=\frac{H(\lambda)-H(0)}{\lambda},
 \qquad D=H(\lambda)-\lambda m-H(0).
\]
则
\[
 t^2-a^2=\|v\|^2\lambda(\lambda+\bar m)
 =s^2+\lambda\|v\|^2m+\|v\|^2D. \tag{1}
\]
凹性给出 (D\ge0)。若 (p_x\in P_S\(x\)) 实现左导数，则
\[
\|v\|^2D=\|y-p_x\|^2-a^2. \tag{2}
\]
闭凸情形进一步有
\[
\|v\|^2D\ge \|P_S\(x\)-P_S(y)\|^2. \tag{3}
\]
式 (1) 是零损失的能量分账。截距 (H(0)) 是残差正则读数，斜率 \(m\) 是带符号的锚缺陷，(D) 是换锚时找回的能量。

---

# 任务一：松弛 PPA、反射预解式和文献谱系

## 2. 松弛 PPA 的严格剖面推导

松弛步写成
\[
 x^+=y+(1-\alpha)\lambda v,
 \qquad \tau=(1-\alpha)\lambda.
\]
假设 \(H\) 在连接 (\tau) 与 \(\lambda\) 的线段上满足 \(2\kappa\)-强凹性，即
\[
H(\tau)\le H(\lambda)+m(\tau-\lambda)-\kappa(\tau-\lambda)^2,
\qquad 0\le\kappa\le1. \tag{4}
\]
因为 (\tau-\lambda=-\alpha\lambda)，逐步计算
\[
\begin{aligned}
q(\tau)
&=H(\tau)+\tau^2\\
&\le H(\lambda)-\alpha\lambda m-\kappa\alpha^2\lambda^2
 +(1-\alpha)^2\lambda^2\\
&=q(\lambda)-\alpha\lambda m
 -\alpha[2-\alpha(1-\kappa)]\lambda^2.
\end{aligned}
\]
乘以 (\|v\|^2) 后得到
\[
\boxed{
 d_S(x^+)^2+\alpha[2-\alpha(1-\kappa)]\|x-y\|^2
 \le d_S(x)^2-\alpha\lambda\|v\|^2m. }
 \tag{5}
\]
这是单步剖面不等式，没有使用单调性。

当 \(\kappa<1\) 时，几何耗散系数为正的范围是
\[
0<\alpha<\frac{2}{1-\kappa}. \tag{6}
\]
当 \(\kappa=1\) 时，该系数对所有 \(\alpha>0\) 都非负。不过 (6) 仅说明左侧的步长项是耗散的。若 \(m<0\)，右侧的斜率项可能抵消甚至超过该耗散项。要得到距离下降或全局收敛，还需要斜率下界、残差关系、预解式覆盖以及沿轨道保持假设的机制。

## 3. 余单调性与曲率的合并

设 (p_x\in P_S\(x\)cap\operatorname{zer}F)，且算子满足图上的余单调条件
\[
\langle v-w,y-z\rangle\ge\eta\|v-w\|^2. \tag{7}
\]
将 ((z,w)=(p_x,0)) 代入，并使用 (m=2\langle v,y-p_x\rangle/\|v\|^2)，得到
\[
 m\ge2\eta. \tag{8}
\]
代入 (5) 得
\[
 d_S(x^+)^2
 \le d_S(x)^2
 -\alpha\lambda\|v\|^2
 \bigl([2-\alpha(1-\kappa)]\lambda+2\eta\bigr). \tag{9}
\]
所以在该锚兼容性条件下，一个严格的充分范围是
\[
\boxed{
0<\alpha<\frac{2(1+\eta/\lambda)}{1-\kappa}}
\qquad\(1+\eta/\lambda>0\). \tag{10}
\]
标准的 (2(1+\bar\eta)) 是把 \(\lambda\) 归一化为一，或把 \(\eta\) 预先除以 \(\lambda\) 的写法。

若只有弱 Minty 形式
\[
\langle v,y-p\rangle\ge-\rho\|v\|^2 
\]
且 \(p\) 不是实现 \(m\) 的最近锚，则不能直接推出 (m\ge-2\rho)。这正是“算子侧条件”和“剖面左导数”之间的锚兼容障碍。若确有兼容性，则 (10) 中 \(\eta=-\rho\)，得到
\[
0<\alpha<\frac{2(1-\rho/\lambda)}{1-\kappa}. \tag{11}
\]

若使用剖面缺陷预算
\[
 m\ge -\frac{2\sigma}{\lambda}q(\lambda),
\]
则 (5) 只能给出
\[
 d_S(x^+)^2+\alpha[2-\alpha(1-\kappa)]s^2
 \le (1+2\alpha\sigma)d_S(x)^2. \tag{12}
\]
它是能量估计，不是无条件的收缩定理。还需要 \(s/d_S(x)\) 的下界、或完整的两支剖面约束，才能把右侧的 \(2\alpha\sigma\) 吃掉。

## 4. 与既有过松弛文献的谱系

| 文献 | 真实假设和结论 | 与 \(H\) 的关系 |
|---|---|---|
| Martinet (1970); Rockafellar (1976) | 最大单调算子，经典 PPA。松弛解析预解式的标准 Fejér 区间是 (0<\alpha<2)。Rockafellar 的 PPA 是 DRS/ADMM 的基础。 | \(\kappa\) 不出现，下降来自单调锚不等式。 |
| Eckstein--Bertsekas (1992), *On the Douglas--Rachford splitting method and the proximal point algorithm for maximal monotone operators*, Mathematical Programming 55, 293--318, DOI 10.1007/BF01581204 | 将 DRS 表为分裂算子的 PPA。一般最大单调情形要求松弛参数远离 (0,2)，没有给出通用 \(\alpha>2\)。 | 说明 DRS 的标准 ((0,2)) 区间是算子侧平均性结果。 |
| Pennanen (2002), *Local convergence of the proximal point algorithm and multiplier methods without monotonicity*, MOR 27, 170--191 | 局部正则和非单调 PPA；不是距离剖面曲率理论。 | 局部轨道需要额外覆盖和正则性。 |
| Iusem--Pennanen--Svaiter (2003), *Inexact variants of the proximal point algorithm without monotonicity*, SIOPT 13, 1080--1097 | 非单调 PPA 的误差版本，采用相对误差控制。 | 关注算子残差和误差，而非 \(S\) 的切向几何。 |
| Combettes--Pennanen (2004), *Proximal methods for cohypomonotone operators*, SICON 43, 731--742, DOI 10.1137/S0363012903427336 | 对 (
ho)-cohypomonotone 算子，在误差可和与公共零点条件下，要求有效松弛 (mu_n=\lambda_n/(1-
ho/\gamma_n)) 落在 ((0,2)) 的内缩区间。等价地，(lambda_n<2(1-
ho/\gamma_n))。 | 上界由算子参数 (
ho) 和近端参数 (gamma_n) 决定，不由零集曲率决定。 |
| Spingarn (1982), *Submonotone mappings and the proximal point algorithm*, NFAO 4, 123--150, DOI 10.1080/01630568208816109 | 最大严格次单调/弱单调背景下的 PPA 扩展。没有一般 \(\alpha>2\) 区间。 | 与 (H'_{-}) 的一阶控制更接近，但未使用距离剖面二阶项。 |
| Bredies--Chenchene--Lorenz--Naldi (2022), *Degenerate Preconditioned Proximal Point Algorithms*, SIOPT 32(3), 2376--2401, DOI 10.1137/21M1448112 | \(M\succeq0\) 的退化预条件 PPA，包含 CP、forward-DR、PRS 的统一表示。标准 Fejér 参数为 (0<\theta_k\le2)，并要求 (sum_k\theta_k(2-\theta_k)=\infty) 等条件。 | 提供 \(H^M\) 的算法接口，但没有 \(H\)-曲率导致的普适 (\tauheta>2)。 |
| Bauschke--Moursi--Wang (2020), *Generalized monotone operators and their averaged resolvents*, preprint | 以 (
ho)-comonotone 算子刻画 averaged/conically nonexpansive resolvents。阈值是算子侧的 (
ho)，不是解集剖面曲率。 | 适合比较反射和平均映射的算子机制。 |
| Evens--Pas--Latafat--Patrinos (2025), *Convergence of the Preconditioned Proximal Point Method and Douglas--Rachford Splitting in the Absence of Monotonicity*, Mathematical Programming 214, 247--301, DOI 10.1007/s10107-024-02182-0, arXiv:2305.03605 | 对 (P\succeq0) 的 PPPA，假设 oblique weak Minty 条件。令 \(\alpha_k=1+q_V(P(z^k-\bar z^k))/q_P(z^k-\bar z^k))，允许 \(\lambda_k\in(0,2\alpha_k))，并要求 \(\liminf\lambda_k(2\alpha_k-\lambda_k)>0)。当 (V=\rho I,P=\gamma^{-1}I) 时得到 (2(1+\rho/\gamma))。 | 这是目前最接近的算子侧过松弛理论。它的增益来自 (V) 的 Rayleigh 商，不是 \(\kappa\)。 |
| Luke--Tam (2025), *Generalized Monotonicity and the Proximal Point Algorithm*, MOR, DOI 10.1287/moor.2025.0863 | 度量次正则性加量化次单调性，得到局部线性 PPA。文中没有宣称普适的 \(\alpha>2\) 区间。 | 与 (H(0)) 和 (H'_{-}) 的两个读数直接相关，但没有保留 (D) 的换锚项。 |
| Evens--Latafat--Patrinos (2025), *Convergence of the Chambolle--Pock Algorithm in the Absence of Monotonicity*, JOTA 206(1), 1--45, DOI 10.1007/s10957-025-02680-x | 在原始--对偶算子上使用 oblique weak Minty 和 semimonotone 条件。步长和松弛区间依赖线性映射的奇异值；强单调情形允许松弛超过 (2)。 | 说明 PDHG 的过松弛增益已能由原始--对偶算子得到，但目前没有以 \(H\)-曲率 \(\kappa\) 表述。 |

因此，当前可诚实宣称的新点是：检索范围内没有找到“解集距离剖面二阶曲率 \(\kappa\) 单独把 PPA 松弛上界推过 (2)”的既有定理。已有过松弛结果主要由余单调性、oblique weak Minty、强单调性或奇异值结构驱动。

## 5. 一个 (eta=0)、(kappa>0)、\(\alpha>2\) 的线性例子

取
\[
S=\mathbb R\times\{0\},
\qquad F(u,n)=n(a,b),
\qquad a\ne0,\ b>0.
\]
零集为 \(S\)。对 (y=(u,n))，有 (v=(an,bn))，并且
\[
q(\tau)=\frac{(1+b\tau)^2}{a^2+b^2},
\qquad
H(\tau)=\frac{1+2b\tau-a^2\tau^2}{a^2+b^2},
\qquad
\kappa=\frac{a^2}{a^2+b^2}.
\]
选自然锚 (p=(u,0)) 时
\[
\langle v,y-p\rangle=bn^2\ge0,
\]
所以它满足锚相对的 (eta=0) 条件。可是它没有全局有限的 cocoercivity/comonotonicity 常数，因为任意两点之差给出
\[
\frac{\langle F(z)-F(z'),z-z'\rangle}{\|F(z)-F(z')\|^2}
=\frac{\Delta u\Delta n+\Delta n^2}{(a^2+b^2)\Delta n^2},
\]
可通过 (Delta u/Delta n\to-\infty) 变成任意负数。

近端方程为
\[
 x_u=y_u+\lambda a y_n,
 \qquad x_n=(1+\lambda b)y_n.
\]
所以松弛更新的法向因子是
\[
\frac{x_n^+}{x_n}=\frac{1+(1-\alpha)\lambda b}{1+\lambda b}.
\]
取 (a=b=1,lambda=1/4)，则 (kappa=1/2)，几何区间为 \(0<\alpha<4\)。取 \(\alpha=3\)，法向因子为
\[
\frac{1-2(1/4)}{1+1/4}=\frac25,
\]
因此 (d_S(x^+)=\frac25d_S(x))，而 (alpha=3>2)。这个例子应准确称为“锚相对弱 Minty、全局非单调”的例子，不能称为全局单调或全局 cocoercive。

还要指出一个不可绕过的结构障碍。若 \(S\) 含有无界仿射直线，(F) 全局单调且 (S\subset\operatorname{zer}F)，则对任意 (s\in S)，
\[
\langle v,y-s\rangle\ge0.
\]
让 (s) 沿直线任意平移，迫使 \(v\) 的切向分量为零。因此“全局单调、无界非孤立直线零集、同时 (kappa>0)”不能同时成立。上面的例子绕开了这一障碍，明确放弃全局单调性并保留锚相对条件。

## 6. 反射预解式与 DRS/PRS 的边界

令 (alpha=2)，于是 (x^+=2y-x=R_{\lambda F}x)。由 (5)
\[
 d_S(R_{\lambda F}x)^2+4\kappa\|x-y\|^2
 \le d_S(x)^2-2\lambda\|v\|^2m. \tag{13}
\]
若
\[
 m\ge-2\kappa\lambda,
\]
则单个反射步不增距；若有严格余量，则获得局部 quasi-Fejér 下降。若只知弱 Minty 斜率 (m\ge-2\rho)，充分条件是 (
ho\le\kappa\lambda)。

这不能直接推出一般 DRS/PRS 复合收敛。DRS 的两个反射分别作用在不同的中间点，通常对应不同的剖面和不同的锚。要把 (13) 望远镜相加，至少还需共同固定点、局部不变邻域、两个腿之间的度量兼容，或一个独立的复合 Lyapunov 函数。即使两个反射各自是等距映射，PRS 也可能只产生旋转而不收敛。因而 (13) 是一个可嵌入 DRS/PRS 证明的单腿条件，不是现成的非单调 PRS 定理。

---

# 任务二：广义度量剖面与算法族

## 7. 半正定预处理的精确商空间形式

令 \(M\succeq0\)，(A=M^{1/2})，定义
\[
\|z\|_M=\|Az\|,
\qquad d_{S,M}(z)=\inf_{p\in S}\|A(z-p)\|.
\]
若 \(Av\ne0\)，并以 (|v|_M^2=\langle Mv,v\rangle) 归一化，则
\[
\begin{aligned}
q^M(\tau)
&=\frac{d_{S,M}(y+\tau v)^2}{\|v\|_M^2}\\
&=\inf_{p\in S}
\frac{\|A(y-p)\|^2+2\tau\langle Av,A(y-p)\rangle
+\tau^2\|Av\|^2}{\|Av\|^2},
\end{aligned}
\]
从而
\[
H^M(\tau)=q^M(\tau)-\tau^2
=\inf_{p\in S}
\frac{\|A(y-p)\|^2+2\tau\langle Av,A(y-p)\rangle}{\|Av\|^2}. \tag{14}
\]
所以 \(H^M\) 的凹性和 \(D_M\\ge0\) 在代数上保留。

更准确地，令 (C=\overline{AS}\) 并在 \(\overline{\\operatorname{ran}A}\) 中工作，则
\[
 d_{S,M}(z)=d_C(Az).
\]
如果 \(C\) 闭凸，\(q^M\) 是商空间中的凸函数，且
\[
0\le\(q^M\)''/2\le1,
\qquad -\(H^M\)''/2+\(q^M\)''/2=1
\]
在二阶可导点成立。若 \(AS\) 不闭，最近点可能不存在，左导数的锚解释失效。若 \(Av=0\)，分母为零，曲线根本没有定义。

因此 \(M\succeq0\) 还必须补上四个条件：

1. \(Av\ne0\)；
2. 在 \(C=\\overline{AS}\) 中投影可实现；
3. 研究对象是商空间，或者 \(S+\\ker M=S\) 使伪距离能区分目标纤维；
4. 预条件图关系能从 (M(x-y)\in\lambda F(y)) 恢复所需的位移代表元。

反例很简单。取 (M=\operatorname{diag}(1,0))，(F\equiv0)，(S=\{0\})。预条件关系只要求 (M(x-y)=0)，因此核方向可以任意改变。\(H^M\) 对核方向完全无感，不能推出原欧氏空间的点收敛。

## 8. 逐类审计

### 8.1 退化/预处理 PPA

**标签： [完全统一且有新增益]（对抽象预条件 PPA，附加剖面条件时）。**

预条件 PPA 写成
\[
\bar z^k\in(P+T)^{-1}Pz^k,
\qquad z^{k+1}=z^k+\alpha_k(\bar z^k-z^k),
\qquad P\succeq0.
\]
在商空间中令 (M=P)，把 ((z^k,\bar z^k)) 看作 \(H^M\) 的一条近端射线，(5) 直接给出几何松弛证书。若能沿所有迭代统一验证 (-{1\over2}\(H^M\)''\ge\kappa)，同时控制 (H^M{}'_{-})，则确实得到超出标准 (0<\alpha\le2) 的新条件。这个增益来自剖面曲率，不能从 (P\succeq0) 单独推出。

### 8.2 Chambolle--Pock / PDHG

考虑
\[
\min_x f\(x\)+g(Lx),
\]
其原始--对偶算子可写为
\[
\mathcal A(x,p)=
\begin{bmatrix}
\partial f\(x\)+L^*p\\
\partial g^*\(p\)-Lx
\end{bmatrix},
\quad
M=\begin{bmatrix}
\tau^{-1}I&-L^*\\
-L&\sigma^{-1}I
\end{bmatrix}.
\]
当 (\tau\sigma\|L\|^2\le1) 时 \(M\succeq0\)，等号时退化。CP 正是
\[
 z^{k+1}\in(M+\mathcal A)^{-1}Mz^k
\]
的一个坐标展开。故 \(H^M\) 统一了其预条件 PPA 表示。

**标签： [可统一但与现有结果等价]。** Bredies--Chenchene--Lorenz--Naldi 已给出退化 PPA 视角；Evens--Latafat--Patrinos 2025 已在非单调 CP 中给出 oblique weak Minty、奇异值依赖的步长和松弛区间，并在强单调情形允许大于 (2)。\(H^M\) 若被用来证明一个额外的统一曲率下界，可产生新特例，但不能宣称已经替代该文的非单调 CP 理论。

### 8.3 ADMM、DRS 与 PRS

对 (0\in A z+B z)，标准 DRS 固定点映射为
\[
T=I-J_{\gamma A}+J_{\gamma B}(2J_{\gamma A}-I),
\qquad z^{k+1}=z^k+\alpha(Tz^k-z^k).
\]
Eckstein--Bertsekas 将它表示成分裂算子的 PPA；Bredies 等将 DRS/PRS 放进退化预条件 PPA。于是 \(H^M\) 可以在**提升空间**中写出。

**标签： [可统一但与现有结果等价]，PRS 的直接复合结论存在本质障碍。** 对 DRS，单个剖面只控制一个 lifted PPA 步；两个反射腿之间仍需要兼容条件。对 PRS，(alpha=2) 的单腿耗散不能消除复合映射的旋转或非收缩行为。Xue 2024 的两篇退化 PPA 分析也强调 DRS 一般不是原空间的普通预解式，而是在降维空间中出现等价 resolvent。

### 8.4 Condat--Vũ 与 Davis--Yin 三算子分裂

Condat--Vũ 求解含有 cocoercive 显式项 \(C\) 的原始--对偶包含，Davis--Yin 的固定点映射是前向一步和两个近端步的组合。在产品空间中可以构造预条件 PPA 或 FDR lift，因此可使用 \(H^M\) 作为 lifted one-step 证书。

**标签： [可统一但与现有结果等价]。** 这里的 \(H^M\) 不能把 \(C\) 的前向评估自动变成单条原始剖面，因为 \(C\) 在当前点而近端项在另一个点取值。新的超松弛结论必须额外证明 lifted profile 的统一曲率和斜率，而不是只引用三算子名称。

### 8.5 显式梯度/前向步

单独一个图点可以把前向更新写成 (y-\gamma v)，即取 (\tau=-\gamma)。但这不是近端关系 (x=y+\lambda v)，输入点没有满足 (y=J_{\lambda F}\(x\)) 的隐式方程。因此 \(H\) 的凹性不提供前向法的下降。

最短反例取
\[
F(z)=Az,
\qquad A=\begin{bmatrix}0&-1\\1&0\end{bmatrix},
\qquad S=\{0\}.
\]
令 (v=Ay)，则
\[
q(\tau)=\frac{\|y+\tau Ay\|^2}{\|Ay\|^2}=1+\tau^2,
\qquad H(\tau)=1.
\]
然而显式步 (y^+=y-\gamma Ay) 满足
\[
\|y^+\|^2=(1+\gamma^2)\|y\|^2>\|y\|^2.
\]
该算子单调、全局度量次正则，但前向步对所有 (gamma>0) 扩距。

**标签： [存在本质障碍（附反例）]。** 单条 \(H\) 曲线没有包含前向步所需的算子 Lipschitz/cocoercivity 或函数值下降结构。

### 8.6 FBS / Proximal Gradient

FBS 对 (0\in Ax+Bx) 的一步为
\[
 y=J_{\gamma A}(x-\gamma Bx),
 \qquad x^+=y-\gamma Bx.
\]
若把 (v=Bx)，则方向在 \(x\) 处评估，而近端点 (y) 是另一个算子 \(A\) 的隐式输出。一般不存在单个 ((y,v)\in\operatorname{gph}(A+B)) 使得 (x^+=y+\tau v) 同时保留两项信息。

**标签： [存在本质障碍]。** 对特殊的线性、可交换或可提升结构可以把 FBS 嵌入产品空间 PPA，但那是额外结构，不能由原始 (H_{y,v}) 自动得到非单调线性收敛。

### 8.7 Extragradient 与 Tseng FBF

EG 先算
\[
 y=x-\gamma F\(x\),
 \qquad x^+=x-\gamma F(y).
\]
第一步的剖面方向是 (F\(x\))，第二步方向是 (F(y))。即便两个点都落在同一个零集距离问题中，也需要两个方向和一个交叉差分 (F(y)-F\(x\))。Tseng FBF 还包含修正项
\[
 x^+=y-\gamma(F(y)-F\(x\)).
\]

**标签： [存在本质障碍]。** 一条 (H_{y,v}) 曲线可记录一条射线，不能记录 (F\(x\)) 与 (F(y)) 的二点关系。主流文献使用 Lipschitz、单调/弱 Minty、或两个评估的交叉项。可统一的对象应是二维剖面或二步 lifted profile，而不是当前的一维 \(H\)。

代表性结果包括 Korpelevich (1976) 的 EG，Tseng (2000) 的 FBF，Gorbunov--Loizou--Gidel (AISTATS 2022) 在单调 Lipschitz VI 下的 last-iterate (O(1/K))，Pethick--Latafat--Patrinos--Fercoq--Cevher 的 ICLR 工作在弱 Minty 情形的全局 EG 型算法，以及 Gorbunov--Taylor--Horváth--Gidel (ICML 2023) 对负余单调的 PPA/EG/OG 方法的复杂度分析。

### 8.8 OGDA 与历史型方法

OGDA 具有
\[
 x_{k+1}=x_k-2\gamma F(x_k)+\gamma F(x_{k-1}),
\]
其状态是 ((x_k,x_{k-1}))，不是一个当前点和一个当前方向。将其放到乘积空间可以写成一个单步映射，但剖面对象必须升级为乘积空间上的 \(H\)，并且零集与度量也随之改变。

**标签： [存在本质障碍]。** Mokhtari--Ozdaglar--Pattathil (AISTATS 2020) 证明 EG/OGDA 可看成 PPA 的近似，这不等于它们由一条精确 \(H\) 曲线统一。Böhm (TMLR 2023) 在 weak-Minty 非凸--非凹问题中给出 OGDA 结果，使用的是历史型 Lyapunov 结构，不能删成单点剖面。

---

## 9. “一条曲线能吃掉多少算法”的诚实边界

当前最强且可直接写成定理的统一范围是：

- **单个近端/预条件近端步**：\(H\) 或 \(H^M\) 完整保留零阶截距、一阶斜率和二阶换锚余量，可给出松弛与反射的精确单步界。
- **由退化 PPA 表示的算法**：CP、DRS、ADMM、部分 Condat--Vũ/Davis--Yin 可以在提升或商空间写成 \(H^M\)，但算法级全局结论还需要核空间恢复、图覆盖和跨腿兼容。
- **显式或多点评估方法**：梯度、FBS、EG、FBF、OGDA 不能由当前一维 \(H\) 无条件统一。需要二维剖面、产品空间剖面或把交叉项显式加入新对象。

因此本研究最稳妥的新定理方向不是“所有算法都已经被一条曲线统一”，而是：

> **距离剖面曲率是预解式松弛的一个独立几何资源。它与算子侧余单调性通过同一个左导数相接，但不能取代算子覆盖、核空间恢复和多点评估交叉控制。**

这句话同时给出真正的新增益和不可绕过的障碍。

---

## 10. 已核验文献清单

1. B. Martinet, “Brève communication. Régularisation d’inéquations variationnelles par approximations successives,” *RAIRO*, 1970.
2. R. T. Rockafellar, “Monotone operators and the proximal point algorithm,” *SIAM Journal on Control and Optimization*, 14(5), 877–898, 1976. DOI: 10.1137/0314056.
3. J. Eckstein and D. P. Bertsekas, “On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators,” *Mathematical Programming*, 55, 293–318, 1992. DOI: 10.1007/BF01581204.
4. T. Pennanen, “Local convergence of the proximal point algorithm and multiplier methods without monotonicity,” *Mathematics of Operations Research*, 27, 170–191, 2002.
5. A. N. Iusem, T. Pennanen, and B. F. Svaiter, “Inexact variants of the proximal point algorithm without monotonicity,” *SIAM Journal on Optimization*, 13(4), 1080–1097, 2003. DOI: 10.1137/S1052623401399587.
6. P. L. Combettes and T. Pennanen, “Proximal methods for cohypomonotone operators,” *SIAM Journal on Control and Optimization*, 43(2), 731–742, 2004. DOI: 10.1137/S0363012903427336.
7. J. E. Spingarn, “Submonotone mappings and the proximal point algorithm,” *Numerical Functional Analysis and Optimization*, 4, 123–150, 1982. DOI: 10.1080/01630568208816109.
8. K. Bredies, E. Chenchene, D. A. Lorenz, and E. Naldi, “Degenerate preconditioned proximal point algorithms,” *SIAM Journal on Optimization*, 32(3), 2376–2401, 2022. DOI: 10.1137/21M1448112.
9. D. R. Luke and M. K. Tam, “Generalized monotonicity and the proximal point algorithm,” *Mathematics of Operations Research*, published online 2025. DOI: 10.1287/moor.2025.0863.
10. B. Evens, P. Pas, P. Latafat, and P. Patrinos, “Convergence of the preconditioned proximal point method and Douglas–Rachford splitting in the absence of monotonicity,” *Mathematical Programming*, 214, 247–301, 2025. DOI: 10.1007/s10107-024-02182-0. arXiv:2305.03605.
11. B. Evens, P. Latafat, and P. Patrinos, “Convergence of the Chambolle–Pock algorithm in the absence of monotonicity,” *Journal of Optimization Theory and Applications*, 206(1), 1–45, 2025. DOI: 10.1007/s10957-025-02680-x.
12. H. H. Bauschke, M. N. Moursi, and X. Wang, “Generalized monotone operators and their averaged resolvents,” preprint, 2020.
13. A. Chambolle and T. Pock, “A first-order primal-dual algorithm for convex problems with applications to imaging,” *Journal of Mathematical Imaging and Vision*, 40, 120–145, 2011. DOI: 10.1007/s10851-010-0251-1.
14. L. Condat, “A primal-dual splitting method for convex optimization involving Lipschitzian, proximable and linear composite terms,” *Journal of Optimization Theory and Applications*, 158, 460–479, 2013.
15. D. Davis and W. Yin, “A three-operator splitting scheme and its optimization applications,” *Set-Valued and Variational Analysis*, 25, 829–858, 2017.
16. P. L. Lions and B. Mercier, “Splitting algorithms for the sum of two nonlinear operators,” *SIAM Journal on Numerical Analysis*, 16, 964–979, 1979.
17. H. H. Bauschke and P. L. Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*, 2nd ed., Springer, 2017.
18. T. Pethick, P. Latafat, P. Patrinos, O. Fercoq, and V. Cevher, “Escaping limit cycles: Global convergence for constrained nonconvex-nonconcave minimax problems,” ICLR, 2022.
19. E. Gorbunov, N. Loizou, and G. Gidel, “Extragradient method: (O(1/K)) last-iterate convergence for monotone variational inequalities and connections with cocoercivity,” AISTATS, PMLR 151, 366–402, 2022.
20. E. Gorbunov, A. Taylor, S. Horváth, and G. Gidel, “Convergence of proximal point and extragradient-based methods beyond monotonicity: The case of negative comonotonicity,” ICML, 2023.
21. A. Böhm, “Solving nonconvex-nonconcave min-max problems exhibiting weak Minty solutions,” *Transactions on Machine Learning Research*, 2023.
22. A. Mokhtari, A. Ozdaglar, and S. Pattathil, “A unified analysis of extra-gradient and optimistic gradient methods for saddle point problems: Proximal point approach,” AISTATS, PMLR 108, 1497–1507, 2020.
23. S. Choudhury, E. Gorbunov, and N. Loizou, “Single-call stochastic extragradient methods for structured non-monotone variational inequalities: Improved analysis under weaker conditions,” NeurIPS 2023, DOI: 10.52202/075280-2833.
24. F. Xue, “On Douglas–Rachford splitting that generally fails to be a proximal mapping: A degenerate proximal point analysis,” *Optimization*, 73(6), 1981–1992, 2024. DOI: 10.1080/02331934.2023.2187256.
25. F. Xue, “Equivalent resolvents of Douglas–Rachford splitting and other operator splitting algorithms: A unified degenerate proximal point analysis,” *Optimization*, 73(8), 2657–2690, 2024. DOI: 10.1080/02331934.2023.2231005.

---

## 11. 公开来源链接

- [Combettes--Pennanen 2004 PDF](https://nms.kcl.ac.uk/teemu.pennanen/cohSICON.pdf)
- [Eckstein--Bertsekas 1992 PDF](https://web.mit.edu/dimitrib/www/Eckstein_Bertsekas_D-R.pdf)
- [Bredies--Chenchene--Lorenz--Naldi 2022](https://arxiv.org/abs/2109.11481)
- [Evens--Pas--Latafat--Patrinos 2025](https://arxiv.org/abs/2305.03605)
- [Luke--Tam 2025](https://doi.org/10.1287/moor.2025.0863)
- [Evens--Latafat--Patrinos 2025 CP](https://doi.org/10.1007/s10957-025-02680-x)
- [Mokhtari--Ozdaglar--Pattathil 2020](https://proceedings.mlr.press/v108/mokhtari20a.html)
- [Gorbunov--Loizou--Gidel 2022](https://proceedings.mlr.press/v151/gorbunov22a.html)
- [Pethick et al. ICLR 2022](https://researchportal.ip-paris.fr/en/publications/escaping-limit-cycles-global-convergence-for-constrained-nonconve/)
- [Böhm 2023](https://mlanthology.org/tmlr/2023/bohm2023tmlr-solving/)
- [Bredies et al. 2022 SIAM page](https://epubs.siam.org/doi/10.1137/21M1448112)

