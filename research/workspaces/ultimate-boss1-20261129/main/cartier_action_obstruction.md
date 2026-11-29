# MKC-ULTIMATE B：非 Q-阶乘时的 Cartier 数值作用障碍

**命题。** 存在复数域上的正规射影终端六维簇 $X$，满足 $K_X\sim 0$，及阶为二的伪自同构 $\sigma\in\operatorname{PsAut}(X)$，使一个无基点的有效 Cartier 除子的严格变换不是 $\mathbb Q$-Cartier。在同一小解消上，由 $X$ 拉回的 Cartier 数值子空间也不受该伪自同构的提升保持。因此当原任务 B 包括非 $\mathbb Q$-阶乘总体空间时，整个伪自同构群按严格变换作用在 Cartier $N^1(X)$ 上的前提已被反例排除。$\Delta=0$，$S=\operatorname{Spec}\mathbb C$。

## 三维构造

取秩四射影二次锥
$$
Q=\{x_0x_3=x_1x_2\}\subset\mathbb P^4,
\qquad v=[0:0:0:0:1].
$$
它只有顶点 $v$ 这一个普通双点。取核线解消
$$
\widetilde Q
=
\left\{(x,[s:t])\in Q\times\mathbb P^1:
\begin{pmatrix}x_0&x_1\\x_2&x_3\end{pmatrix}
\binom{s}{t}=0\right\}.
$$
投影 $\pi:\widetilde Q\to Q$ 在 $Q\setminus\{v\}$ 上是同构，顶点的原像是 $E\simeq\mathbb P^1$。另一投影 $p:\widetilde Q\to\mathbb P^1$ 是光滑的射影平面束，因为每个 $[s:t]$ 给出两个独立线性方程。$p|_E$ 为同构，故 $L_Q=p^*\mathcal O_{\mathbb P^1}(1)$ 在 $E$ 上的次数为一。这个小解消是标准核线构造，亦可对照 [Faenzi–Stipins，§2，页 2–3](https://dfaenzi.perso.math.cnrs.fr/publis/FS.triple_covers.pdf)。

超曲面伴随给出 $\omega_Q=\mathcal O_Q(-3)$。在 $\lvert\mathcal O_Q(6)\rvert$ 中取一个光滑 Cartier 分支除子 $B$ 避开 $v$。这样的选择由无基点线性系和 Bertini 得到。令 $g:Y\to Q$ 为由 $\mathcal L=\mathcal O_Q(3)$ 和分支截面给出的双覆盖。它在 $v$ 附近 étale，在 $Q$ 的光滑部分是沿光滑约化除子的双覆盖。因而 $Y$ 正规射影，只在 $v$ 上方的两个点 $y_1,y_2$ 有普通双点。分支截面在 $B$ 上有奇数重数，故在函数域中不是平方，$Y$ 整体不可约。在 $\operatorname{Tot}(\mathcal L)$ 内，方程 $w^2=b$ 的伴随给出
$$
\omega_Y\simeq g^*(\omega_Q\otimes\mathcal L)\simeq\mathcal O_Y.
$$
普通双点是终端奇点。直接地，局部四维光滑环境中吹起该点的差异系数为 3，超曲面的重数为 2，伴随所得差异系数为 1，解消的例外二次曲面光滑。后续例外除子的差异仍严格为正。

作笛卡儿拉回 $\widetilde Y=Y\times_Q\widetilde Q$，记 $\varphi:\widetilde Y\to Y$ 为投影。将 $\widetilde Y$ 看成 $\widetilde Q$ 上沿 $\pi^*B$ 的双覆盖可见它光滑。$\varphi$ 是射影小解消，在 $y_i$ 上的两条例外曲线 $E_i$ 都同构于 $E$，因此 $K_{\widetilde Y}\sim0$。从 $\widetilde Q$ 拉回的线丛 $L$ 无基点，且
$$
\deg(L|_{E_1})=\deg(L|_{E_2})=1.
$$

## 伪自同构及实际数值障碍

令
$$
X=\widetilde Y\times Y,
\qquad \rho=\varphi\times\mathrm{id}:X\to Y\times Y.
$$
$X$ 射影，$K_X\sim0$。它的局部奇点是普通双点与光滑因子的乘积，沿奇异轨迹做上述吹起得到差异系数为 1 的解消，故 $X$ 终端。设 $\tau$ 交换 $Y\times Y$ 的两因子，并取
$$
\sigma=\rho^{-1}\circ\tau\circ\rho:X\dashrightarrow X .
$$
$\sigma$ 在 $\rho^{-1}(Y_{\mathrm{reg}}\times Y_{\mathrm{reg}})$ 上是阶二正则自同构。其补集的两部分分别是例外曲线乘 $Y$，以及 $\widetilde Y$ 乘奇点，余维至少二。由此 $\sigma$ 是伪自同构。

令 $Z=\widetilde Y\times\widetilde Y$，$q=\mathrm{id}\times\varphi:Z\to X$。交换 $Z$ 两因子的正则自同构 $s$ 满足 $q\circ s=\sigma\circ q$ 作为有理映射。取 $H$ 为无基点线丛 $\operatorname{pr}_1^*L$ 的一个有效 Cartier 除子，取定点 $a\in\widetilde Y\setminus(E_1\cup E_2)$ 和曲线 $C=\{a\}\times E_1\subset Z$。$C$ 被 $q$ 收缩。于是
$$
q^*[H]\cdot C=0,
\qquad
s_*q^*[H]\cdot C=\deg(L|_{E_1})=1 .
$$
每个来自 $X$ 的 Cartier 数值类都拉回为在 $C$ 上次数零的类。展示的两个次数证明了
$$
s_*\big(q^*N^1(X)_\mathbb R\big)\ne q^*N^1(X)_\mathbb R .
$$
如果 $\sigma_*H$ 是 $\mathbb Q$-Cartier，它经 $q$ 的有理 Cartier 拉回将等于其严格变换，因为 $q$ 是小态射。严格变换又恰好是 $s_*q^*H$，因为两者已在两个双有理映射皆同构的大开集上一致。此时次数必须同时为 0 和 1，矛盾。

## 对主任务的影响

这个例子结清了归约所需的一项判断。任意终端原对象的小 $\mathbb Q$-阶乘化上，整个原伪自同构群未必保持来自原对象的 Cartier 数值子空间。因此把 $\mathbb Q$-阶乘模型上的可动锥基本域直接降到原对象的 Cartier 锥会少一个必需假设。见证 $H$ 本身是有效可动的。

原任务如采用字面的 Cartier 作用，B 的该表述须修正。两类候选精确定义是对 $\mathbb Q$-阶乘对象保留全部伪自同构，或在非 $\mathbb Q$-阶乘对象上改用确实保 Cartier 数值空间的子群。采用哪一种还须明确范围并重新核验。这个障碍并未判定这些修正后的基本域命题，也未判定 A、C 或任意维数的标准 $\mathbb Q$-阶乘锥猜想。

## 固定小 Q-阶乘化后可使用的替代表述

设 $(X,\Delta)\to S$ 已有一个射影小 $\mathbb Q$-阶乘化 $X'\to X$，且 $\Delta'$ 为严格变换。可以用 $N^1(X'/S)$ 上的有效可动锥为 B 的另一种定义。这个定义与所选小 $\mathbb Q$-阶乘化无关。证明如下。

给定另一个 $X''\to X$，两模型间的映射是 $S$ 上的伪同构。取两者的公共解消 $p:Z'\to X'$、$r:Z'\to X''$。对 $S$ 上数值平凡的有理 Cartier 除子 $D$，令 $D'$ 为其在 $X''$ 上的严格变换，因为 $X''$ 是 $\mathbb Q$-阶乘的，$D'$ 是有理 Cartier。差 $r^*D'-p^*D$ 是 $r$-例外的，在 $r$ 收缩的每条曲线上次数均为零。对该差及其相反数使用负性引理，得 $r^*D'=p^*D$。投影公式表明 $D'\equiv_S0$。交换两模型，并扩张标量到实数，得到由严格变换诱导的数值空间同构。

严格变换保有效性。对一个 Cartier 倍数，开基底上的相对有理截面由各素除子处的非负赋值刻画。伪同构在两侧识别相应素除子、赋值及截面，因此也识别线性系在余维一是否有固定部分。故 $N^1(X'/S)\simeq N^1(X''/S)$ 对应两侧实际有效可动锥。由共轭，原对象的伪自同构与任一小模型上的伪自同构一一对应，边界支集和系数也经相同的素除子对应被保留。

这给出了不依赖模型选择的可动锥空间，并把该定义下 B 的存在问题归结为小 $\mathbb Q$-阶乘化上的 B。原簇的 Cartier $N^1(X/S)$ 仍可通过拉回视为子空间。上面的例子说明该子空间可能随伪自同构移动。这个表述桥不推出 A、C 或一般的强基本域存在性。
