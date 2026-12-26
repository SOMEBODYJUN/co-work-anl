# 完备平坦几何与真正曲几何的能力边界

固定原向量场、原时间和整个空间。单调性为 \(S_g(F)=\tfrac12\mathcal L_Fg\succeq0\)，平坦为截面曲率恒零，完备为度量空间完备。以下两个全空间分离均允许任意光滑正定度量；不把平坦度量限定为常矩阵。第一部分对应 C537，三维唯一零点部分对应 C538。完备性是这些排除结论的前提。

<a id="flat-curved-separation"></a>

## 二维全局 Lipschitz 分离族

平坦指截面曲率恒为零。所有度量光滑正定，单调指 \(S_g(F)=\tfrac12\mathcal L_Fg\succeq0\)。保持原切向量场及其时间参数。令 \(U=\mathbb R^2\)，坐标为 \((s,t)\)，取 \(0<|\varepsilon|<2/3\)，记
\[
 D=1+t^2,\qquad E=1+2t^2,\qquad
 H(s,t)=t\left(1+\frac{\varepsilon\sin s}{D}\right),\qquad
 F=H\partial_t .
\]
该场全域 Lipschitz，欧氏不单调。它同时容许下列两种完备单调度量，且**不存在任何完备平坦单调度量**。
\[
 g_1=dt^2+\frac{E}{D}ds^2,\qquad
 g_2=dt^2+\cosh^2(t)\,ds^2 .
\]
\(g_1\) 与欧氏度量全域一致可比，零线上高斯曲率为 \(-1\)。\(g_2\) 为全平面完备常曲率 \(-1\) 度量，无全局欧氏一致上界。此断言不排除不完备平坦度量。

