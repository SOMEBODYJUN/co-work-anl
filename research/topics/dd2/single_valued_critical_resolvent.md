# 连续单值预解式下的两个临界余量反例

<a id="dd1-single-valued-critical"></a>
## C528-v1 · 线性与二次余量的端点

取任意 \(\lambda>0\) 和 \(0<L<1/2\)，令 \(\ell=\lambda L\)、\(\nu=1/L>2\)、\(T=\nu(\nu-1)\)。对 \(\alpha=1,2\)，各存在实 Hilbert 空间 \(H\)、紧凸集 \(S\subset H\) 和全域范数连续的单值映射 \(J:H\to H\)，使得
\[
 (I+\lambda F)^{-1}(x)=\{Jx\}\quad(x\in H),\qquad \operatorname{zer}F=\operatorname{Fix}J=S
\]
对某个闭图算子 \(F:H\rightrightarrows H\) 成立。记 \(d(x)=\operatorname{dist}(x,S)\)、\(P=P_S\)。在全空间中，对 \(y=Jx\) 有
\[
 d(y)\le \ell r_F(y),\qquad r_F(y)=\inf_{v\in F(y)}\|v\|,\qquad
 \langle x-y,y-Px\rangle\ge-[T-g(d(x))]d(x)^2,
 \tag{1}
\]
其中 \(g(t)=c\min\{t^\alpha,1\}\) 对 \(t>0\) 成立，\(g(0)=0\)，且 \(c>0\)。定义映射本身在距离窗 \(0<d(x)\le1\) 上的最紧区间余量
\[
 G(u)=T-\sup_{u\le d(x)\le1}
 \frac{[-\langle x-Jx,Jx-Px\rangle]_+}{d(x)^2},\qquad 0<u\le1.
 \tag{2}
\]
两个例子都满足 \(G(u)\asymp u^\alpha\) 当 \(u\downarrow0\)。

| 余量 | 一条唯一确定的轨道 \(x_{i+1}=Jx_i\) |
| --- | --- |
| \(\alpha=1\) | 依范数收敛到零，实际总路长发散，且不 R 线性收敛。 |
| \(\alpha=2\) | 有界，且 \(d(x_i)\to0\)，但具有不同的范数聚点，因而无弱极限。 |

