# 非双曲平面旋转场的精确单调化判别

<a id="degenerate-rotation"></a>

## 定理

令 \(J(x_1,x_2)=(-x_2,x_1)\)，本节 \(s=|x|^2\)，\(F=A(s)x+B(s)Jx\)，\(U=\mathbb R^2\)。取整数 \(m\ge1\)，\(A(s)=s^m a(s)\)，\(a,B\) 光滑于 \([0,\infty)\)，且 \(a(s)>0\) 处处成立。则下列三者等价。

1. 原点邻域上存在光滑正定的普通单调度量，不要求完备或曲率条件。
2. 存在光滑 \(b\) 使 \(B(s)=B(0)+s^m b(s)\)，且
   \[
     m^2 b(0)^2\le(2m+1)a(0)^2 . \tag{6}
   \]
3. 对任意 \(\kappa>0\)，存在与整张 \(\mathbb H^2_{-\kappa^2}\) 等距的全域度量使原场普通单调。

**必要性。** 在小圆盘上将任一可行度量沿旋转群拉回并平均。旋转保持 \(F\)，\(S_g(F)\) 对 \(g\) 线性，故平均度量仍可行。以常数归一化后 \(\bar g(0)=I\)，由半转对称性 \(\bar g=I+O(s)\)，\(D\bar g=O(\sqrt s)\)。常角速度 \(B(0)Jx\) 是 \(\bar g\) 的 Killing 场。若去掉该常角速度后所得场 \(V\) 满足 \(|V|=O(s^{k+1/2})\)、\(|DV|=O(s^k)\)，则
\[
 S_{\bar g}(F)=S_I(V)+O(s^{k+1}),\qquad
 S_I(V)=
 \begin{pmatrix}A+2s A'&s B'\\s B'& A\end{pmatrix}
\]
在欧氏单位径向、正角向标架下成立。若 \(B-B(0)\) 有阶 \(k<m\) 的首个非零项 \(\beta s^k\)，按 \(s^k\) 除后极限的两条对角为零，非对角为 \(k\beta\ne0\)，矛盾。故可光滑除以 \(s^m\)。取 \(k=m\)，极限矩阵对角为 \(((2m+1)a(0),a(0))\)，非对角为 \(mb(0)\)。半正定恰给出 (6)。

