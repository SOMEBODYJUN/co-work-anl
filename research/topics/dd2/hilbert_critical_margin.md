# Hilbert 空间闭凸零集上的临界余量与三种收敛结论

<a id="dd1-hcm"></a>
## DD1-HCM-v1 · 固定余量下界的全类判据

**状态**　`candidate`。下文给出可独立复核的推导和反例。外部优先性及更窄算子类的必要性待核。

在闭凸集上，离零集的距离趋于零，还须控制迭代点沿零集的移动。本文分别问，给定同一个余量函数，哪些条件能对每个实 Hilbert 空间、每个合格的完整预解式及其每条轨道保证范数收敛、原轨道有限长或 R 线性点收敛。当 \(0<L<1/2\) 时，允许零集在其闭仿射包中没有内点，这一范围对反向构造至关重要。

### 1. 对象与量词

固定 \(\lambda,\ell,R>0\)，令
\[
 L=\ell/\lambda,\qquad \nu=1/L,\qquad
 T=T(L)=
 \begin{cases}
 \nu^2/2,&0<\nu\le 2,\\
 \nu(\nu-1),&\nu>2 .
 \end{cases}
\]
预先给定非减函数 \(g:(0,R]\to(0,T]\)，不要求连续。对 \(t>R\) 取 \(g(t)=g(R)\)。记
\[
 D(0)=0,\qquad D(t)=[T-g(t)]t^2\quad(t>0),\qquad \Phi=-D.
\]
若原有非负预算 \(D_0\) 满足 \(D_0(0)=0\)，且在窗内有
\[
 g_R(u)=\inf_{u\le t\le R}\{T-D_0(t)/t^2\}>0,
\]
则可在窗内取 \(g=g_R\)，此时 \(D_0(t)\le D(t)\)。反过来，对上面预先给定的 \(g\)，预算 \(D\) 本身的区间余量恰为 \(g\)。若先固定了更紧的原预算 \(D_0\)，下文针对 \(D\) 的反例未必满足 \(D_0\)。

取任意实 Hilbert 空间 \(H\)、关系 \(F:H\rightrightarrows H\) 和非空闭凸集 \(S\subseteq\operatorname{zer}F\)。记
\[
 J=(I+\lambda F)^{-1},\quad r_F(y)=\inf_{v\in F(y)}\|v\|,\quad
 \inf\varnothing=+\infty,\quad P=P_S,\quad d(x)=\|x-Px\|.
\]
要求 \(J(x)\ne\varnothing\) 对所有 \(x\in H\) 成立。对所有 \(x\in H\) 及每个 \(y\in J(x)\)，记 \(t=d(x),\ a=d(y),\ s=\|x-y\|\)，要求
\[
 a\le\ell r_F(y),\qquad
 \langle x-y,y-Px\rangle\ge-D(t).
 \tag{H1}
\]
这里的残差取自 \(F(y)\) 的完整纤维。由 \(x-y\in\lambda F(y)\) 只能先得 \(\lambda r_F(y)\le s\)，进而 \(s\ge\nu a\)。若 \(0\in F(x)\)，则 \(x\in J(x)\)，把这一点对代入真残差界即得 \(x\in S\)，故全图下有 \(S=\operatorname{zer}F\)。若 \(t=0\)，则 \(Px=x\)，内积条件给 \(-s^2\ge0\)，从而 \(J(x)=\{x\}\)。

考察一切 \(x_{i+1}\in J(x_i)\) 且 \(t_0=d(x_0)\le R\) 的轨道，记 \(t_i=d(x_i),\ p_i=Px_i,\ s_i=\|x_{i+1}-x_i\|\)。定义
\[
 W(t)=\int_0^t\frac{du}{\sqrt{g(u)}},\qquad
 V(t)=\int_0^t\frac{du}{g(u)},\qquad 0\le t\le R .
\]
积分允许为 \(+\infty\)，在零点定义为零。由于正环带上 \(g\) 有正下界，敛散只取决于零附近。

**判据。** 所有轨道都满足 \(t_i\to0\)。对每一行，左栏关于上述全类的断言与右栏条件等价。

