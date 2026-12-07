# DD 的准确真残差误差半径

<a id="dd-exact-robustness-radius"></a>
## C494-v1 · 多值近端关系的准确一阶误差半径

DD 的降距与原空间尾长可以共用一个由算子完整纤维决定的误差半径。半径的下侧保证所有小窗近端选择的收敛，上侧在同一算子上产生任意小初值的离窗轨道。这个半径也是归一化算子空间中到失去严格一阶证书的距离。

### 定义与陈述

设 \(d\ge2,\ m>1\)，目标为 \(\{0\}\)。设 \(F:\mathbb R^d\rightrightarrows\mathbb R^d\) 在某个零邻域上上半连续、非空紧凸值，\(F(0)=\{0\}\)。设 \(W\) 是球面 \(\mathbb S^{d-1}\) 到非空紧凸子集的 Hausdorff 连续映射，且完整零端纤维满足
\[
\omega(R):=\sup_{0<r\le R,\ u\in\mathbb S^{d-1}}
d_H\bigl(r^{-m}F(ru),W(u)\bigr)\longrightarrow0\qquad(R\downarrow0).
\tag{R1}
\]
记物理位移 \(s=\|x-y\|\)，完整输出残差 \(r_F(y)=d(0,F(y))\)，真实近端残差
\[
E_\lambda(x,y)=d(x-y,\lambda F(y)).
\]
以 \(E_\lambda(x,y)\le \eta\lambda\|y\|^m\) 作为误差预算为 \(\eta\ge0\) 的允许边。完全局部的结论先限制输出在共同小球内。若另有完整纤维的局部化条件，即对某共同输出窗 \(B_R\) 和受检参数范围，存在 \(r_0>0\) 使 \(\|x\|<r_0\) 的所有允许边均有 \(y\in B_R\)，则相应结论适用于完整关系。该条件也可对每个足够小的输出窗另行验证。

对 \(h\in C^1(\mathbb S^{d-1})\)，定义
\[
N_h(u)=u+\nabla_{\mathbb S}h(u),\qquad n_h(u)=\frac{N_h(u)}{\|N_h(u)\|},\qquad
\eta_*(W)=\sup_{h\in C^1}\min_{u,\ w\in W(u)} n_h(u)\cdot w .
\tag{R2}
\]
这里 \(\eta_*(W)\) 是有符号量。令 \(\mathbb B\) 为闭欧氏单位球。对 \(\eta\ge0\)，设 \(\pi\) 为紧集
\[
K_\eta=\{(u,w,e):u\in\mathbb S^{d-1},\ w\in W(u),\ e\in\eta\mathbb B\}
\]
上的概率测度，记 \(a=u\cdot(w+e)\)，\(b=P_{u^\perp}(w+e)\)。称 \(\pi\) 为闭测度，若对全部 \(f\in C^1(\mathbb S^{d-1})\) 有 \(\int Df(u)[b]\,d\pi=0\)。令 \(\beta_\eta\) 为这些闭测度的最小 \(\int a\,d\pi\)。

1. 闭测度非空，最小值达到，并有
   \[
   \beta_\eta=\sup_{h\in C^1}\min_{u,\ w\in W(u)}
       \bigl[N_h(u)\cdot w-\eta\|N_h(u)\|\bigr],
   \qquad
   \beta_\eta>0\quad\Longleftrightarrow\quad\eta<\eta_*(W).
   \tag{R3}
   \]
2. 若 \(0\le\eta<\eta_*(W)\)，任给 \(\Lambda>0\)，存在一个 \(V(ru)=r e^{h(u)}\)、\(V(0)=0\)，使所有足够小的非零输出、全部 \(0<\lambda\le\Lambda\) 和全部允许边满足
   \[
   V(x)-V(y)\asymp\lambda\|y\|^m,\qquad
   s\asymp\lambda\|y\|^m,\qquad r_F(y)\asymp\|y\|^m .
   \tag{R4}
   \]
   所有常数对窗内边与参数统一。小 \(V\) 子水平集内，每步有局部解，且每个局部允许选择都留在同一子水平集。若 \(\sum_{j\ge0}\lambda_j=\infty\)，每条此类轨道都收敛到零，且对非零初值有
   \[
   \|x_k\|\asymp
   \left(\|x_0\|^{-(m-1)}+\sum_{j<k}\lambda_j\right)^{-1/(m-1)},
   \qquad
   \|x_k\|\le\sum_{j\ge k}\|x_{j+1}-x_j\|\le C\|x_k\|.
   \tag{R5}
   \]
