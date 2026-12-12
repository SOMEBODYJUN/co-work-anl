# DD1 的逐尺度临界余量与多面体解集

<a id="dd1-polyhedral-vanishing-margin"></a>
## C518-v1 · 有限多面体并集上的点收敛

**状态：derived-checked。** 本命题保留原 PPA、完整真残差与逐边存在一个输入最近点的量词。它在指定的多面体几何类内放宽 DD1 的统一严格门，允许原轨道和任意最近点轨道都无限长。它不声称联合前件涵盖任意闭目标上的全部原 DD1。

## 1. 两个可直接使用的改动

在有限维欧氏空间取非空闭集 \(S\subseteq\operatorname{zer}F\)，固定 \(\lambda,R>0\)。开集 \(U\) 内的 \(d(x,S)\le R\) 处均有非空允许关系 \(\mathcal J(x)\subseteq J_{\lambda F}(x)\)。以下前件逐一检查这些输入的**每个**允许输出，包括可能使轨道出域的那一步。记
\[
 v=x-y\in\lambda F(y),\quad t=d(x,S),\quad a=d(y,S),\quad
 s=\|v\|,\quad \rho=\inf_{f\in F(y)}\|f\|.
\]
保持 \(\exists p\in P_S(x)\) 满足 \(\langle v,y-p\rangle\ge\Phi(t)\)，不要求最近点唯一。零输入须驻定，例如取 \(\Phi(0)=0\)。全图结论要求 \(\mathcal J=J_{\lambda F}\)。工作窗和真残差评价窗须事先对所有受检边核实。

**DD1 的简式。** 取 \(S\) 为有限个闭凸多面体的并，允许低维块、交叉和无界块。保留 \(a\le\ell\rho,\ \ell>0\)。令 \(L=\ell/\lambda\)，把 (D1H2) 在正尺度改成
\[
 \frac{[-\Phi(t)]_+}{t^2}\le T(L)-ct^\alpha,\qquad
 T(L)=
 \begin{cases}
 (1-L)/L^2,&0<L<1/2,\\
 1/(2L^2),&L\ge1/2 ,
 \end{cases}
 \qquad c>0,\quad 0\le\alpha<2 .
 \tag{1}
\]
在该几何类内，原统一严格门蕴含 (1)，取 \(\alpha=0\) 即可。放宽后仍有每条合法无限轨道 \(x_k\to x_\infty\in S\)，点误差为 \(O(t_k^{1-\alpha/2})\)。从初值保证续接和极限留在 \(U\) 的新预算见 (7)。若 \(1\le\alpha<2\)，实际长度、乃至任意一列最近点的长度都可以无穷。§4 给严格例。

## 2. 有限个超平面下的位移引理

给定 \(m\) 个单位法向的仿射函数 \(h_i(x)=\langle n_i,x\rangle-b_i\)。对 \(I\subseteq\{1,\ldots,m\}\)，置 \(E_I=\bigcap_{i\in I} n_i^\perp\)，空交为全空间。\(P_{E_I}\) 是正交投影。对 \(m>0\)，定义有限常数
\[
 K=\max_{\varnothing\ne I\subseteq\{1,\ldots,m\}}
 \sup_{\substack{z\in E_I^\perp\\ \|z\|=1}}
 \frac{1}{\max_{i\in I}|\langle n_i,z\rangle|},\qquad
 C_0=1,\quad C_j=1+2K(1+C_{j-1}).
 \tag{2}
\]
分母在相应紧球面上处处正。可用 \(\max_I \sqrt{|I|}/\sigma_{\min}^+(N_I)\) 上界 \(K\)，其中 \(N_I\) 以 \(n_i^\top\) 为行，\(\sigma_{\min}^+\) 是最小正奇异值。只取各行空间的一组线性无关行也能上界，故至多须枚举维数那么多行组成的独立组。\(m=0\) 时只用 \(C_0\)。

设有限链 \(x_0,\dots,x_N\) 的第 \(k\) 条边有标签集 \(I_k\)，满足
\[
 \|x_{k+1}-x_k\|\le B,\quad
 |h_i(x_k)|\le A\ (i\in I_k),\quad
 \|P_{E_{I_k}}(x_{k+1}-x_k)\|\le e_k
\]
其中 \(A,B,e_k\ge0\)。则
\[
 \|x_N-x_0\|\le C_m\left(A+B+\sum_{k<N}e_k\right).
 \tag{3}
\]
若所有标签集都空，右端可直接取 \(\sum e_k\)。