**充分性。** 由 (6)，即使等号成立也有 \(S_I(F)\succeq -L s^{m+1}I\) 于原点附近。使用 [C533-v1](complete_curved_metrics.md#complete-negative-curvature) 的 Poincaré 度量 \(h_D=e^{2u}I\)、\(u=\log[2D/(\kappa(D^2-s))]\) 时，\(F(u)=2s^{m+1}a(s)/(D^2-s)\)。故取 \(D\) 充分小，可得 \(S_{h_D}(F)\succ0\) 于 \(0<|x|<D\)，中心为零。以下说明非双曲时的全域延拓细节，避免误用 [C533-v1](complete_curved_metrics.md#complete-negative-curvature) 的指数衰减。\(-F\) 的半径满足 \(\dot r=-rA(r^2)<0\)，因而全域正向完备且趋零。

取 \(0<\delta<D/3\)，令 \(\beta\) 如 [C533-v1](complete_curved_metrics.md#complete-negative-curvature) 第二步，且在 \(|x|\le 3\delta\) 等于一。构造 \(Z=(1-\chi)F+\chi\lambda x\)，其中 \(\chi\) 在 \([\delta,2\delta]\) 内从零升到一，\(\lambda>\max_{[\delta,3\delta]} A(r^2)\)。由前述环带严格正余量和 [C533-v1](complete_curved_metrics.md#complete-negative-curvature) 的配方不等式，再取大 \(\lambda\) 可使 \(S_{h_D}(Z)\succeq0\) 至 \(3\delta\)。直至半径 \(3\delta\)，两场的径向速度均只依赖半径，且 \(Z\) 的径向速度不小于 \(F\)。故从同一截面出发，\(Z\) 到 \(3\delta\) 以前 \(\beta F\) 仍在 \(\beta=1\) 区域。\(Z\) 外部线性且处处径向外指，双向完备，其负流趋零。于是相同截面拼接得到 C533-v1 的式 (3)，那里 \(a=1/(\beta\circ\Psi^{-1})\) 是新坐标下的速度系数，与本节的径向系数 \(a(s)\) 无关。[C533-v1](complete_curved_metrics.md#complete-negative-curvature) 第四步以半径为自变量、取 \(c=0\)，该正文的式 (4) 仍然充分，式 (5) 仍全域可解，得到所需的完备常负曲率度量。反向 3 推出 1 直接成立。证毕。

例如 \(F=|x|^2x+(1+b|x|^2)Jx\) 对每个 \(b\in\mathbb R\) 都有 \(-F\) 的 GAS 平衡点，且 \(DF(0)=J\) 均半单。其单调化的充要条件为 \(|b|\le\sqrt3\)。故仅靠 GAS 和虚轴谱半单，不能处理一般非双曲情形。该判别尚未覆盖平坦到无穷阶的径向系数、角向依赖的一般扰动、多值图或度量全域一致可比要求。临界等号处的高阶余量和截面拼接已另由算法席独立重构；外部文献中是否已有相同判别尚未确定。


**非对称方向。** 一般非对称有限阶椭圆焦点的局部充要判据和锐渐近下界已见 [C540](focus_flow_invariant.md#focus-first-jet)。其一般全域延拓、多值图及无限阶分类仍开放。


<a id="complete-flat-rotation"></a>

## 同一旋转类也有完备平坦度量

**定理。** 沿用 [本页定理](#degenerate-rotation) 的 \(A(s)=s^m a(s),\ s=r^2,\ m\ge1,\ a(s)>0\)，旋转速度为 \(B(s)\)。其判据
\[
 B(s)=B(0)+s^m b(s),\qquad
 |m b(0)|\le \sqrt{2m+1}\,a(0)
\]
也等价于全域完备平坦单调度量存在。这里不需双向流完备。必要性直接用该定理的局部条件。

为证充分性，设 \(P(r)=rA(r^2)\)，则 \(\dot r=P(r)\)，\(\dot\theta=B(r^2)\)。记 \(C(s)=(1+2m)a(s)+2sa'(s)\)，有 \(P'(r)=s^m C(s)\)。取 \(0\le\chi(s)\le1\) 光滑，原点附近恒为 1，支撑在 \(C>0\) 的充分小区间中。令
\[
 q=\frac{m b(0)}{\sqrt{2m+1}\,a(0)},\qquad
 \widehat B(0)=B(0),\qquad
 \widehat B'(s)=q\chi(s)s^{m-1}\sqrt{a(s)C(s)}
\]
并在支撑外令该导数为零。于是 \(\widehat B(s)-B(s)=O(s^{m+1})\)。取
\[
 \psi(s)=\int_0^s\frac{\widehat B(u)-B(u)}{2u A(u)}\,du .
\]
分子光滑且消失到 \(m+1\) 阶，故被积函数光滑。令 \(\phi=\theta+\psi(r^2)\)，沿原场 \(\dot\phi=\widehat B(r^2)\)。

再选光滑 \(k(r)\ge0\)，在包含整个角速度变化区间的原点邻域恒零，其他地方使 \(P'+kP\ge0\)。这可令 \(k\) 在 \(P'>0\) 的小区间内从零过渡到 \(1+(P'/P)^2\)，以后保持后者。取
\[
 R(r)=\int_0^r \exp\!\left(\int_0^u k(v)\,dv\right)du .
\]
则 \(R=r\) 于角速度变化区间，\(R'\ge1\)，所以 \((r,\theta)\mapsto(R,\phi)\) 给出整个平面的光滑微分同胚，中心由光滑旋转矩阵 \(e^{\psi(|x|^2)J}\) 保证正则。拉回 \(dR^2+R^2d\phi^2\) 得完备平坦度量。在 \(R=r\) 且 \(C>0\) 的内区，欧氏正交极标架下应变为
\[
 \begin{pmatrix}s^m C(s)&s\widehat B'(s)\\s\widehat B'(s)&s^m a(s)\end{pmatrix},
 \qquad\det=s^{2m}a(s)C(s)(1-q^2\chi(s)^2)\ge0 .
\]
外区角速度为常数，故应变的两个特征值为 \(\partial_R(R'P)=P'+kP\ge0\) 和 \(R'P/R>0\)。中心连续延拓即可。该构造包括临界等号，未断言全域一致可比。


[独立复核](../../runs/RUN-20261226-intrinsic-monotonization/reports/adversary.md#flat-rotation-reconstruction)核对中心光滑性、角速度支撑、径向过渡与临界等号。因此这整个有限阶旋转类不能用作曲率不可替代的例子。阈值的数值常数已有复幂扇形先例，见[一般焦点正文](focus_flow_invariant.md#focus-first-jet)。