| 对每个合格对象及每条轨道的保证 | 给定余量的充要条件 |
| --- | --- |
| 存在 \(x_\infty\in S\) 使 \(x_i\to x_\infty\) 依范数成立 | \(W(R)<\infty\) |
| 原轨道满足 \(\sum_i s_i<\infty\) | \(V(R)<\infty\) |
| 存在 \(x_\infty\in S\)、\(C<\infty\)、\(0<q<1\) 使 \(\lVert x_i-x_\infty\rVert\le Cq^i\) | \(\inf_{0<t\le R}g(t)>0\) |

第三行允许 \(C,q\) 依赖轨道，充分性将给出公共速率。第一行的必要性见证有两个不同的范数聚点，因而连弱收敛也失败。第二、三行的必要性见证可以强收敛到零。反例均来自紧凸零集和一个固定的全域非空、闭图、可多值的 \(J\)。

表格不要求单个算子的最佳余量满足右栏。举例说，\(J=P_S\) 对任何这样的 \(g\) 都合格，所有轨道一步到达零集。若只在 \(d(x)\le R\) 检查全体输出及覆盖，以下正向证明仍然成立，反例则满足更强的全域要求。若使用上述常延并允许任意初距，取更大有限窗即可，三项判据不变。

<a id="dd1-hcm-upper"></a>
### 2. 正向估计

闭凸投影满足 \(\langle x-Px,z-Px\rangle\le0\) 对所有 \(z\in S\) 成立。事实上，平行四边形恒等式和中点凸性使距离极小化列为 Cauchy 列，闭性给出极小点，同一恒等式给出唯一性。再沿极小点到 \(z\) 的线段取距离平方的单侧导数，即得所用不等式。交换两个输入相加还得 \(\|Px-Py\|\le\|x-y\|\)。

写 \(h=\|y-Px\|\)，由 (H1) 展开
\[
 s^2+h^2\le (1+2T)t^2-2t^2g(t)\quad(t>0),\qquad
 s\le B t,\quad B=\sqrt{1+2T}.
\]
以下记
\[
 \begin{array}{c|c|c}
 & K & E_i \\ \hline
 0<\nu\le2 & 1+\nu^2 & \|p_{i+1}-p_i\|\\
 \nu>2 & 2\nu^2-\nu & \|\delta_i\|/\sqrt\nu
 \end{array}
 \qquad
 \delta_i=x_{i+1}-x_i+\nu(x_i-p_i).
\]
在 \(0<\nu\le2\) 时，输出投影的不等式给 \(h^2\ge a^2+\|Py-Px\|^2\)。在 \(\nu>2\) 时，直接配方得
\[
 s^2+h^2=(2-1/\nu)s^2+(1-\nu)t^2+\|y-x+\nu(x-Px)\|^2/\nu.
\]
分别代入 \(s\ge\nu a\) 及各支的 \(T\)，得到同一估计
\[
 E_i^2+2t_i^2g(t_i)\le K(t_i^2-t_{i+1}^2)\qquad(t_i>0).
 \tag{H2}
\]
因此 \(t_{i+1}<t_i\)，后继点仍在窗内，可以一直迭代。若正距离的极限为 \(\tau>0\)，左端每次至少为 \(2\tau^2g(\tau)>0\)，右端求和有界，矛盾。到达零距离后按驻定处理，以下求和均可在此截断。

**有限长与线性收敛。** 由 (H2) 得
\[
 t_i\le K\frac{t_i-t_{i+1}}{g(t_i)}
 \le K\int_{t_{i+1}}^{t_i}\frac{du}{g(u)},\qquad
 \sum_{i\ge m}s_i\le BK V(t_m).
 \tag{H3}
\]
若 \(g_*:=\inf_{0<t\le R}g(t)>0\)，则 \(0<q:=\sqrt{1-2g_*/K}<1\)，因为两支均有 \(2T<K\)。此时 \(t_{i+1}\le q t_i\)，从而原轨道收敛且
\[
 \|x_m-x_\infty\|\le \frac{B}{1-q}t_m
 \le \frac{B}{1-q}t_0q^m.
\]

