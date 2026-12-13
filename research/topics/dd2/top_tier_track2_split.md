# 临界步长下的非单调 Chambolle–Pock 迭代

<a id="track-2-2"></a>
## 2.2 从分量曲率到原变量点收敛

考虑 \(\mathbb R^n\) 上的分解
\[
 \min_{u}\{ f(u)+h^*(Ku)\},\qquad
 K=I,\qquad f(u)=-\tfrac c2\|u\|^2,
 \tag{1}
\]
其中 \(h^*\) 是 \(h\) 的凸共轭。采用先原始后对偶的 Chambolle–Pock（CP）迭代，原始与对偶步长均为 \(1\)，外推系数与松弛参数也均为 \(1\)。
\[
 \begin{aligned}
 u^+&=\operatorname{prox}_f(u-v),\\
 v^+&=\operatorname{prox}_h(v+2u^+-u).
 \end{aligned}
 \tag{2}
\]
这里 \(\operatorname{prox}_g(r)\) 取 \(g(y)+\|y-r\|^2/2\) 的全局极小点。步长乘积恰为 \(1/\|K\|^2\)，因而预条件矩阵退化。本节采用[原始–对偶约化](splitting.md#dd2-splitting-scope)，从 \(h\) 的曲率推导[临界一步定理](top_tier_track2.md#track-2-1-convex)所需的两个估计。例中连约化轨道也有无限长度。

### 结构条件

固定 \(A>2\)，记
\[
 c=1-1/A,\qquad p=2A-1,\qquad m=\frac{A-2}{A+1}.
\]
于是 \(0<m<c<1,\ 1+m=p/(A+1),\ 1+c=p/A\)。设 \(h\in C^2(\mathbb R^n)\)，满足
\[
 \nabla h(0)=0,\quad \nabla^2 h(0)=mI,\qquad
 mI\preceq\nabla^2h(v)\preceq cI ,
 \tag{3}
\]
并且存在 \(0<\alpha<2,\ 0<\delta\le c-m\)，使所有 \(v\) 满足
\[
 \langle \nabla h(v)-mv,v\rangle
 \ge\delta\|v\|^2\,\omega(\|v\|),\qquad
 \omega(r)=\frac{r^\alpha}{1+r^\alpha}.
 \tag{4}
\]
下界 (4) 只约束沿 \(v\) 的内积，允许 \(h\) 非径向。

**定理。** 在 (3)–(4) 下，两次近端计算处处唯一。从任意 \((u^0,v^0)\) 出发，(2) 的原始–对偶迭代点均收敛到 \((0,0)\)。它是原始–对偶算子
\[
 T(u,v)=(-cu+v,\nabla h(v)-u)
\]
的唯一零点，且 \(u=0\) 是 (1) 的唯一全局极小点。\(T\) 非单调，但有全局真残差界 \(\|(u,v)\|\le A r_T(u,v)\)。约化近端关系的最小线性误差界常数为 \(L=1/2\)，其最小一致二次缺陷系数等于临界值 \(T_{\rm DD}(1/2)=2\)。

**证明。** 两个近端子问题的 Hessian 分别为 \(I/A\) 和 \(I+\nabla^2h\succeq(1+m)I\)，故均强凸且有唯一极小点。由 \(m>0\)，每个 \(u\) 都唯一确定 \(v=(\nabla h)^{-1}(u)\)，它是 \(h(v)-\langle u,v\rangle\) 的极小点。因此 \(\nabla h^*(u)=v\)，对 \(\nabla h(v)=u\) 求导可得 \(\nabla^2 h^*(u)=(\nabla^2h(v))^{-1}\succeq c^{-1}I\)。目标函数至少 \((1/c-c)\)-强凸，且在 \(0\) 的梯度为零。这里的结论是原问题的极小点与 \(T\) 的零点。固定 \(v=0\) 时 \(f(u)-h(0)\) 向下无界，故 \((0,0)\) 不是全局鞍点。

取 \(x=(u,v)\)，有 \(\langle (u,0),T(u,0)-T(0,0)\rangle=-c\|u\|^2\)。另一方面 \(\|\nabla h(v)\|\le c\|v\|\)，所以
\[
 r_T(x)=\|T(x)\|\ge\|(v,-u)\|-\|(-cu,\nabla h(v))\|
 \ge (1-c)\|x\|.
 \tag{5}
\]
这验证了全图真残差界与零点唯一性。

### 约化关系与真残差

令 \(Cz=(z,-z),\ z=C^*x=u-v\)，记 \(y=(u^+,v^+)\)，\(w=C^*y\)。由两个近端子问题的一阶条件，
\[
 M=CC^*=\begin{pmatrix}I&-I\\-I&I\end{pmatrix},\quad
 T(y)=M(x-y)=C(z-w),\qquad
 u^+=Az,\quad v^++\nabla h(v^+)=pz .
 \tag{6}
\]
反向由 \(T(y)=C(z-C^*y)\) 可逐行得到同一对方程，故 (6) 给出完整近端关系。此处 \(C^*\) 把商空间等距映到 \(\mathbb R^n\)，因为 \(\|x\|_M=\|u-v\|\)。在[约化公式 (16)–(18)](top_tier_track2.md#track-2-1-quotient)中，这只是把 \(\operatorname{ran}M\) 用等距坐标 \(z\mapsto (z,-z)/\sqrt2\) 表示。

定义
\[
 G(w)=\{q:\exists y,\ C^*y=w,\ Cq=T(y)\}.
\]
于是 \(q\in G(w)\) 当且仅当 (6) 在输入 \(z=w+q\) 处产生输出 \(w\)。以下固定任意这样的图点。记 \(V=v^+\)，并令
\[
 H_V=\int_0^1\nabla^2h(sV)\,ds,\qquad
 Q=p(I+H_V)^{-1}-AI .
\]
由 \(\nabla h(V)=H_V V\) 和 (3)，
\[
 mI\preceq H_V\preceq cI,\qquad
 0\preceq Q\preceq I,\qquad V=(AI+Q)z,\qquad
 w=-Qz,\quad q=(I+Q)z .
 \tag{7}
\]
最后三个等式中的 \(Q\) 可随输入变化。因为 \(1+\lambda\ge2\lambda\) 对谱值 \(\lambda\in[0,1]\) 成立，故 \(\|q\|\ge2\|w\|\)。在完整 \(G(w)\) 上取下确界得
\[
 d(w,\operatorname{zer}G)=\|w\|\le \tfrac12 r_G(w),\qquad
 r_G(w)=\inf_{q\in G(w)}\|q\|,\quad\inf\varnothing=+\infty .
 \tag{8}
\]
零集由 (5) 和 \(G\) 的定义确定。沿 \(z\to0,\ z\ne0\)，(7) 给 \(V\to0,\ H_V\to mI,\ Q\to I\)，所以 \(\|w\|/\|q\|\to1/2\)。因 \(r_G(w)\le\|q\|\)，任意原点邻域的常数都不能小于 \(1/2\)。这里直接检验了完整约化纤维，单靠 (5) 的一般范数换算得不到这个精确常数。

### 临界缺陷与原变量

令 \(t=\|x\|_M=\|z\|\)。最近零点是原点。由 (6)–(7)，
\[
 \langle M(x-y),y\rangle=\langle q,w\rangle
 =-\langle z,(Q+Q^2)z\rangle .
 \tag{9}
\]
由于 \(Q^2\preceq I\)，且 \(z=(I+H_V)V/p,\ (I-Q)z=(A+1)(H_V-mI)V/p\)，有
\[
 \begin{aligned}
 2t^2+\langle q,w\rangle
 &\ge\langle z,(I-Q)z\rangle\\
 &=\frac{A+1}{p^2}\langle (I+H_V)V,(H_V-mI)V\rangle\\
 &\ge\frac1p\langle V,\nabla h(V)-mV\rangle\\
 &\ge\frac{\delta A^2}{p}\,t^2\omega(At).
 \end{aligned}
 \tag{10}
\]
倒数第二步把 \(I+H_V\) 写成 \((1+m)I+(H_V-mI)\)，最后用 \(\|V\|\ge At\)。故可取
\[
 \Phi(t)=-[2-\kappa\omega(At)]t^2,\qquad
 \kappa=\delta A^2/p\le A/(A+1)<1 .
\]
由于 \(Q\to I\)，(9) 除以 \(t^2\) 后趋于 \(-2\)，故任何正半径内都不能采用严格小于 \(2\) 的一致二次缺陷系数。反之，(10) 的区间余量为 \(g_R(s)=\kappa\omega(As)\)，在 \(s>0\) 时为正，且 \(g_R(s)^{-1/2}=O(s^{-\alpha/2})\) 在零点附近可积。由 [2.1 定理 2](top_tier_track2.md#track-2-1-convex) 对 \(G\) 的结论，\(z^i\to0\)。由 (6)–(7) 又有
\[
 \|(u^{i+1},v^{i+1})\|\le\sqrt{A^2+(A+1)^2}\,\|z^i\| ,
\]
这就证明了原变量的点收敛。

<a id="track-2-2-example"></a>
### 原始变量和对偶变量的长度同时发散

取 \(n=1,\ A=3\)，令
\[
 f(u)=-u^2/3,\qquad
 h(v)=\tfrac14\bigl(v^2-|v|+\log(1+|v|)\bigr).
\]
直接求导得
\[
 h'(v)=v/4+\frac{v|v|}{4(1+|v|)},\qquad
 h''(v)=\tfrac12-\frac1{4(1+|v|)^2}.
\]
两式在零点也成立，故 (3)–(4) 可取 \(m=1/4,\ c=2/3,\ \alpha=1,\ \delta=1/4\)。

从 \(z=u-v\ne0\) 出发，令 \(t=|z|\)，\(b=|v^+|\)。由 (6)，\(v^+\) 与 \(z\) 同号，且
\[
 5t=\frac54 b+\frac{b^2}{4(1+b)} .
\]
右端严格介于 \(5b/4\) 和 \(3b/2\) 之间，故 \(3t<b<4t\)。于是
\[
 a=|z^+|=b-3t,\qquad z^+=-\operatorname{sgn}(z)a,\qquad
 t-a=\frac{b^2}{5(1+b)}\sim\frac{16}{5}t^2\quad(t\downarrow0).
 \tag{11}
\]
最后一步用了 \(b/t\to4\)。任取 \(z^0\ne0\)，约化轨道逐步变号且始终非零。由已证点收敛及 (11)，
\[
 \frac1{t_{i+1}}-\frac1{t_i}=\frac{t_i-t_{i+1}}{t_i t_{i+1}}\longrightarrow\frac{16}{5},
 \qquad t_i\sim\frac5{16i}.
\]
这里 \(t_i=|z^i|\)，第二式由第一式求和后取平均得到。两个原分量都逐步变号。对 \(i\ge1\)，
\[
 |u^{i+1}-u^i|=3(t_i+t_{i-1}),\qquad
 |v^{i+1}-v^i|=b_i+b_{i-1},\qquad b_i=|v^{i+1}|\sim4t_i .
\]
两式右端都不可和。特别地，原变量的欧氏步长 \(\|(u^{i+1},v^{i+1})-(u^i,v^i)\|\sim25/(8i)\)，而约化步长 \(t_i+t_{i+1}\) 也不可和。这里的无限长度直接来自临界交替，与[约化有限长而原变量无限长的恢复例](splitting.md#dd2-splitting-anchored-threshold)不同。

<a id="track-2-2-comparison"></a>
### 同一分解和单位松弛下的比较

[Evens、Latafat 与 Patrinos，JOTA 206 (2025)，第 7 篇](https://doi.org/10.1007/s10957-025-02680-x)的定理 3.1 采用假设 II.A3 和松弛规则 I。对上面的标量例，原文 \(L=I,\ \gamma=\tau=1\)，两个分量的值域投影均为恒等，只有一个不同的正奇异值。故原文式 (8) 的权重为 \(\beta_{\rm P}I\oplus\beta_{\rm D}I\)，式 (13) 给 \(\bar\eta=\beta_{\rm P}+\beta_{\rm D}\)。唯一零点为原点。取 (6) 的完整图点 \(y=(u^+,v^+)\)，则 \(T(y)=(q,-q)\)，\(|q|=t+a\)。斜弱 Minty 不等式要求
\[
 -a(t+a)=\langle T(y),y\rangle
 \ge(\beta_{\rm P}+\beta_{\rm D})(t+a)^2 .
\]
让 \(t\downarrow0\)，由 (11) 得 \(\bar\eta\le-1/2\)。松弛规则 I 对常数松弛 \(1\) 要求 \(1<2(1+\bar\eta)\)，故该定理的这组条件不能覆盖本例。

就原文定理 2.1 后讨论的受限图而言，上界恰可达到。每个图值在 \(\operatorname{ran}M\) 中的图点都可写成 (6) 的形式，因而
\(\langle q,w\rangle+\|q\|^2/2=(t^2-a^2)/2\ge0\)，取 \(\beta_{\rm P}=\beta_{\rm D}=-1/4\) 即满足受限图的不等式。相应的松弛上端为 \(1\)，仍不含端点。在全图取 \(y=(u,0)\)，\(u\ne0\)，这对权重会要求 \(-2u^2/3\ge-13u^2/36\)，故不能沿用。

[Alcantara，arXiv:2611.20523v2，命题 3.4(b) 及式 (10)](https://arxiv.org/pdf/2611.20523v2) 的前向算子在这里是 \(I-(I+G)^{-1}\)。取任意固定的允许权重 \(U\succeq-\varepsilon I,\ V\)，记原文在第 \(i\) 步使用的方向系数为 \(\beta_i\)。由原文的相对半单调性与 \(\langle q,Vq\rangle\ge\beta_i\|q\|^2\)，在上述非零轨道上必有
\[
 \beta_i\le\frac{\langle q,z\rangle+\varepsilon t^2}{\|q\|^2}
 =\frac{t(t+a)+\varepsilon t^2}{(t+a)^2},\qquad
 \limsup_i\beta_i\le\frac{2+\varepsilon}{4}.
\]
由 (8) 的最小常数，原文的 \(\widehat\chi\ge1/2\)，故单位松弛下
\[
 \limsup_i\Delta_i=\limsup_i(2\beta_i-1-2\varepsilon\widehat\chi^2)\le0 .
\]
这排除了该命题所需的一致正余量。两项比较只涉及上述定理在同一算子、同一更新和同一参数下的适用性。此处 \(K=I\) 且步长乘积为 \(1\)，约化迭代也有 [Douglas–Rachford 表示](splitting.md#dd2-splitting-scope)。结论不涉及其他松弛参数或所有非单调分裂定理。