**证明。** 记括号为 \(D_*\)，按实际出现的不同标签数 \(j\) 归纳。\(j=0\) 由三角不等式。设出现的标签并为 \(I\)，对每个 \(i\in I\) 取其首次和末次出现的边号 \(f,l\)。从 \(x_0\) 到 \(x_f\) 以及从 \(x_{l+1}\) 到 \(x_N\) 的两段都未使用 \(i\)，归纳给两段各自的端点位移不超过 \(C_{j-1}D_*\)。因为 \(h_i\) 为 1-Lipschitz，
\[
 |h_i(x_0)|\le C_{j-1}D_*+A,\qquad
 |h_i(x_N)|\le C_{j-1}D_*+A+B .
\]
两式相加，(2) 给 \(x_N-x_0\) 在 \(E_I^\perp\) 上的分量范数至多 \(2K(1+C_{j-1})D_*\)。而 \(E_I\subseteq E_{I_k}\)，故在 \(E_I\) 上的分量范数至多 \(\sum e_k\)。合并即得 (3)。各超平面无须共同交点。证毕。

## 3. DD1 两支的证明和局部预算

令 \(D(t)=[-\Phi(t)]_+\)，\(n=x-p\)。有
\[
 s\ge a/L,\qquad
 s^2+\|y-p\|^2\le t^2+2D(t),\qquad
 \langle v,n\rangle\ge s^2-D(t).
 \tag{4}
\]
第一式只用 \(\rho\le s/\lambda\)。由最后一式和 \(\|n\|=t\)，可取步帽 \(s\le bt\)，其中 \(b=(1+\sqrt{1+4T(L)})/2\)。

将每个多面体写成有限个 \(h_i\le0\)，等式写作两侧不等式，去掉零法向的冗余式，收集所有行形成 (2) 的表。每条边选一个包含见证锚 \(p\) 的块，令 \(I\) 为该块满足 \(-h_i(p)\le bt\) 的行。则 \(|h_i(x)|\le(1+b)t\) 对 \(i\in I\) 成立。\(p+E_I\) 内以 \(p\) 为心、半径 \(bt\) 的闭球仍在该块，因为其余行留有超过 \(bt\) 的余量。双向微移 \(p\) 及其最近性给 \(n\perp E_I\)。又 \(\|P_{E_I}(y-p)\|=\|P_{E_I}v\|\le bt\)，所以 \(p+P_{E_I}(y-p)\in S\)，从而
\[
 a^2+\|P_{E_I}v\|^2\le\|y-p\|^2 .
 \tag{5}
\]
零输入已驻定，可另取空标签。

两支都给出同一形式，其中 \(A_L,d_L>0\) 如下
\[
 \|P_{E_I}v\|^2\le A_L(t^2-a^2)-d_Lt^{2+\alpha},\qquad
 (A_L,d_L)=
 \begin{cases}
 (1+L^{-2},2c),& L\ge1/2,\\
 ((2b-1)b^2,2bc),& L<1/2\quad(b=1/L).
 \end{cases}
 \tag{6}
\]
第一支直接合并 (1)、(4)、(5)。第二支用 \(T(L)=b(b-1)\) 及 (4)，得
\[
 \begin{aligned}
 \|P_{E_I}v\|^2&\le\|v-bn\|^2
 \le(1-2b)s^2+2bD(t)+b^2t^2\\
 &\le(2b-1)(b^2t^2-s^2)-2bc\,t^{2+\alpha}
 \le (2b-1)b^2(t^2-a^2)-2bc\,t^{2+\alpha}.
 \end{aligned}
\]
此步保留了临界步帽的方向信息。把低支生搬进第一支会丢失该估计。