**强收敛。** 设 \(W(R)<\infty\)。对 (H2) 左端用算术几何平均不等式，得
\[
 2\sqrt2 E_i t_i\sqrt{g(t_i)}
 \le K(t_i^2-t_{i+1}^2)\le2Kt_i(t_i-t_{i+1}),
 \qquad
 \sum_{i\ge m} E_i\le\frac K{\sqrt2}W(t_m).
 \tag{H4}
\]
当 \(0<\nu\le2\)，投影序列因此有限长。由 \(t_i\to0\) 与 \(S\) 闭，原轨道收敛到同一个 \(x_\infty\in S\)，且
\[
 \|x_m-x_\infty\|\le t_m+\frac K{\sqrt2} W(t_m).
 \tag{H5}
\]

当 \(\nu>2\)，(H4) 只控制偏差 \(\delta_i\)。为控制原轨道，再从 (H2) 取
\[
 \begin{aligned}
 \sum_{i\ge m}t_i^2
 &\le K\sum_{i\ge m}\frac{t_i^2-t_{i+1}^2}{2g(t_i)}
 \le K\int_0^{t_m}\frac{u}{g(u)}\,du\\
 &\le K\int_0^{t_m}\frac{W(u)}{\sqrt{g(u)}}\,du
 =\frac K2 W(t_m)^2 .
 \end{aligned}
 \tag{H6}
\]
这里用到非减性给出的 \(u/\sqrt{g(u)}\le W(u)\)，末式由 \(W\) 绝对连续得到，允许 \(g\) 有跳跃。固定 \(z\in S\)，投影不等式给 \(\langle x_i-p_i,x_i-z\rangle\ge t_i^2\)，故
\[
 \|x_{i+1}-z\|\le
 \sqrt{\|x_i-z\|^2+\nu(\nu-2)t_i^2}+\|\delta_i\|.
\]
对 \(c\ge0\)，函数 \(u\mapsto\sqrt{u^2+c}\) 在非负半轴上单调且为 1-Lipschitz。取 \(z=p_m\) 固定不动，逐次将偏差移至根号之外，得到对所有 \(n\ge m\)
\[
 \begin{aligned}
 \|x_n-x_m\|
 &\le t_m+\sqrt{t_m^2+\nu(\nu-2)\sum_{i=m}^{n-1} t_i^2}
       +\sum_{i=m}^{n-1}\|\delta_i\|\\
 &\le t_m+\sqrt{t_m^2+\nu(\nu-2)K W(t_m)^2/2}
       +K\sqrt{\nu/2}\,W(t_m).
 \end{aligned}
 \tag{H7}
\]
右端趋零，故原轨道为 Cauchy 列，极限在 \(S\) 中。取 \(n\to\infty\) 给出点误差上界。这里没有使用相对内球，也没有推出投影轨道有限长。

<a id="dd1-hcm-witness"></a>
### 3. 两种几何构造和完整原图

下面从任意严格递减到零的正数列 \((t_i)_{i\ge0}\) 出发，令 \(r_i=t_{i+1}/t_i\)。先确定法向坐标所用的空间 \(H_0\)、紧凸集 \(S_0\) 和点 \(\xi_i\)，使 \(d(\xi_i,S_0)=t_i\)。记
\[
 \pi_i=P_{S_0}\xi_i,\qquad s_i^0=\|\xi_{i+1}-\xi_i\|,\qquad
 \sigma_i^0=-\langle \xi_i-\xi_{i+1},\xi_{i+1}-\pi_i\rangle/t_i^2 .
\]
这里 \(\sigma_i^0\) 保留符号。为简明，逐步计算时记 \(r=r_i\)。

**当 \(\nu>2\) 时用紧凸盒。** 取 \(H_0=\ell^2(\mathbb N_0)\)，置
\[
 h_i=\frac{\nu-2}{2}t_i,\qquad c_i=\sqrt{h_i^2-h_{i+1}^2},\qquad
 S_0=\{z\in H_0:\ |z_k|\le c_k\ \text{对每个 }k\ge0\}.
\]
由于 \(\sum_{k\ge i}c_k^2=h_i^2\to0\)，全盒尾部范数一致趋零。有限维截断为紧盒，故 \(S_0\) 全有界，结合闭性得范数紧。它凸且包含每条坐标轴上一段正长度的线段，所以闭仿射包为 \(H_0\)。因 \(c_i\to0\)，其中任何正半径球在某个坐标方向的宽度都超过盒宽，故在闭仿射包中没有内点。

