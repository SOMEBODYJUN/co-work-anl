# 闭凸目标上的 DD2 点收敛与有限长度

<a id="dd2-convex-projection-threshold"></a>
## C513-v1 · 同一距离递推上的两个级数

近端迭代靠近一个多点零集时，法向分量可以反复转动。为了保证点收敛，只需控制最近点沿零集的移动。下面在固定的 DD2 数据下分别求出最近点轨道与原轨道的最坏长度。即使缺陷无限接近降距临界值，两种长度也可用同一次标量迭代判定。临界余量本身可以振荡。

### 1. 数据、量词与主结论

固定 \(\lambda,R>0\)。取严格递增同胚 \(\psi:[0,\infty)\to[0,\infty)\)，以及连续非减的 \(D:[0,R]\to[0,\infty)\)，\(D(0)=0\)。定义
\[
 g(t)=\lambda\psi^{-1}(t),\qquad G(t)=t^2+g(t)^2,\qquad
 E(t)=t^2+2D(t),\qquad \delta(t)=G(t)-E(t).
\]
本页假设
\[
 0<g(t)\le 2t,\qquad \delta(t)=g(t)^2-2D(t)>0
 \quad(0<t\le R).
 \tag{CP1}
\]
这里 \(\delta\) 表示平方量，[C482](index_quotient.md#dd2-compensation-quotient) 所用的加性余量等于 \(\delta/2\)。另记
\(\mu=G^{-1}\circ E\)。由 (CP1)，\(\mu\) 连续严格递增，\(\mu(0)=0\)，且 \(0<\mu(t)<t\) 对所有正尺度成立。

令 \(H\) 为有限维欧氏空间，\(F:H\rightrightarrows H\)，\(S\subseteq\operatorname{zer}F\) 非空闭凸，记 \(P=P_S\)、\(d(x)=\|x-Px\|\)。对每个 \(d(x)\le R\) 的输入，假设允许关系 \(\mathcal J(x)\) 非空，且每个 \(y\in\mathcal J(x)\) 满足
\[
 \begin{gathered}
 x-y\in\lambda F(y),\qquad
 t=d(x),\quad a=d(y),\quad s=\|x-y\|,\quad j=\|Px-Py\|,\\
 a\le\psi(r_F(y)),\qquad r_F(y)=\inf_{v\in F(y)}\|v\|,
 \qquad \langle x-y,y-Px\rangle\ge-D(t).
 \end{gathered}
 \tag{CP2}
\]
这沿用 [DD2 的原图量词](core.md#dd2-main-theorem)。每步只在输入最近点检验内积，真残差取完整纤维的下确界。这里的函数假设允许使用普通逆，不涉及非单调原模的逆运算。若另给下降目标 \(\varphi\)，以下反向例适用于 \(\mu\le\varphi<\mathrm{id}\) 的正尺度，零处取零。若用更小的目标筛选轨道，须重做必要性论证。

对给定 \(t\in[0,R]\)，取 \(r_0=t,\ r_{n+1}=\mu(r_n)\)，置
\[
 K(t)=\sum_{n\ge1}\sqrt{\delta(r_n)},\qquad
 W(t)=\sum_{n\ge1}g(r_n).
 \tag{CP3}
\]
两个和都从 \(n=1\) 开始，允许 \(+\infty\)。考虑所有满足上述条件的 \(H,F,S,\mathcal J\) 和初距至多 \(R\) 的全部轨道。用 \(x_k\) 表示轨道，\(t_k=d(x_k)\)。

**定理。** 每条轨道均有 \(t_{k+1}\le\mu(t_k)\) 和 \(t_k\to0\)。下表每行的两个条件等价。

| 统一结论 | 充要条件 |
| --- | --- |
| 每条轨道都收敛到 \(S\) 中一点 | \(K(R)<\infty\) |
| 每条投影轨道都满足 \(\sum_k\|Px_{k+1}-Px_k\|<\infty\) | \(K(R)<\infty\) |
| 每条原轨道都满足 \(\sum_k\|x_{k+1}-x_k\|<\infty\) | \(W(R)<\infty\) |

同一个级数在正初距上要么处处有限，要么处处发散。最坏原轨道总长恰为 \(W(t)\)。若 \(V(t)\) 表示初距恰为 \(t\) 时的最坏投影总长，则
\[
 \frac{K(t)}{2\sqrt6}\ \le\ V(t)\ \le\ K(t).
 \tag{CP4}
\]
下面给出 \(V\) 的准确递推。有限时，任意轨道满足
\[
 \sum_{i\ge k}\|Px_{i+1}-Px_i\|\le V(t_k),\qquad
 \|x_k-x_\infty\|\le t_k+V(t_k).
 \tag{CP5}
\]
仿射目标类的最坏点误差恰为 \(\sqrt{t^2+V(t)^2}\)。对一般闭凸目标，这个数给出类上最坏点误差的下界，(CP5) 给出上界。

全部必要性结论在 \(H=\mathbb R^3\)、同一条仿射零线、连续单值 \(F\)、\(I+\lambda F\) 为全域同胚且使用完整近端时仍成立。若 \(K(R)=\infty\)，存在这样的一个固定算子具有有界不收敛轨道。上述必要条件量化整个数据类。单个给定算子可以有更好的结论。

<a id="dd2-projection-bellman"></a>
### 2. 精确的投影位移与最坏投影尾长

写 \(p=Px,\ q=Py,\ n=x-p,\ m=y-q\)。凸投影满足
\(\langle n,q-p\rangle\le0,\ \langle m,p-q\rangle\le0\)，这是分别沿 \(p,q\) 之间的线段求距离平方的单侧导数。于是
\[
 \|y-p\|^2\ge a^2+j^2,\qquad
 s^2=\|n-m+p-q\|^2\ge (t-a)^2+j^2.
\]
另有 \(g(a)\le\lambda r_F(y)\le s\)，而同一输入锚的平方展开给 \(s^2+\|y-p\|^2\le E(t)\)。合并得
\[
 \begin{split}
 &0\le a\le\mu(t),\qquad 0\le j\le L(t,a),\\
 &L(t,a)^2=\min\{E(t)-G(a),\ a(t-a)+D(t)\}.
 \end{split}
 \tag{CP6}
\]
这里先用全域定义的 \(G\) 得到 \(G(a)\le E(t)\)，因此每个允许输出都满足 \(a\le\mu(t)\le R\)，再对输出使用 (CP1)。第一项保留真残差，第二项保留两个法向向量之差的下界。零输入强制 \(s=0\)。正输入严格降距，\(\mu^{\circ k}(R)\downarrow0\)，故距离窗不变且每一步可以续接。

**同一完整图实现所有链。** 取 \(\mathbb R^2\times\mathbb R\) 和固定直线 \(S=\{0\}\times\mathbb R\)，以下依次写法向、切向坐标。给定任何符合 (CP6) 的 \(t,a,j\)，从任意法向长度 \(t\) 的点出发，令切向位移等于 \(j\) 或 \(-j\)，法向末长为 \(a\)，两个法向向量的差长取
\[
 b=\sqrt{\max\{(t-a)^2,\ g(a)^2-j^2\}} .
 \tag{CP7}
\]
由 \(g(a)\le2a\le t+a\) 有 \(t-a\le b\le t+a\)，故平面三角形存在。若 \(a=0\)，直接取末法向为零。此时以及 \(a>0\) 时均有
\[
 s^2=\max\{(t-a)^2+j^2,\ g(a)^2\},\qquad
 \|y-p\|^2=a^2+j^2.
\]
因此 (CP6) 同时保证 \(s\ge g(a)\) 和锚条件。这个构造对起点在零线上的投影位置和法向方向都没有限制，可以逐步接续。

在全域投影图上并入所有满足 \(t\le R,\ s\ge g(a),\ \langle x-y,y-Px\rangle\ge-D(t)\) 的边，称所得关系为 \(J\)。定义
\(F(y)=\{(x-y)/\lambda:y\in J(x)\}\)。两部分都闭，反代是图坐标的线性同胚，故 \(F\) 闭图且 \(J_{\lambda F}=J\) 全域非空。只有零线上的点能是固定点。正距离输出不可能来自投影底图，故其**全部**前像满足 \(s\ge g(a)\)，取下确界即得真残差界。零线上的输出有零残差，投影边本身锚积为零。未作输出的点允许 \(F\) 取空值，§4 另给连续且处处有值的实现。

**递推与准确性。** 令
\[
 V_0(t)=0,\qquad V_{N+1}(t)=
    \max_{0\le a\le\mu(t)}\{L(t,a)+V_N(a)\},\qquad
 V(t)=\lim_{N\to\infty}V_N(t).
 \tag{CP8}
\]
以 \(a=\theta\mu(t)\)，\(0\le\theta\le1\) 参数化可见每个 \(V_N\) 连续且最大值达到。由 (CP6) 和同一完整图的实现，\(V_N\) 正是最坏 \(N\) 步投影长度。任意有限链可以最后投影入 \(S\) 并驻定，故其极限 \(V\) 正是最坏总长的上确界。\(V_N\) 随 \(N\) 非减。对固定 \(a\)，\(L(t,a)\) 随可行的 \(t\) 非减，\(\mu\) 保序，所以 \(V_N,V\) 对 \(t\) 也非减。若有非负函数 \(B\) 满足 \(B(t)\ge L(t,a)+B(a)\) 对全部可行的 \(t,a\) 成立，归纳即得 \(B\ge V\)。反之固定首步再让 \(N\to\infty\) 可知 \(V\) 自身满足该不等式。

<a id="dd2-projection-series"></a>
### 3. 无需余量单调性的级数判据

对任意 \(t>0\)，把 \((0,t]\) 分成 \((r_{n+1},r_n]\)。考虑一条从 \(t\) 开始的标量可行链。若一步的起距 \(u\) 在第 \(n\) 区间，末距 \(a>0\) 在第 \(m\) 区间，则 \(a\le\mu(u)\le r_{n+1}\)，故 \(m>n\)。由 \(G(r_{i+1})=E(r_i)\)，
\[
 \begin{split}
 L(u,a)^2&\le E(u)-G(a)\le E(r_n)-E(r_m)\\
 &=\sum_{\ell=n+1}^{m}\delta(r_\ell).
 \end{split}
 \tag{CP9}
\]
末距为零时取 \(m=\infty\)，余步位移为零。开平方后以各项平方根之和作上界，相邻步使用的下标区间不相交。这证明 \(V(t)\le K(t)\)。

反向令 \(u=r_n,\ a=r_{n+2}\)。由于 \(G(v)\le5v^2\)，\(G(\mu(v))=E(v)\ge v^2\)，有 \(a\ge u/5\)。这时 (CP6) 的第一项恰为 \(\delta(r_{n+1})\)，第二项满足
\[
 a(u-a)+D(u)\ \ge\ \frac{u^2-a^2+2D(u)}6
 \ \ge\ \frac{\delta(r_{n+1})}6.
\]
依次取 \(r_0,r_2,r_4,\ldots\) 得到 \(K\) 中奇数项之和的 \(1/\sqrt6\) 倍作为下界。先从 \(r_0\) 到 \(r_1\) 再取 \(r_3,r_5,\ldots\) 得到偶数项的同样下界。取两者较大值便得 (CP4)。

若某个 \(t_*>0\) 有 \(V(t_*)<\infty\)，取 \(\mu^{\circ N}(R)\le t_*\)，则 \(V(R)\le N\max L+V(t_*)<\infty\)，最大值取遍 (CP6) 的紧定义域。结合 (CP4)，\(K,V\) 的敛散与正初距无关。有限时
\[
 0\le V(t)-V_N(t)\le V(\mu^{\circ N}(t))
 \le V(\mu^{\circ N}(R))\le K(\mu^{\circ N}(R))\longrightarrow0 .
 \tag{CP10}
\]
最右端是同一收敛级数的余项。故 \(V\) 连续且 \(V(0)=0\)。将 (CP8) 取一致极限，得 \(V(t)=\max_{0\le a\le\mu(t)}\{L(t,a)+V(a)\}\)。逐次取最大点，余项由 (CP10) 趋零，故有一条无限链达到总长 \(V(t)\)。

投影长度有限时，\(Px_k\) 是 Cauchy 列。由 \(t_k\to0\) 和 \(S\) 闭，得到 \(x_k\to x_\infty\in S\) 与 (CP5)。若 \(S\) 仿射，则 \(x_k-Px_k\) 和 \(Px_k-x_\infty\) 正交，点误差至多 \(\sqrt{t_k^2+V(t_k)^2}\)。在达到 \(V(t)\) 的链上使全部切向位移同向，即在初距 \(t\) 达到此界。一般凸投影只给 \(\langle x_k-Px_k,Px_k-x_\infty\rangle\ge0\)，不能凭此作同样的正交分解。

<a id="dd2-projection-homeomorphic"></a>
### 4. 处处单值的原算子、完整近端与有界反例

先给一个通用实现。仍在 \(\mathbb R^2\times\mathbb R\) 的同一零线上，取连续严格递增的 \(f:[0,R]\to[0,R]\)，满足 \(f(0)=0,\ 0<f(t)\le\mu(t)\) 于正尺度。再取连续的有符号位移 \(l\)，使 \(|l(t)|\le L(t,f(t))\)。令 \(a=f(t),\ j=|l(t)|\)，按 (CP7) 定义 \(b\)。对 \(t>0\) 取
\[
 \alpha(t)=\arccos\frac{t^2+a^2-b^2}{2ta},\qquad
 T(z,w)=\left(\frac{f(t)}t\,\mathcal R_{\alpha(t)}z,\ w+l(t)\right),
 \quad t=\|z\|,
 \tag{CP11}
\]
其中 \(\mathcal R_\alpha\) 为法平面旋转。因 \(g(a)\le2a<t+a\)，有 \(b<t+a\)，故 \(0\le\alpha(t)<\pi\)。在零线上取恒等映射。在 \(t>R\) 取 \(f(t)=f(R)+t-R\)，角和有符号位移均取 \(R\) 处的值。

\(f\) 延拓成全半轴同胚，反求 \(t\) 后反向旋转、平移就得 \(T^{-1}\)。零处由 \(f(t)\to0,\ l(t)\to0\) 保证两向连续，无需角度或位移符号有极限。因此
\[
 F(y)=\frac{T^{-1}(y)-y}{\lambda}
 \tag{CP12}
\]
连续单值，\(I+\lambda F=T^{-1}\) 为全域同胚，完整 \(J_{\lambda F}=T\)。所有正尺度满足 \(f(t)<t\)，故零集恰为指定直线。对每个窗内输入，按 (CP7) 有 \(s\ge g(a)\)，此处 \(r_F(y)=s/\lambda\) 由单值性成立，且锚条件由 (CP6) 保证。

这些实现还满足 [DD3 的整段同伦有界性](global_proximal_solvability.md#dd3-global-coverage)。对任意 \(y=T(x)\)，\(0<\nu\le\lambda\)，有 \(y+\nu F(y)=(1-\theta)y+\theta x\)，其中 \(\theta=\nu/\lambda\)。当 \(t>R\) 时，将其法向分量投向两条单位法向的角平分线，得其到零线的距离至少为 \(f(t)\cos(\alpha(R)/2)\)。故该距离有界时，\(t\) 跨 \(\nu\) 一致有界，\(\|x-y\|\le t+f(t)+|l(t)|\) 也一致有界。对同伦输入的最近点 \(p_\nu\)，\(\|y-p_\nu\|\le d(y+\nu F(y))+\|x-y\|\)。内积负部因此在有界距离窗上一致有界。完整输出存在性已由显式逆得到，此处只核相容性。

**有限侧的达到性。** 固定正初距，取 §3 中达到 \(V\) 的一条链 \(u_0,u_1,\ldots\)。其正输入不会一步进入零。事实上 \(L(u,0)^2=D(u)\)，而充分小的 \(a>0\) 使 (CP6) 中的两项都严格大于 \(D(u)\)，且 \(V(a)\ge0=V(0)\)。所以 \(u_i\) 严格递减到零。令
\[
 h(u_i)=\mu^{-1}(u_{i+1})\le u_i,\qquad h(0)=0.
\]
在相邻节点间作线性插值，若 \(u_0<R\) 则再连到 \((R,R)\)。节点纵坐标严格保序，故 \(h\) 连续严格递增且 \(h(t)\le t\)。用 \(f=\mu\circ h\) 和 \(l(t)=L(t,f(t))\) 代入 (CP11)，同一个 \(T\) 就实现整条最优链及同向位移，达到投影长度和仿射点误差。这里的 \(T\) 可依给定初距而选。

**发散侧的有界不收敛。** 令 \(r_0=R\)。若 \(K(R)=\infty\)，§3 的奇、偶两列至少有一列发散。取 \(f=\mu^{\circ2}\)，从 \(u_0=r_0\) 或 \(r_1\) 开始，令 \(u_{i+1}=f(u_i)\)，使
\[
 J_i=L(u_i,u_{i+1})\longrightarrow0,\qquad \sum_i J_i=\infty .
\]
从切向坐标 \(0\) 起，先累加 \(+J_i\) 直到首次达到或超过 \(1\)，再累加 \(-J_i\) 直到首次达到或低于 \(-1\)，如此往复。每段都有限，越界量趋零，故切向坐标有界且至少有两个不同聚点。记相应符号为 \(c_i\)。在相邻 \(u_i\) 间对 \(c(u_i)=c_i\) 作线性插值，在 \([u_0,R]\) 取 \(c_0\)，置
\[
 l(t)=c(t)L(t,f(t))\quad(t>0),\qquad l(0)=0.
 \tag{CP13}
\]
因 \(|c|\le1\) 且 \(L(t,f(t))\to0\)，\(l\) 在零处连续。(CP11)–(CP12) 给定了一个固定的连续原算子。轨道上的符号由输入半径唯一决定，全部近端输出都唯一。由此得到有界、距离归零、步长趋零而不点收敛的实例。任何足够晚的轨道尾部仍不收敛，故同一算子在任意小的正距离窗都有反例。这就证明表中前两行的必要性。

<a id="dd2-projection-length"></a>
### 5. 原轨道的准确长度

这里补出 [C472](functional_power_recovery.md#general-monotone-defect-exact-tail) 在 (CP1) 内的证明。因为 \(g(\mu(t))\le2\mu(t)<t+\mu(t)\)，且
\(g(\mu(t))^2=t^2+2D(t)-\mu(t)^2\)，长度 \(g(\mu(t))\) 可由纯法向运动达到。本节只需要平方能量这一支，统一下降目标可取 \(\varphi=\mu\)。

写 \(\ell(t)=g(\mu(t))\)。从 \(W(t)=\sum_{i\ge0}\ell(\mu^{\circ i}(t))\) 可见 \(W\) 非减。若某个正初距有有限和，则从 \(R\) 经有限步即可到其下，故 \(W(R)<\infty\)。此时级数一致收敛，\(W\) 在零处连续。取 \(r\ge a\ge0,\ r>0\)，分别从 \(r,a\) 迭代 \(\mu\) 得 \(r_i,a_i\)。由 \(D\) 非减，
\[
 \ell(r_i)^2-\ell(a_i)^2
 \ge (r_i^2-a_i^2)-(r_{i+1}^2-a_{i+1}^2).
\]
左端不超过 \(2\ell(r)(\ell(r_i)-\ell(a_i))\)。求和得 \(W(r)-W(a)\ge(r^2-a^2)/(2\ell(r))\)。对实际边取 \(r=\mu(t)\)，则
\[
 s^2\le E(t)-a^2=\ell(t)^2+r^2-a^2,\qquad
 s-\ell(t)\le\frac{r^2-a^2}{2\ell(t)}\le W(r)-W(a).
\]
所以 \(s\le W(t)-W(a)\)，求和即得实际长度上界。零输入另由驻定处理。

在 (CP11) 中取 \(f=\mu,\ l=0\)。由
\(g(\mu(t))^2\ge t^2-\mu(t)^2\ge(t-\mu(t))^2\)，(CP7) 使每步 \(s=\ell(t)\)。这一个完整同胚对每个正初距同时达到 \(W(t)\)，包括 \(+\infty\) 的情形，且投影恒定。这证明表中第三行，也说明无限原长度可以伴随点收敛。

<a id="dd2-projection-integrals"></a>
### 6. 积分形式与临界例

**只加 \(\delta\) 非减。** 令
\[
 I(t)=\int_{(0,t]}\frac{dE(u)}{2\sqrt{\delta(u)}}.
\]
以下 Stieltjes 积分先在正的紧子区间上计算，再取非负的零端极限。有
\[
 \frac45 I(t)\le V(t)\le I(t)+\sqrt{\delta(t)}.
 \tag{CP14}
\]
事实上 \(G(t)-G(a)\ge\delta(t)+j^2\ge2j\sqrt{\delta(t)}\)，从而每步 \(j\le\int_{(a,t]}dG/(2\sqrt\delta)\)。上界由 \(G=E+\delta\) 及 \(\int_{(0,t]}d\delta/(2\sqrt\delta)=\sqrt{\delta(t)}\) 得到。

下界取 \(\theta=1/2\)，在每个正输入距离 \(t\) 处令
\[
 E(t)=G(a)+\theta^2\delta(a),\qquad j=\theta\sqrt{\delta(a)} .
 \tag{CP15}
\]
右端对 \(a\) 连续严格递增，在 \(0,t\) 两端分别低于、高于 \(E(t)\)，故唯一解在 \((0,t)\)，反复迭代必趋零。(CP6) 第一项等于 \(j^2\)。又
\(t^2-a^2\le g(a)^2+j^2\le5a^2\)，故 \(t<3a\)。第二项至少为
\((t^2-a^2+2D(t))/4=(g(a)^2+j^2)/4\ge j^2\)。
于是各步可接续，且
\[
 \int_{(a,t]}\frac{dE}{2\sqrt\delta}
 \le\frac{E(t)-E(a)}{2\sqrt{\delta(a)}}
 =\frac{1+\theta^2}{2\theta}\,j .
\]
相加即得下界。若在 \((0,t]\) 上 \(D\ge\delta\)，可取 \(\theta=1\)，因为 (CP6) 第二项至少为 \(D(t)\ge\delta(a)\)。此时下界改进为 \(I(t)\le V(t)\)。

**再取相对余量 \(\varepsilon(t)=\delta(t)/g(t)^2\) 非减。** 此条件已蕴含 \(\delta\) 非减。写
\[
 P_1(t)=\int_0^t\frac{u\,du}{g(u)\sqrt{\varepsilon(u)}},\qquad
 P_2(t)=\int_0^t\frac{u\,du}{g(u)\varepsilon(u)} .
\]
则
\[
 \frac45P_1(t)\le V(t)\le5P_1(t),\qquad
 2P_2(t)\le W(t)\le10P_2(t).
 \tag{CP16}
\]
第一组下界由 \(dE\ge d(u^2)\) 得到。对长度，令 \(a=\mu(t)\)。有
\(E(t)-E(a)=\delta(a)\) 和 \(G(t)-G(a)=\delta(t)\)。由于 \(g/\delta=1/(\varepsilon g)\) 非增，
\[
 \int_{(a,t]}\frac g\delta\,dE\le g(a)\le g(t)
 \le\int_{(a,t]}\frac g\delta\,dG .
\]
沿 \(\mu\) 迭代求和即得 \(2P_2\le W\le\int(g/\delta)\,dG\)。

两个上界分别使用 \(dG=2u\,du+2g\,dg\)。对 \(h=\varepsilon^{-1/2}\) 或 \(\varepsilon^{-1}\)，有
\[
 \int_{(0,t]}h\,dg\le2\int_0^t h(u)\,du
 \le4\int_0^t\frac{u h(u)}{g(u)}\,du .
\]
首式来自 \(g(u)\le2u\) 和 \(h\) 非增。具体地，先把 \(h\) 截于有限高度并连续补到零，分部积分 \(h(t)g(t)+\int g\,d(-h)\)，再放开截断取单调极限。代入 \(V\le\int dG/(2\sqrt\delta)\) 和上式的 \(W\) 上界，得 (CP16)。

**幂次与临界端点。** 在足够小的窗内，取 \(g(t)=t^m,\ \varepsilon(t)=t^\kappa,\ m>1,\ \kappa\ge0\)，即 \(2D(t)=t^{2m}(1-t^\kappa)\)。这组数据满足 (CP1)，\(D\) 非减。由 (CP16)，
\[
 \begin{array}{ll}
 \text{全部轨道点收敛}&\Longleftrightarrow\quad m+\kappa/2<2,\\
 \text{全部轨道有限长}&\Longleftrightarrow\quad m+\kappa<2 .
 \end{array}
 \tag{CP17}
\]
两处等号均属发散侧。以 \(m=4/3,\ \kappa=1\) 为例，所有轨道点收敛，§5 的固定同胚却有无限原长度。又 \(D\ge\delta\) 在小窗成立，\(E'(t)\sim2t\)，由 (CP14) 的改进下界可得
\(V(t)\sim I(t)\sim6t^{1/6}\)。此时 \(V(t)/t\to\infty\)，故一般闭凸类的最坏点误差也有同一个首项。保持 \(m=4/3\) 改为 \(\kappa=4/3\)，§4 即给出有界不收敛的唯一完整近端轨道。

<a id="dd2-projection-critical-linear"></a>
**线性真模也能到达点收敛的临界值。** 取 \(0<R\le1\)，
\[
 g(t)=t/4,\qquad \varepsilon(t)=t^2/4,\qquad
 D(t)=\frac{t^2}{32}(1-t^2/4),\qquad \delta(t)=t^4/64.
\]
\(D\) 在该窗非减，\(P_1\) 对数发散。使用 (CP13) 的同胚 \(f=\mu^{\circ2}\)。直接反解得
\[
 \mu(t)^2=t^2-\frac{t^4}{68},\qquad
 t^2-f(t)^2=\frac{t^4+\mu(t)^4}{68}\sim\frac{t^4}{34}.
 \tag{CP18}
\]
在 (CP6) 中第一项为 \(\delta(\mu(t))\)，第二项至少为 \(D(t)\ge3t^2/128>\delta(\mu(t))\) 对 \(t>0\) 成立。故 \(L(t,f(t))=\mu(t)^2/8\)。第一项起作用意味着
\((t-f(t))^2+L(t,f(t))^2\le g(f(t))^2\)，所以插值期间任意 \(|c(t)|\le1\) 仍有 \(s=g(f(t))\)，真残差界处处取等。沿 \(t_{k+1}=f(t_k)\) 有 \(t_{k+1}^{-2}-t_k^{-2}\to1/34\)，即 \(t_k\sim\sqrt{34/k}\)。从任意指定正初距出发，\(L(t_k,f(t_k))\sim34/(8k)\)，可按该链一次选定 (CP13) 的符号，使唯一轨道有界而不收敛。

**振荡余量的检验。** 取 \(g(t)=t^{4/3}\)，\(\delta(t)=t^{11/3}(2+\sin(t^{-1/2}))\)。在足够小的正窗上 \(\delta'(t)=O(t^{13/6})=o((g^2)'(t))\)，所以 \(2D=g^2-\delta\) 非负且递增。沿 \(t^{-1/2}\) 为连续整数倍 \(\pi\) 的点，\(\delta'\) 的主项 \(-t^{13/6}\cos(t^{-1/2})/2\) 交替变号，相对余量也不单调。由 \(G(t)-G(\mu(t))=\delta(t)\) 及 \(G'(v)\sim2v\)，先得 \(\mu(t)/t\to1\)，再得 \(t-\mu(t)\asymp t^{8/3}\)。对 \(t^{-5/3}\) 用中值定理，知沿递推每步的增量有正常数双边界，故 \(r_n\asymp n^{-3/5}\)。于是 \(K\) 的项为 \(n^{-11/10}\) 量级，\(W\) 的项为 \(n^{-4/5}\) 量级。即使 (CP14)–(CP16) 的单调性前提失效，(CP3) 仍能区分统一点收敛与无限原长度。

<a id="dd2-projection-reach"></a>
### 7. 正 reach 目标、局部留域与范围界限

**正 reach。** 将闭凸条件放宽为非空闭集 \(S\) 在 \(d<\tau\) 的管内有唯一最近点，\(\tau>R\)。保持 (CP1)–(CP2) 的其余前提。则 §1 表中三个敛散判据对这一类仍成立。投影总长的上界改为
\[
 \sum_{i\ge k}\|Px_{i+1}-Px_i\|
 \le \frac{K(t_k)}{\sqrt{1-R/\tau}} .
 \tag{CP19}
\]
不把 (CP8) 的精确值转授非凸目标。

先由 \(\|y-p\|\ge a\) 得 \(G(a)\le E(t)\)，故输出在同一管内。对 \(q=Py,\ a>0,\ e=(y-q)/a\)，证明 \(P(q+v e)=q\) 对 \(a\le v<\tau\) 成立。管内投影连续，因为收敛点列的最近点有界，每个收敛子列的极限由唯一性确定。取 \(0<h<a/2,\ a+h<\tau\)。连续映射
\[
 z\longmapsto y+h\,\frac{z-Pz}{d(z)}
\]
把闭球 \(\overline B(y,h)\) 送入自身，球内 \(d(z)\ge a-h>h\)。由有限维 Brouwer 不动点定理取不动点 \(z\)。此时 \(y\) 在 \(Pz\) 到 \(z\) 的线段上，距 \(Pz\) 为 \(d(z)-h\)，而距离函数的 Lipschitz 界给 \(d(y)\ge d(z)-h\)，故 \(Pz=q\)，\(z=q+(a+h)e\)。将任意给定的 \([a,v]\) 有限等分为长度小于 \(a/2\) 的步即可逐次延伸。比较 \(q+v e\) 到 \(q,p\) 的距离并令 \(v\uparrow\tau\)，得
\[
 \langle e,p-q\rangle\le\frac{\|p-q\|^2}{2\tau},\qquad
 \|y-p\|^2\ge a^2+(1-a/\tau)j^2.
\]
\(a=0\) 时后一式直接取等。因此 \((1-R/\tau)j^2\le E(t)-G(a)\)，(CP9) 的分区间求和给 (CP19)。§5 的长度上界只需 \(s^2+a^2\le E(t)\)。必要性由同一条零线给出，它对任意 \(\tau\) 都满足唯一投影条件。

**局部使用。** 若只在开集 \(U\) 内、\(d(x)\le R\) 的每个输入上有非空允许关系，要求 (CP2) 仍对这些输入的所有允许输出成立，包括可能离开 \(U\) 的末步。闭凸时令 \(B(t)=V(t)\)，正 reach 时取 \(B(t)=K(t)/\sqrt{1-R/\tau}\)。从满足
\[
 x_0\in U,\qquad t_0\le R,\qquad 2t_0+B(t_0)<d(x_0,U^c)
\]
的点出发，每个合法有限前缀都满足
\(\|x_i-x_0\|\le t_i+t_0+\sum_{h<i}\|Px_{h+1}-Px_h\|\le2t_0+B(t_0)\)。
所以末步不能出界。按非空性续接并取极限，得到 \(x_\infty\in S\cap U\)。这允许 \(W(t_0)=\infty\)。若 \(W(t_0)<d(x_0,U^c)\)，也可直接使用 §5 的有限长度留域。

**与已有结论的关系。**

- [C419](../../canonical/dd2_function_hypotheses.md#fh-general-length) 对原步长下界吸收缺陷时要求统一正余量。[C420](../../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp) 在零缺陷及更宽的连续非减原模类上已有统一长度的积分充要条件。这里 \(D=0\) 时 \(K=W\)；新增的两种敛散行为出现在负锚下界逼近临界值时。
- [C426](target_geometry.md#dd2-convex-scalar-realization) 和 [C427](target_geometry.md#dd2-affine-exact-geometry) 处理单边距离和步长的可实现性。(CP6) 保留最近点位移，在同一零线上接续任意合格的标量链。[C472](functional_power_recovery.md#general-monotone-defect-exact-tail) 和 [C482](index_quotient.md#dd2-compensation-quotient) 已处理自由闭目标中的实际尾与临界余量。这里的额外结论是同一批标量数据在闭凸目标上的点收敛阈值，以及对应的精确投影尾。
- [C330](../../../CLAIMS.md#c330) 在正 reach 流形上用额外的局部图点对曲率条件估计切向位移。本页只在输入最近点检验 (CP2)。因此，在半阶真误差界下存在坏轨道，不排除加入图点对信息后恢复点收敛。
- [C496](smooth_target_geometry.md#dd-smooth-tangent-threshold) 固定光滑目标芽，区分余维和线性模。[C497](smooth_target_geometry.md#dd-critical-curvature-gauge) 在 \(L<1/2\) 的临界平面曲线使用曲率校正。这里的最坏见证用余维二法平面，线性情形 \(g(t)=t/L\) 要求 \(L\ge1/2\)。本页的必要性不适用于每条指定曲线或每个指定余维。

**严格边界。** 若把 (CP1) 放宽到 \(\delta=0\)，取 \(g(t)=ct,\ 0<c\le2,\ 2D(t)=c^2t^2\)。让法平面作定角旋转 \(\cos\alpha=1-c^2/2\)，切向不动。按 (CP12) 定义的连续单值算子有全域唯一完整近端，真实步长 \(s=ct\)，输出距 \(a=t\)，真残差 \(ct/\lambda\)，锚积恰为 \(-D(t)\)。每个正初距轨道保持原距离。这说明在允许临界相等时，连距离归零都需要额外条件。
