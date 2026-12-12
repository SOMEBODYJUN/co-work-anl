# DD1 的幂次余量、两个临界障碍和原图判别

本报告中的 `derived-checked` 限于 RUN 内逐式重建，不改规范状态。固定有限维欧氏空间、非空闭集 \(S\subseteq\operatorname{zer}F\)、\(\lambda>0\)，使用 [DD1 修订合同](../../../topics/dd2/dd1_recovery.md#dd1-assumption-map)及 [DD2.1–DD2.5](../../../topics/dd2/core.md#dd2-main-theorem)。设 \(U\) 开，\(U_R=U\cap\{d(\cdot,S)\le R\}\) 上允许关系 \(\mathcal J(x)\subseteq J_{\lambda F}(x)\) 逐点非空。每条允许边满足
\[
 x-y\in\lambda F(y),\quad t=d(x,S),\quad a=d(y,S),\quad s=\|x-y\|,\qquad
 a\le\ell\inf_{v\in F(y)}\|v\|,\quad
 \exists p\in P_S(x):\ \langle x-y,y-p\rangle\ge\Phi(t).
\]
取 \(\ell>0,\ L=\ell/\lambda,\ \sigma(t)=[-\Phi(t)]_+/t^2\)（仅正尺度）。另保留零输入驻定，取 \(\Phi(0)=0\) 即可。故 \(s\ge a/L\)，仅单值例中由原纤维唯一性辨认残差。

## A1 · 闭凸目标上 DD1 的直接删改（derived-checked，C513 特化）

设 \(S\) 闭凸、\(L\ge1/2\)，记 \(C=1+L^{-2},\ T=1/(2L^2)\)。把 \(\sup_{0<t\le R}\sigma(t)<T\) 换成
\[
 \sigma(t)\le T-c t^\alpha\quad(0<t\le R),\qquad c>0,\quad 0\le\alpha<2.
 \tag{A1}
\]
若要求真正放松，可取 \(1\le\alpha<2\)。令
\[
 Q(t)=t\sqrt{1-(2c/C)t^\alpha},\qquad
 H(t)=\frac{C}{\sqrt{2c}(1-\alpha/2)}t^{1-\alpha/2}.
\]
取 \(x^0\in U_R\) 满足 \(2t_0+H(t_0)<d(x^0,U^c)\)，其中 \(t_k=d(x^k,S)\)，空补集的距离取无穷。所有允许轨道都无限续接，且
\[
 t_{k+1}\le Q(t_k),\qquad \sum_{j\ge k}\|P_Sx^{j+1}-P_Sx^j\|\le H(t_k),
 \qquad x^k\to x^\infty\in S\cap U,\quad \|x^k-x^\infty\|\le t_k+H(t_k).
\]

**证明。** 令 \(q=P_Sy\)。沿线段 \([q,p]\) 用 \(q\) 的最近性得 \(\langle y-q,p-q\rangle\le0\)。同一输入锚的平方展开给
\[
 \|p-q\|^2\le\|y-p\|^2-a^2
 \le t^2-2\Phi(t)-s^2-a^2
 \le C(t^2-a^2)-2ct^{2+\alpha}.
 \tag{A2}
\]
因 \(\sigma\ge0\)，有 \(cR^\alpha\le T\)，根有定义。故 \(a\le Q(t)<t\) 于正尺度。用 \(\sqrt{u-v}\le u/(2\sqrt v)\)（\(u\ge v>0\)），得
\[
 \|p-q\|\le \frac{C}{\sqrt{2c}}t^{-\alpha/2}(t-a)
 \le \frac{C}{\sqrt{2c}}\int_a^t r^{-\alpha/2}\,dr=H(t)-H(a).
\]
对刚得到、尚未确认在 \(U\) 的末点也适用这个估计。有限前缀满足 \(\|x^m-x^0\|\le t_m+t_0+H(t_0)\)，所以逐步留域。连续严格降距给 \(t_k\downarrow0\)，投影列 Cauchy，所述结论随之成立。

**与 DD2 和逻辑包含的关系。** 在 DD2 取 \(\psi(\rho)=\ell\rho,\ D(t)=Tt^2-ct^{2+\alpha},\ \varphi=Q\)，则 \(\Sigma_L(Q(t)/t)=D(t)/t^2\)。保留原最近锚、原真残差与三段降距门，只在轨道层删去 (DD2.8) 的有限级数假设及其留域预算，改用 (A2) 和上面的前缀预算。若需要 DD2.8 的非减比较函数，可用 \(\max_{0\le u\le t}Q(u)\)。在小窗上 \(D\) 非减，取 \(g(t)=t/L,\ G(t)=Ct^2,\ \delta(t)=2ct^{2+\alpha}\)，[C513](../../../topics/dd2/convex_target_integral_thresholds.md#dd2-convex-projection-threshold) 的 \(\mu=Q\)。当 \(\alpha>0\) 时，\(r_{n+1}=Q(r_n)\) 满足 \(r_{n+1}^{-\alpha}-r_n^{-\alpha}\to\alpha c/C\)。所以 \(K\) 收敛恰在 \(\alpha<2\)，\(W\) 收敛恰在 \(\alpha<1\)；\(\alpha=0\) 时两者都是几何级数。上面给了直接证明，不要求原 \(\Phi\) 单调。

同一闭凸目标、同一 \(L\ge1/2\) 和全距离窗上，旧统一严格门以 \(c=(T-\sup\sigma)/R^\alpha\) 蕴含 (A1)，反向由 A2 的实例否定。局部允许旧预算与新预算任一足够时启动相应证明，不能说旧预算必蕴含新预算。对任意闭目标或一般原模，新增凸性、线性误差界等结构，均未证明整套新前件覆盖全部旧前件。

## A2 · 精确无限长例与二次分界（derived-checked）

任取 \(L\ge1/2,\ c,h>0,\ \alpha\ge1\)。在 \(\mathbb R^2\times\mathbb R\) 取 \(S=\{0\}\times\mathbb R\)。对 \(x=(z,w),\ t=\|z\|\) 定义
\[
 \nu=(2c+h^2)/C,\quad a(t)=t\sqrt{1-\nu t^\alpha},\quad j(t)=h t^{1+\alpha/2},\quad
 b(t)^2=a(t)^2/L^2-j(t)^2,\quad
 \cos\theta(t)=\frac{t^2+a(t)^2-b(t)^2}{2ta(t)}.
\]
在充分小的 \(0<t\le R\) 上 \(a\) 严格递增，\(b/t\to1/L>0\)，且 \(t-a\le b\le2a\le t+a\)。故可取角在 \([0,\pi]\) 中。定义
\[
 J(z,w)=\big((a(t)/t)R_{\theta(t)}z,\ w+j(t)\big).
\]
零线上取恒等，窗外保持 \(a(t)/t,j(t)/t,\theta(t)\) 在 \(R\) 的值。径向同胚、逐半径旋转和平移给全域同胚，\(F=(J^{-1}-I)/\lambda\) 连续单值，完整预解式为 \(J\)，零集恰为 \(S\)。取 \(U=\mathbb R^3\)，整个距离窗不变。每条窗内边有
\[
 s^2=b^2+j^2=a^2/L^2,\quad a=\ell r_F(y),\qquad
 -\langle x-y,y-P_Sx\rangle=(Ca^2+j^2-t^2)/2=Tt^2-ct^{2+\alpha}.
\]
因此 (A1) 的正尺度上确界恰为 \(T\)。每个正初距有 \(t_{k+1}^{-\alpha}-t_k^{-\alpha}\to\alpha\nu/2\)，所以 \(s_k=t_{k+1}/L\asymp k^{-1/\alpha}\)，总长发散。切向位移 \(j(t_k)\asymp k^{-1/\alpha-1/2}\) 恒正，在 \(1\le\alpha<2\) 可和，原点列收敛；在 \(\alpha\ge2\) 切向坐标趋于正无穷。后者即使有逐尺度严格余量与连续降距曲线也失败。§D 另给有界的二次临界反例。

## B · 只允许 \(\sigma\le T(L)\) 的反例（derived-checked）

* \(L\ge1/2\)。取 \(S=\{0\}\subset\mathbb R^2\)，\(J=R_\theta\)，\(\theta=2\arcsin(1/(2L))\)，\(F=(J^{-1}-I)/\lambda\)。全域完整预解式唯一，\(a=t,\ s=t/L,\ a=\ell r_F(y)\)，缺陷 \(s^2/2=T(L)t^2\)。任意非零初值有恒正步长。特别地 \(L=1/2\) 时一维 \(J=-I\) 已足够。
* \(0<L<1/2\)。取 \(m=1/L>2\)，任意 \(d>0\)，一维闭区间 \(S=[(2-m)d,0]\)，在完整投影图上加入 \(x=d\) 与 \(y=(1-m)d\) 间双向两边。令 \(F(z)=\{(w-z)/\lambda:z\in J(w)\}\)。完整 \(J_{\lambda F}=J\) 闭图且处处非空，固定点恰为 \(S\)。两条额外边的输入锚依次是 \(0,(2-m)d\)，两端距离均为 \(d\)，位移 \(md\)，两端各只有对方一个前像，故 \(a=\ell r_F\)。两向缺陷同为 \(m(m-1)d^2=T(L)d^2\)。其他投影边输出为零点，缺陷、残差均为零。全窗下可永远选择二周期。若要**同图任意小窗**，令 \(d_n=2^{-n}/(16m)\)，将第 \(n\) 个区间与两端点构形平移 \(2^{-n}\)，目标取各区间并上 \(0\)，底图取新目标的完整投影图。第 \(n\) 块在 \([15,17]2^{-n}/16\) 内，其他块相距至少 \(13\cdot2^{-n}/32>d_n\)，原最近性与唯一正输出前像不变。额外边只在 \((0,0)\) 累积，补成一个完整闭图。这个多尺度目标不再凸。

低 \(L\) 不能照抄 (A2)，因为 \(2T(L)-L^{-2}=(1-2L)/L^2>0\)。仿射目标另有更强结论。正交分解给 \(s^2\le(t+a)^2+\|p-q\|^2\) 与 \(\|y-p\|^2=a^2+\|p-q\|^2\)。令 \(r=a/t\)，则
\[
 \sigma(t)\ge (s/t)^2-1-r\ge r^2/L^2-1-r.
\]
右端在 \(r\ge1\) 递增，\(r=1\) 处为 \(L^{-2}-2>T(L)\)。故即使 \(\sigma\le T(L)\) 也有统一 \(r\le\kappa<1\)。再用原二次步帽 \(s\le (1+\sqrt{1+4T(L)})t/2\)，得到原有限长度结论（局部仍核相应前缀预算）。此分支在仿射目标上不能靠触及原自由门产生无限长。

## C · 原图中的一个内积条件（derived-checked，RUN 内推导）

在 [DD2 主定理](../../../topics/dd2/core.md#dd2-main-theorem) 中保留原误差界、锚条件、三段门与端点修正，并有连续非减比较函数 \(Q\)，\(Q(0)=0,\ \varphi(t)\le Q(t)<t\) 于正尺度。以下证明只用它们给出的 \(a\le Q(t)\)。在 DD1 上也可以先用 (A1) 的标量降距计算，允许任意 \(\alpha\ge0\)：由 \(\|y-p\|\ge a\) 直接得到 \(a\le t\sqrt{1-2ct^\alpha/C}\)，不必假设凸性（仍取 \(L\ge1/2\)）。若 \(L<1/2\)，同样的幂次余量使步帽给 \(a\le Lt(1+\sqrt{1+4(T(L)-ct^\alpha)})/2<t\)。这两条曲线都可取从零至 \(t\) 的最大值获得连续非减比较函数。

取正交投影 \(P\)（可为恒等），在 \(S\) 上满足某个 \(\kappa>0\) 的下界 \(\|Pp-Pq\|\ge\kappa\|p-q\|\)。取 \(V(u)=\sqrt{1+\|u\|^2}\)，有限非负非减函数 \(h:[0,R]\to[0,\infty)\) 满足 \(h(0)=h(0+)=0\)，连续 \(\eta:[0,\infty)\to[0,\infty)\) 在正半轴严格为正。用以下**逐边原图不等式**替换 (DD2.8) 的长度门
\[
 \boxed{\quad
 \frac{\langle Py,P(x-y)\rangle}{\sqrt{1+\|Py\|^2}}+h(t)-h(a)
 \ \ge\ \eta(\|Py\|)\,\|P(x-y)\| .
 \quad}
 \tag{C1}
\]
这里 \(x=y+\lambda f,\ f\in F(y)\) 只遍历全部受检边。取 \(h=0\) 即为原算子方向的代数检查，D 给出多项式实例。未要求预知聚点、尾部或任何沿轨道级数。

**结论与证明。** 每条无限合法轨道都收敛于 \(S\) 中一点。由 \(V\) 的凸性（或对 \((1,Py),(1,Px)\) 用 Cauchy 不等式），可知 \(V(Px)+h(t)\) 的一步减少量至少为 (C1) 的右端。\(t_k\to0\) 给 \(h(t_k)\to0\)，故 \(\|Px^k\|\) 有极限 \(r\)。若 \(r=0\)，则 \(Px^k\to0\)；若 \(r>0\)，则 \(\eta(\|Px^k\|)\) 在尾部有正下界，望远镜给出 \(Px^k\) 的有限变差。任取最近点 \(p_k\) 均有 \(\|Pp_k-Px^k\|\le t_k\)，于是 \(Pp_k\) 为 Cauchy 列，下界 \(\kappa\) 给 \(p_k\) 也为 Cauchy 列。用 \(t_k\to0\) 与闭性即得结论。

**留域。** 全距离窗自动不变。局部须独立核留域。例如 \(U=\{x:\|Px\|<M\}\) 时，由初值 \(V(Px^0)+h(t_0)<\sqrt{1+M^2}\) 得每个有限前缀的下一点仍在 \(U_R\)，极限也在 \(U\)。一般开域也可检验闭集 \(\{d(x,S)\le t_0,\ V(Px)\le V(Px^0)+h(t_0)\}\subset U\)，或保留另证的旧预算。只知无限合法时不能保证极限属于开域。

**严格包含的范围。** 旧 DD2 比较级数给 \(s\le\Theta(t)-\Theta(a)\)。取 \(P=I,\ h=2\Theta,\ \eta=1\)，由 \(\|\nabla V\|\le1\) 得 (C1)。旧修订 DD1 的 \(s\le bt,\ a\le\gamma t,\ \gamma<1\) 同样可取 \(h(t)=2bt/(1-\gamma)\)。因此对已另证留域的同一对象，这个存在型条件涵盖任意闭目标上的上述旧判据。D 的 \(\beta=1\) 使其严格。若将 \(P,h,\eta\) 限死为某一组，则不再有此包含，亦未证明涵盖 DD2 的每个独立长度版本。实用成本在于给出一个方向不等式和一个投影，存在性本身没有通用低成本算法。该论证使用初等 Lyapunov 下降，不声称方法新颖。

## D · 二次临界的原图对照（derived-checked）

在 \(\mathbb R^2\times\mathbb R\) 置 \(R_\perp(u_1,u_2)=(-u_2,u_1)\)，\(\lambda=1,\ \ell=L=1/2\)，取 \(\beta\in\{0,1\}\)，
\[
 A_\beta(u)=R_\perp u+\beta\|u\|^2u,\qquad
 F_\beta(u,v)=\big(v^2 A_\beta(u),-(2+v^2)v\big),\qquad S=\mathbb R^2\times\{0\}.
\]
两者均为全域多项式，零集恰为 \(S\)。完整近端输入 \(x=(b,z)\) 与输出 \(y=(u,v)\) 满足
\[
 z=-(1+v^2)v,\quad b=(1+\beta v^2\|u\|^2)u+v^2R_\perp u,\qquad
 \|b\|^2=r^2[(1+\beta v^2r^2)^2+v^4],\quad r=\|u\|.
 \tag{D1}
\]
先由严格递减满射解 \(v\)，再用严格递增满射解 \(r\ge0\)，之后线性方程唯一解出 \(u\)，其模恰为 \(r\)。这就核了全部分支。\(U=\{\|b\|<1/2\}\) 与 \(t=|z|\le1\) 的柱窗逐步不变，因 \(a=|v|,\ t=a+a^3,\ r\le\|b\|\)。

由单值性 \(\rho=s\ge (2+a^2)a\)，故线性真误差界成立。最近输入锚为 \((b,0)\)，且 \(\|A_\beta(u)\|^2=r^2+\beta^2r^6<1\)，所以
\[
 -\langle x-y,y-(b,0)\rangle=(2+a^2)a^2+a^4\|A_\beta(u)\|^2
 \le D(t):=2t^2-2a^4.
\]
这里 \(a\) 是 \(t\) 的唯一函数。共同预算满足 \(T(1/2)-D(t)/t^2=2a^4/t^2\asymp t^2\)，实际缺陷除以 \(t^2\) 也趋于 \(2\)。取 \(\Phi=-D,\ \psi(\rho)=\rho/2\)，\(Q=\varphi=\sqrt{t^2-4a^4/5}\)，则 \(Q^2=a^2+(6/5)a^4+a^6\) 严格递增，\(Q/t\ge1/\sqrt5\)，而 \(\Sigma_{1/2}(Q/t)=D(t)/t^2\)。故两例都保留严格的逐尺度 DD2 降距门、原线性真误差界和同一个比较函数。这里相同的是预算，未声称两者的实际残差或锚积都相等。

令 \(t_k=|v_k|,\ r_k=\|u_k\|\) 表示迭代点的两种半径。任取 \(t_0r_0>0\)。由 \(t_k=t_{k+1}+t_{k+1}^3\) 得 \(t_{k+1}^{-2}-t_k^{-2}\to2\)，故 \(\tau_k=t_{k+1}^2\sim 1/(2k)\)。实际步长至少为 \(2t_{k+1}\)，总长发散。

* \(\beta=1\)。取 \(P(u,v)=(u,0),\ h=0,\ \eta(r)=r^3/2\)，在柱窗中 \(\sqrt{1+r^2}\sqrt{1+r^4}\le2\)。故 \(\langle u,A_1(u)\rangle=r^4\) 直接给 (C1)，所有初值点收敛。更细地，置 \(w_k=r_k^{-2}\)。由 (D1) 有
  \[
    w_{k+1}-w_k=2\tau_k w_k r_{k+1}^2+\tau_k^2(1+r_{k+1}^4)w_k .
  \]
  因 \(w_k r_{k+1}^2=[(1+\tau_kr_{k+1}^2)^2+\tau_k^2]^{-1}\in[1/3,1]\)，有 \((2/3)\tau_k\le w_{k+1}-w_k\le2\tau_k+2\tau_k^2 w_k\)。迭代上界并用 \(\prod_k(1+2\tau_k^2)\le\exp(2\sum_k\tau_k^2)<\infty\)，得 \(w_k\asymp\log k\)。于是 \(x^k\to0\)，但连最近点的位移 \(\tau_k\|A_1(u_{k+1})\|\asymp1/(k\sqrt{\log k})\) 也不可和。
* \(\beta=0\)。切半径 \(r_k=r_0\prod_{j<k}(1+\tau_j^2)^{-1/2}\) 有正极限，切相位每步减少 \(\arctan\tau_k\)，和发散而单项趋零。累计转角首次超过 \(2\pi n\) 和 \((2n+1)\pi\) 的两列越界量分别趋零，给出两个不同聚点。因此即使有界、算子多项式、完整预解唯一、零集仿射与共同二次临界预算，点收敛仍需要额外信息。

若 \(t_0=0\) 则驻定，若 \(r_0=0\) 则切坐标保持零。该例对照的是 [C513](../../../topics/dd2/convex_target_integral_thresholds.md#dd2-convex-projection-threshold) 统一类的临界缺口以及 [lookup 的旋转反例](lookup.md)；这里同时保留 DD1 的线性真残差条件。无须全锚 Fejér 性，实际上只要切坐标移动，取仿射零面上沿反向延长的零点即可使到该零点的距离增大。