由 (6)，\(t^2-a^2\ge(d_L/A_L)t^{2+\alpha}\)，故每个无限合法轨道的距离降至零。记 \(\beta=1-\alpha/2>0\)。由 \(u^2+w^2\ge2uw\)，取 \(u=\|P_{E_I}v\|,\ w=\sqrt{d_L}\,t^{1+\alpha/2}\)，得
\[
 \|P_{E_I}v\|\le\frac{A_L}{\sqrt{d_L}}(t-a)t^{-\alpha/2}
 \le W(t)-W(a),\qquad
 W(t)=\frac{A_L}{\beta\sqrt{d_L}}t^\beta .
\]
于是从任一时刻 \(k\) 到任何已认证末步的终点 \(x_j\)，(3) 以 \(A=(1+b)t_k,\ B=bt_k\) 给出
\[
 \|x_j-x_k\|\le H(t_k),\qquad
 H(u)=C_m\big[(1+2b)u+W(u)\big].
 \tag{7}
\]
若初值属于该窗且 \(H(t_0)<d(x_0,U^c)\)，每个有限前缀的下一点必仍在窗内，逐步覆盖可无限续接。若 \(U\) 是全空间，或另已证明全输出留在一个闭子集内且该子集包含于 \(U\)，不需 (7) 的初值限制。\(H(t_k)\to0\) 给 Cauchy 与点误差界，闭性和距离归零给极限在 \(S\)，严格初值预算还给极限在 \(U\)。此证明不预设轨道有界。若只知全程合法而无位置预算，极限可能在 \(U\) 的边界。

## 4. 同族的正例与临界反例

取 \(H=\mathbb R^2\times\mathbb R,\ \lambda=1,\ \ell=1/2\)，\(S\) 为两坐标轴的并乘最后一条实轴，即两个相交平面。记 \(C(u_1,u_2)=(u_2,-u_1)\)。固定 \(\alpha>0,\ 0<R\le1\)，对 \(0<t\le R\) 令
\[
 f(t)=\frac{t}{(1+t^\alpha)^{1/\alpha}},\quad
 a=f(t),\quad h(t)=\sqrt{t(t-a)},\quad
 D(t)=2t^2-2a(t-a).
\]
令 \(D(0)=0,\ \Phi=-D\)。在全域 \(P_S\) 上并入下列全部边形成 \(J\)，对每个 \(w\in\mathbb R,\ j=0,1,2,3\) 取
\[
 x=(C^j(t,t),w)\quad\longmapsto\quad
 y=(C^j(a,-a),w+h(t)).
 \tag{8}
\]
定义 \(F(y)=\{x-y:y\in J(x)\}\)。图的线性坐标变换给 \(J_F=J\)，故这是原 PPA 的完整关系。\(P_S\) 闭图，全覆盖，附加边在 \(t\downarrow0\) 的有限极限已属于投影图，故 \(F\) 闭图。附加边均非驻定，\(\operatorname{zer}F=S\)。非实际输出点允许空纤维。距离窗全输出不变，\(U=H\)。

**真残差与锚。** 投影边以输出为锚，\(a=\rho=0\)，锚积为零。额外边的输出不在 \(S\)，由 \(f\) 严增和四条射线互异，输出只对应一个前像，故 \(\rho=s\)。在 \(j=0\) 时取 \(p=(t,0,w)\)，旋转给其余三式。直接算得
\[
 s^2=2(t^2+a^2)+h^2\ge4a^2,\qquad
 -\langle x-y,y-p\rangle=(t-a)^2+(t+a)a+h^2=D(t).
\]
另一最近锚 \((0,t,w)\) 距 \(y\) 更远，锚积更小，故这里真需要允许按边选锚。\(s/a\to2\)，所以 \(\ell=1/2\) 最优。以 \(r_a=a/t=(1+t^\alpha)^{-1/\alpha}\) 记比率，则
\[
 T(1/2)-D(t)/t^2=2r_a(1-r_a)\sim(2/\alpha)t^\alpha .
\]
在整个窗内该差除以 \(t^\alpha\) 有正常数下界。统一严格门失效，且不是人为放松 \(\ell\) 或锚下界造成。

**原 DD2 三段门。** 取 \(\psi(\rho)=\rho/2,\ \varphi(t)=Q(t)=\sqrt{t^2-4a(t-a)/5}\)。它连续、正尺度严格小于 \(t\)，且非减，因为 \(0<f'(t)\le1\) 意味着 \([a(t-a)]'=f'(t)(t-a)+a(1-f'(t))\le t\)。有 \(r=\varphi(t)/t\ge\sqrt{4/5}\)，\(z=2r\in[1-r,1+r]\)，故 \(\Sigma=(5r^2-1)/2=D(t)/t^2\)。这里的 \(\varphi\) 由自由预算认证，不与实际 \(f\) 混同。