写 \(v_i=(c_k\mathbf 1_{\{k\ge i\}})_{k\ge0}\)，则
\[
 \|v_i\|=h_i,\qquad \langle v_i,v_{i+1}\rangle=h_{i+1}^2,\qquad
 \xi_i=(-1)^i\frac{\nu}{\nu-2}v_i,\qquad \pi_i=(-1)^iv_i .
\]
最后一式由逐坐标截断得到，故 \(\|\xi_i-\pi_i\|=t_i\)、\(\|\xi_i\|=\nu t_i/2\)。展开平方和内积可得
\[
 \begin{aligned}
 (s_i^0)^2/t_i^2&=\frac{\nu^2}{4}(1+3r^2)\ge\nu^2 r^2,\\
 \langle \xi_i-\xi_{i+1},\xi_i-\pi_i\rangle/t_i^2
   &=\frac{\nu}{2}(1+r^2),\\
 \sigma_i^0&=\frac{\nu^2}{4}(1+3r^2)-\frac{\nu}{2}(1+r^2),\\
 T-\sigma_i^0&=C_\nu(1-r^2),\qquad C_\nu=\frac{\nu(3\nu-2)}4 .
 \end{aligned}
 \tag{H8}
\]
此外 \(\|\pi_{i+1}-\pi_i\|^2=h_i^2+3h_{i+1}^2\)。这一步解释了 (H4) 在此支为何必须保留偏差向量。

**当 \(0<\nu\le2\) 时用平面旋转。** 取 \(H_0=\mathbb R^2,\ S_0=\{0\}\)，令 \(\theta=2\arcsin(\nu/2)\)，\(\xi_i=t_i(\cos(i\theta),\sin(i\theta))\)。此时 \(\pi_i=0\)，由 \(\cos\theta=1-T\) 得
\[
 \begin{aligned}
 (s_i^0)^2/t_i^2&=(1-r)^2+\nu^2 r\ge\nu^2 r^2,\\
 \sigma_i^0&=r^2-r\cos\theta,\qquad T-\sigma_i^0=(1-r)(T+r).
 \end{aligned}
 \tag{H9}
\]
在 \(\nu=2\) 时只需交替反向，公式仍成立。

**加入切向位移。** 另取有限维空间中的非空紧凸集 \(Q\) 和 \(q_i\in Q\)，用乘积 Hilbert 范数，令
\[
 S=S_0\times Q,\qquad x_i=(\xi_i,q_i),\qquad p_i=(\pi_i,q_i).
\]
此时 \(Px_i=p_i\)，且 \(d(x_i)=t_i\)。记 \(d_i=\|q_{i+1}-q_i\|\)，要求 \(d_i\to0\)。设
\[
 A_\nu(r)=
 \begin{cases}
 (T+r)/(1+r),&0<\nu\le2,\\
 C_\nu,&\nu>2.
 \end{cases}
\]
由正交分解，
\[
 \begin{aligned}
 s_i^2&=(s_i^0)^2+d_i^2\ge \nu^2 t_{i+1}^2,\\
 \sigma_i&=-\langle x_i-x_{i+1},x_{i+1}-p_i\rangle/t_i^2
          =\sigma_i^0+d_i^2/t_i^2,\\
 T-\sigma_i&=A_\nu(r_i)(1-r_i^2)-d_i^2/t_i^2 .
 \end{aligned}
 \tag{H10}
\]

