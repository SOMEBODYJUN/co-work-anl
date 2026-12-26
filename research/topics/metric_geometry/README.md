# 同一单调算子能否同时表示两个原近端步？

> 作者已终止此研究分支。下列 C530–C532 作为历史数学结果保留，不再作为目标一的主攻方向，也不继续谱推广、TP4 或四维共振。当前任务转为真正曲度量下的内在黎曼单调化及黎曼 PPA；允许近端几何随度量改变。

给定原算子 \(F\)，改变向量场的度量和改变预解式的坐标是两个问题。即使向量场在某个平坦度量下强单调，且每个单独的原近端步都能化成强单调预解式，两个不同步长仍可能无法共用同一个坐标与同一个目标算子。本页证明这种障碍的一个充要判据、一个取到边界的平面族和该族的二阶近似障碍。

**范围。** 这里要求目标算子 \(G\) 固定，物理步长不变。结论不排除同一距离下的共同下降估计，也不排除目标 \(G_t\) 随步长变化。平面族在障碍出现后仍可由原 PPA 全局线性收敛。本页涉及[目标一](../../ppa-studio/FOUNDATIONAL_GOALS.md#metric-geometry)的算法等价分支。任意曲率度量下一般单调化、一般多值图的逆向分类及一阶算法复杂度仍开放。

## 对象与等价关系

沿用 [D01](../../foundations.md#d01)，取 \(n\ge1\)，实欧氏空间 \(\mathbb R^n\)，完整图 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)。对 \(t>0\) 写
\[
 S_t(x)=x+tF(x),\qquad J_{tF}(p)=\{x:p\in S_t(x)\},\qquad
 r_F(x)=\inf_{v\in F(x)}\|v\|.
\]
空值的残差为 \(+\infty\)。图 \(G\) 单调指所有图点对满足
\(\langle y-y',w-w'\rangle\ge0\)。若不能真扩图且保持单调，就称极大单调。

**预解式的全域性。** 对极大单调 \(G\) 及 \(t>0\)，\(J_{tG}\) 处处为单点。为完整起见，令 \(p_i=y_i+tw_i,\ q_i=y_i-tw_i\)，\((y_i,w_i)\in\operatorname{gph}G\)。平方差恒等式给 \(\|q_i-q_j\|\le\|p_i-p_j\|\)，故 \(p_i\) 唯一确定 \(q_i\)，也唯一确定 \(y_i\)。若缺某个输入 \(p\)，每个非空有限子族都存在 \(q\) 同时满足 \(\|q-q_i\|\le\|p-p_i\|\)。事实上，取
\(\max_i(\|q-q_i\|^2-\|p-p_i\|^2)\) 的极小点。它在活跃 \(q_i\) 的凸包中，否则向最近凸包点移动可严格减小所有活跃项。写 \(q=\sum_i\alpha_i q_i\)，只取活跃点的凸组合，则极小值为
\[
 \tfrac12\sum_{i,j}\alpha_i\alpha_j
 (\|q_i-q_j\|^2-\|p_i-p_j\|^2)
 -\Big\|p-\sum_i\alpha_i p_i\Big\|^2\le0.
\]
极大单调图非空，固定其中一个闭球后，由紧性与有限交性质可同时满足全图约束。此时添加 \(((p+q)/2,(p-q)/(2t))\) 仍单调，违反极大性。

给定非空 \(T\subset(0,\infty)\)，称 \(C(T)\) 成立，若存在同一个全局 \(C^\infty\) 微分同胚 \(h:\mathbb R^n\to\mathbb R^n\) 和同一个欧氏极大单调关系 \(G\)，满足
\[
 h(J_{tF}(p))=J_{tG}(h(p))\qquad(p\in\mathbb R^n,\ t\in T).             \tag{1}
\]
左边为完整集合的像。交换逆图的两个坐标，并用 \(h\) 的双射性，得等价条件
\[
 h(S_t(x))=h(x)+tG(h(x))\qquad(x\in\mathbb R^n,\ t\in T).             \tag{2}
\]
因此 \(h(\operatorname{zer}F)=\operatorname{zer}G\)。步长任取于 \(T\) 时，每个初值、每步全部输出和迭代次数逐一对应。这里不计 \(h,h^{-1}\) 的实际实现开销，也不把两个算子的真残差视为相等。下文原场均为全域单值，此时 (2) 强制 \(G\) 也全域单值，但没有预先指定 \(G(h(x))=Dh(x)F(x)\)。

另一个问题固定原切向量 \(F(x)\)。若 \(h\) 为光滑全局微分同胚，拉回度量 \(g_x=Dh(x)^\top Dh(x)\) 下，\(h\) 是到欧氏空间的全局等距映射，故度量完备且平坦。沿从 \(x\) 到 \(y\) 的仿射参数化极短测地线 \(\gamma:[0,1]\to\mathbb R^n\)，端点配对差为
\[
 g_y(F(y),\dot\gamma(1))-g_x(F(x),\dot\gamma(0))
 =\langle Dh(y)F(y)-Dh(x)F(x),h(y)-h(x)\rangle .
\]
差非负即测地单调，差至少为 \(m\|h(y)-h(x)\|^2\) 即 \(m\)-强单调。切向量按微分推送，(2) 则约束实际离散位移。

<a id="metric-two-step-rigidity"></a>
## C530-v1 · 两步长仿射刚性

**定理。** 设 \(F:\mathbb R^n\to\mathbb R^n\) 连续，\(F(0)=0\)，在原点可微且 \(DF(0)=cI\)、\(c>0\)。假设有 \(m>0\) 使
\[
 \langle x,F(x)\rangle\ge m\|x\|^2 \qquad(x\in\mathbb R^n).
\]
对任意固定 \(0<\mu<\lambda\)，\(C(\{\mu,\lambda\})\) 等价于
\[
 \exists P=P^\top\succ0\quad
 (x-y)^\top P(F(x)-F(y))\ge0\qquad(x,y\in\mathbb R^n).                \tag{3}
\]
每个见证 \(h\) 都是仿射映射。若 (3) 成立，线性坐标可以同时用于所有正步长。

**证明。** 记 \(s=\mu/\lambda\in(0,1)\)。从 (2) 消去共同的 \(G(h(x))\)，得到
\[
 h(S_\mu x)=(1-s)h(x)+s h(S_\lambda x).                              \tag{4}
\]
以下先由 (4) 证明仿射性，只用 \(h\) 全域连续和原点附近光滑。

固定 \(t>0,z\in\mathbb R^n\)。取 \(R>\|z\|/(1+tm)\)，则在 \(\|x\|=R\) 上有 \(\langle x,S_t x-z\rangle>0\)。若闭球内无根，连续映射
\[
 x\longmapsto -R\,\frac{S_t x-z}{\|S_t x-z\|}
\]
把闭球映到其边界。Brouwer 不动点定理给一个球面不动点，此处上述内积为负，矛盾。故 \(S_t\) 满射。取 \(S_\lambda x=z\) 的任一根，由原点配对及 \(S_\mu x=(1-s)x+sz\) 得
\[
 \|x\|\le q\|z\|,\qquad \|S_\mu x\|\le b\|z\|,\qquad
 q=(1+\lambda m)^{-1}<1,\quad b=(1-s)q+s<1.                           \tag{5}
\]

令 \(w(x)=h(x)-h(0)-Dh(0)x\)。每个仿射映射都满足 (4)，故 \(w\) 也满足。若其 Taylor 展开有最低阶非零齐次项 \(H_j\)，则 \(j\ge2\)。用 \(\epsilon x\) 代入 (4)，由 \(S_t(\epsilon x)=\epsilon(1+tc)x+o(\epsilon)\) 得
\[
 \big[(1+\mu c)^j-(1-s)-s(1+\lambda c)^j\big]H_j(x)=0 .
\]
括号严格为负，因为 \(1+\mu c=(1-s)+s(1+\lambda c)\) 且正半轴上的 \(j\) 次幂严格凸。因此所有阶系数为零。

为排除 Taylor 系数全零的非零光滑函数，取整数 \(K\ge2\) 使 \(b^K+(1-s)q^K<s\)。对任意 \(R>0\)，Taylor 余项及连续性给
\[
 D_R=\sup_{0<\|z\|\le R}\frac{\|w(z)\|}{\|z\|^K}<\infty .
\]
在每个 \(z\) 处取 (5) 的根，由 (4) 得
\(s\|w(z)\|\le D_R[b^K+(1-s)q^K]\|z\|^K\)。
取上确界即得 \(D_R=0\)。故 \(h(x)=Ax+b_0\) 且 \(A\) 可逆。由 (2)，\(G(h(x))=AF(x)\)，单调性给 (3) 中的 \(P=A^\top A\)。

反向取 \(A=P^{1/2}\)，\(h(x)=Ax\)，定义 \(G(Ax)=AF(x)\)。由 (3) 得单调性，由 \(S_t\) 满射得 \(I+tG\) 满射。若 \((y,v)\) 与 \(G\) 全图单调相关，选 \(u\) 使 \(u+tG(u)=y+tv\)。则
\[
 0\le\langle y-u,v-G(u)\rangle=-t\|v-G(u)\|^2,
\]
故 \((y,v)\) 已在图中，得到极大性。(2) 对所有 \(t>0\) 成立。证毕。

<a id="metric-sharp-separation"></a>
## C531-v1 · 平坦度量、单独一步与共用两步的精确分离

令 \(R(x_1,x_2)=(-x_2,x_1)\)，\(Q(\theta)=\exp(\theta R)\)，\(r=\|x\|\)。对 \(a\in\mathbb R\) 取
\[
 F_a(x)=x+\omega(r)Rx,\qquad \omega(r)=\frac{ar^2}{1+r^2}.           \tag{6}
\]

**定理。** 对所有 \(a\)，原切向量场 \(F_a\) 均可在一个完备、平坦、一致椭圆的光滑度量下成为 1-强单调场。对每个单独的 \(t>0\)，\(C(\{t\})\) 成立，目标可取 1-强单调，坐标及其逆映射的全局 Lipschitz 常数均可界为 \(1+4|a|\)。对每个含两个不同正步长的集合 \(T\)，则
\[
                  C(T)\quad\Longleftrightarrow\quad |a|\le4.          \tag{7}
\]
对任意 \(a,x_0\) 和任意正步长序列 \((t_j)_{j\ge0}\)，完整原 PPA 每步唯一，且
\[
 \|x_k\|\le\|x_0\|\prod_{j=0}^{k-1}(1+t_j)^{-1},
 \qquad r_{F_a}(x_k)=\sqrt{1+\omega(\|x_k\|)^2}\,\|x_k\| .           \tag{8}
\]
若 \(\sum_j\log(1+t_j)=\infty\)，则 \(x_k\) 收敛至唯一零点 0。固定正步长时得到全局线性收敛。

**证明。** 先取 \(\phi(r)=-\frac a2\log(1+r^2)\) 及 \(h_0(x)=Q(\phi(r))x\)。它保持半径，逆映射反转角度，二者在原点也光滑。在径向、切向正交基下，去掉旋转后的微分为
\[
 \begin{pmatrix}1&0\\ r\phi'(r)&1\end{pmatrix}
 =\begin{pmatrix}1&0\\-\omega(r)&1\end{pmatrix}.
\]
正逆导数范数均不超过 \(1+|a|\)，故拉回度量一致椭圆。微分将径向、切向分量为 \((r,r\omega(r))\) 的场推为 \(Dh_0(x)F_a(x)=h_0(x)\)。端点配对差恰等于平方测地距离。

固定 \(t>0\)，原正向图可写成
\[
 S_t x=\rho_t(r)Q(\beta_t(r))x,\qquad
 \rho_t(r)=\sqrt{(1+t)^2+t^2\omega(r)^2},\quad
 \beta_t(r)=\arctan\frac{t\omega(r)}{1+t}.
\]
因 \(\omega\omega'\ge0\)，半径映射 \(f_t(r)=r\rho_t(r)\) 的导数至少为 \(1+t\)，将 \([0,\infty)\) 双射到自身。角度可唯一反转，原点处 \(DS_t(0)=(1+t)I\)，故 \(S_t\) 是全局光滑微分同胚。从 \(f_t(r)\ge(1+t)r\) 逐步归纳给出 (8) 的距离界。残差式由 \(x\perp Rx\) 得到，同样有 \(\langle x,F_a(x)\rangle=\|x\|^2\)。

现在为这一固定步长取 \(u=f_t^{-1}\)，定义
\[
 \gamma(r)=-\sum_{j=1}^\infty\beta_t(u^j(r)),\qquad
 h_t(x)=Q(\gamma(r))x .
\]
由 \(u^j(r)\le r(1+t)^{-j}\) 与 \(\beta_t(r)=O(r^2)\) 得局部一致收敛。原点附近 \(f_t,\beta_t\) 分别有奇、偶解析延拓，\(u\) 是奇解析逆且 \(u'(0)=(1+t)^{-1}\)。在充分小的复圆盘上 \(|u(z)|\le c|z|\) 对某 \(c<1\) 成立。故级数在此盘内正规收敛，得到偶解析函数，\(\gamma(\|x\|)\) 在原点是 \(\|x\|^2\) 的解析函数。任意正半径经有限次 \(u\) 迭代进入小盘，其邻域上以有限前缀接解析尾项，故 \(h_t\) 全局光滑，逆映射仍由反转角度得到。

移位求和给 \(\gamma(f_t(r))=\gamma(r)-\beta_t(r)\)，因而
\[
 h_t(S_t x)=\rho_t(r)h_t(x),\qquad
 G_t(y)=\frac{\rho_t(\|y\|)-1}{t}y
\]
满足 (2)。\(DG_t\) 的切向特征值为 \((\rho_t-1)/t\ge1\)，径向特征值再增加 \(r\rho_t'/t\ge0\)，原点导数为 \(I\)。沿线段积分得 1-强单调，\(I+tG_t\) 满射给极大性。这里 \(h_t,G_t\) 均可依赖所选步长。

这些单步坐标可统一控制。令 \(\alpha=1+t,\ s_j=u^j(r)\)，则 \(f_t'\ge f_t/r\) 给 \(s u'(s)\le u(s)\)，从而 \(r(u^j)'(r)\le s_j\)。由角函数公式，
\[
 s|\beta_t'(s)|\le\frac{2t|a|}{\alpha}\min(s^2,s^{-2}),\qquad
 s_{j+1}\le s_j/\alpha .
\]
在 \(s_j>1\) 的部分反向求和，在 \(s_j\le1\) 的部分正向求和，两个几何和各至多为 \((1-\alpha^{-2})^{-1}\)。利用局部解析尾项逐项求导即得 \(|r\gamma'(r)|\le4t|a|/(\alpha(1-\alpha^{-2}))\le4|a|\)。与 \(h_0\) 同样的剪切计算给出正逆映射的 Lipschitz 界。

最后，对 \(r>0\)，在 \(e_r=x/r,e_\theta=Re_r\) 中有
\[
 DF_a(x)=
 \begin{pmatrix}1&-\omega\\ \omega+d&1\end{pmatrix},\qquad
 d=r\omega'(r)=\frac{2ar^2}{(1+r^2)^2}.
\]
场全局 Lipschitz 且 \(DF_a(0)=I\)。导数对称部的最小特征值为 \(1-|d|/2\)，全域下确界 \(1-|a|/4\) 在 \(r=1\) 达到。可微场单调时取方向差商得导数对称部半正定，反向沿线段积分即可。因此欧氏单调当且仅当 \(|a|\le4\)。若 (3) 对某个 \(P\) 成立，由 \(F_a(Rx)=RF_a(x)\)，则 \(R^\top PR\) 也可行，二者之和为 \(\operatorname{tr}(P)I\)。故 (3) 与欧氏单调等价。应用 C530-v1 得 (7)，等号端点包含在内。证毕。

<a id="metric-second-order-obstruction"></a>
## C532-v1 · 同一目标的二阶近似障碍

**定理。** 对 (6) 的同一场，以下条件等价于 \(|a|\le4\)。存在全局 \(C^2\) 微分同胚 \(h\)、固定欧氏极大单调关系 \(G\) 和同一正序列 \(t_j\downarrow0\)，对每个固定 \(p\in\mathbb R^2\) 均有
\[
 h(J_{t_jF_a}p)-J_{t_jG}(h(p))=o(t_j^2).                            \tag{9}
\]
此处比较坐标空间中的输出，误差为逐点小阶。对所有 \(a\)，取 C531-v1 的 \(h_0\) 和 \(G=I\)，则对所有 \(p\in\mathbb R^2,\ t>0\) 有
\[
 \|h_0(J_{tF_a}p)-J_{tI}(h_0(p))\|\le C_a\frac{t^2}{(1+t)^2}\|p\|                 \tag{10}
\]
其中 \(C_a=(3|a|+a^2)(1+a^2)/2\)，未声称系数最优。因此在 \(|a|>4\) 时，该统一目标合同下的二阶大 \(O\) 不能改为对所有输入成立的小 \(o\)。

**证明。** 当 \(|a|\le4\)，取 \(h=I,\ G=F_a\) 即可。设 (9) 成立，以下 \(t\) 沿指定序列，记 \(F=F_a,\ u=J_{tF}p,\ z=J_{tG}h(p)\)。由 (8)，\(\|u\|\le\|p\|\)，而 \(p-u=tF(u)\)，故 \(u\to p\)。由 (9)，\(z\to h(p)\)，且
\[
 \frac{h(p)-z}{t}=\frac{h(p)-h(u)}{t}+o(t)
       \longrightarrow Dh(p)F(p).
\]
极大单调图是闭的，因为图点序列的极限与全图单调相关。故 \(H(h(p))=Dh(p)F(p)\) 是 \(G\) 的全域 \(C^1\) 选择。任取 \(w\in G(y)\)，分别和 \(H(y+\epsilon v)\)、\(H(y-\epsilon v)\) 作单调比较，令 \(\epsilon\downarrow0\) 得 \(\langle w-H(y),v\rangle=0\) 对一切 \(v\) 成立。于是 \(G=H\)。

在 \(u\) 处对 \(h(p)=h(u+tF(u))\) 作二阶展开，并用 \(h(p)=z+tH(z)\)，得到
\[
 h(u)-z=t\big(H(z)-H(h(u))\big)
          -\tfrac12 t^2 D^2h(u)[F(u),F(u)]+o(t^2).
\]
由于 \(H\) 局部 Lipschitz，右侧第一项由 (9) 为 \(o(t^3)\)。除以 \(t^2\) 并取极限即得
\[
                      D^2h(p)[F(p),F(p)]=0\qquad(\forall p).         \tag{11}
\]

令 \(w\) 为 \(h(x)-h(0)-Dh(0)x\) 的任一分量。用极坐标表示 \(w=w(r,\theta)\)。正交径向和切向基下，Hessian 的三个分量为 \(w_{rr}\)、\(w_{r\theta}/r-w_\theta/r^2\)、\(w_r/r+w_{\theta\theta}/r^2\)。因而 (11) 给
\[
 r^2w_{rr}+2\omega(rw_{r\theta}-w_\theta)
       +\omega^2(rw_r+w_{\theta\theta})=0\qquad(r>0).
\]
对每个 \(k\in\mathbb Z\)，令 \(u_k(r)=(2\pi)^{-1}\int_0^{2\pi}w(r,\theta)e^{-ik\theta}\,d\theta\)。由 \(C^2\) 正则性，可在积分下求径向导数并对角变量分部积分，得到
\[
 r^2u_k''+(2ik\omega+\omega^2)r u_k'
                -(2ik\omega+k^2\omega^2)u_k=0 .
\]
除以 \(r^2\) 后，因 \(\omega=ar^2/(1+r^2)\)，系数连续延至 \(0\)。去掉仿射项后 \(w=O(r^2)\)、\(w_r=O(r)\) 一致于角度，且沿各固定方向的二阶导数连续到原点，故 \(u_k(0)=u_k'(0)=0\)。线性常微分方程初值唯一性给 \(u_k\equiv0\)。每个半径上连续圆周函数的 Fourier 系数全零，用三角多项式一致逼近其复共轭再积分得平方模积分为零，所以 \(w=0\)。于是 \(h(x)=Ax+b\)，\(G(h(x))=AF(x)\)。单调性给 (3)，由 C531-v1 必有 \(|a|\le4\)。

最后证明 (10)。令 \(\theta(x)=-a\log(1+\|x\|^2)/2\)。当 \(x\ne0\) 时，\(\|D\theta(x)\|\le|a|/\|x\|\)，且
\[
 D^2\theta(x)=-\frac{aI}{1+\|x\|^2}
             +\frac{2axx^\top}{(1+\|x\|^2)^2},
 \qquad \|D^2\theta(x)\|\le \frac{|a|}{1+\|x\|^2}.
\]
对 \(h_0(x)=Q(\theta(x))x\) 求两次导数，得到
\[
 \|D^2h_0(x)\|\le 2\|D\theta(x)\|
       +\|x\|(\|D^2\theta(x)\|+\|D\theta(x)\|^2)
 \le \frac{3|a|+a^2}{\|x\|}.
\]
任取 \(t>0,\ u=J_{tF}p\)。若 \(u=0\) 则 \(p=0\)，(10) 成立。否则沿线段 \(u+sF(u)\)、\(0\le s\le t\)，半径至少为 \(\|u\|\)。由 Taylor 积分余项、\(Dh_0(u)F(u)=h_0(u)\) 和 \(\|F(u)\|^2\le(1+a^2)\|u\|^2\) 得
\[
 \|h_0(p)-(1+t)h_0(u)\|\le C_a t^2\|u\|.
\]
除以 \(1+t\)，再用 \(\|u\|\le\|p\|/(1+t)\) 得 (10)。证毕。

## 与已知结果的界线

Kvalheim、Revzen 的 [arXiv:1911.11996v4](https://arxiv.org/pdf/1911.11996) 第 6 页定义 1、2 及第 11 页命题 2、式 (20)，已在双曲吸引不动点的整个吸引域上给出非共振条件下的光滑线性化。对 (6)，分别取固定 \(t\) 的离散微分同胚 \(J_{tF_a}\) 和连续流 \(\dot x=-F_a(x)\)。前者由 (8) 全域吸引，后者全局 Lipschitz 且 \(\dot r=-r\)，双侧完备、全域吸引。时一微分均为 \(qI\)，前者 \(q=(1+t)^{-1}\)，后者 \(q=e^{-1}\)。谱展宽为 1，且 \(q^j\ne q\) 对所有整数 \(j\ge2\) 成立。因此该命题的光滑版本已分别给出单步共轭到 \(J_{tI}\) 及连续场共轭到 \(\dot z=-z\)。这些存在性本身不作为新颖性主张。

McLachlan 等的 [arXiv:1409.1019](https://arxiv.org/pdf/1409.1019) 第 4–6 页定义 2.1–2.3、定理 2.4 用各维积分器对仿射映射的等变性刻画 B-series。McLachlan、Stern 的 [arXiv:2111.10042](https://arxiv.org/pdf/2111.10042) 第 4 页 §2.2 已讨论非线性映射下的强等变性。这里固定一个原场，从两个实际步长或二阶误差约束反推未知坐标必须仿射，目标可为非线性极大单调关系。这些反向断言没有从上述定理的条件直接得到。此比较限于所核版本，不认证全球优先权。

[一手定理查新对照表](../../runs/RUN-20261226-metric-geometry-direction/reports/cross_prior_art.md)、[独立重构与量词核验](../../runs/RUN-20261226-metric-geometry-direction/reports/cross_constructor.md)及[符号与数值复算](../../runs/RUN-20261226-metric-geometry-direction/artifacts/adversary_checks.output.txt)保留在本轮 RUN。复算只检验具体代数与实例，普遍结论由本页证明给出。
