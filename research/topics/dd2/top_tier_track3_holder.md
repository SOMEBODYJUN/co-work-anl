# 退化饱和损失下的近端轨道长度

<a id="track-3-2"></a>
## 3.2 一致线性观测的非凸回归

设 \(A\in\mathbb R^{N\times n}\) 的秩至少为一，\(b\in\operatorname{ran}A\)，各观测权重 \(w_j>0\)。允许观测冗余和参数不可辨识。考虑
\[
 \min_{x\in\mathbb R^n} f(x)=\sum_{j=1}^N w_j\,\rho_p((Ax-b)_j),
 \qquad \rho_p(s)=\frac{|s|^p}{p(1+|s|^p)},\qquad
 \frac52\le p<3.
 \tag{1}
\]
当 \(p=2\) 时，损失等于 [Barron，CVPR 2019，式 (6)](https://openaccess.thecvf.com/content_CVPR_2019/papers/Barron_A_General_and_Adaptive_Robust_Loss_Function_CVPR_2019_paper.pdf) 中尺度为 \(1/2\) 的 Geman–McClure 损失的四分之一。这里把平方换成 \(p\) 次幂，保留大残差处的饱和性，使原点处二阶曲率消失。下文研究这一改型在一致数据下的数学性质。

令 \(F=\nabla f,\ S=\{x:Ax=b\},\ d(x)=\operatorname{dist}(x,S)\)。记 \(\sigma_+\) 为 \(A\) 的最小正奇异值，并令
\[
 m=p-1,\quad B=\|A\|,\quad
 w_-=\min_j w_j,\quad w_+=\max_j w_j,\quad
 L_f=(p+1)w_+B^2.
\]
固定 \(0<\lambda<1/L_f\)，作原目标的精确近端迭代
\[
 x^{k+1}=\mathop{\rm argmin}_{y}
 \left\{f(y)+\frac{\|y-x^k\|^2}{2\lambda}\right\}.
 \tag{2}
\]

**定理。** 函数 \(f\) 非凸且 \(L_f\)-弱凸，\(\operatorname{zer}F=\operatorname{argmin} f=S\)。每个近端子问题都有唯一全局极小点。对任意 \(R>0\)，在 \(d(y)\le R\) 上，真残差 \(r_F(y)=\|F(y)\|\) 与 \(d(y)^m\) 同阶，最优 Hölder 误差界指数为 \(1/m\)，每个解附近的线性误差界都失效。从任意初值出发，(2) 都以有限长度收敛到 \(P_S(x^0)\)。

以下用[现稿的三段补偿与耦合长度势](../../../发表成果整理/DD/sections/dd2.tex)证明轨道结论。只保留零缺陷和同一 Hölder 模时，三段判据允许的每个比较级数都发散，而耦合长度势仍给出有限尾长。保留内积的正下界后，同一模型还能使用第三段补偿。

### 完整近端关系与真残差

**证明。** 对 \(s\ne0\)，有
\[
 \rho_p'(s)=\frac{|s|^{p-2}s}{(1+|s|^p)^2},\qquad
 \rho_p''(s)=\frac{|s|^{p-2}[(p-1)-(p+1)|s|^p]}{(1+|s|^p)^3}.
\]
两式均连续延拓为零。因为 \(|s|^{p-2}/(1+|s|^p)^2\le1\)，所以 \(|\rho_p''(s)|\le p+1\)。由链式法则，\(\|\nabla^2 f\|\le L_f\)。任取 \(x_*\in S\) 和 \(Ad\ne0\)，沿直线 \(x_*+\tau d\)，当 \(\tau\) 充分大时，每个非恒定损失项的二阶导数都为负，故 \(f\) 非凸。式 (2) 中的目标至少 \((1/\lambda-L_f)\)-强凸且强制，唯一极小点恰是完整方程 \(x=y+\lambda F(y)\) 的唯一解。

对任意 \(y\)，记 \(p_y=P_S(y),\ e=y-p_y,\ a=\|e\|,\ h=Ay-b=Ae\)。由于 \(e\perp\ker A\)，有 \(\sigma_+ a\le\|h\|\le Ba\)。又 \(F(y)=A^{\mathsf T}(w_j\rho_p'(h_j))_j\)，故
\[
 \langle F(y),e\rangle=\sum_{j=1}^N
 \frac{w_j|h_j|^p}{(1+|h_j|^p)^2}.
 \tag{3}
\]
此和为零恰在 \(S\) 上，且 \(F\) 在 \(S\) 上为零。由 (1) 各项非负，得到 \(\operatorname{zer}F=\operatorname{argmin}f=S\)。

当 \(a\le R\) 时，令
\[
 c_R=\frac{w_-N^{1-p/2}\sigma_+^p}{(1+(BR)^p)^2},\qquad C=w_+B^p .
\]
由 \(\sum_j|h_j|^p\ge N^{1-p/2}\|h\|^p\)，(3) 给 \(\langle F(y),e\rangle\ge c_R a^p\)。再由 Cauchy–Schwarz 不等式和 \(\|h\|_{2m}\le\|h\|\)，
\[
 c_R a^m\le r_F(y)\le B w_+\|h\|_{2m}^m\le C a^m .
 \tag{4}
\]
于是 \(d(y)\le(r_F(y)/c_R)^{1/m}\)。对任意 \(x_*\in S\)，沿任一单位法向 \(d\perp\ker A\) 取 \(y=x_*+\epsilon d\)。若指数 \(\beta>1/m\) 的误差界在 \(x_*\) 附近成立，则 \(\epsilon\le K C^\beta\epsilon^{m\beta}\)，令 \(\epsilon\downarrow0\) 即得矛盾。特别地，每个解附近的线性界都失败。

### 同一近端对的距离与方向

令 \(x=y+\lambda F(y),\ t=d(x),\ s=\|x-y\|\)。因 \(x-y\in\operatorname{ran} A^{\mathsf T}=(\ker A)^\perp\)，两点在仿射解集上的投影相同。因此 \(p_y\) 也是所需的输入最近锚，且
\[
 t^2=a^2+s^2+2\lambda\langle F(y),e\rangle,\qquad
 s=\lambda r_F(y).
 \tag{5}
\]
第二式使用 \(F\) 的单值性。(3) 和 (5) 先在全空间给 \(a\le t\)。于是距离管 \(t\le R\) 对全部输出不变，所有这些输出都适用 (4)。零距离输入驻定。对任意初值可固定 \(R>0,\ R\ge d(x^0)\)，此后在 \(0\le t\le R\) 上作估计，无需另设位置窗。

记
\[
 H=1+\lambda C R^{m-1},\qquad c=c_R/H^p,\qquad
 \psi(\xi)=(\xi/c)^{1/m}\quad(\xi\ge0).
 \tag{6}
\]
由 \(t\le a+s\le Ha\)，同一组数据给出
\[
 a\le\psi(r_F(y)),\qquad
 \langle x-y,y-P_S(x)\rangle\ge \lambda c t^p .
 \tag{7}
\]
选择略小的 \(c\) 是为了在下文两种内积估计中保持同一个 \(\psi\)。令 \(u=\lambda C R^{m-1}\)，因 \(c_R\le C,\ p>2\)，有
\[
 \lambda c R^{m-1}\le\frac{u}{(1+u)^p}\le\frac14 .
 \tag{8}
\]

<a id="track-3-2-potential"></a>
### 零缺陷下的第一支与耦合长度势

先只用 \(\Phi_0(t)=0\) 和 (6) 的 \(\psi\)。对 \(t>0\)，用下式唯一确定 \(\varphi_0(t)\in(0,t)\)，并令 \(\varphi_0(0)=0\)。
\[
 \varphi_0(t)^2+(\lambda c)^2\varphi_0(t)^{2m}=t^2.
 \tag{9}
\]
对任一目标 \(0\le\varphi(t)<t\)，严格超水平集为 \((c\varphi(t)^m,\infty)\)，故其下确界不在集合内。记 \(r=\varphi(t)/t,\ z=\lambda c\varphi(t)^m/t\)。取 \(\varphi=\varphi_0\) 时，\(r^2+z^2=1\)，从而 \(1-r\le z\le1+r\)。[三段补偿](core.md#dd2-main-theorem)的第一支恰取等号
\[
 -\Phi_0(t)/t^2=0=\Sigma(r,z)=(r^2+z^2-1)/2 .
\]
这给出 \(a\le\varphi_0(t)\)，也可直接用 (4)–(5) 验证。

**比较级数的限制。** 在同一 \((\Phi_0,\psi)\) 下，若 \(\varphi(t)<\varphi_0(t)\)，则 \(r^2+z^2<1\)，所以第一支的右端为负，第二支所需的 \(z>1+r\) 不可能，而第三支的 \(r(r-1)\) 在其定义域内也为负。故能通过三段判据的目标必有 \(\varphi\ge\varphi_0\)。任一连续非减比较函数 \(Q\ge\varphi\) 因而满足 \(Q^{\circ j}(t)\ge u_j:=\varphi_0^{\circ j}(t)\)。

对 \(t>0\)，由 (9) 得 \(u_j\downarrow0\)。令 \(\nu=2m-2\in[1,2)\)，则
\[
 u_{j+1}^{-\nu}-u_j^{-\nu}
 =\frac{1-(1+(\lambda c)^2u_{j+1}^{\nu})^{-\nu/2}}{u_{j+1}^\nu}
 \longrightarrow \tfrac{\nu}{2}(\lambda c)^2 .
\]
故 \(u_j\sim[(\nu/2)(\lambda c)^2j]^{-1/\nu}\)。此时步长根界 \(B_{\Phi_0}(t)=t\)，其非减上包络也是 \(t\)。由于 \(1/\nu\le1\)，[现稿的比较级数](../../../发表成果整理/DD/sections/dd2.tex)在每个正尺度都满足
\[
 \sum_{j\ge0}\overline B_{\Phi_0}(Q^{\circ j}(t))
 \ge\sum_{j\ge0}u_j=\infty .
 \tag{10}
\]

**耦合长度势。** 仍只用这两个控制函数。对 \(0\le t\le R\)，取
\[
 q(t)=\lambda\psi^{-1}(t/2)=\lambda c(t/2)^m,\qquad
 P(t)=\int_0^t\frac{u}{q(u)}\,du
 =\frac{2^m t^{2-m}}{\lambda c(2-m)} .
 \tag{11}
\]
由 (8)，\(q(t)\le t/2\)，且 \(D(t)=[-\Phi_0(t)]_+=0\le q(t)^2/4\)。因为 \(m<2\)，有 \(P(R)<\infty\)。

对 \(t>0\)，若 \(s<q(t)\)，则 \(a\le\psi(s/\lambda)<t/2\)，与 \(a\ge t-s\ge t/2\) 矛盾。因此在同一步上有 \(s\ge q(t)\) 和 \(t^2-a^2\ge s^2\)。利用 \(q\) 非减，
\[
 P(t)-P(a)\ge\frac{t^2-a^2}{2q(t)}
 \ge\frac{s^2}{2q(t)}\ge \frac{s}{2}.
 \tag{12}
\]
这里零缺陷使一般耦合长度势中的常数 \(4\) 可改成 \(2\)。沿 (2) 求和，记 \(t_k=d(x^k)\)，得
\[
 \sum_{j\ge k}\|x^{j+1}-x^j\|\le 2P(t_k).
\]
若 \(t_k\) 趋于正数，每步距离平方都至少减少一个固定正数，故 \(t_k\downarrow0\)。由 (5) 前的投影恒等式，\(P_S(x^k)=P_S(x^0)\)，因此 \(x^k\to P_S(x^0)\)。这完成了定理的证明。

<a id="track-3-2-signed"></a>
### 保留正内积后，第三支也给出有限长度

现在恢复 (7) 的正下界 \(\Phi_+(t)=\lambda c t^p\)，保留同一 \(\psi\)。取 \(\varphi_+(t)=t-\lambda c t^m\)。对 \(t>0\)，由 (8) 得
\[
 r=1-\lambda c t^{m-1}\ge3/4,\qquad
 z=(1-r)r^m<1-r,\qquad
 -\Phi_+(t)/t^2=-(1-r)\le r(r-1).
\]
这正是第三支。式 (8) 还给出 \(\Phi_+(t)\le t^2/4,\ \varphi_+'(t)\ge1-m/4>0\)。因此可取 \(Q=\varphi_+\)。对 \(u_{j+1}=Q(u_j),\ u_0=t>0\)，有 \(u_j\downarrow0\)，且
\[
 u_{j+1}^{1-m}-u_j^{1-m}
 =\frac{(1-\lambda c u_j^{m-1})^{1-m}-1}{u_j^{m-1}}
 \longrightarrow(m-1)\lambda c .
\]
故 \(u_j\) 与 \(j^{-1/(m-1)}\) 同阶，因 \(m<2\) 而可和。又 \(0\le\overline B_{\Phi_+}(u)\le u\)，所以此时比较级数也收敛。两次检验沿用同一 \(\psi\)，恢复正内积下界后可改取更强的目标 \(\varphi_+\)。由 (8)，所有允许目标均有 \(z\le1/4\)，本例不触发第二支。

原模型还能给出更强的实际尾界。对 \(a>0\)，以 \(e/a\) 为单位方向投影，得
\[
 t\ge\langle x-p_y,e/a\rangle
 \ge a+\lambda c_R a^m,\qquad
 t-a\le s\le\lambda C a^m .
\]
于是 \(s\le(C/c_R)(t-a)\)，实际尾长至多为 \((C/c_R)t_k\)。若 \(t_0>0\)，轨道不能有限步到达 \(S\)，否则 (5) 中 \(F(y)=0\) 会给出 \(x=y\in S\)。利用 \(a\le t\le Ha\)，对 \(u^{1-m}\) 用中值定理得
\[
 (m-1)\lambda c_R H^{-m}
 \le a^{1-m}-t^{1-m}
 \le (m-1)\lambda C .
\]
求和得到 \(t_k=\Theta(k^{-1/(p-2)})\)。

目标函数本身也满足幂型 Kurdyka–Łojasiewicz 梯度不等式。由 \(\|h\|_p\le\|h\|\) 得 \(f(y)\le C a^p/p\)，再由 (4) 得
\[
 \|\nabla f(y)\|\ge c_R(p/C)^{(p-1)/p}\,[f(y)-\min f]^{(p-1)/p}.
\]
因此 (10) 的分离限于同一零缺陷与残差模下的比较级数和耦合长度势。它不排除利用正内积或目标函数值的有限长度证明。

### 三个位置的相对观测

取 \(p=5/2\)、单位权重以及
\[
 A=\begin{pmatrix}1&-1&0\\0&1&-1\\-1&0&1\end{pmatrix},\qquad
 b=(1,1,-2)^{\mathsf T}.
\]
三条相对位置观测之和为零，第三条由前两条确定。解集是
\(S=(1,0,-1)^{\mathsf T}+\mathbb R(1,1,1)^{\mathsf T}\)。因 \(A^{\mathsf T}A=3I-\mathbf 1\mathbf 1^{\mathsf T}\)，有 \(B=\sigma_+=\sqrt3,\ L_f=21/2\)，可取 \(\lambda=1/12\)。例如 \(R=1/\sqrt3\) 时，
\[
 c_R=3/4,\quad C=3^{5/4},\quad H=5/4,\quad
 c=(3/4)(4/5)^{5/2}.
\]
误差界的最优指数为 \(2/3\)。零缺陷的最小比较序列按 \(1/j\) 衰减，而 (11) 的长度势正比于 \(\sqrt t\)。任意非解初值的实际距离按 \(k^{-2}\) 衰减。由投影恒等式，极限在三个位置上保留初始均值。这个确定性算例说明冗余和整体平移如何进入结论，未假设不一致的含噪数据也满足同一误差界。
