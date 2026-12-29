<a id="bregman-games-splitting"></a>

# 对偶射线上的均衡选择、乐观学习与分裂法的适用范围

本报告使用原剖面
\(B(t)=\inf_{p\in S}D_h(p,x(t))-D_h(y,x(t))\)，
\(\nabla h(x(t))=\nabla h(y)+t\xi\)（仿射域中按商空间理解）。原欧氏归一化仍为
\(H=d_{S,M}(y+tv)^2/\|v\|_M^2-t^2\)。
二次核与 \(\xi=Mv\) 时 \(2B=\|v\|_M^2 H\)。以下各命题是本轮推导，文献结果另列。数值只核对公式和反例。

**主要结论。** 在调和博弈论文实际用来选取均衡的几何中，任意可达对偶弦的剖面都是仿射函数。保留该文的算法、假设、初始化、极限选择和末次迭代界的形式，可以扩大两种算法的充分步长范围，证明依赖已有的乐观镜像下降能量。另一类四人有限博弈给出正曲率。其真实两次查询算法可从初值和收益表预先算出线性率，固定本步最近点的估计却允许实际增距。对非凸 DRS 和 ADMM，原文的包络下降不蕴含到 DRS 固定点集的距离逐步下降。

## 1　[HG] 的比较口径

[HG] 为 Lazarsfeld 等 [arXiv:2610.18560v1](https://arxiv.org/pdf/2610.18560v1)，下文引用该版本的页码和编号。[网页正文](https://arxiv.org/html/2610.18560v1)的主定理框有时在纯文本提取中缺失。

- 第 2–3 节和式 (3)–(10)。有限玩家的策略空间 \(W=\prod_i\Delta_{d_i}\)，原始范数和对偶范数分别为各块范数和各块对偶范数的平方和开根。\(G\) 为损失算子，\(\mathrm{NE}=\{p\in W:\langle G(p),w-p\rangle\ge0\ \forall w\in W\}\)。块正权 \(M=\operatorname{diag}(m_i I)\)，\(\kappa_M=m_{\max}/m_{\min}\)。
  \[
  S=\mathrm{WMEQ}_M(G)=\{p\in W:\langle MG(w),w-p\rangle=0\ \forall w\in W\},
  \quad S\cap\operatorname{ri}W\ne\varnothing .
  \]
  依连续性，把 \(w\) 沿 \(p\) 至任一单块改变的线段趋向 \(p\)，得到 \(S\subseteq\mathrm{NE}\)。一般没有反向包含。
- 固定 \(\eta_i>0,\ \eta=\max_i\eta_i,\ Q=\sum_i(\eta/\eta_i)Q_i,\ Q_M=\sum_i m_i(\eta/\eta_i)Q_i,\ H_Q=Q^*\)。下文统一缩放步长时固定各比值。初始 \(w_0=\nabla H_Q(z_0)\in\operatorname{ri} W\) 与 Assumption 5 相容，\(w_{-1}=w_0\)，\(w_t=\nabla H_Q(z_t)\)。OFTRL 用
  \(z_{t+1}=z_t-\eta(2G(w_t)-G(w_{t-1}))\)，每步一个新查询。EGFTRL 用
  \(\tilde w_t=\nabla H_Q(z_t-\eta G(w_t)),\ z_{t+1}=z_t-\eta G(\tilde w_t)\)，每步两个查询。
- Assumptions 1–4 要求原算子全域 \(L\)-Lipschitz、范数由 \(B_0\) 界定，\(L,B_0\ge1\)。\(Q\) 在相对内部严格凸、二阶连续可微、相对梯度在趋向相对边界时范数趋于无穷，且 \(D_Q(w',w)\ge\|w'-w\|^2/2\) 对所有内部基点及可行 \(w'\) 成立。\(H_Q\) 二阶连续可微，
  \(\exp(-\omega\|z-z'\|_*)\nabla^2 H_Q(z')\preceq\nabla^2 H_Q(z)\preceq\exp(\omega\|z-z'\|_*)\nabla^2 H_Q(z')\)，\(\omega\ge1\)。
- 第 8 页 Assumption 5。令 \(N=\prod_i\operatorname{span}\{\mathbf1_i\},\ T=N^\perp,\ U_0=P_T\operatorname{span}G(W)\)。\(P_T\) 是欧氏正交投影，不假定它在任意块范数下非扩张。可达集 \(\nabla H_Q(z_0+U_0)\) 不含于 \(\mathrm{NE}\)，
  \(\pi_0(u)=P_TG(\nabla H_Q(z_0+u)):U_0\to U_0\) 的每个零点均有可逆导数。这里按通常意义把 Jacobian 理解为微分，在有限正规形博弈中算子多重仿射。若将其弱化为仅有各偏导数，后面的误差界须另证。
- 第 8 页 Theorem 4.1 给出的充分条件是
  \(0<\eta\le(880 L B_0\omega\kappa_M)^{-1}\)。对两算法均有唯一的极限
  \(w_*=\arg\min_{p\in S} D_{Q_M}(p,w_0)\)，并存在依赖问题及初值的 \(\gamma>0\)，使对全部 \(t\ge0\)
  \[
  D_Q(w_*,w_{t+1})\le 2\kappa_M D_Q(w_*,w_0)e^{-\gamma\eta^2t}. \tag{G1}
  \]
  这是未加权 \(Q\) 的末次迭代上界，极限由加权 \(Q_M\) 选择。式 (11) 还给 \(\mathrm{Gap}(w)\le L\,\operatorname{diam}(W)\sqrt{2D_Q(w_*,w)}\)。直接证明只需 \(G(w_*)\) 是块常向量以及 \(G\) 的 Lipschitz 性。
- 第 9 页 Theorem 4.5 单列普通 FTRL。线性 \(G\)、内部加权等式解存在、\(w_0\notin\mathrm{NE}\)、\(0<\eta\le(10 B_0\omega\kappa_M)^{-1}\) 下，对任意内部 NE \(p\) 和 \(\alpha>D_{Q_M}(p,w_0)\)，存在正数 \(\beta(w_0,p,\alpha)\)，使 \(D_Q(p,w_t)\ge\kappa_M^{-1}D_Q(p,w_0)(1+\beta\eta^2)^t\) 直至 \(T_\alpha=\sup\{t:D_{Q_M}(p,w_t)\le\alpha\}\)。这里按第 3 节的正则化及初值约定理解。此式不声称固定几何因子能在离开任意给定子水平集后一直使用。

### 1.1　命题 G0　沿所有可达弦曲率为零

取 \(p,q\in S\)。两条定义式相减得
\[
\langle MG(w),p-q\rangle=0\qquad\forall w\in W.
\]
所以对任意 \(\xi\in M\operatorname{span}G(W)+N\)，仿射族
\(D_{Q_M}(p,y)-t\langle\xi,p-y\rangle\) 的斜率与 \(p\) 无关。其下包络 \(B(t)\) 仿射，所有活动锚恒定。对偶图中 \(\nabla Q_M(w_t)=Mz_t\bmod N\)，故这覆盖普通、隐式、乐观、外梯度 FTRL 的每个存在的对偶步，也覆盖其任意可达对偶点之间的整条直线。单纯形上对每一块加常数无效。熵的第二参数始终在相对内部，第一参数可以在边界，按 \(0\log 0=0\) 扩张。换成全部 \(\mathrm{NE}\)、换权或把原变量的连线当作对偶直线都需要新的证明。

即使各点确有多个均衡，这一结论仍成立。例如两人匹配硬币再加一个零损失玩家，前两人唯一均衡为均匀分布，第三人任意，\(M=I\) 时整个集合等于 \(S\)。各合法方向的第三块均为零。在 [HG] 的原坐标中，若 \(w^+\) 为普通 FTRL 一步，三点恒等式直接给出
\[
D_{Q_M}(p,w^+)-D_{Q_M}(p,w)=D_{Q_M}(w,w^+)>0
\quad(w\notin\mathrm{NE},\ p\in S\cap\operatorname{dom}Q_M).
\]
严格性来自内部 \(G(w)\notin N\)。这对第一步 OFTRL 同样成立。它也说明 (G1) 不能改写成从第零步起逐步严格收缩。隐式 FTRL 在有解时右侧改为 \(-D_{Q_M}(w^+,w)\)。这些恒等式与 [HG] 式 (16) 一致。原变量直线上的反向剖面 \(R\) 既改变散度次序，又不跟随熵的真实对偶步，G0 并未断言该剖面也仿射。

## 2　定理 G1　同算法、同选点、更宽的充分步长范围

在第 1 节 [HG] Theorem 4.1 的同一组假设下，令
\(L'=L\sqrt{\kappa_M}\)，\(d=\eta L'\)。则以下任一范围均保证原选点结论及式 (G1)。

| 算法 | 充分条件 | 可用的前因子 |
|---|---|---|
| EGFTRL | \(0<d<1\) | \(\kappa_M\) |
| OFTRL | \(0<d<1/2\) | \((1+d+2d^2)\kappa_M\le2\kappa_M\) |

在每一固定的闭上界 \(d\le\bar d\) 内，只要 \(\bar d\) 严格小于相应端点，下面构造的 \(\gamma>0\) 可以统一取值。故取 \(\bar d=3/4\) 和 \(1/3\) 就已严格包含原定理的整个步长范围，仍有与步长无关的指数常数。这里比较充分条件和上界形式，不比较两个存在性指数的大小。证明不需要用到 Assumption 4 的指数 Hessian 比较式。

### 2.1　几何、唯一可达均衡与紧集上的误差界

设 \(C=M^{1/2},\ X=CW,\ x=Cw,\ y=Cz\)，记
\[
R_0(x)=Q_M(C^{-1}x),\quad F=R_0^*,\quad V(x)=CG(C^{-1}x),\quad
U=P_T\operatorname{span}V(X)=CU_0 .
\]
这里 \(R_0\) 是加权正则项，与反向剖面符号分开。由各块分离和 \(C\) 与 \(P_T\) 交换，有
\(\nabla F(Cz)=C\nabla H_Q(z)\)，\(\operatorname{Lip}(V)\le L'\)，
\[
m_{\min}D_Q(w',w)\le D_{R_0}(Cw',Cw)=D_{Q_M}(w',w)\le m_{\max}D_Q(w',w).
\]
逐块代入 1-强凸性得 \(R_0\) 对原乘积范数仍 1-强凸。以下 \(D=D_{R_0}\)，
\(x(y)=\nabla F(y)\)，\([a]\) 表示模 \(N\) 的类，
\(\|[a]\|_*=\inf_{n\in N}\|a+n\|_*\)。故
\(|\langle a,v\rangle|\le\|[a]\|_*\|v\|\) 对 \(v\in T\) 成立。内部点的原变分不等式算子 \(V+N_X\) 的最小对偶范数正是 \(e(x)=\|[V(x)]\|_*\)。这是整个法锥纤维的下确界。

相对梯度在切空间内处处导数正定，故由逆函数定理其像开。若梯度序列收敛，则对应原变量有聚点，陡峭性排除边界，连续性说明像闭。于是像为整个 \(T\)。每个对偶向量有一个唯一内部原像，且强凸不等式保证它优于所有其他可行点，包括定义域内的边界点。因此共轭梯度良定，强单调性和对偶配对给
\[
\|x(y)-x(y')\|\le\|[y-y']\|_*,
\qquad
D(x(y'),x(y))=D_F(y,y')\le \tfrac12\|[y-y']\|_*^2.
\tag{G2}
\]
第二个估计可由第一式沿线段积分得到。以上亦证明所有有限步均留在相对内部。

任取 \(p^\circ\in CS\cap\operatorname{ri}X\)。对有界的初始 \(y_0=Cz_0\)，在 \(u\in U\) 上最小化
\(F(y_0+u)-\langle p^\circ,y_0+u\rangle\)。该式强制趋于无穷。事实上在共轭上确界中取 \(p^\circ+\epsilon u/\|u\|_2\)，其中固定小球完全位于相对内部，\(R_0\) 在球上有界，得到下界 \(\epsilon\|u\|_2-O(1)\)。严格凸性来自相对梯度的严格单调性及 \(U\cap N=\{0\}\)。唯一极小点 \(u_*\) 给出
\(x_*=x(y_0+u_*)\) 和 \(x_*-p^\circ\perp U\)，故 \(x_*\in CS\)。任意 \(p\in CS\) 都有 \(p-x_*\perp U\)。对任意可达 \(x=x(y_0+u)\)，三点恒等式给
\[
D(p,x)=D(p,x_*)+D(x_*,x).
\tag{G3}
\]
特别地 \(C^{-1}x_*\) 是 (G1) 中的唯一选点。在 \(x_*\) 处，沿各可行切方向对等式 \(\langle V(x),x-x_*\rangle=0\) 取极限，得 \(V(x_*)\in N\)。

下证没有其他可达 NE。令 \(\pi(u)=P_T V(x(y_0+u))=C\pi_0(C^{-1}u)\)。若 \(\pi(u)=0\)，对
\(\langle\pi(u),x(y_0+u)-x_*\rangle=0\)
在该点沿 \(U\) 的任意方向微分。Assumption 5 使 \(D\pi(u)\) 满射到 \(U\)，故 \(x(y_0+u)-x_*\perp U\)。严格单调性即给 \(u=u_*\)。

写 \(E(x)=D(x_*,x)\)，\(E_0=E(x_0)\)。对任意有限 \(a\ge0\)，
\(\mathcal K_a=\{x(y_0+u):u\in U,\ E(x(y_0+u))\le a\}\)
是相对内部的紧集。证明与前述强制性相同，在共轭式中改用中心 \(x_*\)。在此紧集上有一个有限 \(C_a>0\) 满足
\[
E(x)\le C_a e(x)^2.\tag{G4}
\]
在 \(u_*\) 附近，可逆微分给出 \(e(x(y_0+u))\ge c\|[u-u_*]\|_*\)，这里用到 \(U\) 上商范数确为范数，且 \(e=\|[\pi]\|_*\)。再用 (G2)。其余部分由紧性与无其他零点得到。于是 \(C_a=\max\{1,\sup E/e^2\}\) 可在静态紧集的非零点上取，空集时用 1。这一常数依赖问题和初值，未声称对一般收益表有简单闭式。

### 2.2　同一三点式下的两个证明

记 \(P(b,g)=x(y_b-\eta g)\)，其中 \(x(y_b)=b\)。设 \(a=P(b,g)\)，\(b'=P(b,V(a))\)。由相对梯度差及加权等式的无权形式 \(\langle V(a),a-x_*\rangle=0\)，有
\[
E(b')-E(b)=-D(a,b)-D(b',a)+\eta\langle g-V(a),b'-a\rangle
\le-\tfrac12\|a-b\|^2+\tfrac{\eta^2}{2}\|g-V(a)\|_*^2.
\tag{G5}
\]
具体地先把差写成 \(-D(b',b)+\eta\langle V(a),x_*-b'\rangle\)，再把 \(D(b',b)\) 于 \(a\) 处分解。最后用强凸性与 Young 不等式。

**EGFTRL。** 取 \(b=x_t,\ g=V(x_t)\)，则 \(b'=x_{t+1}\)。由 (G5) 得
\(E(x_{t+1})-E(x_t)\le-(1-d^2)\|a-b\|^2/2\)。
以有限前缀归纳，全部 \(b\) 在 \(\mathcal K_{E_0}\)。预测点 \(a\) 的有效对偶坐标也有静态紧界，由该紧集对应的有界 \(u\) 加上 \(-\eta P_T V(b)\) 即得。两点集的闭凸包紧含于相对内部。取其上 \(\nabla R_0\) 从原范数到对偶商范数的 Lipschitz 上界 \(K\ge1\)，由二阶连续可微性可取有限值。于是
\(\eta e(b)\le K\|a-b\|\)。由 (G4) 可取
\(\gamma_E=(1-\bar d^2)/(2 C_{E_0} K^2)\)，得到
\(E(x_{t+1})\le E_0 e^{-\gamma_E\eta^2(t+1)}\)。这里的 \(K\) 可用 \(0\le\eta\le\bar d/L'\) 的预测点并集统一确定。

**OFTRL。** 对 \(t\ge1\) 定义
\[
\widehat y_t=y_t+\eta V(x_{t-1}),\quad h_t=x(\widehat y_t),\quad
\phi_1=0,\quad \phi_{t+1}=\tfrac{\eta^2}{2}\|V(x_t)-V(x_{t-1})\|_*^2,
\quad P_t=E(h_t)+\phi_t .
\]
按原始第一步有 \(h_1=x_0\)。真实递推给
\(x_t=P(h_t,V(x_{t-1}))\)，
\(\widehat y_{t+1}=\widehat y_t-\eta V(x_t)\)，
\(h_{t+1}=P(h_t,V(x_t))\)。
这些辅助变量不增加查询。记 \(A_t=\|x_t-h_t\|\)，\(B_t=\|h_t-x_{t-1}\|\)。由 (G2) 和两种预测方向之差，\(B_t^2\le2\phi_t\)，含 \(t=1\)。在 (G5) 中取 \(b=h_t,\ g=V(x_{t-1}),\ a=x_t,\ b'=h_{t+1}\) 得
\[
\begin{split}
P_{t+1}-P_t&\le-A_t^2/2-\phi_t+2\phi_{t+1}\\
&\le-A_t^2/2-\phi_t+d^2(A_t+B_t)^2\\
&\le-(1-4d^2)(A_t^2/2+\phi_t).
\end{split}\tag{G6}
\]
故所有 \(h_t\) 在 \(\mathcal K_{E_0}\)。还需要从辅助变量回到实际输出。用 (G2)、\(V(x_*)\in N\) 和 \(h_t\) 处的 Minty 等式，
\[
\begin{split}
E(x_t)&= E(h_t)+D(h_t,x_t)+\eta\langle V(x_{t-1}),x_*-h_t\rangle\\
&\le E(h_t)+\tfrac{d^2}{2}\big(B_t+\sqrt{2E(h_t)}\big)^2
+d B_t\sqrt{2E(h_t)}
\le (1+d+2d^2)P_t .
\end{split}\tag{G7}
\]
因此所有 \(x_t\) 在 \(\mathcal K_{2E_0}\)，无须假设事后有界。取后者凸包上的梯度 Lipschitz 上界 \(K\ge1\)，用预测方程得到
\[
\eta e(h_t)\le d B_t+K A_t,\quad
\eta^2 P_t\le 2C_{E_0}K^2 A_t^2+
\big(4C_{E_0}\bar d^2+\bar d^2/(L')^2\big)\phi_t.
\]
于是记 \(C'= \max\{4C_{E_0}K^2,4C_{E_0}\bar d^2+\bar d^2/(L')^2\}\)，
\(\gamma_O=(1-4\bar d^2)/C'\)。将此式代回 (G6)，有
\(P_{t+1}\le E_0 e^{-\gamma_O\eta^2 t}\)。再用 (G7) 和两种散度的比较即得 (G1)。若 \(E_0=0\)，两个算法的原变量均恒定，以上不等式直接成立。

**来源与贡献边界。** [Azizian、Iutzeler、Malick、Mertikopoulos，COLT 2021，第 5 页 OMD 与第 22 页 Lemma B.1](https://polaris.imag.fr/panayotis.mertikopoulos/files/BregmanRates-COLT.pdf) 已有基点、预测点与方向差平方的势函数。取 \(X_t=h_t,\ X_{t+1/2}=x_t,\ X_{1/2}=x_0\)，其确定性版本直接接近 (G6)。[Legacci 等，NeurIPS 2024，式 (13)–(15)、Theorem 4](https://proceedings.nips.cc/paper_files/paper/2024/file/df5a8051be8bf4eaaabceb67c6d48332-Paper-Conference.pdf) 已给调和博弈两类预测及其混合的 NE 集收敛，文中取零对偶初值，步长界为 \(m_iK_i/(2(N+2)\max_j m_jG_j)\)，不能直接按单个全局 \(L\) 排序。[HG] 第 5 节及附录 H、I 已用可达集上的唯一性、紧性及算子控制。上面的严格比较仅针对 [HG] Theorem 4.1 写明的充分步长，依靠这些机制和末次迭代转换 (G7)。G0 排除了同一集合、同一几何下的正曲率解释。

### 2.3　EGFTRL 的端点反例

以两个二元玩家为例，令各块的有符号均值 \(r_i=p_{i,+}-p_{i,-}\)，记 \(J(r_1,r_2)=(r_2,-r_1)\)，双行动损失为 \(((Jr)_i,-(Jr)_i)\)。各块采用 \(\ell_1\) 与其对偶 \(\ell_\infty\)，故 \(L=1,\ B_0=\sqrt2\) 可用，\(M=I\)。Shannon 负熵在均值坐标的二阶导数为 \(1/(1-r_i^2)\)，故满足 1-强凸性。对偶 Hessian 的二次型是 softmax 分布的方差，写成 \(\inf_c\sum_j p_j(a_j-c)^2\) 即由概率比界得到 \(\omega=2\)。可达集为全相对内部，唯一均衡 \(r=0\)，有效导数在该点等于可逆的 \(J\)。等式条件由反对称性给出。

在真实半对数几率 \(\theta_i=(z_{i,+}-z_{i,-})/2=\operatorname{atanh}(r_i)\) 下，EGFTRL 映射为
\[
T(\theta)=\theta-\eta J\tanh(\theta-\eta J\tanh\theta),
\quad DT(0)=(1-\eta^2)I-\eta J.
\]
其各奇异值平方均为 \(1-\eta^2+\eta^4\)。当 \(\eta\ge1\)，可选任意小的初始点而不在有限步命中零。理由是每个 \(T^k\) 实解析且其在零点的导数可逆，故各零集闭且无内点，其可数并不能覆盖任何开球。若轨道趋零，则
\(E(\theta)=\sum_i\log\cosh\theta_i\sim\|\theta\|^2/2\)，故 \(E_{t+1}/E_t\to1-\eta^2+\eta^4\)。大于 1 时这与收敛冲突，等于 1 时对数增量的 Cesàro 均值趋零，排除任何正指数率。若不趋零，(G1) 自然也失败。因此对 \(\kappa_M=1\) 的统一 \(L\)-步长门，EGFTRL 的开端点 1 不可放宽。OFTRL 的 \(1/2\) 在这里仅作充分界。

## 3　定理 G2　一个有反馈的四人熵博弈

这里故意改变 [HG] 的博弈类，保留同一个 EGFTRL 更新。例子检验的是用整段曲率下界能否事前推出收敛，以及去掉该项的本步固定投影估计会损失什么。

### 3.1　收益表、解集和真实残差

四位玩家各选 \(\pm1\)，用 \(r=(u,v),\ f=(a,b)\in[-1,1]^2\) 记两个玩家组的行动均值。给定 \(c>0,\ 0<\delta<1/2\)，定义
\[
k(f)=1+\delta(a+b),\qquad
g(r,f)=\big(k(f)Jr,\ cJr\big),\qquad J(u,v)=(v,-u).
\]
在纯策略顶点，玩家 \(i\) 选 \(s_i\) 时损失为 \(s_i g_i(r,f)\)，其余人取对应顶点值。每一 \(g_i\) 都与自身行动无关，且对其余变量分别仿射。因此以上 \(g_i\) 就是独立混合时的真实期望损失系数，原始两动作损失向量为 \((g_i,-g_i)\)。后两人会通过 \(k(f)\) 改变前两人的更新，不能预先把 \(k\) 固定为常数。

对每个 \(f\)，前两人面对正倍数的匹配硬币。若 \(v>0\)，最优反应要求 \(u=-1\)，进而要求 \(v=-1\)，矛盾。\(v<0\) 同理，\(v=0\) 则须 \(u=0\)。故全部 NE 为
\(S=\{(0,0)\}\times[-1,1]^2\)，且此时后两人都无差异。内部点的单纯形变分不等式残差在第 2.3 节的乘积对偶范数下等于
\[
r_{G+N_W}(w)=\sqrt{k(f)^2+c^2}\,\|r\|_2 ,
\]
因为每块给 \((g_i,-g_i)\) 加常数后的最小无穷范数恰为 \(|g_i|\)。此式不声称在边界成立。

不存在任何块正权下的全局加权 Minty 等式解。若有，必在 \(S\)，写为 \(p=(0,f_*)\)。固定 \(f\ne f_*\) 并令 \(r\to0\)，加权内积的首项为
\(c\langle Jr,\operatorname{diag}(m_3,m_4)(f-f_*)\rangle\)，其余为 \(O(\|r\|^2)\)。选方向令首项严格为负，即使允许减去任意固定倍的残差平方也无法得到全域下界。因而该例也排除了以单一 NE 为锚的这种全局弱 Minty 条件。

### 3.2　静态条件和结论

每位玩家用 Shannon 负熵和相同步长。设 \(\theta=\operatorname{atanh}r,\ \psi=\operatorname{atanh} f\)，逐坐标作用。由真实熵更新与两动作损失向量可直接得到
\[
\begin{aligned}
r'&=\tanh(\theta-\eta k(f)Jr),&
f'&=\tanh(\psi-\eta cJr),\\
\theta^+&=\theta-\eta k(f')Jr',&
\psi^+&=\psi-\eta cJr'.
\end{aligned} \tag{G8}
\]
算法不访问 \(S\) 或距离，亦没有构造新算子。令 \(D_h\) 为四块熵散度，\(D_f\) 为后两块熵散度，分别在各行动分布上取值。对 \(w=(r,f)\) 有
\[
p_w=(0,f),\quad E(w)=\inf_{p\in S} D_h(p,w)
=\sum_{i=1}^2\log\cosh\theta_i
=-\tfrac12\sum_i\log(1-r_i^2).
\]
取任何内部初值和预先给定的 \(E_0>0\) 使 \(E(w_0)\le E_0\)。选取上界 \(\eta_0\ge\eta>0\)，设
\[
\begin{gathered}
l=1-2\delta,\quad b_0=1+2\delta,\quad
m=\operatorname{sech}^2(\operatorname{arcosh}(e^{E_0})+\eta_0 b_0),\\
H_0=b_0+\frac{2c\delta}{ml},\quad
A=(1-\eta^2 H_0^2)m^2l^2,\quad D_0=c^2(1+\eta b_0)^2.
\end{gathered}
\]
若 \(\eta H_0<1\)，则全轨道均有
\[
E(w_{t+1})\le \rho E(w_t),\qquad
\rho=1-\eta^2 A e^{-2E_0}\in(0,1). \tag{G9}
\]
全部策略趋于一个内部均衡，原始真残差和该均衡的原变量误差均为 \(O(\rho^{t/2})\)。不同于调和条件下的固定选点，这里未把极限预设成初始的最近点。

还有一个只使用统一曲率下界的证书。给定 \(M_0>0\)，令
\[
A_{\rm low}= A-\tanh^2(M_0)D_0,\qquad
\rho_{\rm low}=1-\eta^2 A_{\rm low}e^{-2E_0}.
\]
若 \(\eta H_0<1,\ A_{\rm low}>0\) 且
\[
\|\psi_0\|_\infty+
\frac{\eta c(1+\eta b_0)\sqrt{2E_0}}{1-\sqrt{\rho_{\rm low}}}
\le M_0,\tag{G10}
\]
则仅用整条实际更新弦上的下界
\[
-B''(s)\ \ge\ \operatorname{sech}^2 M_0\,\|\xi_f\|_2^2\ \ge\
\frac{c^2\operatorname{sech}^2 M_0}{c^2+b_0^2}\,\|\xi\|_2^2,\qquad
\xi=(-k(f')Jr',-cJr'),\quad 0\le s\le\eta \tag{G11}
\]
中的第一条不等式，即可推出 (G9) 将 \(\rho\) 换为 \(\rho_{\rm low}\) 的版本及对应收敛结论。若只保留最右端的统一标量系数，则须将 \(A_{\rm low}\) 换成第 3.3 节的 \(A_{\rm uni}\)，并同步修改 (G10) 及结论中的率。这里 \(\xi\) 的二范数取四个半对数几率坐标，数值等于原损失向量的乘积对偶范数。以下证明不从 (G9) 反推 (G10) 所需的留域性。

### 3.3　证明

在本步 \(E(w)\le E_0\) 的条件下，每个 \(|\theta_i|\le\operatorname{arcosh}(e^{E_0})\)。在预测段上 \(\tanh'\in[m,1]\)，故
\[
m\eta l\|r\|\le\|r'-r\|\le\eta b_0\|r\|,\quad
\|r'\|\le(1+\eta b_0)\|r\|,\quad \|f'-f\|\le\eta c\|r\|.
\]
本节未标下标的均值坐标范数为二范数。于是
\[
\|k(f')Jr'-k(f)Jr\|
\le b_0\|r'-r\|+\sqrt2\delta\eta c\|r\|^2
\le H_0\|r'-r\|.
\]
最后一步用 \(\|r\|\le\sqrt2\)。对前两块单独使用 (G5) 的三点计算，其中两次方向为 \(k(f)Jr,k(f')Jr'\)，只需第二个方向与 \(r'\) 正交。均值坐标中熵 1-强凸，因此对当前固定锚 \(p_w\) 得
\[
D_h(p_w,w^+)-D_h(p_w,w)
\le -\tfrac12(1-\eta^2H_0^2)\|r'-r\|^2+D_f(f,f^+)
\le -\tfrac{\eta^2}{2}A\|r\|^2+D_f(f,f^+).\tag{G12}
\]

沿最后一次更新方向的真实对偶线 \(w(s)=(\tanh(\theta+s\xi_r),\tanh(\psi+s\xi_f))\)，从定义得
\[
 B(s)= E(w)+s\langle\xi_r,r\rangle-D_f(f,f(s)),\qquad
 B(0)+sB'(0)-B(s)=D_f(f,f(s)).
\]
这里是沿起点支撑线的差，若改按终点支撑，散度次序也要交换。故在 (G12) 中换锚的精确收益恰为 \(D_f(f,f^+)\)。同时
\( \|r\|^2/2\le E(w)\le e^{2E_0}\|r\|^2/2\)，后者由 \(1-r_i^2\ge e^{-2E_0}\) 和 \(-\log(1-t)\le t/(1-t)\) 得到。代入即得 (G9) 的一步式，逐步归纳可保持子水平集。\(\rho>0\) 来自 \(A\le m^2l^2\le H_0^2\)。后两块每步半对数几率变化至多
\(\eta c(1+\eta b_0)\sqrt{2E_0}\rho^{t/2}\)，故极限有限，余项以同一几何率衰减。这证明全策略收敛和残差估计。

再独立验证只使用统一下界的版本。对上式求二阶导得
\[
-B''(s)=\sum_{i=1}^2(\xi_f)_i^2\operatorname{sech}^2(\psi_i+s(\xi_f)_i).
\]
若 \(r\ne0\) 则 \(r'\ne0\)，否则 \(\theta=\eta k(f)Jr\) 与
\(\langle\operatorname{atanh} r,r\rangle>0\) 矛盾。故每条非退化实际弦均为正曲率。假设前 \(t\) 步满足 \(\rho_{\rm low}\) 的估计。由 \(r'\) 的上界，把本步全段也包括在内，累加后两块变化长度并应用 (G10)，得 \(\|\psi+s\xi_f\|_\infty\le M_0\)。故 (G11) 对本步生效。保留更直接的同一估计
\(-B''(s)\ge\operatorname{sech}^2 M_0\|\xi_f\|^2\)
时，积分后从 (G12) 扣去的量至少为
\(\eta^2\operatorname{sech}^2(M_0)\|\xi_f\|^2/2\)。
另一方面 \(D_f(f,f^+)\le\eta^2\|\xi_f\|^2/2\)，且 \(\|\xi_f\|^2\le D_0\|r\|^2\)。于是得到 \(A_{\rm low}\)，完成有限前缀归纳。若只给 (G11) 右侧已经以 \(b_0\) 放松的标量，须在扣减时保留方向比，或作下述相应修正。

**常数读法。** 直接下界的归一化系数是
\(c^2\operatorname{sech}^2 M_0/(c^2+k(f')^2)\)，其中 \(k(f')\) 来自实际查询。若统一只保留 (G11) 的最右端常数，以上同一证明用
\[
A_{\rm uni}=A-\left(1-\operatorname{sech}^2 M_0
\frac{c^2+l^2}{c^2+b_0^2}\right) D_0
\]
替代 \(A_{\rm low}\)，并在 (G10) 和率中一并替代。这样只需 \(\|\xi\|^2\ge(c^2+l^2)\|r'\|^2\)。两种读法的量词不同。

### 3.4　显式可行区间与去掉曲率的反例

取 \(c=2,\delta=1/16,\eta=1/8,\eta_0=1/4,\ E_0=\log\cosh(10^{-4}),\ M_0=1/8,\ \|\psi_0\|_\infty\le1/24\)。直接下界给
\(A_{\rm low}=0.55334703\ldots,\ \rho_{\rm low}=0.99135395\ldots\)，仅保留归一化常数 \(0.74789703\ldots\) 给 \(A_{\rm uni}=0.06683051\ldots,\ \rho_{\rm uni}=0.99895577\ldots\)。不依赖小数舍入的验证如下。用 \(\cosh x\le(1-x^2/2)^{-1}\)（比较幂级数），得 \(m>0.92\)，故 \(H_0<1.44,\ A>0.62\)。
\(D_0<5.21,\ \tanh^2 M_0<1/64\)，故 \(A_{\rm low}>0.53\)，且
\(A_{\rm uni}>0.62-(1-(63/64)(305/337))\,5.21>0.05\)。由
\(2E_0\le10^{-8},\ 1-\sqrt{\rho_{\rm uni}}\ge(1-\rho_{\rm uni})/2\)，(G10) 中改用较弱系数后的分式仍小于 \(0.074\)，与 \(1/24\) 之和小于 \(1/8\)。

取 \(r=(\epsilon,0),\ f=0\)，其中 \(\epsilon>0\) 足够小。由 (G8) 得 \(r'=(\epsilon,\tanh(\eta\epsilon)),\ f'=(0,\tanh(c\eta\epsilon))\)。代入 \(\log\cosh x=x^2/2+O(x^4)\)，
\[
\begin{aligned}
E(w^+)-E(w)&=\tfrac12\eta^2(\eta^2-1)\epsilon^2+O(\epsilon^3)<0,\\
D_h(p_w,w^+)-D_h(p_w,w)
&=\tfrac12\eta^2\big(\eta^2-1+c^2(1+\eta^2)\big)\epsilon^2+O(\epsilon^3)>0.
\end{aligned}
\]
所以固定本步最近点的精确变化本身就会为正，去掉换锚项后无法认证该步降距。这里同一目标也可通过消去后两块的距离并直接分析前两块得到。严格分离限于冻结最近锚的这条估计，不排除直接消元或其他已有能量证明，也没有对 [HG] 假设类内的正曲率改进。

## 4　DRS 与 ADMM 的版本、步长和残差

### 4.1　欧氏非凸分裂

[TP] 为 Themelis、Patrinos，[SIAM J. Optim. 30 (2020), 149–181](https://doi.org/10.1137/18M1163993)。比较了 [arXiv:1709.05747v4](https://arxiv.org/pdf/1709.05747v4) 与 [作者于 2020-03-17 上传的全文](https://www.researchgate.net/publication/338491995_Douglas--Rachford_Splitting_and_ADMM_for_Nonconvex_Optimization_Tight_Convergence_Results)。出版社页面可核书目信息和摘要，以下版本差异特指上述两份全文，未把作者版的每行公式等同于期刊排印版。

[TP] Assumption I、Theorems 4.1、4.3、4.4、4.7–4.9。目标 \(\varphi=\varphi_1+\varphi_2\) 有极小点，\(\varphi_1\in C^{1,1}(\mathbb R^p)\) 的梯度 Lipschitz 常数为 \(L>0\)，\(\varphi_1-\sigma\|\cdot\|^2/2\) 凸，\(-L\le\sigma\le L\)，\(\varphi_2\) 真、下半连续。任意初值 \(s\) 下取全局近端极小点
\[
u=\operatorname{prox}_{\gamma\varphi_1}(s),\quad
v\in\operatorname{prox}_{\gamma\varphi_2}(2u-s),\quad
s^+=s+\lambda(v-u).
\]
\(\gamma<1/L\) 时第一子问题强凸，第二子问题由
\(\varphi_2(z)\ge\min\varphi-\varphi_1(z)\) 和光滑二次上界得到强制性。写 \(s_-=[\sigma]_-=\max\{-\sigma,0\},\ p_0=\sigma/L,\ b_\lambda=(2-\lambda)/(2\lambda\gamma)\)。可用的参数和正下降常数如下。

1. \(0<\lambda<2\)，\(0<\gamma<\min\{1/L,(2-\lambda)/(2s_-)\}\)，零分母按 \(+\infty\) 处理。按作者版 (4.3)，
\[
 c=\begin{cases}
 b_\lambda-L\max\{s_-/[2(L-s_-)],\ \gamma L/\lambda-1/2\},&
 p_0\ge\lambda/2-1,\\
 b_\lambda-s_-/\lambda,&p_0<\lambda/2-1 .
 \end{cases}\tag{S1}
\]
2. \(\sigma>0,\ 2\le\lambda<4/(1+\sqrt{1-p_0})\)，记
\(\Delta=\sqrt{(p_0\lambda)^2-8p_0(\lambda-2)}\)，
\[
\frac{p_0\lambda-\Delta}{4\sigma}<\gamma<
\frac{p_0\lambda+\Delta}{4\sigma},\qquad
c=b_\lambda+\sigma(1/2-\gamma L/\lambda). \tag{S2}
\]
此处常数按证明式 (4.10) 和 (4.11) 重算。区间在 \(0<\gamma<1/L\) 内，因二次式 \(2p_0\xi^2-p_0\lambda\xi+\lambda-2\) 的顶点 \(\lambda/4<1\)，在 \(1\) 处值为 \((1-p_0)(\lambda-2)\ge0\)，\(\xi=\gamma L\)。

[TP] 的能量是 Douglas–Rachford 包络
\[
\mathcal E_\gamma(s)=\varphi_1(u)+\varphi_2(v)+\langle\nabla\varphi_1(u),v-u\rangle
+\tfrac1{2\gamma}\|u-v\|^2 .
\]
具体估计为
\[
\mathcal E_\gamma(s)-\mathcal E_\gamma(s^+)\ge
\frac{c}{(1+\gamma L)^2}\|s-s^+\|^2,\qquad
\operatorname{dist}(0,\widehat\partial\varphi(v))
\le \frac{1-\gamma\sigma}{\gamma}\|u-v\| . \tag{S3}
\]
第二式涉及 Fréchet 次微分的整个纤维，左端并非 DRS 步长。

**常数复核。** 记 \(u'=u(s^+),\ d_u=u-u',\ d_g=\nabla\varphi_1(u)-\nabla\varphi_1(u')\)。在新包络的第二个极小化中代入旧 \(v\)，用
\(\lambda(u-v)=d_u+\gamma d_g\)，展开后得
\[
\mathcal E_\gamma(s)-\mathcal E_\gamma(s^+)\ge
 b_\lambda\|d_u\|^2-\frac{\gamma}{\lambda}\|d_g\|^2
 +D_{\varphi_1}(u,u').
\tag{S4}
\]
此处 \(D_{\varphi_1}\) 仅指一阶 Taylor 余项。若 \(0<\lambda<2\)，取
\(L_0=\max\{L,2s_-/(2-\lambda)\}>s_-\)。
对凸且 \(L_0+s_-\) 光滑的 \(a=\varphi_1+s_-\|\cdot\|^2/2\)，有
\(D_a(u,u')\ge\|\nabla a(u)-\nabla a(u')\|^2/[2(L_0+s_-)]\)。
这是从 \(u\) 对 \(a-\langle\nabla a(u'),\cdot\rangle\) 走一个倒光滑常数的梯度步，再和最小点 \(u'\) 比较所得。交换两点相加得
\(\|d_g\|^2\le(L_0-s_-)\langle d_g,d_u\rangle+L_0s_-\|d_u\|^2\)。
代回第一个单向界并整理得
\[
 D_{\varphi_1}(u,u')\ge
 \frac{\|d_g\|^2-L_0s_-\|d_u\|^2}{2(L_0-s_-)} .
\]
于是 (S4) 中梯度平方系数非负时用零下界，为负时用 \(\|d_g\|\le L_0\|d_u\|\)。得到
\(b_\lambda+\min\{-L_0s_-/[2(L_0-s_-)],L_0/2-\gamma L_0^2/\lambda\}\)。
若 \(L_0>L\)，由 \(\gamma L_0<1,\ s_-/L_0=1-\lambda/2\) 得最小项为 \(-s_-/\lambda\)。若 \(L_0=L\)，所得恰为 (S1) 第一行。两项加 \(b_\lambda\) 均正，因为 \(\gamma L_0<1\) 且 \(s_-/L_0\le1-\lambda/2\)。

在 (S2) 中，用权 \(1-2\gamma L/\lambda,\,2\gamma L/\lambda\) 分别组合强凸下界 \(\sigma\|d_u\|^2/2\) 和光滑凸下界 \(\|d_g\|^2/(2L)\)。代入 (S4) 抵消梯度平方项，得到 (S2)，正性等价于上述二次式严格小于零。再用
\(\|s-s^+\|\le(1+\gamma L)\|d_u\|\) 得 (S3) 第一式。第二式来自
\[
\gamma^{-1}(u-v)-\nabla\varphi_1(u)+\nabla\varphi_1(v)\in\widehat\partial\varphi(v).
\]
此向量为凸函数 \(\|\cdot\|^2/(2\gamma)-\varphi_1\) 的梯度差，其光滑上界为 \(\gamma^{-1}-\sigma\)。例如可用上面凸光滑梯度不等式于 \(\varphi_1-\sigma\|\cdot\|^2/2\)，展开平方即得；若 \(L=\sigma\) 则直接成立。

**版本差异和反例。** v4 第 10 页 (4.3) 在最大值中把 \(\gamma L/\lambda-1/2\) 印成其相反数，第 13 页 Theorem 4.3(ii) 在 (S3) 第二式多除以 2。作者 2020 年上传全文这两处采用上述正确形式。取
\(\varphi_1(s)=s^2/2,\ \varphi_2=0,\ L=\sigma=\lambda=1,\ \gamma=9/10,\ s=19/10\)。
则 \(u=1,\ v=1/10,\ s^+=1\)，实际包络下降约 \(0.03615\)，v4 所列下界约 \(0.12465\)，(S1) 给 \(0.03490\)。驻点残差为 \(1/10\)，v4 所列上界为 \(1/20\)。(4.5) 所列强凸项 \((\sigma/\lambda)(1/2-\gamma L/\lambda)\) 和证明 (4.10) 也有差异。若 \(L=\sigma=1,\lambda=3,\gamma=3/4\)，参数在 (S2) 内，前者算出 \(c=-5/36\)，后者 \(c=1/36\)。较小常数仍可作弱不等式，但不能据负数推出正下降。上述校核不改变参数范围。

因 \(\mathcal E_\gamma\ge\varphi(v)\ge\inf\varphi\)，(S3) 可求和，得
\(\sum_k\|u^k-v^k\|^2<\infty\) 以及
\(\min_{0\le i\le k}\|u^i-v^i\|=o(k^{-1/2})\)，后一条由后半段和的尾项趋零得到。[TP] Theorem 4.3 还给共同聚点的驻点性质和相同目标值，\(\varphi\) 水平有界时序列有界。Theorem 4.4 另要求水平有界及两函数半代数，给原变量 \(u^k,v^k\) 收敛于同一驻点。Theorem 4.9 是 Assumption I 整类上的紧性，特别是 \(0<\lambda<2\) 的步长限制及 \(\lambda=2\) 时强凸与 \(\gamma<1/L\) 的要求。不能把 \(\lambda>2\) 的充分窗整体称为最优，亦不能用某个特例更大的可行窗反驳整类的反例。

**逐步降距的反例。** \(\varphi_1=0\) 可用 \(L=1,\sigma=0\)，
\(\varphi_2(z)=(z^2-1)^2\)，\(\lambda=1,\gamma=1/8\) 满足 [TP] 的参数。近端子问题二阶导 \(12z^2+4>0\)，故 \(s^+=v\) 唯一，关系为 \(s=v+v(v^2-1)/2\)。固定点集恰为 \(\{-1,0,1\}\)。取 \(s=0.104\) 得 \(s^+=0.2\)，到固定点集的距离严格增加，(S3) 仍成立。故平凡地把一维距离支撑套在 \(T^{-1}-I\) 上，无法从 [TP] 原假设推出逐步 Fejér 下降并据此恢复该文全部保证。

### 4.2　[TP] 的原生 ADMM 映射

令 \(r=Ax+Bz-b,\ \mathcal L_\beta=f(x)+g(z)+\langle y,r\rangle+\beta\|r\|^2/2\)，\(\beta=1/\gamma\)。论文第 2 页的更新次序是
\[
 y^{1/2}=y-\beta(1-\lambda)r,\quad
 x^+\in\arg\min_x\mathcal L_\beta(x,z,y^{1/2}),\quad
 y^+=y^{1/2}+\beta(Ax^++Bz-b),\quad
 z^+\in\arg\min_z\mathcal L_\beta(x^+,z,y^+).
\]
[TP] Assumption II 要求 \(f,g\) 真下半连续，\(A\) 满射；v4 的(a2)另列 \(\beta\) 使子问题可解，2020作者全文的(a2)未写此句，但实际更新和Theorem 5.5仍需子问题极小点存在。并要求
\(\varphi_1(s)=\inf_{Ax=s}f(x)\) 满足上述光滑及下曲率条件，\(\inf_{Bz=t}g(z)\) 下半连续，约束问题有极小点。记 \(\varphi_2(s)=\inf_{Bz=b-s}g(z)\)。令
\(s=Ax-y/\beta,\ u=Ax,\ v=b-Bz\)。逐项代入有
\[
s^+=b-Bz-y^{1/2}/\beta=s+\lambda(v-u).
\]
在 \(x\) 子问题配方得 \(\varphi_1+\beta\|\cdot-s^+\|^2/2\)，在 \(z\) 子问题对 \(v^+=b-Bz^+\) 配方得
\(\varphi_2+\beta\|\cdot-(2u^+-s^+)\|^2/2\)。两次全局极小都实现各自纤维下确界。故从任意第 \(-1\) 步三元组做完一次更新后，\(k\ge0\) 的像满足 DRS，且 \(\nabla\varphi_1(u^k)=-y^k\)，从而 \(\mathcal L_\beta(x^k,z^k,y^k)=\mathcal E_\gamma(s^k)\)。这就是 Theorem 5.5 的原问题像空间映射，不需要假设非凸对偶 DRS 等价。

Theorem 5.6 的下降量至少为 \(c\lambda^2\|Ax^k+Bz^k-b\|^2/(1+\gamma L)^2\)，其中 \(L,\sigma\) 属于像函数。最佳可行性残差为 \(o(k^{-1/2})\)，三元组聚点满足 KKT 且同值。约束目标水平有界时 \((Ax^k,y^k,Bz^k)\) 有界，另加 \(f\in C^{1,1}\) 得原三元组有界。Theorem 5.8 在约束目标水平有界且 \(f,g\) 半代数时给的是 \((Ax^k,y^k,Bz^k)\) 收敛。不能把可行性残差等同于完整 KKT 残差，或从像的收敛无条件反推核方向。取 \(A=(1,0), B=-1,\ b=0,\ f(x)=x_1^2/2,\ g(z)=z^2/2\)，初始像和乘子全零，则每步可取 \(x_2^k=k\)。该例只否定无附加假设的核恢复，约束目标不水平有界。

### 4.3　三个不同的 Bregman 分裂

**块近端正则化。** Wang、Xu、Xu，[arXiv:1410.8625v3](https://arxiv.org/pdf/1410.8625v3) 式 (5)–(7)、第 5 页 Assumptions 1、2 和 Theorems III.4、III.8。约束 \(Ax=By\)，二次增广拉格朗日量 \(\mathcal L_\alpha\) 保留。先对 \(y\) 极小化 \(\mathcal L_\alpha(x^k,y,p^k)+D_\psi(y,y^k)\)，后对 \(x\) 极小化 \(\mathcal L_\alpha(x,y^{k+1},p^k)+D_\phi(x,x^k)\)，最后 \(p^{k+1}=p^k+\alpha(Ax^{k+1}-By^{k+1})\)。要求 \(f\in C^1,\ g\) 真下半连续，\(f+g\) 次解析，\(\nabla f,\nabla\phi,\nabla\psi\) Lipschitz，\(AA^\top\succeq\mu_0 I\)，\(\mathcal L_\alpha\) 关于 \(x\) 或 \(\phi\) 为 \(\mu_1\)-强凸，且 \(B\) 单射或 \(\psi\) 强凸。取
\[
\alpha>\frac{4((\ell_f+\ell_\phi)^2+\ell_\phi^2)}{\mu_1\mu_0}.
\]
对有界的已生成三元组序列，文中给有限长度并收敛至驻点。凸可微核按其 Bregman 距离定义，子问题需实际可解。这不是把二次罚项替换掉。

**非二次罚项和对偶增量。** Tan、Guo，[JNVA 9 (2025), 179–196](https://jnva.biemdas.com/issues/JNVA2025-2-2.pdf)，式 (1.4)–(1.5)、Definition 2.4、Assumption A、Theorems 3.1–3.2。约束 \(Ax+y=b\)，依次极小化
\[
 f(x)+g(y)+\langle\lambda,Ax+y-b\rangle+\beta D_h(-y,Ax-b)
\]
的 \(x,y\) 块，然后令 \(\lambda^+=\lambda+\beta(\nabla h(Ax^+-b)-\nabla h(-y^+))\)。\(f\) 真下半连续，\(g\in C^1\)，
\(\|\nabla g(u)-\nabla g(v)\|\le L[D_h(u,v)+D_h(v,u)]/\|u-v\|\)
在核内部异点成立。核满足文中核类、二阶可微、1-强凸，梯度在有界集有 Lipschitz 界 \(L_h\)。另要 \(A^\top A\succeq M I,\ M>0,\ \beta>2LL_h^2\)。在已生成序列有界、相应增广函数具有文中要求的 Kurdyka–Łojasiewicz 性质时，给有限长度及临界点收敛。第 193 页的率还需要给定极限处的幂指数，\(0\) 对应有限终止，\((0,1/2]\) 对应几何率。核为四次时 \(L_h\) 依赖有界窗，未经静态留域证明不能当作输入端的全局常数。这里仅列原文前提作算法区分，不以此分析路线证明本报告的结论。

**对偶反射 BDRS。** Ma、Xiao、Zhao，[arXiv:2509.08739v1](https://arxiv.org/pdf/2509.08739v1)，式 (3.1)、(3.5)、Theorem 3.1、Appendix B。给定 \(z\)，用 \(H=\nabla h\) 表示镜像映射，正确的两个原算子调用满足
\[
H(z)-H(p)=\gamma v,\ v\in B(p),\qquad
2H(p)-H(z)-H(q)=\gamma u,\ u\in A(q),\qquad
H(z^+)=H(z)+H(q)-H(p)=H(z)-\gamma(u+v).
\tag{S5}
\]
需保证反射点在对偶域内、两次预解存在及末步可取逆。这确实给 \(B\) 剖面一条对偶射线，但通常 \(p\ne q\)，所以 \(u+v\) 不能当作同一原变量上的真图残差。例取二次核、\(A=B=I,\ z=1,\gamma=1\)，则 \(p=1/2,\ q=0,\ z^+=1/2,\ u+v=1/2\)，而 \((A+B)(z^+)=1\)。原生 BDRS 也不同于先把算子写成 \(H\circ B\circ H^{-1}\) 再用欧氏预解。标量 \(h(t)=t^4/4+t^2/2,\ B=I,\ z=\gamma=1\) 时 (S5) 第一式为 \(p^3+2p=2\)，共轭后的欧氏预解给 \(p^3+p=1\)，两式无公共根。

Theorem 3.1 针对凸约束 \(Mu+Nv=b\) 的特定对偶分解 \(A(w)=-M\partial f^*(-M^\top w), B(w)=-N\partial g^*(-N^\top w)+b\)。式 (3.5) 的原问题两块使用共同罚项
\(\gamma^{-1}h^*(\nabla h(w)+\gamma(Mu+Nv-b))\)，先 \(u\) 后 \(v\)，再令
\(\nabla h(w^+)=\nabla h(w)+\gamma(Mu^++Nv^+-b)\)。对常步长、可达且满足所需最优性关系的初值，从 \(H(p)=H(z)+\gamma(Nv_{\rm old}-b)\) 出发，在 (S5) 的第二个预解取 \(u_{\rm dual}=-Mu_{\rm new}\)，则
\(H(q)=H(p)+\gamma(Mu_{\rm new}+Nv_{\rm old}-b)\)。
故 \(H(z^+)=H(p)+\gamma Mu_{\rm new}\)。下一次第一预解给
\(H(p^+)=H(p)+\gamma(Mu_{\rm new}+Nv_{\rm new}-b)\)。
这些式子和 Fenchel 次梯度互逆关系正好给出两块驻点方程。此处使用凸子问题极小点和匹配的初始第一预解；若 \(\gamma\) 改变，从式 (3.13) 移到 (3.14) 时下一次第一预解涉及 \(\gamma_{k+1}\)，不能无说明替成 \(\gamma_k\)。未将常步长推导推广为任意变步长或非凸等价。

### 4.4　原生 BDRS 的一条可恢复界

[MXZ] Appendix B，Theorem B.1 及第 32 页末式研究凸 \(f+g\) 的单纯形情形，要求 \(\operatorname{im}\nabla h^*\subset\operatorname{dom} f\cap\operatorname{dom}g\)，两函数次梯度有无穷范数界 \(G\)，\(h\) 在单纯形上对 \(\ell_1\) 为 \(\sigma\)-强凸，\(\nabla h^*\) Lipschitz。原文取 \(\gamma_k=1/\sqrt{k}\)，按 \(k=1\) 起算以避免零分母。其末式控制最佳目标误差，推导中略去 \(\gamma_k^2\) 的系数。下面给显式系数，不主张为最佳。

设 (S5) 每步均在核内部可执行，取 \(A=\partial f,\ B=\partial g\)，令 \(\Phi=f+g\)，\(S=\arg\min\Phi\) 有有限散度的最优点并且各步左投影取到。原文附录中先 \(f\) 后 \(g\)，对调两函数即可。只需 \(p,q,z^+\) 处存在所用的有界次梯度，以及 \(H\) 的逆在涉及点上按商范数为 \(1/\sigma\)-Lipschitz，这由强凸性推出。记 \(E(z)=\min_{s\in S}D_h(s,z)\)，取本步最近点 \(s_z\)，
\(\Gamma_k=D_h(s_z,z^+)-E(z^+)\ge0\)。这是沿 (S5) 的起点支撑余量。由
\(H(z^+)-H(p)=-\gamma u,\ H(z^+)-H(q)=\gamma v\)
得两段原变量距离均至多 \(\gamma G/\sigma\)。再由凸性，取 \(t\in\partial f(z^+)\) 满足 \(\|t\|_\infty\le G\)，则
\[
 f(z^+)-f(s_z)\le\langle t,z^+-q\rangle+\langle u,q-s_z\rangle
 \le\langle u,z^+-s_z\rangle+2\gamma G^2/\sigma.
\]
同理处理 \(g,p,v\)。用三点恒等式得
\[
 E(z^+)-E(z)+\Gamma_k+D_h(z^+,z)
 =-\gamma\langle u+v,z^+-s_z\rangle
 \le-\gamma(\Phi(z^+)-\min\Phi)+4\gamma^2G^2/\sigma.
\]
从 \(z_1\) 开始求和得
\[
\min_{1\le k\le n}(\Phi(z_{k+1})-\min\Phi)
\le\frac{E(z_1)+(4G^2/\sigma)\sum_{k=1}^n\gamma_k^2-
\sum_{k=1}^n(\Gamma_k+D_h(z_{k+1},z_k))}{\sum_{k=1}^n\gamma_k}.
\tag{S6}
\]
去掉非负项即得 \(O((1+\log n)/\sqrt n)\)。若无投影取到，固定任一有限散度最优点并去掉 \(\Gamma_k\) 同样成立。没有静态正下界时 (S6) 不构成严格的统一加速，也不控制末次可行性或原图残差。

这一结论不迁移到带硬边缘约束的全部熵输运问题，后者的指示函数不满足上述定义域与次梯度界。[Ma，2026-09-28，Theorem 3.2、第 4 节与 Theorem 5.1](https://optimization-online.org/wp-content/uploads/2026/09/BDRS-counterexample.pdf) 给出 \(36\times6\) 正矩阵缩放的非平凡六周期及 \(72\times12\) 输运例，后者对任意固定正参数仍有六个不同子列极限。这里引用这些例子限定外推范围，不使用它们证明 (S6)。

## 5　同口径比较与复现

| 直接基准 | 同一对象和输出 | 结论的适用范围 |
|---|---|---|
| [HG] Theorem 4.1，OFTRL | 同初值、同当前和前次损失、同 \(Q_M\) 选点及 \(D_Q\) 末次输出 | \(d<1/2\) 的充分条件严格扩大。权重、步长比和上界 \(\bar d<1/2\) 固定时指数常数对步长统一。曲率为零 |
| [HG] Theorem 4.1，EGFTRL | 同初值、同两次原损失查询、同选点和输出 | \(d<1\) 的充分条件严格扩大。无权整类的端点有反例。曲率为零 |
| [HG] Theorem 4.5 | 同普通 FTRL | 证明了等式和内部非平衡时严格增距，未据此声称改进原文子水平集内的定量下界 |
| G2 本步冻结最近均衡 | 同一四人有限博弈、同一步 EGFTRL、同一输入 | 静态曲率下界可证收缩，原最近锚的精确变化反而可为正。与 [HG] 的博弈类不同 |
| [TP] Theorems 4.1、4.3、5.5、5.6 | 原欧氏近端、同一松弛位置、包络和可行性残差 | 可复核原能量下降；到DRS固定点集距离的逐步下降命题已反驳。没有同类非凸 Bregman 改进 |
| Wang 等、Tan–Guo | 各自的块顺序、核和罚项 | 两种算法与 (S5) 不同。未推出其有限长度或末次率的改进 |
| Ma–Xiao–Zhao Appendix B | 同凸目标、同两次预解、同递减步长、最佳目标值误差 | (S6) 恢复量级并给系数和换锚项。未得到严格最坏率改进 |

**复现。** 仓库根目录运行下列命令。Python 3.12.16，mpmath 1.3.0，100 位十进制精度，无随机种子。恒等式和不等式容差为 \(10^{-78}\)，局部 Taylor 系数另用 \(\epsilon=10^{-28}\) 且要求绝对误差小于 \(10^{-26}\)。均匀曲率认证采用第 3.4 节的小窗。脚本的 120 步轨道另用较大窗 \(E_0=\log\cosh(1/2)\)，仅检验精确换锚公式 (G9)，不能将该轨道上的采样曲率与小窗的统一下界混用。


```sh
python3 research/code/bregman_mdph/games_verify.py
```

```text
mpmath 1.3.0 dps 100 deterministic
harmonic initial E, OFTRL E101, EGFTRL E100: 0.409618797504464 1.33578591967154e-21 3.33059552669378e-7
EGFTRL eta, linearized modulus squared: 0.85 0.79950625
EGFTRL eta, linearized modulus squared: 1.0 1.0
EGFTRL eta, linearized modulus squared: 1.1 1.2541
coupled eta*H, static contraction rho: 0.20294950508141697 0.997037860612949644
certified uniform normalized curvature: 0.74789703478724246
direct A, rho, summed motion bound: 0.5533470327578643 0.9913539526996188 0.006581933528517923
uniform A, rho, summed motion bound: 0.06683051684218861 0.9989557731847831 0.05460150691663497
set and frozen changes / eps²: -0.0076904296875 0.0240478515625
max Taylor coefficient error: 3.8146973e-34
coupled E120, min sampled normalized curvature: 0.01015204629961216 0.5670627676035783
TP corrected bound, DRE drop, v4 bound: 0.0349030470914127 0.0361495844875346 0.124653739612188
TP distance to DRS Fix increases: 0.104 -> 0.2
identity checks, max abs error: 575 3.214652e-101
inequalities, max violation: 777 0.0
```


### 补充：到唯一全局极小点也可增距

此补充由主代理独立代回，并由 splitting_verify.py 复算。取 \(\varphi_1=0,\ \varphi_2(z)=(z^2-1)^2-z/8,\ \lambda=1,\gamma=1/8\)。\(\varphi_1\) 可取 \(L=1,\sigma=0\)；目标水平有界且半代数，近端目标的二阶导为 \(12z^2+4>0\)。原目标 \(\varphi_2\) 的驻点是 \(4z^3-4z-1/8=0\) 的三根，各在 \((-1,-.9),(-.04,0),(1,2)\)。对任意正z，\(\varphi_2(z)<\varphi_2(-z)\)，故唯一全局极小点为正根s_*。取实际输出 \(v=-1/5\)，则输入
\[s=v+\gamma\varphi_2'(v)=-957/8000=-0.119625,\quad s^+=v.\]
两点均在s_*左侧且 \(s^+<s\)，故到唯一极小点的距离严格增加。到驻点集的距离亦从约 .08834439 增至 .16871939，目标值反而下降约 .03993762。此例没有反驳[TP]驻点收敛定理；它反驳从这些条件额外推导“距离逐步收缩”。程序还用25步原生熵BDRS复核(S6)和两次预解恒等式，最大等式误差约 \(1.08\times10^{-101}\)。
