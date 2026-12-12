# 逐边局部距离增量的包含审查与三维圆周见证

本报告核对基线 d1a13ce 的 [DD2 正文](../../../topics/dd2/core.md)、[DD1 恢复](../../../topics/dd2/dd1_recovery.md)及相应函数版本。局部测试来自构造席经主持人传达的公式。以下独立推导了前缀界、旧预算保留和三维严格例。它们是本 RUN 送审材料，未据此修改规范命题。

## 一、要削弱的是哪一组前提

固定 \(H=\mathbb R^n\)、\(n\ge1\)、关系 \(F:H\rightrightarrows H\)、非空闭 \(S\subseteq\operatorname{zer}F\)、\(\lambda>0\)。受检边满足
\[
 y\in\mathcal J(x)\subseteq J_{\lambda F}(x)=\{y:x-y\in\lambda F(y)\},
 \quad t=d(x,S)\le R,\quad a=d(y,S),\quad s=\|x-y\|.
\]
同窗保留 [E0](../../../topics/dd2/core.md#dd2-exact-contract) 的真残差与有符号锚条件
\[
 \rho=\inf_{v\in F(y)}\|v\|\in D_\psi,\qquad a\le\psi(\rho),\qquad
 \exists p\in P_S(x):\ \langle x-y,y-p\rangle\ge\Phi(t).
\]
图成员只给出 \(\rho\le s/\lambda\)。每条边可有自己的 \(p\)。保留原输出位置限制、真残差域与允许分支，只有允许关系在受检窗逐点等于完整关系时，结论才及于全部近端根。零输入的受检输出须为自身。一般 signed DD1 只有正尺度门时，原文 [C442](../../../topics/dd2/dd1_recovery.md#dd1-zero-obstruction) 已给二周期，故严格包含的基线须用 D1Z5 修订版。零输入从未被访问的条件路径仍可只检正尺度。

保留原来的距离认证环节。已预设 \(\varphi\) 的场合，照原版本核 \(a\le\varphi(t)\)，使用 DD2 分段门时保留原严格超水平端点例外。为统一不同版本，只需另有经原数据认证的标量上界 \(a\le A(t)\)，\(A(0)=0,\ 0\le A(t)<t\) 于正尺度，且对每个 \(0<l<R\)，存在 \(\epsilon_l>0\)，使
\[
 l<u\le R,\quad u<l+\epsilon_l\quad\Longrightarrow\quad A(u)\le l .
 \tag{1}
\]
原比较曲线 \(Q\) 可直接作 \(A\)。正距离严格下降给极限 \(l\ge0\)，若 \(l>0\)，各项最终落入该右邻域且严格大于 \(l\)，下一项却不超过 \(l\)，矛盾。全程只在距离已由输入认证时评价下一输出。单有 DD2 一步门或距离版 D 并无原来的点收敛结论，不列为被削弱的完整点收敛前提。

## 二、局部测试与有限前缀

给定 \(\nu>1\) 和显式非负非减标量函数 \(W\)，在 \([0,R]\) 有限，\(W(0)=W(0+)=0\)。每个允许输入和**每个**允许输出都检验
\[
 \boxed{\quad \|y-z\|-\|x-z\|\le W(t)-W(a)
 \qquad(z\in S,\ \|x-z\|\le\nu t).\quad}
 \tag{2}
\]
这里的 \(z\) 是比较用的目标点。没有要求原来的内积下界在所有 \(z\) 上成立。最简单的版本固定 \(\nu=2,\ W(t)=Ct\)。此时只须检验一个标量上确界
\[
 \sup_{\substack{(x,y)\text{ 受检},\ t>0,\ z\in S\\\|x-z\|\le2t}}
 \frac{[\|y-z\|-\|x-z\|]_+}{t-a}\le C.
 \tag{3}
\]
只有正距离且已证 \(a<t\) 才作除法，空集按费用零处理。若已给定 \(W\)，记 \(\delta=W(t)-W(a)\ge0\)，等价检验为
\[
 2\langle y-x,x-z\rangle+s^2\le2\delta\|x-z\|+\delta^2 .
\]
这是每条边和一个有界闭集上的不等式。对半代数描述和给定有理幂函数，可引入非负变量表示范数及其幂，把检验写成有限个变量上的实代数命题。任意闭集或任意函数若没有有效表示，不能保证一般算法可判定。式 (3) 不必先求轨道、极限点或未知修正函数。一般 DD2 还可用下节表中已知函数或 \(Ct^\beta\) 直接代入 (2)。

**独立重置证明。** 记 \(t_i=d(x_i,S),\ W_i=W(t_i)\)，令 \(c_\nu=(\nu+1)/(\nu-1)\)。任取有限受检前缀中的 \(k\le j\)，末端 \(x_j\) 无须预先属于输入工作域。先令 \(b=k\)，取 \(p_b\in P_S(x_b)\)。从 \(b\) 开始沿用同一点比较，到首个 \(m\le j\) 使 \(\|x_m-p_b\|>\nu t_m\) 为止。在此前各步的输入处 (2) 均可用，故到该步输出仍有
\[
 \nu t_m<\|x_m-p_b\|\le t_b+W_b-W_m=:D .
\]
取新最近点 \(p_m\) 并重启。由 \(D>\nu t_m\)，
\[
 \|p_m-p_b\|\le D+t_m
 \le c_\nu(D-t_m)
 =c_\nu(t_b-t_m+W_b-W_m).
\]
即使 \(m=j\)，该重启也仅用最近点存在性。末段起点重新记为 \(b\)，则 \(\|x_j-p_b\|\le t_b+W_b-W_j\)。所有重置段相加得到
\[
\begin{aligned}
 \|x_j-x_k\|&\le t_k+c_\nu(t_k-t_b+W_k-W_b)+t_b+W_b-W_j\\
 &\le (1+c_\nu)t_k-(c_\nu-1)t_j+c_\nu(W_k-W_j).
\end{aligned}
\tag{4}
\]
特别地，\(\nu=2\) 给 \(4t_k-2t_j+3(W_k-W_j)\)。已知无限合法时，(1) 与 (4) 给 Cauchy，闭性给极限在 \(S\)，点误差至多 \((1+c_\nu)t_k+c_\nu W_k\)。仅为定性收敛，甚至可删除 \(W(0+)=0\)，因为 \(W_k\) 非增有下界，此时 \(W_k-W_j\) 的尾部仍一致趋零。整个论证未假设轨道有界、最近点唯一、锚点序列长度有限或未来有限段的行为。

**留域的量词。** 若从初值保证全部选择可续，令 \(U\) 开，在 \(U_R=\{x\in U:d(x,S)\le R\}\) 逐点有允许输出且全部受检，包括可能越界的输出。式 (4) 直接给预算 \((1+c_\nu)t_0+c_\nu W_0<d(x_0,U^c)\)。只保留这个较大预算会遗漏旧初值。要把旧位置预算也包含进来，对 \(U\ne H\) 可采用另一项逐边检验
\[
 d(x,U^c)-d(y,U^c)\le W(t)-W(a),
 \qquad W_0<d(x_0,U^c).
 \tag{5}
\]
每个已认证前缀都给 \(d(x_j,U^c)\ge d(x_0,U^c)-W_0+W_j>0\)，而 \(t_j\le R\)。先归纳再用覆盖续接，极限仍留在 \(U\)。在原支付逐正边严格且初值预算允许等号的版本，第一正边严格余量同样可传给 (5)；抽象非严格式本身不能保证边界安全。\(U=H\) 时直接省略 (5)，不作无穷相减。已有独立不变性或原本只论已知合法路径时沿用原要求，后一情形只保证极限在 \(S\)，未必在开 \(U\)。

## 三、完整旧前提如何进入同一条件

反三角不等式及距离函数的 1-Lipschitz 性分别给
\[
 \|y-z\|-\|x-z\|\le s,\qquad
 d(x,U^c)-d(y,U^c)\le s\quad(U\ne H).
\]
故任何同窗已有 \(s\le W(t)-W(a)\) 的版本，均以原 \(W\) 自动满足 (2)、(5)。这一条推导适用于全部旧例，没有在旧 DD 中另外限制 \(F\) 或 \(S\)。下表保留各行自己的原前提，不把右列条件交叉相加。

| 版本及原距离来源 | 直接可用的 \(W\) 与理由 |
|---|---|
| [修订 DD1](../../../topics/dd2/dd1_recovery.md#dd1-uniform-recovery)，原 \(\ell>0,\ L=\ell/\lambda\)，\(\sup_{0<t\le R}[-\Phi(t)]_+/t^2\le\theta<T(L)\) | \(b=(1+\sqrt{1+4\theta})/2,\ \kappa=\min\{Lb,L\sqrt{(1+2\theta)/(1+L^2)}\}<1\)。由 \(s\le bt,\ a\le\kappa t\)，得 \(W(t)=bt/(1-\kappa)\)。保留 \(T(L)=(1-L)/L^2\) 于 \(L\le1/2\)，其余 \(T(L)=1/(2L^2)\)。 |
| [DD2 主轨道 DD2.8–9](../../../topics/dd2/core.md#dd2-main-trajectory)，原 signed \(\Phi\)、\(a\le\varphi(t)\le Q(t)<t\)，连续非减 \(Q\)，\(\overline B\) 有限、零连续及 \(\Theta(R)<\infty\) | \(B_\Phi(u)=(u+\sqrt{u^2-4\Phi(u)})/2,\ \overline B(t)=\sup_{u\le t}B_\Phi(u)\)。按原实根条件取 \(W=\Theta=\sum_{j\ge0}\overline B(Q^{\circ j})\)。则 \(W(t)-W(a)\ge W(t)-W(Q(t))=\overline B(t)\ge s\)。 |
| [C400 L-tail](../../../topics/dd2/core.md#dd2-exact-dynamics)，线性误差界、非负缺陷及原分段门，连续目标的非减上包络 \(Q\)，原比较级数收敛 | \(b_L=(1+\sqrt{1+4T(L)})/2,\ W(t)=b_L\sum_{j\ge0}Q^{\circ j}(t)\)，同理差至少 \(b_Lt\)。 |
| [C401 F、C419 F-raw](../../../topics/dd2/core.md#dd2-exact-dynamics)，\(b=(\operatorname{id}+\psi(\cdot/\lambda))^{-1}\) 或已证 \(0<b(t)\le s\) 的非减下界，原积分收敛，\(2D\le(1-\delta)b^2,\ 0<\delta\le1\) | \(W(t)=(2/\delta)\int_0^t u/b(u)\,du\)。原式给 \(t^2-a^2\ge\delta s^2\)，故差至少 \((t^2-a^2)/(\delta b(t))\ge s\)。取 \(A(t)=\sqrt{[t^2-\delta b(t)^2]_+}\)，因 \(b(u)\ge b(l)>0\) 于 \(u>l\)，(1) 成立。 |
| [原 F1–F3 及 FT](../../../topics/dd2/original_f_conditions.md)，普通逆分支 \(q(t)=\lambda\psi^{-1}(t/2)>0\)，F1 为 \(D\le q^2/4\)，F2 已给 \(q(t)\le t/2\) 的小窗，F3 可积主函数 \(\bar g\ge t/q(t)\) | \(W(t)=4\int_0^t\bar g(u)\,du\) 或 \(4P(t)=4\int_0^t u/q(u)\,du\)。原真残差及三角式给 \(s\ge q(t)\)，套上行 \(\delta=1/2\)。 |
| [C453 不用 F2](../../../topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)，保原 F1 与该版局部逆和积分条件 | 原 FI9–FI10 给 \(W=(16\sqrt3/3)P+(3+2\sqrt3)q\)。原 FI18 的 \(A=\max\{t/2,\sqrt{[t^2-q(t)^2/2]_+}\}\) 连续且正处严格下降。 |
| [C472 准确尾](../../../topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)，连续非减 \(D\)、全域严格同胚 \(\psi\)、GF3 与 GT1 有限 | \(g=\lambda\psi^{-1},\,\mu\) 为 GF3 的连续严格增实际标量上界，\(a\le\mu(t)\le\varphi(t)<t\)。取 GT1 的 \(W(t)=\sum_{j\ge0}g(\mu^{\circ(j+1)}(t))\)，直接用 GT2 的同一步支付。 |

各行的认证窗口、非空要求及位置预算按第二节分别转入。尤其不能用 F 版较窄的二次吸收条件去替换 DD1 的两段临界门，也不能声称只检 \(W=Ct\) 就已包括一般 DD2 的全部积分和级数证书。上述包含范围是这些原有限长度充分定理，未覆盖所有事实上收敛的固定算子。

## 四、三维圆周的严格例

取 \(H=U=\mathbb R^3,\ \lambda=1,\ R=1/4\)，
\[
 S=\{(p,0):p\in\mathbb R^2,\ \|p\|=1\},\qquad
 X(p,u)=((1+u_1)p,u_2),\qquad
 M=\begin{pmatrix}-1/3&-2\sqrt2/3\\2\sqrt2/3&-1/3\end{pmatrix}.
\]
\(M\) 是平面旋转。对 \(\|u\|=t\le R\)，有 \(1+u_1>0\)，故 \(P_S(X(p,u))=\{(p,0)\}\) 且距离为 \(t\)。反过来，每个窗内输入都能唯一写成此形，因前两个坐标的范数至少 \(3/4\)。

**完整关系。** 在全域 \(P_S\) 的图上并入每条
\[
 x=X(p,u)\ \longmapsto\ y=X(p,v),\qquad
 0<t=\|u\|\le R,\quad v=\frac{Mu}{1+t},\qquad a=\|v\|=\frac{t}{1+t}.
 \tag{6}
\]
记并图为 \(J\)，取 \(F(y)=\{x-y:y\in J(x)\}\)。线性坐标变换 \((x,y)\mapsto(y,x-y)\) 是同胚，直接反代给 \(J_F=J\)。投影图闭且全域非空，附加边补上 \(t=0\) 后为紧参数集的连续像，补入的点已在投影图中，故 \(F\) 闭图。仅投影分支有恒等边且恰在 \(S\)，故 \(\operatorname{zer}F=S\)，零输入驻定。整个窗内全部输出仍在窗内。

投影边有 \(a=\rho=0\)，取 \(p_x=y\)，锚积为零。更明确地，\(F((p,0))=\{((r-1)p,h):r\ge0,\ h\in\mathbb R\}\)。非投影附加输出满足 \(a>0\)。由其平面方向恢复 \(p\)，由第三坐标及平面半径恢复 \(v\)，再由 \(t=a/(1-a),\,u=(1+t)M^\top v\) 恢复唯一前像。投影底图无此输出，故其**完整真残差**确为 \(s\)。其余未取到的输出点允许空纤维。

**旧标量门。** 置 \(\ell=\sqrt{3/8},\ \psi(\rho)=\ell\rho,\ f(t)=t/(1+t)\)、
\[
 D(t)=f(t)^2+\frac{t f(t)}3,\quad \Phi=-D,\qquad
 Q(t)=\varphi(t)=\sqrt{\frac{3t^2+2t f(t)+6f(t)^2}{11}} .
\]
在 (6) 上 \(a=f(t)\)，唯一输入锚为 \(p_x=(p,0)\)，
\[
 s^2=t^2+a^2+\tfrac23ta\ge\tfrac83a^2,\qquad
 \langle x-y,y-p_x\rangle=-a^2-\tfrac13ta=-D(t).
\]
故原 E0 成立。所有附加边在 \(t\downarrow0\) 时满足 \(a/\rho\to\sqrt{3/8}\)，任何可用 \(\ell'\) 都不小于 \(\ell\)，且任何统一锚下界 \(\Phi'\le-D\)。于是
\[
 \sup_{0<t\le R}\frac{[-\Phi'(t)]_+}{t^2}
 \ge\lim_{t\downarrow0}D(t)/t^2=\tfrac43=T(\ell)\ge T(\ell').
\]
在同一正窗内缩小半径也无法挽回旧 DD1 统一严格门。

\(Q\) 连续严格增且 \(0<Q(t)<t\) 于正尺度。写 \(r=Q/t\)，则 \(r>\sqrt{3/11}>1/2,\ z=r/\ell=\sqrt{8/3}\,r\)，故 \(1-r\le z\le1+r\)。中支正好给
\[
 \Sigma(r,z)=\tfrac12(\tfrac{11}3r^2-1)=D(t)/t^2 .
\]
原 DD2 一步门连同预设目标均成立。直接核 \(Q^2-a^2=(t-a)(3t+5a)/11\) 也给出同一个距离上界。

**局部费用的有限核算。** 给定 \(z=(p',0)\in S\)，写 \(h=\|p-p'\|\)，\(d_x=\|x-z\|,\ d_y=\|y-z\|\)。有
\[
 d_x^2=t^2+(1+u_1)h^2,\qquad d_y^2=a^2+(1+v_1)h^2 .
\]
若 \(d_x\le2t\)，则 \(h^2\le3t^2/(1-t)\)。因 \(v_1-u_1\le a+t,\ d_y+d_x\ge a+t\)，
\[
 [d_y-d_x]_+
 \le[h^2-(t-a)]_+
 \le\left(\frac{3(1+t)}{1-t}-1\right)(t-a)
 \le4(t-a).
\]
这一步先取正部，分母方向因而正确。投影边费用至多 \(s=t\)，且 \(a=0\)。故取 \(\nu=2,\ W(t)=4t\) 即已覆盖所有边，完全不需求解函数方程。

**实际无穷长度和任意有界分块。** 始终选 (6) 时，\(p\) 固定，
\[
 t_k=(t_0^{-1}+k)^{-1},\qquad u_k=t_k M^k u_0/t_0.
\]
\(\sum s_k\ge\sqrt{8/3}\sum t_{k+1}=\infty\)，而 \(x_k\to(p,0)\)。其他选择一旦投影便驻定。旧 DD2 的任何同窗有限长度充分证书都不可能成立。就 DD2.8 本身，\(\overline B(u)\ge u\) 且 \(Q^{\circ k}(t_0)\ge t_k\)，所以其级数确实发散。

设 \(M\) 的转角为 \(\theta\)。由余弦递推 \(q_m=3^m\,2\cos(m\theta)\) 满足 \(q_0=2,\ q_1=-2,\ q_{m+1}=-2q_m-9q_{m-1}\)。模 3 可见 \(3\nmid q_m\) 对每个 \(m\ge1\) 成立，故 \(M^m\ne I\)。对每个 \(m\ge1\)，
\[
 \frac{\|x_{k+m}-x_k\|^2}{t_k^2}
 =1+\left(\frac{t_{k+m}}{t_k}\right)^2
 -2\frac{t_{k+m}}{t_k}\cos(m\theta)
 \longrightarrow 2-2\cos(m\theta)>0.
\]
给定任意 \(M_0<\infty\)，上式对 \(1\le m\le M_0\) 有共同最终正下界。故任何 \(0=k_0<k_1<\cdots\)、\(k_{i+1}-k_i\le M_0\) 都满足
\(\sum_i\|x_{k_{i+1}}-x_{k_i}\|=\infty\)，因为 \(t_{k_i}\ge(t_0^{-1}+M_0i)^{-1}\)。这排除了所有有界步数的分块端点有限长解释，不对无界分块作同样断言。本三维例投影点固定，不能据此宣称最近点轨道有无穷长度。

## 五、与全锚准 Fejér 及局部 Fejér 的关系

**全锚准 Fejér。** [Combettes–Vũ，Variable Metric Quasi-Fejér Monotonicity，作者 PDF，定义 3.1、命题 3.4，页 4–6](https://pcombet.math.ncsu.edu/nonan3.pdf#page=4) 允许变度量。仅比较其欧氏度量特化 \(W_n=I\)。定义 3.1(i) 对每个固定 \(z\in S\) 都要有一列可和 \(\epsilon_n(z)\ge0\)，并容许可和的共同乘性误差 \(\eta_n\ge0\)，控制
\[
 \phi(\|x_{n+1}-z\|)\le(1+\eta_n)\phi(\|x_n-z\|)+\epsilon_n(z).
\]
(ii) 还要求同一加性误差可用于所有 \(z\)。命题 3.4 在 (ii)、有界且一致正定的度量、非空闭目标、递增上半连续且只在 0 消失并满足 (3.7) 的 \(\phi\) 下，以距离趋零刻画向目标中一点的强收敛。这里比较 \(\phi(r)=r,r^2\) 两个例子。

对 (6) 的非终止轨道，固定任意 \(z=(p',0)\ne(p,0)\)，仍记 \(h=\|p-p'\|>0\)，\(w_k=M^ku_0/t_0\)。有
\[
 D_k:=\|x_k-z\|^2=h^2+h^2t_k(w_k)_1+t_k^2,\qquad
 D_{k+1}-D_k=h^2t_k Lw_k+O(t_k^2),\quad L=e_1^\top(M-I).
\]
\(L\ne0\)，且 \(L,LM\) 线性无关，因为 \(M\) 无实特征向量。故单位圆上 \(|Lw|+|LMw|\) 有正下界。将相邻两项配对，\(t_{k+1}/t_k\to1\)，得到 \(|D_{k+1}-D_k|+|D_{k+2}-D_{k+1}|\ge c_h t_k\) 对充分大 \(k\) 成立。取偶数 \(k\) 求和，变差无穷。\(D_k\) 有界，故正增量之和亦无穷。开平方时分母有界，正增量之和仍无穷。因此这两种 \(\phi\) 连 (i) 都不满足，固定目标小弧中任取一个异于极限的点也失败。这不排除变度量、其他标度或单点目标。证明中所用局部测试会随 \(t\) 缩小，固定非极限目标点最终已不在测试范围。

**局部 Fejér 已有一般原理。** [Kohlenbach–Pinto，Fejér monotone sequences revisited，作者 2024-11-04 PDF，定义 2.3、定理 2.5，页 3–4](https://www2.mathematik.tu-darmstadt.de/~kohlenbach/fejer-revisited.pdf#page=3) 的对象是序列。用 \(\mathscr P(n,m)\) 表示其谓词 \(S(n,m)\)，以免混同本报告目标。定义要求对每个固定目标点与精度，在序列某项足够接近该点且谓词成立时，对**全部未来项**有给定误差的 \((G,H)\) 距离比较。定理 2.5 还需紧度量空间、按给定表示显式闭的目标和满足谓词的任意精度近似目标点。[定义 3.1、定理 3.4，页 6–7](https://www2.mathematik.tu-darmstadt.de/~kohlenbach/fejer-revisited.pdf#page=6) 采用对目标点一致的模、包含序列且中心在零集的球、正则模和近似点指标界，给 Cauchy 速率；完备与零集闭时给强收敛及速率。

具体映射如下。由 (4) 已在任意有限前缀得到
\[
 \|x_{n+l}-z\|\le\|x_n-z\|+E(t_n),\qquad
 E(t)=(1+c_\nu)t+c_\nu W(t).
\]
取两函数 \(G=H=\operatorname{id}\)、谓词恒真，目标 \(S\)，一致模 \(\rho_*(r)\) 取到 \(1/(\rho_*(r)+1)\le R\) 且 \(E(1/(\rho_*(r)+1))\le1/(r+1)\) 即可，因为 \(t_n\le\|x_n-z\|\)。这里使用 \(W(0+)=0\)。在有限维取以 \(z_0\in P_S(x_0)\) 为心、半径 \(1+2t_0+E(t_0)\) 的闭球，(4) 保全部序列与其最近点在球内，可用球内的目标交集和距离子水平表示应用定理 2.5。更直接地，对定理 3.4 取 \(f=d(\cdot,S)\)，正则模 \(\mu(k)=k\)，用 (4) 给出的有界球；有非减比较曲线 \(Q\) 时，近似点指标界可取最小 \(j\) 使 \(Q^{\circ j}(t_0)<1/(k+1)\)。这里 \(f\) 仅用于该文序列定理的映射，原 PPA 图的残差始终是 \(r_F\)。

故一般局部 Fejér 收敛原理已有先例。本处的工作是把**一条允许边**与半径 \(\nu t\) 内目标点的比较变为 (4) 的全未来估计，从而兼顾原 DD 前提的严格包含、前缀留域及闭图反见证。本文独立证明 (4)，不把上述序列定理的全未来前件当作可在图上直接验得的假设。此对照不认定公开优先性。

## 六、三个边界

1. **C518、C519 的反向包含。** 取二维单位圆 \(S\)，单用 \(J=P_S,\ \lambda=1\)。对 \(y\in S\)，\(F(y)=\{(r-1)y:r\ge0\}\)；其余点为空。完整逆关系给 \(J_F=P_S\)，包括原点处整圆的输出。投影图因距离连续及 \(S\) 闭而闭，线性坐标变换给 \(F\) 闭图。所有输入有输出，精确零集为 \(S\)，零输入驻定；全部输出 \(a=\rho=0\)，取 \(p=y\)，则 \(\Phi=0,\ell=1\) 给 DD1。单位圆上任意不同两点的中点都不在圆上，故每个包含于圆的非空凸集至多一点，有限个闭凸多面体的并不可能等于该圆。此例也不属于 C519 的处处单值指定矩阵族。这恰排除旧 DD1 蕴含那两套完整前件。
2. **\(\nu=1\) 的失败。** [C518 §4 末二维例](../../../topics/dd2/polyhedral_point_convergence.md) 取 \(x=(u,w),\ t=|u|,\ a=t/\sqrt{1+t^2},\ h^2=t(t-a),\ y=(-\operatorname{sgn}(u)a,w+h)\)。唯一最近点 \(z=(0,w)\) 满足 \(\|y-z\|^2=a^2+h^2=t^2-a(t-a)\le t^2\)，故 \(\nu=1\) 即使用 \(W=0\) 也通过。该完整关系保留线性真误差界和 DD2 中支，但 \(t_k=(t_0^{-2}+k)^{-1/2}\)，\(h_k\sim1/(\sqrt2\,k)\)，末坐标逃逸。故任意常数 \(\nu>1\) 与只比较最近点有实质差别。
3. **(2) 不等同于点收敛。** 仍用 [C518 §4，式 (8)](../../../topics/dd2/polyhedral_point_convergence.md)，取 \(\alpha=1\)。全部轨道点收敛。始终选附加边时，在 \(j=0\) 的方位，另一个最近点 \(z=(0,t,w)\) 满足 \(\|y-z\|-\|x-z\|=\sqrt{a^2+(t+a)^2+h^2}-t\ge a\)。其余方位旋转同理，\(\sum a_k=\infty\)，不可能由任何有限非负 \(W\) 的逐步差支付。该结论也表明本条件没有暗含对 C518 全部模型的覆盖。

以上三维见证、反向包含和文献对照均无需五维扩展。最近锚变差同时发散的组合构造暂不作为本报告结论。