**同一完整预解式。** 在乘积空间 \(H\) 上令
\[
 \operatorname{gph}J=\operatorname{gph}P_S\cup
       \{(x_i,x_{i+1}):i\ge0\},\qquad
 F(y)=\{(x-y)/\lambda:y\in J(x)\}.
 \tag{H11}
\]
投影底图保证 \(J\) 全域非空。新增边下标趋于无穷时，\(\xi_i,\xi_{i+1}\to0\) 且 \(d_i\to0\)，所以任何范数聚点形如 \(((0,q),(0,q))\)，\(q\in Q\)，已属于投影底图。故 \(J\) 闭图。图坐标变换 \((x,y)\mapsto(y,(x-y)/\lambda)\) 为线性同胚，故 \(F\) 也闭图，直接反解得 \(J=(I+\lambda F)^{-1}\)。新增边严格降距，没有新增固定点，因此 \(\operatorname{zer}F=S\)。

在投影边上，\(y=Px\in S\)，真残差及锚定内积均为零。在新增边上，\(x_{i+1}\notin S\)，不可能是投影输出，且各 \(t_i\) 互异，故其唯一前像为 \(x_i\)。于是
\[
 F(x_{i+1})=\{(x_i-x_{i+1})/\lambda\},\qquad
 r_F(x_{i+1})=s_i/\lambda,\qquad d(x_{i+1})\le\ell r_F(x_{i+1}).
\]
因此只需让 (H10) 的末行不小于 \(g(t_i)\)，(H1) 就对完整图成立。这里允许未作输出的点有 \(F(y)=\varnothing\)，也允许在 \(x_i\) 处选择投影而立即终止运动。沿新增边一直选择便得到所需见证。

<a id="dd1-hcm-necessity"></a>
### 4. 对任意给定非减余量的必要性

三项中只要有一项右栏失败，就有 \(\inf g=0\)。以下设 \(\inf g=0\)，由非减性得 \(g(t)\to0\) 当 \(t\downarrow0\)。写
\[
 (A_-,A_+)=
 \begin{cases}
 (\min\{T,1\},\max\{T,1\}),&0<\nu\le2,\\
 (C_\nu,C_\nu),&\nu>2 .
 \end{cases}
\]
则 \(0<A_-\le A_\nu(r)\le A_+\)。固定 \(b\ge0\)，要求 \(b^2<A_-\)。记
\[
 M=A_- - b^2>0,\qquad f_b(r)=[A_\nu(r)-b^2](1-r^2)
 \quad(1/2\le r\le1).
\]
函数 \(f_b\) 在给定区间上连续严格递减，且 \(f_b(1)=0\)。在 \(\nu>2\) 时这由常系数直接得到。在 \(0<\nu\le2\) 时，
\[
 f_b(r)=(1-r)[T-b^2+(1-b^2)r],\qquad
 f_b'(r)=-(T-b^2)-(1-b^2)(2r-1)<0 .
\]
选任意充分小的 \(t_0>0\)，使 \(2t_0\le R,\ g(t_0)\le f_b(1/2),\ bt_0\le1\)。递推取
\[
 f_b(r_i)=g(t_i),\quad 1/2\le r_i<1,\qquad
 t_{i+1}=r_i t_i,\qquad d_i=b t_i\sqrt{1-r_i^2}.
 \tag{H12}
\]
每步有唯一的 \(r_i\)。若 \(t_i\downarrow\tau>0\)，则 \(f_b(r_i)\ge g(\tau)>0\)，故 \(r_i\le f_b^{-1}(g(\tau))<1\)，与正极限矛盾。因此 \(t_i\downarrow0\)，进而 \(r_i\to1\)、\(d_i\to0\)。这一论证没有将极限移入 \(g\)。只要实现所指定的 \(d_i\)，(H10) 就给出精确等式 \(T-\sigma_i=g(t_i)\)。

**处理余量跳跃。** 记 \(\Delta_i=t_i-t_{i+1}\)。由于 \(2u\ge t_i\) 对 \(u\in[t_{i+1},t_i]\) 成立，对 \(\gamma=1/2,1\) 有
\[
 \int_{t_{i+1}}^{t_i}\frac{du}{g(2u)^\gamma}
 \le \frac{\Delta_i}{g(t_i)^\gamma}
 \le \int_{t_{i+1}}^{t_i}\frac{du}{g(u)^\gamma}.
 \tag{H13}
\]
对 \(i\ge m\) 求和，左端为 \(\tfrac12\int_0^{2t_m}g(v)^{-\gamma}dv\)。这一缩放避免了对相邻尺度的余量比作任何假设。

