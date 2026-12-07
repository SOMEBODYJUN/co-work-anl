# DD 的上极限余量与 Brezis--Lieb 型解耦候选

## 文献对应

用户提到的文章是 H. Brezis 与 E. Lieb 的 *A relation between pointwise convergence of functions and convergence of functionals*, Proceedings of the American Mathematical Society 88 (1983), 486--490, DOI `10.1090/S0002-9939-1983-0699419-3`。

其核心是解耦余量，而不是把 Fatou 引理的下界直接改写成等式。若 `f_n -> f` 几乎处处，且序列有统一的 `L^p` 控制，则

\[
\|f_n\|_p^p-\|f_n-f\|_p^p-\|f\|_p^p\longrightarrow0.
\]

一般函数型版本控制

\[
\int|j(f_n)-j(f_n-f)-j(f)|\,d\mu.
\]

证明先用任意小的 `epsilon` 把增长分解为一项依赖极限函数和一项依赖残差函数，再固定 `epsilon` 使用支配收敛，最后令 `epsilon` 趋于零。统一可积性是必要的边界条件。

## DD 中的逐边余量

对一条合法原近端边 `e=(x,y,p)` 定义

\[
L_e=\frac{d(y,S)}{\lambda r_F(y)},\qquad
\sigma_e=\frac{[-\langle x-y,y-p\rangle]_+}{d(x,S)^2},
\qquad
\kappa_e=\frac{d(y,S)}{d(x,S)}.
\]

在 C400/C483 的自由几何类中，逐边上界为

\[
\widehat\kappa_e=K(L_e,\sigma_e),
\quad
K(L,\sigma)=\min\left\{Lb,\,L\sqrt{\frac{1+2\sigma}{1+L^2}}\right\},
\quad
b=\frac{1+\sqrt{1+4\sigma}}2.
\]

分别取正则指数和单调指数的上极限会形成盒式上界

\[
\widehat\kappa_{\rm box}=K(\limsup L_e,\limsup\sigma_e).
\]

它丢掉了同一条边上的配对关系。候选解耦余量是

\[
\delta_e=\widehat\kappa_e-\kappa_e\ge0,
\qquad
G_n=\frac1n\sum_{j<n}\log\frac{\widehat\kappa_{e_j}}{\kappa_{e_j}}.
\]

若沿一条轨道 `liminf G_n >= g > 0`，并且

\[
\limsup_{n\to\infty}\frac1n\sum_{j<n}\log\widehat\kappa_{e_j}
\le \log\widehat\kappa<0,
\]

则

\[
\limsup_{n\to\infty}\frac1n\log\frac{d_n}{d_0}
\le \log\widehat\kappa-g.
\]

这是一个比单独的正则指数/单调指数上极限更精确的轨道平均收敛率。它使用逐边真实耦合，和 Brezis--Lieb 余量的作用相似。

## 需要进一步证明的整类版本

可在尺度壳 `I_j=(t_{j+1},t_j]` 上放置边测度 `nu_j`，以完整边的归一化剖面 `z_j` 和极限剖面 `z_*` 定义

\[
\mathcal R_j=
\int\left[J(z_*+z_j)-J(z_j)-J(z_*)\right]d\nu_j.
\]

若有点态壳收敛和统一可积性，则应当证明 `R_j -> 0` 或证明其可求和，从而把 DD 的耗散预算分解为极限核心和逃逸残差。仅有逐边点态收敛不能推出这一点，必须保留一个统一可积或增长控制条件。这是移植 Brezis--Lieb 方法时最重要的量词边界。

当前状态是研究候选，不新增正式 Claim。需用一个完整原图类构造 `G_n>0` 的严格例子，并和已有 C483 的逐边配对结果区分，证明该余量确实带来新的收敛率或有限长度信息。

## 一个可直接证明的平均缺口命题

设一条允许轨道的距离比为 `kappa_j=a_j/t_j`，逐边几何上界为 `K_j=K(L_j,sigma_j)`，并假设 `0<kappa_j<=K_j<1`。定义

\[
\mathfrak g_n=\frac1n\sum_{j=0}^{n-1}log\frac{K_j}{\kappa_j}.
\]

若 `liminf g_n >= g>0`，且 `limsup n^{-1}sum log K_j <= log K<0`，则

\[
\limsup_{n\to\infty}\frac1n\log\frac{t_n}{t_0}
\le \log K-g.
\]

证明只是对逐步恒等式 `log(t_n/t_0)=sum log kappa_j` 做加减，但它把逐边耦合损失变成了可累积的平均量。用 `K_j=K(L_j,sigma_j)` 时，这个量严格保留同一条边上的正则和单调数据，区别于 `K(limsup L_j, limsup sigma_j)` 的矩形上界。

## Brezis--Lieb 型测度版本

若在尺度壳或方向空间上给边数据加概率测度 `nu_n`，令 `z_n=(L_n,sigma_n)`、`z_n=z+r_n`，并对一个连续增长泛函 `J` 假设

\[
|J(a+b)-J(a)|\le\varepsilon\Phi_\varepsilon(a)+\Psi_\varepsilon(b),
\]

同时有 `z_n -> z` 几乎处处、`J(z)` 可积、`Psi_epsilon(r_n)` 统一可积，则 Brezis--Lieb 的两步估计给

\[
\int|J(z_n)-J(r_n)-J(z)|\,d\nu_n\to0.
\]

对 `J(L,sigma)=K(L,sigma)^p` 可把逐边收缩预算分解成极限核心和逃逸边预算。这里必须先验证 `K^p` 在所选盒上满足增长分解，不能仅由点态收敛使用 Fatou。若只取 `J(g,D)=g^2/2-D`，其余量解耦项可化为 `g r_n`，是最容易先完成的二次原型，但它还需要说明怎样进入 DD2 的路径积分。