3. 若 \(\eta>\max\{0,\eta_*(W)\}\)，固定任意 \(\lambda>0\)。对每个充分小的 \(R>0\) 及任意小的正初半径，可构造一条有限允许前缀，其初值具有该半径，全部点位于 \(\overline B(0,2R)\)，最后一点在 \(B(0,R)\) 之外。因而该误差门下的允许关系在零点失去局部 Lyapunov 稳定性。此结论使用同一 \(F\) 的真实残差作用域，固定步长与实际采样点均进入证明。等号 \(\eta=\eta_*(W)\) 的实际稳定性留给高阶项。
4. 在上述 \(W\) 的空间以 \(d_\infty(W,\widehat W)=\sup_u d_H(W(u),\widehat W(u))\) 为距离。若 \(\eta_*(W)>0\)，则
   \[
   \eta_*(W)=d_\infty\bigl(W,\{\widehat W:\eta_*(\widehat W)\le0\}\bigr).
   \tag{R6}
   \]
   最近的失去严格证书的对象之一是 \(W+\eta_*(W)\mathbb B\)。

### 闭测度对偶与对象空间

在 \(C(K_\eta)\) 中记 \(\mathcal L=\{(u,w,e)\mapsto Dh(u)[b]: h\in C^1\}\)。闭测度在其上积分恒零，故任意 \(h\) 的下界均不超过 \(\beta_\eta\)。反过来，假设 \(a-\alpha+\mathcal L\) 与严格正连续函数的开锥不相交。Hahn–Banach 分离给一个非零连续线性泛函，将该仿射集置于开锥的下侧。沿 \(\mathcal L\) 的正负倍数移动，得到该泛函湮灭 \(\mathcal L\)。对开锥元素取正倍数缩放，得到泛函为正，且在 \(a-\alpha\) 上取值非正。归一化后由 Riesz 表示得到闭概率测度，其 \(\int a\le\alpha\)。对代价零用这一步可证闭测度非空，因为每个 \(h\) 在球面最大点有 \(Dh=0\)，\(\mathcal L\) 无严格正元素。闭条件对弱收敛封闭，\(K_\eta\) 紧，故最小值达到。对 \(\alpha<\beta_\eta\) 使用分离的逆否命题，再使 \(\alpha\uparrow\beta_\eta\)，即得对偶。对每个 \((u,w)\) 先在 \(\|e\|\le\eta\) 内取最小值，得到 (R3) 的右式。正余量存在当且仅当某个 \(h\) 使 (R2) 中的最小值大于 \(\eta\)。