**强收敛的必要性。** 若 \(W(R)=\infty\)，取 \(0<b^2<A_-\)。由 (H12) 得
\[
 d_i=b(1+r_i)\sqrt{A_\nu(r_i)-b^2}\,
             \frac{\Delta_i}{\sqrt{g(t_i)}}.
\]
结合 (H13)，
\[
 \frac{b\sqrt M}{2}W(2t_m)
 \le\sum_{i\ge m}d_i
 \le 2b\sqrt{A_+}\,W(t_m).
 \tag{H14}
\]
因此 \(\sum_i d_i=\infty\)，而 \(0<d_i\le1\) 且 \(d_i\to0\)。取 \(Q\) 为 \(\mathbb R^2\) 的闭单位圆盘，置
\[
 \theta_0=0,\qquad
 \theta_{i+1}=\theta_i+2\arcsin(d_i/2),\qquad
 q_i=(\cos\theta_i,\sin\theta_i).
\]
弦长恰为 \(d_i\)。每次角增量至少为 \(d_i\) 且趋于零，故 \(\theta_i\to+\infty\)。取首次越过 \(2k\pi\) 与 \((2k+1)\pi\) 的下标，超出量均趋于零。因而 \(x_i\) 至少有 \((0,(1,0))\) 与 \((0,(-1,0))\) 两个范数聚点。该紧凸零集上的有界轨道连弱极限也不存在。

**有限长度的必要性。** 若 \(V(R)=\infty\)，取 \(b=0,\ Q=\{0\},\ q_i=0\)。有
\[
 \frac{\Delta_i}{g(t_i)}
 =\frac{t_i}{A_\nu(r_i)(1+r_i)}
 \le\frac{t_i}{A_-},\qquad s_i\ge\nu t_{i+1}\ge\nu t_i/2 .
\]
由 (H13) 得
\[
 \sum_{i\ge m}s_i\ge\frac{\nu A_-}{4}V(2t_m).
 \tag{H15}
\]
故原轨道无限长。此时 \(\xi_i\to0\)，所以 \(x_i\to0\)。

**R 线性的必要性。** 只要 \(\inf g=0\)，仍取 \(b=0\) 的构造。由 \(r_i\to1\) 得
\[
 \frac{\log t_n}{n}=\frac{\log t_0}{n}
                 +\frac1n\sum_{i=0}^{n-1}\log r_i\longrightarrow0 .
\]
于是 \(t_n^{1/n}\to1\)，而 \(\|x_n-0\|\ge t_n\)。若存在 \(C<\infty,\ 0<q<1\) 使 \(\|x_n-0\|\le Cq^n\)，取 \(n\) 次根即矛盾。这就完成三行判据的反向证明。

### 5. 尾量的阶与投影长度

当 \(\inf g=0\) 且 \(W(R)<\infty\) 时，取固定 \(0<b^2<A_-\)，再把 \(t_0\) 缩小到 \(2b\sqrt{A_+}W(t_0)\le1\)。取 \(Q=[0,1]\)、\(q_0=0\)、\(q_{i+1}=q_i+d_i\)，(H14) 保证 \(q_i\in Q\)。此时
\[
 \|x_m-x_\infty\|\ge q_\infty-q_m\ge\frac{b\sqrt M}{2}W(t_m).
\]
另一方面，因 \(t\le\sqrt T\,W(t)\)，(H5)、(H7) 都给出只依赖 \(\nu\) 的常数乘 \(W(t_m)\) 的上界。类似地，(H3) 和 (H15) 在 \(V(R)<\infty\) 时给出 \(V(t_m)\) 阶的原轨道尾长界。构造可从任意充分小的正初距开始，因此这两项是相应全类最坏尾量的阶，未主张常数最优。若 \(\inf g>0\)，两积分均与 \(t\) 同阶，一步投影即给出 \(t\) 阶的下界。