**无限长度与点收敛。** 沿始终选 (8) 的真实轨道，
\[
 t_k=(t_0^{-\alpha}+k)^{-1/\alpha},\qquad
 h(t_k)\sim\alpha^{-1/2}t_k^{1+\alpha/2},\qquad
 s_k\ge2t_{k+1}.
\]
若 \(1\le\alpha<2\)，则 \(\sum h(t_k)<\infty,\ \sum s_k=\infty\)，极限为 \((0,0,w_0+\sum h(t_k))\)。任何时刻选投影都立即终止，故该完整关系的所有选择均收敛。回到始终选 (8) 的轨道，任取 \(p_k\in P_S(x_k)\)，平面坐标在第 \(k+2\) 步已反向，故 \(\|p_{k+2}-p_k\|\ge t_k\)。三角不等式求和给 \(\sum\|p_{k+1}-p_k\|=\infty\)。由此也可知旧 DD2 的 \(\Theta(R)\) 必发散。

若 \(\alpha=2\)，则 \(h(t_k)\sim1/(\sqrt2\,k)\)，同一选择使末坐标趋于正无穷。仍保持真线性误差界、同一几何类、每个正尺度严格降距和原三段门。故 (1) 不能统一放宽到 \(\alpha=2\)。若要有界反例，在 (8) 同时准许 \(\pm h(t)\)。每个正输出的两个前像步长相同，真残差与全部标量数据不变。由 \(w_0=0\) 起，先取正号至首次达到 1，再取负号至首次降到 0，如此反复。每段有限，越界量趋零，故有界且至少有两个聚点。

**更小的端点反例。** 在 \(\mathbb R^2\) 取 \(S=\{0\}\times\mathbb R\)，\(a=t/\sqrt{1+t^2}\)，并令
\[
 J(u,w)=(-\operatorname{sgn}(u)a,\ w+h(t)),\qquad
 t=|u|,\qquad h(t)=\sqrt{t(t-a)}.
\]
零点处取恒等。\(t>1\) 时延拓 \(a=f(1)+t-1\)，\(h=h(1)\)。这是全域同胚，所以 \(F=J^{-1}-I\) 连续单值且 \(J_F=J\)。仍取 \(\lambda=1,\ell=1/2\)，在 \(t\le1\) 上有 \(\rho=s\ge t+a\ge2a\)，
\[
 D(t)=(t+a)a+h^2=t^2+a^2,\qquad
 2-D(t)/t^2=\frac{t^2}{1+t^2}.
\]
原门取 \(Q=\varphi=\sqrt{(3t^2+2a^2)/5}\)，仍在 \(z=2r\) 的中段取等。全域 \(U=H\) 且 \(0<t_0\le1\) 时 \(t_k=(t_0^{-2}+k)^{-1/2}\)，末坐标逃逸。这里“更小”只比较本节两个构造的维数。若只想说明把严格门直接换成非严格门的错误，一维 \(J=-I,\ F=-2I,\ S=\{0\},\lambda=1,\ell=1/2\) 已给 \(a=t,\ D=2t^2\) 的非驻定二周期。


## 5. 检验范围与既有结果

闭凸及正 reach 目标的相应平方根余量门已有 [C513](convex_target_integral_thresholds.md#dd2-convex-projection-threshold)。本页增加有限超平面位移引理、允许交叉与多值最近点的几何处理，以及 DD1 低支的方向估计。多面体描述是原模型的有限结构；只判断收敛无需计算常数 K，若要具体局部半径才需法向矩阵的奇异值界。真残差界、最近锚缺陷与允许根覆盖仍须对同一窗口认证。

完整证明由构造席提出，BOSS 和反驳席分别重建有限标签归纳、两支估计、有限前缀留域与完整反例纤维；[独立报告](../../runs/RUN-20261212-dd-checkable-convergence/reports/adversary.md)记录阅读范围。有限精确复算见 [代码](../../code/dd_checkable_convergence/README.md)。公开优先性、任意闭集、一般曲面和固定低支最优阈值未在本命题中认证。RUN 内一般函数证书和低支多步附录各保留原状态，不是本命题承重依赖。