**曲度量的直接验证。** 令 \(e=|\varepsilon|\)，则
\[
 H_s=\frac{\varepsilon t\cos s}{D},\qquad
 H_t=1+\frac{\varepsilon(1-t^2)\sin s}{D^2}\ge1-e.
\]
二者有界，故场全域 Lipschitz。欧氏应变的行列式为 \(-H_s^2/4\)，在 \(s=0,\ t\ne0\) 时严格负。对 \(g=dt^2+W(t)^2ds^2\)，按 \((s,t)\) 的坐标顺序，
\[
 S_g(F)=\begin{pmatrix} H W W' &H_s/2\\ H_s/2&H_t\end{pmatrix},\qquad
 \det S_g(F)= t\!\left(1+\frac{\varepsilon\sin s}{D}\right)WW'
 \left(1+\frac{\varepsilon(1-t^2)\sin s}{D^2}\right)
 -\frac{\varepsilon^2 t^2\cos^2 s}{4D^2}.
\]
两种选择分别给 \(WW'=t/D^2\) 和 \(WW'=\sinh t\cosh t\)，均有 \(tWW'\ge t^2/D^2\)。因此
\[
 \det S_g(F)\ge \frac{t^2}{D^2}\left[(1-e)^2-e^2/4\right]\ge0.
\]
结合 \(H_t>0\) 得到全部方向单调，离开零线后严格正定。两度量均不小于欧氏度量，故完备，且 \(g_1\le 2I\)。由 \(K=-W''/W\) 得
\[
 K_{g_1}=\frac{6t^4+2t^2-1}{D^2 E^2},\qquad K_{g_2}=-1.
\]

**排除每一种完备平坦几何。** 反设存在完备平坦单调度量 \(g\)。由单连通、完备及零曲率，存在到整个欧氏平面的光滑等距微分同胚 \(\Phi\)。具体地，取一点的正交标架，以该点指数映射作全域参数，Cartan–Hadamard 给其为微分同胚，零曲率 Jacobi 场公式给其微分为平行移动。故 \(Y=\Phi_*F\) 在整个欧氏平面上满足 \(\operatorname{sym}DY\succeq0\)，沿直线积分得两点单调。

\(Y\) 的零集恰为 \(\Phi(\mathbb R\times\{0\})\)。它是闭的一维无边界嵌入子流形且凸。为证凸性，对任意两零点的凸组合 \(z\)，将单调性不等式作同一凸组合可得 \(\langle Y(x),x-z\rangle\ge0\) 对所有 \(x\) 成立。代入 \(x=z\pm h v\)，令 \(h\downarrow0\) 即得 \(Y(z)=0\)。该零集若含三个不共线点就包含实心三角形，违背维数，故在一直线内。又在该直线内既开又闭，因而是整条直线。作欧氏刚体变换将之写为 \(\{(u,0)\}\)。

任取 \((u,v)\)，与任意零点 \((a,0)\) 比较得
\[
 (u-a)Y_1(u,v)+vY_2(u,v)\ge0\qquad(\forall a\in\mathbb R).
\]
令 \(a\) 趋向两个无穷端，知 \(Y_1\equiv0\)。此时 \(\det(\operatorname{sym}DY)=-(\partial_uY_2)^2/4\ge0\)，故 \(Y=(0,h(v))\)。因此零线上 \(DY\) 的特征值恒为 \(0,h'(0)\)。然而在每个原零点 \(p=(s,0)\)，
\[
 DY(\Phi(p))=D\Phi(p)\,DF(p)\,D\Phi(p)^{-1},
 \qquad \sigma(DF(s,0))=\{0,1+\varepsilon\sin s\}.
\]
相似关系来自求导时含 \(D^2\Phi\) 的一项被 \(F(p)=0\) 消去。横向特征值非常数，矛盾。证毕。

此例的全域、完备性与同一切向量场均已固定。零集有正维，故无法要求强单调。原场对每一零点 \(p=(a,0)\) 甚至满足 \(\langle F(x),x-p\rangle\ge\|F(x)\|_2^2/(1+e)\)。上述分离只涉及单调化，不蕴含所有平坦算法失败。


<a id="vertical-flat-boundary"></a>

## 法向纤维类的全域充要判别

令 \(d\ge1\)，\(U=\mathbb R^d_s\times\mathbb R_t\)，\(F=H(s,t)\partial_t\)。假设 \(H\) 光滑，\(H(s,t)=0\) 当且仅当 \(t=0\)，\(\lambda(s)=\partial_t H(s,0)>0\)，且 \(F\) 的双向流完备。全域 Lipschitz 是最后一项的充分条件。则

1. 每一个这样的场都容许完备的常截面曲率 \(-1\) 单调度量。
2. 存在完备平坦单调度量，当且仅当 \(\lambda\) 为常数。

两者均在整个原空间上检验 \(S_g(F)\succeq0\)，不要求全域欧氏一致可比。不主张对有限时间逃逸场也有同一判据。

**横向坐标。** 由 \(H(s,t)=tA(s,t)\)，\(A(s,t)=\int_0^1\partial_t H(s,ut)\,du\)，得 \(A\) 光滑且处处正。设
\[
 v(s,t)=t\exp\!\left[\int_0^t \left(\frac{\lambda(s)}{H(s,\tau)}-\frac1{\tau}\right)d\tau\right].
\]
被积函数为 \((\lambda(s)-A(s,\tau))/(\tau A(s,\tau))\)，在 \(\tau=0\) 有光滑延拓。因而 \(v_t(s,0)=1\)，其他点 \(v_t=\lambda(s)v/H>0\)。沿原场 \(Fv=\lambda(s)v\)。对每个固定 \(s\)，从正、负两个半轴各取一点，随原场正时间趋于无穷，\(v\) 分别趋于正、负无穷。正时间完备性保证两段都存在。于是 \((s,t)\mapsto(s,v)\) 为全域光滑微分同胚，原场在此坐标下是 \(\lambda(s)v\partial_v\)。若 \(\lambda\) 恒定，直接拉回欧氏度量 \(dv^2+|ds|^2\)，即得完备平坦单调度量。

**曲度量。** 先在底空间 \(\mathbb R^d\) 上取标准双曲空间的指数坐标度量
\[
 h_0=dr^2+\sinh^2 r\,d\Omega^2
\]
（\(d=1\) 时取欧氏直线），故 \(h_0\succeq I\)。取光滑非降 \(\alpha:[0,\infty)\to[1,\infty)\) 使 \(2\alpha(|s|^2)\ge|\nabla\log\lambda(s)|_2\)，由紧球上取累积上界并提前一段平滑升阶即可。映射 \(P(s)=\alpha(|s|^2)s\) 的最小奇异值至少为 \(\alpha(|s|^2)\)，沿射线严格递增并覆盖全径，故为全域微分同胚。于是 \(h=P^*h_0\) 满足 \(|d\log\lambda|_h\le2\)，这里微分用对偶范数。取
\[
 g=dv^2+\cosh^2 v\,h .
\]
该度量与整张 \(\mathbb H^{d+1}_{-1}\) 等距。在双曲面模型中将底面点记为 \(p\in\mathbb H^d_{-1}\)，映射 \((p,v)\mapsto(\cosh v\,p,\sinh v)\) 是到整张上叶的微分同胚，拉回 Lorentz 内积正是上式。这同时给出完备性与常负曲率。

在 \((\xi,b)\in T_s\mathbb R^d\times\mathbb R\) 上的应变为
\[
 S_g(F)((\xi,b),(\xi,b))=
 \lambda v\sinh v\cosh v\,|\xi|_h^2+
 vb\,d\lambda(\xi)+\lambda b^2
 \ge \lambda(|v|\,|\xi|_h-|b|)^2 .
\]
最后一步使用 \(v\sinh v\cosh v\ge v^2\) 和 \(|d\lambda|_h\le2\lambda\)。通过上述横向坐标拉回，得到原场的全域完备负曲率单调度量。

**平坦必要性。** 由二维分离族的全平坦坐标和凸性论证，零集的像为闭凸无边界嵌入超曲面。它的仿射包维数至少为 \(d\)，否则无法包含其 \(d\) 维切空间的平移。若维数为 \(d+1\)，由凸性将含满维单形，矛盾。故像在某仿射超平面中，且相对该超平面开闭，于是等于整个超平面。将其写为 \(\{(u,0)\}\)。逐一与 \((u+a,0)\) 比较，任意 \(a\in\mathbb R^d\) 迫使场的水平分量恒为零。应变矩阵的各水平对角元均为零，正半定性使对应的整行均零。因此竖向分量只依赖高度。沿整个超平面法向特征值为常数，零点处导数的相似不变性即要求 \(\lambda(s)\) 恒定。证毕。

<a id="single-zero-rotation-separation"></a>

## 三维唯一零点的旋转分离族

在 \(U=\mathbb R^2_y\times\mathbb R_z\) 上取 \(J(y_1,y_2)=(-y_2,y_1)\)，令
\[
 0<\varepsilon\le\tfrac12,\qquad
 f(y)=\frac{|y|^2}{1+|y|^2},\qquad
 H(y,z)=z\left(1+\frac{\varepsilon f(y)}{1+z^2}\right),\qquad
 F(y,z)=(Jy,H(y,z)).
\]
该场光滑、全局 Lipschitz 且仅有原点一个零点。它在整张三维双曲空间度量下单调，却在 \(\mathbb R^3\) 上的任何完备平坦度量下都不能单调化。

**正向构造。** 写 \(r=|y|\)，取
\[
 h=dr^2+\sinh^2r\,d\theta^2,\qquad
 g=dz^2+\cosh^2 z\,h .
\]
\(h\) 的球心按指数坐标光滑延拓，\(h\succeq I\)。由 法向纤维判别 中的双曲面等距映射，\(g\) 完备且所有截面曲率均为 \(-1\)，无欧氏全域一致上界。平面旋转是该度量的等距群，故 \((Jy,0)\) 应变恒零。令 \(D=1+z^2\)，直接求导有
\[
  |df|_h\le|\nabla f|_2=\frac{2r}{(1+r^2)^2}\le1,\qquad
 d_y H=\frac{\varepsilon z}{D}\,df,\qquad
 H_z=1+\frac{\varepsilon f(y)(1-z^2)}{D^2}\ge1-\varepsilon.
\]
这些导数有界，给出场的欧氏全局 Lipschitz 性及双向完备性。对任意水平向量 \(\xi\) 和竖直速度 \(b\)，
\[
 \begin{aligned}
 S_g(F)((\xi,b),(\xi,b))
   &=H\sinh z\cosh z\,|\xi|_h^2+b\,d_yH(\xi)+H_z b^2\\
   &\ge z^2|\xi|_h^2-\varepsilon |z|\,|\xi|_h |b|+(1-\varepsilon)b^2\ge0 .
 \end{aligned}
\]
最后一个二元二次型的行列式为 \(1-\varepsilon-\varepsilon^2/4>0\)。欧氏应变的水平块为零，混合块在 \(r>0,z\ne0\) 时非零，因此欧氏不单调。

**任意完备平坦度量的障碍。** 设 \(Q\) 为 \(-F\) 流的时间 \(T=2\pi\) 映射。水平分量整圈回到原位，若 \(z\ne0\)，则 \(|z|\) 严格下降，故
\[
 \operatorname{Fix}Q=\mathbb R^2\times\{0\},\qquad
 DQ(y,0)=\operatorname{diag}\!\left(I_2,e^{-T(1+\varepsilon f(y))}\right).
\]
导数公式来自沿零高度轨道的竖向变分方程，因 \(d_yH(y,0)=0\) 且 \(f\) 在旋转下恒定。特别地，横向乘子随半径变化。

若有完备平坦单调度量，以其全域欧氏等距坐标 \(\Phi\) 表示，则 \(N=\Phi Q\Phi^{-1}\) 在整个欧氏三维空间非扩张。确实 \(-F\) 的流微分不增长，取连接曲线长度下确界即可。欧氏非扩张映射的固定集闭且凸。两个固定点间线段上的任一点，其像到两端的距离均不增加，三角不等式只能取等，故像等于该点。由法向纤维判别的维数论证，\(\Phi(\operatorname{Fix}Q)\) 为整张仿射平面。作刚体变换把它写为 \(\{(u,0):u\in\mathbb R^2\}\)。

记 \(N(u,w)=(B(u,w),C(u,w))\)。与任意固定点 \((a,0)\) 比较有
\[
 |B(u,w)-a|^2+|C(u,w)|^2\le |u-a|^2+w^2
 \qquad(\forall a\in\mathbb R^2).
\]
一次项迫使 \(B(u,w)=u\)。再比较任意两个同高点 \((u,w),(u',w)\)，水平方向已经用尽原距离，因此 \(C(u,w)=C(u',w)\)。于是 \(N=(u,c(w))\) 的导数在整个固定平面上恒为 \(\operatorname{diag}(I_2,c'(0))\)。固定点处 \(DN(\Phi(p))=D\Phi(p)DQ(p)D\Phi(p)^{-1}\)，与原横向乘子变化矛盾。证毕。

三维旋转分离族 的原点线性化为 \(J\oplus1\)，满足半单虚轴谱条件。这里用的是整周期固定点集的全域结构，原场零点没有正维分支。该证明不适用于所有不完备平坦度量，也没有推出所有平坦算法失败。



## 实际黎曼近端步

**完整近端步。** 上述常负曲率构造均为有限维、完备、单连通、场光滑且定义在全空间、零集非空。故 [Hadamard 近端命题](riemannian_ppa.md#intrinsic-proximal-definition)给出每个正步长的全域唯一输出，任意初值及任意正下界步长序列收敛到一个零点。二维分离族 的两张度量和普通欧氏度量甚至给出相同近端方程。固定 \(s\) 的竖线是单位速测地线，由 \(g\ge I\) 也知道它在两端点间最短。输入 \((s,t_0)\) 的输出为 \((s,t)\)，其中 \(t_0=t+\ell H(s,t)\)，\(\ell>0\) 为步长。标量右端导数至少 \(1+\ell(1-e)\)，故满射单射，\(|t|\le |t_0|/[1+\ell(1-e)]\)。这里不靠 \(g_1\) 满足 Hadamard 条件。实际隐式求解成本、黑箱学习度量的代价和优于任意平坦算法的速率均未由这些结果推出。


<a id="jgo-original-examples"></a>

## 先例核对　可变法向谱及完备性

[da Cruz Neto、Ferreira、Lucambio Pérez、Németh，2003 年稿](https://optimization-online.org/wp-content/uploads/2003/08/709.pdf)，第 9–10 页 Problem 4.4 及式 (12) 后的计算，及[期刊版，JGO 35 (2006)](https://files.cercomp.ufg.br/weby/up/328/o/ConvMonTrans_2006.pdf?1332018765=)，第 65–66 页 Problem 4.4、式 (25) 后的计算，已有全平面场
\[
 X(x,y)=\big(e^x(\cosh y-1),e^{-x}\sinh y\big),
 \qquad g=dx^2+e^{2x}dy^2,\qquad K=-1 .
\]
零集为 \(y=0\)，直接求导得 \(DX(x,0)=\operatorname{diag}(0,e^{-x})\)。任意完备平坦单调度量不可能存在，这是上文平坦刚性对既有例子的直接推论。该场的导数无界，所列双曲度量也没有全局欧氏一致可比性。

[以作者主页所列 PDF 为准，Ferreira、Lucambio Pérez、Németh，JGO 31 (2005)](https://files.cercomp.ufg.br/weby/up/328/o/SingMonExtraGrad_2005.pdf?1332019309=)，第 142 页定理 6.2 已给出开凸域上光滑单调场的零集凸性。第 142–143 页 Example 6.1 的场是
\[
 Y(p_1,p_2)=(p_2\sinh p_1,1-\cosh p_1),\qquad p_2>0 .
\]
取 \(\Psi(x,y)=(y,e^{-x})\)，直接得到 \(\Psi_*X=Y\) 及
\(\Psi^*[(dp_1^2+dp_2^2)/p_2^2]=g\)。
原文有两处需单独核算。第 142 页末印作 \(g_{ii}=1/p_2\)，第 143 页所用双曲 Christoffel 符号对应 \(1/p_2^2\)。原文称 \(Y\) 在普通欧氏上半平面上非单调，然而
\(\operatorname{sym}DY=\operatorname{diag}(p_2\cosh p_1,0)\succeq0\)，在该凸域上沿线积分即得欧氏单调。故 \(\Psi^*(dp_1^2+dp_2^2)=dy^2+e^{-2x}dx^2\) 也使 \(X\) 单调。它平坦但不完备，因为固定 \(y\) 走向 \(x=+\infty\) 长度有限。这表明删掉完备性的结论确实会改变。

因此，曲度量可容许变化的法向谱已有明确实例，且结合初等平坦刚性即可推出一个分离例。不能将裸存在例、零集凸性或指定单调场的近端收敛列为新的发现。2006 年期刊版 §3.2 式 (12)–(13)、定理 1、命题 3 已给出 Hadamard 上完整隐式步、非空零集下的收敛和等距变换公式，原文参数为本文步长的倒数。本二维分离族可进一步比较全局 Lipschitz 场及一致可比的曲度量，法向纤维判别可比较完整纤维类的充要刻画，三维分离族可比较唯一零点的整周期障碍。尚未核定这些组合的外部优先性。


**证明复核。** [算法席的逐项重构](../../runs/RUN-20261226-intrinsic-monotonization/reports/translator.md#cf1-cf3-reconstruction)核对了应变、曲率、全域覆盖、零集与周期固定集的谱障碍。[精确符号复算](../../code/intrinsic_monotonization/verify_separation.py)只检查两个显式族的恒等式，不代替任意平坦度量的反证。