对 \(0<\nu\le2\)，全类投影轨道有限长等价于 \(W(R)<\infty\)，由 (H4) 和圆盘反例即得。对 \(\nu>2\)，该保证等价于 \(V(R)<\infty\)。充分性来自投影非扩张，必要性来自 (H8) 后的投影步公式及 (H15) 所用的 \(\sum_i t_i=\infty\)。所以两个分支的点收敛判据相同，但投影长度判据不同。

<a id="dd1-hcm-endpoints"></a>
### 6. 可直接代入的临界例与适用边界

在 \(\nu>2\) 时，以下两例取 \(R=1\)，对 \(t>1\) 作常延。由 \(T-C_\nu=\nu(\nu-2)/4>0\)，所列余量都在规定范围内。

1. **点收敛、无限长且不 R 线性。** 取 \(t_i=1/(i+1)\)，使用 (H8) 的紧凸盒，令 \(Q=\{0\}\)。因 \(r_i=(1+t_i)^{-1}\)，可取 \(g(t)=C_\nu[1-(1+t)^{-2}]\)。此时 \(g(t)\sim2C_\nu t\)，故 \(W(1)<\infty,\ V(1)=\infty\)。直接计算得 \(\|x_i\|=\nu/[2(i+1)]\)，而 \(s_i\ge\nu/(i+2)\)。这同时否定在一般 Hilbert 闭凸类中由平方根积分推出原轨道或投影轨道有限长、R 线性收敛的断言。
2. **临界二次余量下有界而不弱收敛。** 取 \(t_i=1/\sqrt{i+1}\)，由这列距离重新确定盒的边长并添加圆盘坐标，令 \(b=1\)。此时 \(1-r_i^2=1/(i+2)\)，\(d_i=1/\sqrt{(i+1)(i+2)}\)，(H10) 恰给 \(g(t)=(C_\nu-1)t^2/(1+t^2)\)。在零附近 \(1/\sqrt{g(t)}\) 与 \(1/t\) 同阶，角度无界增长而增量趋零，两个聚点如上。

更一般地，若 \(g(t)\asymp t^\alpha\) 当 \(t\downarrow0\)，\(\alpha\ge0\)，则全类的 R 线性保证恰在 \(\alpha=0\) 成立，原轨道有限长保证恰在 \(\alpha<1\) 成立，强收敛保证恰在 \(\alpha<2\) 成立。两个积分端点都落在发散侧。

**与既有结果的关系。** [C522-v1](one_step_point_convergence.md#dd1-one-step-convex) 的两个基本平方估计给出 (H2)，其低 \(L\) 支的有限维证明利用相对内球。[现行闭凸解集定理](../../../发表成果整理/DD/sections/global.tex) 在 \(0<L<1/2\) 时明确保留了闭仿射包内点假设。紧凸盒不满足该假设。本文在此支用 (H6)–(H7) 取得无内球假设的充分性，并由 (H8)–(H15) 给出全类的反向构造。对有限维闭凸类单独量化时，这一支已有更强结论。

[C513-v1](convex_target_integral_thresholds.md#dd2-convex-projection-threshold) 的 (CP1) 要求其逆残差模至多为 \(2t\)，线性情形对应 \(0<\nu\le2\)。在其有限维及连续非减缺陷预算等前提下，代入该文的逆残差模 \(\nu t\) 和相对余量 \(2g(t)/\nu^2\)，(CP16) 的两积分分别为 \(W(t)/\sqrt2\) 与 \(\nu V(t)/2\)。该文还处理更一般的非线性模和振荡余量级数，并给出连续单值原算子见证。本记录以固定的非减余量下界为数据，允许跳跃和非单调的 \(D\)，未把必要性推及固定的某个 \(S\)、连续单值 \(F\)、唯一预解式或更具体的分裂算法。

**独立复核时的关键检查。** 从 (H8) 的尾向量内积重算缺陷系数，再由 (H11) 逐一检查新增边、投影边和聚点的完整纤维。把 \(g\) 换成有跳跃的非减函数时，(H12) 只对连续的 \(f_b\) 求逆，(H13) 对两种积分分别使用 \(2t_{i+1}\ge t_i\)。若遗漏这一缩放，右端点采样的和只自动给出积分的一侧估计，尚不能证明发散方向。