两个构造沿用[紧凸盒的几何计算](hilbert_critical_margin.md#dd1-hcm-witness)。以下给出轨道和全域单值映射的直接公式，并检查完整原像。

### 1. 两条轨道的严格余量

令 \(H=\ell^2(\mathbb N_0)\times\mathbb R^2\)。给定严格递减到零的 \((t_i)\)，定义
\[
 h_i=\frac{\nu-2}{2}t_i,\qquad c_i=\sqrt{h_i^2-h_{i+1}^2},\qquad
 S_0=\{z\in\ell^2: |z_k|\le c_k\text{ 对所有 }k\ge0\}.
\]
因 \(\sum_{k\ge i}c_k^2=h_i^2\to0\)，盒内向量的尾部范数一致趋零，且每个有限维截断是紧盒。故闭凸集 \(S_0\) 在范数下紧。记 \(v_i=(c_k\mathbf 1_{\{k\ge i\}})_k\)，则 \(\|v_i\|=h_i\) 且 \(\langle v_i,v_{i+1}\rangle=h_{i+1}^2\)。给定紧凸集 \(Q\subseteq\mathbb R^2\) 和 \(q_i\in Q\)，取
\[
 S=S_0\times Q,\qquad
 x_i=\left((-1)^i\frac{\nu}{\nu-2}v_i,q_i\right),\qquad
 p_i=\left((-1)^iv_i,q_i\right).
\]
按坐标投影可得 \(p_i=Px_i\)、\(d(x_i)=t_i\)。设 \(y_i=x_{i+1}\)、\(s_i=\|x_i-y_i\|\)、\(r_i=t_{i+1}/t_i\)、\(b_i=\|q_{i+1}-q_i\|\)，并记 \(C_\nu=\nu(3\nu-2)/4\)。尾向量的内积恒等式给出
\[
 \begin{aligned}
 s_i^2&=\frac{\nu^2}{4}(t_i^2+3t_{i+1}^2)+b_i^2>\nu^2t_{i+1}^2,\\
 \langle x_i-p_i,y_i-p_i\rangle&=t_i^2-\frac{\nu}{2}(t_i^2+t_{i+1}^2)<0,\\
 T+\frac{\langle x_i-y_i,y_i-p_i\rangle}{t_i^2}
 &=C_\nu(1-r_i^2)-\frac{b_i^2}{t_i^2}.
 \end{aligned}
 \tag{3}
\]
例如，第二式把 \(y_i-p_i\) 写为 \(x_i-p_i-(x_i-y_i)\) 即得。第三式由 \(\langle x_i-y_i,y_i-p_i\rangle=\langle x_i-y_i,x_i-p_i\rangle-s_i^2\) 展开。

当 \(\alpha=1\)，取 \(t_i=1/(i+1)\)、\(Q=\{0\}\)、\(q_i=0\)。式 (3) 的最后一行等于 \(C_\nu[1-(1+t_i)^{-2}]\)，在 \(0<t_i\le1\) 时不小于 \(3C_\nu t_i/4\)。当 \(\alpha=2\)，取 \(t_i=1/\sqrt{i+1}\)、\(Q\) 为闭单位圆盘，令
\[
 b_i=t_i\sqrt{1-r_i^2}=\frac1{\sqrt{(i+1)(i+2)}},\qquad
 \theta_0=0,\quad \theta_{i+1}=\theta_i+2\arcsin(b_i/2),\quad
 q_i=(\cos\theta_i,\sin\theta_i).
\]
弦长恰为 \(b_i\)。式 (3) 的最后一行等于 \((C_\nu-1)t_i^2/(1+t_i^2)\)，不小于 \((C_\nu-1)t_i^2/2\)。两例均可取
\[
 c=(C_\nu-1)/4,\qquad D(t)=[T-g(t)]t^2,\qquad D(0)=0.
\]
因 \(T-C_\nu=\nu(\nu-2)/4>0\)，有 \(D(t)\ge0\) 且 \(D\) 连续。两例的每一对 \((x_i,y_i)\) 都严格满足 \(\langle x_i-y_i,y_i-p_i\rangle+D(t_i)>0\)。

### 2. 全域连续单值的构造

对任意 \(x\in H\)，写 \(p=Px\)、\(n=x-p\)、\(t=\|n\|\)。令
\[
 E_i(x)=\|x-y_i\|-\nu t_{i+1},\qquad
 N_i(x)=-\langle n,y_i-p\rangle,\qquad
 B_i(x)=\langle x-y_i,y_i-p\rangle+D(t).
\]
式 (3) 与所选 \(D\) 保证 \(E_i(x_i),N_i(x_i),B_i(x_i)>0\)。在距离轴上取开区间 \((l_i,u_i)\)，其中 \(l_i=(t_i+t_{i+1})/2\)，\(u_i=(t_{i-1}+t_i)/2\) 对 \(i\ge1\) 成立，\(u_0=3t_0/2\)。这些区间互不相交，且在 \(t>0\) 的任一紧子区间上只出现有限个。定义
\[
 w_i(x)=\max\left\{0,\min\left\{1,\frac{t-l_i}{t_i-l_i},\frac{u_i-t}{u_i-t_i},
 \frac{E_i(x)}{E_i(x_i)},\frac{N_i(x)}{N_i(x_i)},\frac{B_i(x)}{B_i(x_i)}\right\}\right\},
 \qquad
 Jx=p+\sum_{i\ge0}w_i(x)(y_i-p).
 \tag{4}
\]
每个输入至多有一个正权重，因此 (4) 定义全空间上的单值映射。\(w_i(x_i)=1\)，故 \(Jx_i=y_i\)。每个权重连续。由于 \(t>0\) 处局部只有有限个权重参与，\(J\) 在 \(H\setminus S\) 连续。\(x\in S\) 时所有权重为零，所以 \(Jx=x\)。

现在验证所有输入的方向缺陷与距离界。若权重全为零，\(Jx=p\)，两条不等式立即成立。若 \(w=w_i(x)>0\)，令 \(z=y_i-p\)，则 \(\langle n,z\rangle<0\)、\(\|n-z\|>\nu t_{i+1}\) 及 \(\langle n-z,z\rangle>-D(t)\)。因 \(Jx=p+wz\)，凸性给出 \(d(Jx)\le w d(y_i)=w t_{i+1}\)。另一方面，
\[
 \|n-wz\|^2-w^2\|n-z\|^2
 =(1-w)\bigl[(1+w)\|n\|^2-2w\langle n,z\rangle\bigr]\ge0.
\]
故 \(d(Jx)\le L\|x-Jx\|\)。方向内积同时满足
\[
 \langle x-Jx,Jx-p\rangle
 =w\langle n-z,z\rangle+w(1-w)\|z\|^2\ge-D(t).
 \tag{5}
\]
由 (5)，若 \(s=\|x-Jx\|\)，则 \(s^2-st\le D(t)\le Tt^2\)。由于 \(\nu(\nu-1)=T\)，解二次不等式得 \(s\le\nu t\)。对任何 \(x_*\in S\)，于是有 \(\|Jx-x_*\|\le (1+\nu)\|x-x_*\|\)，这也证明 \(J\) 在 \(S\) 上连续。

### 3. 完整预解式、真残差与精确零点集

定义 \(F(y)=\{(x-y)/\lambda:x\in H,\ Jx=y\}\)，约定空纤维的真残差为 \(+\infty\)。对任意 \(x,y\)，
\[
 y\in(I+\lambda F)^{-1}(x)
 \quad\Longleftrightarrow\quad (x-y)/\lambda\in F(y)
 \quad\Longleftrightarrow\quad Jx=y.
\]
所以完整预解式恰为 (4)。\(F\) 的图由 \(J\) 的闭图经线性同胚 \((x,y)\mapsto(y,(x-y)/\lambda)\) 得到，故为闭图。对每个有前像的 \(y\)，上一节的全域估计逐一给出
\[
 d(y)\le L\|x-y\|\quad\text{对所有 }x\text{ 满足 }Jx=y.
\]
对完整前像取下确界即得 \(d(y)\le \ell r_F(y)\)。这一证法允许非单射和残差下确界不取到。取 \(y=x\) 说明每个固定点都满足 \(d(x)=0\)，结合 \(J|_S=I\) 得 \(\operatorname{zer}F=\operatorname{Fix}J=S\)。

### 4. 实际区间余量与轨道结论

式 (5) 给 \(G(u)\ge c u^\alpha\) 对 \(0<u\le1\) 成立。对 \(t_{i+1}<u\le t_i\)，区间上确界包含 \(x_i\)。即使该步内积为正，取负部仍给
\[
 G(u)\le T+\frac{\langle x_i-y_i,y_i-p_i\rangle}{t_i^2}.
\]
右侧在第一例不超过 \(2C_\nu t_i\)，在第二例不超过 \((C_\nu-1)t_i^2\)，而两例均有 \(t_i\le2u\)。故 \(G(u)\asymp u^\alpha\)。这给出了完整映射在整个距离窗上的余量阶，包括权重全为零的输入。

第一例有 \(\|x_i\|=\nu/[2(i+1)]\)，且 \(s_i\ge\nu/(i+2)\)。故轨道依范数收敛到零，总路长发散，也不能有几何速率。第二例的 \(\ell^2\) 分量范数为 \(\nu t_i/2\to0\)，而累积转角发散，因每次角增量至少为 \(b_i\)、\(\sum_i b_i=\infty\)。角增量趋零，故首次越过 \(2k\pi\) 与 \((2k+1)\pi\) 的点分别给出范数聚点 \((0,(1,0))\) 与 \((0,(-1,0))\)。唯一确定的轨道因此有界且无弱极限。

### 5. 自检与范围

- **一维。** 取 \(S=\{0\}\) 时，\(d(y)\le L\|x-y\|\le L[d(x)+d(y)]\)，立即给出收缩因子 \(L/(1-L)<1\)。上述端点不能由单点零集复现。
- **二维。** 对单位闭圆盘，若 \(0<t\le2/(\nu-1)\)，则 \(p-(\nu-1)(x-p)\in S\)。写 \(\delta=y-x+\nu(x-p)\)、\(K=2\nu^2-\nu\)，由式 (1) 配方得 \(\|\delta\|^2/\nu+2g(t)t^2\le K(t^2-d(y)^2)\)。此时 \(d(y)\le\|\delta\|\)，故 \(d(y)/t\le\sqrt{\nu K/(1+\nu K)}<1\)。这与闭仿射包内球下的结论一致。
- **尺度与维数。** 两例都从 \(t_0=1\) 出发，\(t_i\downarrow0\)；式 (2) 的正环带余量由 (1) 统一控制。每个盒的闭仿射包含全部坐标轴，且盒尾宽度趋零，故其 \(\ell^2\) 仿射方向无内球。第二例附加的二维圆盘不改变这一点。式 (3) 中 \(r_i\) 是距离比，完整真残差始终记为 \(r_F\)。

两例的预解式均连续且处处唯一。原算子 \(F\) 允许空值与多值，且 (4) 允许不同输入投影到同一个零点。因而这些反例的范围是连续单值预解式，不包括同胚预解式或连续单值原算子的附加要求。