固定 \(h\) 后 \(n_h\) 是单位向量，相应的最小值关于 \(W\) 为 1-Lipschitz。取上确界后 \(\eta_*\) 仍为 1-Lipschitz。对任何 \(\delta\ge0\)，逐纤维加 \(\delta\mathbb B\) 使每个单位方向的最小值恰减 \(\delta\)，即
\[
\eta_*(W+\delta\mathbb B)=\eta_*(W)-\delta,\qquad d_\infty(W,W+\delta\mathbb B)=\delta .
\]
第二式可在任一纤维上用线性泛函的支持点取到。因此 1-Lipschitz 给出 (R6) 的下界，取 \(\delta=\eta_*(W)\) 给上界及达到。闭测度对偶的单值连续动力系统先行形式见 [Tobasco–Goluskin–Doering，式 (17b)–(17c)、(21)–(25)](https://arxiv.org/pdf/1705.07096)。这里的带误差闭测度作用在真实近端纤维的归一化数据上。

### 严格侧的充分性、覆盖和原空间尾界

取 (R3) 中有统一正余量的 \(h\)。对实际边记 \(y=ru\)，\(v\in F(y)\)，\(x=y+\lambda v+e_{\rm act}\)，其中 \(\|e_{\rm act}\|\le\eta\lambda r^m\)。紧值保证可取这样一个 \(v\)。令 \(\tau=\lambda r^{m-1}\)，\(g=v/r^m+e_{\rm act}/(\lambda r^m)\)，则 \(x=r(u+\tau g)\)。\(g\) 一致有界，且距 \(W(u)+\eta\mathbb B\) 不超过 \(\omega(r)\)。用一阶齐次性与球面附近的一致可微性得
\[
V(x)-V(y)
=r\tau\left[e^{h(u)}N_h(u)\cdot g+o(1)\right].
\]
余项对所有边和 \(0<\lambda\le\Lambda\) 一致趋零。正余量给出 \(V(x)-V(y)\asymp r\tau\) 并给 \(\|g\|\) 正下界，故实际位移 \(s=r\tau\|g\|\asymp r\tau\)。预算 \(\eta\) 也允许零扰动，因此所有 \(v/r^m\) 有统一正下界和有限上界。取完整纤维的下确界得 \(r_F(y)\asymp r^m\)。(R1) 的全纤维上界才允许这个双边识别。

局部覆盖可直接对精确边验证。由 (R1) 得 \(\|v\|\le M\|y\|^m\) 于共同小窗内。对非零小输入 \(x\)，令 \(t=\|x\|\)，取球 \(\overline B(x,\lambda M(2t)^m)\)，其半径小于 \(t\)。映射 \(y\mapsto x-\lambda F(y)\) 把该球映入自身，且上半连续、非空紧凸值。Kakutani 不动点定理给一个局部精确根，因而也给允许根。零输入可取零根。零输出必有零输入。对足够小的非零输出，\(\|x-y\|/r=O(\Lambda r^{m-1})<1\)，故其输入非零。取包含在上述输入窗的 \(V\) 小子水平集，(R4) 保证每个受检小输出仍在该子水平集。逐步应用局部覆盖即可续接。完整关系另由前述局部化要求排除窗外输出。

由 (R4) 得 \(V(x)/V(y)=1+O(\lambda r^{m-1})\)。对 \(F\) 的每条实际允许边积分 \(p t^{-p-1}\)，其中 \(p=m-1\)，可得 \(V(y)^{-p}-V(x)^{-p}\asymp\lambda\)。沿留域轨道求和得到 (R5) 的距离式。由 \(s\le C[V(x)-V(y)]\)，实际步长之和望远镜有上界。若步长参数的和发散，距离式给极限零。三角不等式给 (R5) 的尾长下界。上界本身也适用于参数和有限的留域轨道。

### 严格上侧的实际离窗轨道

选 \(\bar\eta\in[0,\eta)\) 使 \(\beta_{\bar\eta}\le0\)。令 \(\pi\) 为其最小闭测度，\(\nu\) 为方向边缘。对 \(\pi\) 按 \(u\) 解体，取条件均值 \(\bar w(u),\bar e(u)\)。凸性给 \(\bar w(u)\in W(u)\)、\(\|\bar e(u)\|\le\bar\eta\)，两者均有 Borel 版本，且这些条件在 \(\nu\)-几乎处处成立。写 \(\bar g(u)=\bar w(u)+\bar e(u)\)，\(A(u)=u\cdot\bar g(u)\)。闭条件表明恒定边缘 \(\nu\) 是球面切向场 \(-P_{u^\perp}\bar g(u)\) 的弱连续方程解，且 \(\int A\,d\nu=\beta_{\bar\eta}\le0\)。

使用 [Ambrosio–Trevisan，Lecture notes on the DiPerna–Lions theory in abstract measure spaces，Theorem 7.4](https://cvgmt.sns.it/media/doc/paper/2703/Toulouse_notes.pdf#page=18)。其欧氏版本要求 Borel 速度场、弱连续概率解及 \(\int_0^T\int |b|\,d\mu_s ds<\infty\)。把球面及 \(\nu\) 嵌入 \(\mathbb R^d\)，场在球外取零。切向性使欧氏紧支撑试函数的场导数等于限制在球面后的场导数，故闭条件给分布意义的连续方程。场有界，时间边缘恒定，所以满足定理假设。由叠加原理得到绝对连续路径的概率律，其每个时刻的边缘均为 \(\nu\)。路径按有理时刻及连续性留在球面，并由 Fubini 在几乎全部时间满足条件均值的纤维条件。对任意 \(T>0\) 和 \(\varepsilon>0\)，存在一条这样的角轨道 \(u(s)\)，\(0\le s\le T\)，使
\[
\int_0^T A(u(s))\,ds\le \varepsilon T/2 .
\]
这是因为积分对路径律的期望至多为零。

取 \(0<\varepsilon<\eta-\bar\eta\)。令 \(r(s)=r_0\exp\bigl(\int_0^s [\varepsilon-A(u(\sigma))]d\sigma\bigr)\)。选 \(T\) 使 \(r_0 e^{\varepsilon T/2}>2R\)。若 \(r_0<R\)，连续路径必先达到 \(2R\)。沿此有限路径用 \(dt/ds=r(s)^{1-m}\) 转回物理时间，写 \(z(t)=r(s(t))u(s(t))\)，则
\[
z'(t)=-\|z(t)\|^m\bigl[\bar w(u)+\bar e(u)-\varepsilon u\bigr]\quad\text{几乎处处}.
\tag{R7}
\]
由于 \(|r'_{\rm physical}(t)|\le C r(t)^m\)，从最后一次达到 \(R\) 到第一次达到 \(2R\) 的时间至少 \(C^{-1}(2R)^{-m}R\)，对充分小 \(R\) 大于固定 \(\lambda\)。故在此段有一个严格落在 \(R\) 外的网格时刻 \(k\lambda\)。取自 \(t=0\) 至该时刻的整步样本。所有涉及到的插值点在半径 \(2R\) 内。

在任一采样间隔 \([t,t+\lambda]\) 记 \(y=z(t+\lambda)\)、\(r_y=\|y\|\)、\(u_y=y/r_y\)。由 (R7) 有 \(|d\log r/dt|\le C(2R)^{m-1}\)，其方向速度也有同一阶上界。故在整段上一致有
\[
r(t')/r_y=1+O(\lambda R^{m-1}),\qquad
\|u(t')-u_y\|=O(\lambda R^{m-1}).
\]
将 \(\|z(t')\|^m\bar w(u(t'))/r_y^m\) 在区间内平均，其结果到 \(W(u_y)\) 的距离为 \(o_R(1)\)。这是因为 \(W\) 在紧球面上一致 Hausdorff 连续，\(\bar w(u(t'))\in W(u(t'))\) 至几乎处处，且凸紧集 \(W(u_y)+o_R(1)\mathbb B\) 保持平均值。由 (R1) 可在完整 \(r_y^{-m}F(y)\) 中以附加误差 \(o_R(1)\) 取真实图值。对 (R7) 的扰动部分求平均，归一化范数至多为 \(\bar\eta+\varepsilon+o_R(1)\)。合并得到
\[
E_\lambda(z(t),y)
\le\bigl[\bar\eta+\varepsilon+o_R(1)\bigr]\lambda r_y^m .
\]
余项对所有初半径与采样步一致。取 \(R\) 充分小使右侧在预算 \(\eta\) 内，即得近端离窗前缀。必要性使用 Hausdorff 收敛的内侧来返回真 \(F(y)\)，以及凸性来保住条件平均和时间平均。

### 回到 DD1–DD3 的条件

**DD2 的坐标变换。** 对严格余量给出的 \(h\)，令 \(T(ru)=r e^{h(u)}u\)，\(T(0)=0\)。\(T,T^{-1}\) 在零外的一阶导数齐次零次且有界，沿线段积分得全局双 Lipschitz。对每个固定 \(\lambda\) 定义完整的变换算子
\[
\widetilde F_\lambda(T(y))
=\left\{\frac{T(y+\lambda v)-T(y)}{\lambda}:v\in F(y)\right\}.
\]
则 \(J_{\lambda\widetilde F_\lambda}=T\circ J_{\lambda F}\circ T^{-1}\)。在完整纤维上取下确界给 \(r_{\widetilde F_\lambda}(T(y))\asymp r_F(y)\)。同理，对 \(v\in F(y)\) 比较 \(\|T(x)-T(y+\lambda v)\|\) 与 \(\|x-y-\lambda v\|\)，给出两个近端真残差的双边比较。这个算子定义含 \(\lambda\)，所以可变参数的估计使用 (R4)，逐参数的完整共轭使用本式。

固定 \(\lambda\) 的局部精确边现在有正锚下界。由 \(\|T(x)\|=V(x)\)、(R4) 及双 Lipschitz 性，
\[
2\langle T(x)-T(y),T(y)\rangle
=V(x)^2-V(y)^2-\|T(x)-T(y)\|^2
\ \ge\ c\lambda r^{m+1}-C\lambda^2r^{2m}.
\tag{R8}
\]
在共同小窗，右端至少为 \(c'\lambda r^{m+1}\)。因此在新坐标中可取有符号锚下界 \(\Phi(t)=c''\lambda t^{m+1}\)，并取真残差模 \(\psi(\rho)=C'\rho^{1/m}\)。这里 \(t=V(x)\asymp r\)。取 \(\varphi(t)=t-\gamma\lambda t^m\)，\(\gamma>0\) 足够小，可落回 [DD2 的分段补偿判据](core.md#dd2-main-theorem)。确实在 \(\varphi(t)/t\ge1/2\) 时，(DD2.3) 的各支均至少为 \(\varphi(t)/t-1\)，而 \(-\Phi(t)/t^2\le-\gamma\lambda t^{m-1}\)。原物理长度仍由 (R4) 及 \(T\) 的双 Lipschitz 性控制。若存在某 \((u,w)\) 使 \(w\in W(u)\) 且 \(u\cdot w<0\)，则 (R1) 给任意小尺度的精确原边
\[
\|x\|^2/\|y\|^2
=1+2\lambda r^{m-1}\bigl[u\cdot w+o(1)\bigr]+O(\lambda^2r^{2m-2})<1 .
\]
它们让所有要求原欧氏距离逐边下降的统一 DD2 目标失效，却仍可在 \(\eta_*(W)>0\) 时适用 (R4)–(R5) 和新坐标的正锚下界。

严格分离在正余量下是一个开类。取非恒定 \(h\) 及连续切向场 \(b\)，使某处 \(Dh(u)[b(u)]>c>0\)。围绕 \(w=b+(c-Dh[b])u\) 取半径充分小的紧凸球纤维，所有标签保留共同 \(N_h\cdot w>0\)，且某些标签有严格负径向部分。两性质在 \(d_\infty\) 的进一步小扰动下保持。故原欧氏 DD2 距离失败与新度量的成功同时出现于整片真正多值算子类。

**DD1 的一阶版本。** 若在 (R1) 取 \(m=1\)，保留严格余量并令 \(\Lambda\) 足够小，\(\tau=\lambda\le\Lambda\) 仍使上述一阶余项小于余量。于是 \(V(x)-V(y)\asymp\lambda V(y)\)、\(s\lesssim V(x)-V(y)\) 和 \(r_F(y)\asymp\|y\|\)。用 \(\log(V(x)/V(y))\asymp\lambda\) 给出累计参数的指数收缩与同样的原尾长支付。式 (R8) 的相对余项 \(O(\lambda)\) 可吸收。在变换坐标中保留线性误差界及非负锚条件，可直接适用 DD1。此处只使用严格侧；固定任意步长的反向逃逸证明需要 \(m>1\)。

**DD3 的完整覆盖。** 另设 \(F(ru)=r^m W(u)\) 对所有 \(r>0\) 成立。对 \(0\le\eta<\eta_*(W)\)，取严格 \(h\)。所有 \(g\in W(u)+\eta\mathbb B\) 满足 \(N_h(u)\cdot g\ge c>0\)，所以 \(\|g\|\) 有共同正下界，且 \(g\) 避开非正径向射线。紧性和 \(\|u+\tau g\|\ge\tau\|g\|-1\) 给
\[
\inf_{u,\ g\in W(u)+\eta\mathbb B,\ \tau\ge0}\|u+\tau g\|=\chi>0 .
\]
令 \(F_\eta(y)=F(y)+\eta\|y\|^m\mathbb B\)，其值非空紧凸且上半连续，\(F_\eta(0)=\{0\}\)。对任意 \(\mu>0\) 的同伦边 \(z=y+\mu v\)、\(v\in F_\eta(y)\)，取 \(\tau=\mu\|y\|^{m-1}\) 可得 \(\|y\|\le\|z\|/\chi\)，且 \(\|z-y\|\le(1+1/\chi)\|z\|\)。从而
\[
\langle z-y,y\rangle\ge-(1+1/\chi)\|z\|^2/\chi .
\]
这就是 [C477 的 DD3](global_proximal_solvability.md#dd3-global-coverage) 上半连续紧凸值情形所需的统一同伦锚下界。C477 给每个固定步长的全域覆盖，\(\chi\) 给小输入的完整纤维局部化。对原算子的允许关系恰为 \(J_{\lambda F_\eta}\)，因为紧值保证 \(E_\lambda\) 的最小值可取。只给 (R1) 时，全域路线需要单独的定位条件；局部 Kakutani 证明只承担小窗覆盖。
