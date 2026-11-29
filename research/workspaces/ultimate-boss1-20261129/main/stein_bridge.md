# MKC-ULTIMATE 的 Stein 分解归约

设 $f\colon (X,\Delta)\to S$ 为复代数簇之间的射影满射，$X$ 正规，且 $K_X+\Delta\equiv_S0$。取 Stein 分解
$$
X\stackrel{g}{\longrightarrow}S'\stackrel{h}{\longrightarrow}S,
\qquad g_*\mathcal O_X=\mathcal O_{S'},\quad h\text{ 有限}.
$$
采用以所有缩曲线定义的相对数值空间、实际有效锥及其忠实数值作用像。以下群论分别适用于支集保持与系数保持的约定。

## 实际锥和群

**命题。** $f$ 与 $g$ 的相对数值空间、有效 nef 锥和有效可动锥相同。两种实际群的 $S'$ 版本在 $S$ 版本中都有有限指数。

因为 $h$ 有限，一条不可约完整曲线被 $f$ 缩掉当且仅当被 $g$ 缩掉。因此 $N^1(X/S)=N^1(X/S')$，相对 nef 条件及对数典范类的相对数值平凡性一致。实际有效 Cartier 类给出的锥在同一数值空间里一致。若有效性定义为 $f_*\mathcal O_X(D)\ne0$，有限推前是忠实的，故也一致。

对任意 Cartier 除子 $D$，相对评价映射分解为
$$
g^*h^*h_*g_*\mathcal O_X(D)
\longrightarrow g^*g_*\mathcal O_X(D)
\longrightarrow \mathcal O_X(D).
$$
第一箭头满射。对有限态射的仿射片，这来自 $B\otimes_A M\to M$ 将 $1\otimes m$ 送到 $m$。两个评价映射因而有相同像。这对 $D$ 的每个正整数倍成立，保留相对线性系在余维一上的生成性质。

$S'$ 的函数域为 $\mathbb C(S)$ 在 $\mathbb C(X)$ 中的代数闭包。$S'$ 正规，因为正规整簇任一非空开子簇上的正则函数环在其分式域中整闭。有限正规 $S'$ 因而是 $S$ 在该中间域中的正规化。任意 $S$ 上的双有理自映射保留中间域，诱导唯一的 $S$ 上的 $S'$ 自同构。核为 $S'$ 上的相应群。有限域扩张仅有有限个自同构，群的指数因而有限，数值作用像的指数也有限。

若连通纤维一侧已保留同一有理结构中的格，较大群也保留一个格，把有限多个左陪集代表作用后的格相加即可。有限多个可公度格的和仍是格，整个群置换这些加项。

## 尖锥的强基本域

**命题。** 若 $S'$ 上的实际有效 nef 锥有有理多面体轨道覆盖，则 $S$ 上有强有理多面体基本域，包括 Cartier 数值 nef 锥的非 $\mathbb Q$-阶乘情形。若有效可动锥闭包尖，且伪自同构的数值作用与不变格已经建立，同一归约也处理有效可动锥。

写 $C$ 为相关实际有效锥，$\Gamma'\subseteq\Gamma$ 为 $S'$ 与 $S$ 上的忠实像。若有有理多面体锥 $D\subset C$ 满足 $\Gamma'D=C$，则 $\Gamma D=C$。设 $O=\operatorname{relint}C$。由有理轨道覆盖知 $C$ 的线性张成有理，以下在其上采用忠实作用。由于 $D$ 的生成者有理，
$$
D\subset O_+:=\operatorname{conv}(\overline O\cap V_{\mathbb Q}).
$$
若 $\overline O$ 尖，Li–Zhao v8 Proposition 3.3 给出 $\Gamma D=O_+$，从而 $C=O_+$。再用 Lemma 3.5 在同一 $C$ 得到强有理多面体基本域。实际有效锥与有理凸包的等式是本步骤的推论。$C=\{0\}$ 时忠实作用平凡，取 $\{0\}$。

对 nef 锥，若 $[D]$ 和 $-[D]$ 都 nef，则 $D$ 对所有缩曲线的度数为零，所以 $[D]=0$。nef 锥闭，任一有效 nef 子锥的闭包仍尖。一般正规 $X$ 的自同构拉回 Cartier 除子。射影 $X$ 上的相对 Cartier 数值格为通常 Cartier 数值格的像。对准射影情形，可把相对 Cartier 类拉至固定的准射影解消，再延拓到其光滑射影紧化。每条完整缩曲线经解消后有一条支配它的完整曲线，由投影公式可用此有限维数值空间控制原空间。取有限条完整缩曲线给出数值坐标后，整 Cartier 类的坐标为整数，形成满格。

## 部分退化锥的强基本域

**命题。** 设 $C$ 为有效可动锥，$L=\operatorname{lin}(\overline C)$ 为其闭包中的最大线性子空间。假设 $L$ 有理、$L\subset C$、数值群在 $L$ 上的像有限，且 $S'$ 版本有强有理多面体基本域 $D$。则 $S$ 版本也有强域。

因 $L\subset C$，凸锥满足 $C+L=C$。写 $p\colon V\to V/L$。有 $C=p^{-1}(p(C))$，商映射开，所以
$$
\overline C=p^{-1}(\overline{p(C)}).
$$
于是 $\overline{p(C)}$ 尖。

$\Gamma'(D\cap L)=L$。群可数，若 $D\cap L$ 低维，全部平移都为零测集，无法覆盖 $L$。因此 $D\cap L$ 在 $L$ 中满维。同理 $D$ 在 $\operatorname{span} C$ 中满维。

设 $K$ 为 $\Gamma$ 在 $V/L$ 上的作用核。若 $k\in K\cap\Gamma'$ 且 $k|_L=1$，取 $x\in\operatorname{Int}D$。有 $kx-x\in L$。因为凸锥 $D\cap L$ 张成 $L$，可将 $kx-x$ 写为 $a-b$，其中 $a,b\in D\cap L$。因此
$$
k(x+b)=x+a\in \operatorname{Int}D\cap k\operatorname{Int}D .
$$
这里使用 $\operatorname{Int}D+D\subset\operatorname{Int}D$。强分离迫使 $k=1$。所以 $K\cap\Gamma'$ 单射到有限的 $L$ 上作用像，由有限指数得到 $K$ 有限。

$p(D)$ 给出商锥的有理多面体覆盖。商格存在是因为 $L$ 有理。依尖锥论证，商像 $\overline\Gamma$ 在 $p(C)$ 有强域 $Q$。全原像 $p^{-1}(Q)$ 为 $C$ 内的有理多面体锥。商上的强分离及 $p$ 的开性说明它是弱域，集合稳定子恰为 $K$。取有理线性函数 $\ell$ 在对偶空间避开所有非恒等 $k\in K$ 的固定子空间，保留满足 $\ell(x)\ge\ell(kx)$ 的部分。每个 $K$ 轨道可在切得的锥中达到 $\ell$ 的最大值。每个非平凡约束在切得锥的内部严格成立，与 $k^{-1}$ 的不等式比较即得强分离。商图像非恒等的元素已有商上的强分离。

一个几何适用情形是 $g$ 为 $\mathbb Q$-阶乘 klt Calabi–Yau 纤维空间且 $R^1g_*\mathcal O_X=0$，采用 Li–Zhao v8 Propositions 4.4–4.5 的假设。此时闭可动锥的最大线性子空间有理，并包含于闭有效锥的最大线性子空间。后者由竖直素除子类张成，且在实际有效锥内。可动锥在有效锥内，故 $L$ 就是闭可动锥的最大线性子空间，且 $L\subset C$。取有限多个竖直素除子类张成竖直空间。一个素除子的像仍须是同一底空间真闭集的逆像中的余维一分支，只有有限种可能。有限态射 $h$ 保持竖直性，因而 $S$ 上的数值群在上述竖直空间和 $L$ 上的像也有限。

## 最小模型与收缩目标

**命题。** 若正规射影最小模型与正规连通纤维收缩目标在 $S'$ 上各只有有限个同构类，相应对象在 $S$ 上也各只有有限个同构类。

设 $X\dashrightarrow Y$ 为 $S$ 上的正规射影最小模型。标记给出 $\mathbb C(Y)$ 与 $\mathbb C(X)$ 在 $\mathbb C(S)$ 上的同构，所以 $Y\to S$ 的有限 Stein 基底在该标记下等于 $S'$。相应标记是 $S'$ 上的有理映射，因为到 $S'$ 的两个映射在泛点一致。模型定义中的缩除子条件、差异数比较和边界推前保持一致。相对 nef 对数典范类也由相同缩曲线检测。于是得到 $S'$ 上的最小模型。

设 $u\colon X\to Z$ 是 $S$ 上的正规收缩，并且 $u_*\mathcal O_X=\mathcal O_Z$。将 $Z\to S$ 的推前与 $u_*$ 复合可知 $Z\to S$ 的有限 Stein 基底仍是 $S'$，因而 $u$ 也是 $S'$ 上的正规收缩。有限基底分解保留射影性，例如利用原射影嵌入和到有限分离基底的图。$S'$ 上有限多个无标记同构类忘去结构后仍有限。

## 尚未解决的情形

若 $\operatorname{lin}(\overline C)\not\subset C$，实际有效锥可能只含某些线性方向在不同商纤维上的部分。此时全原像步骤不能给出实际有效锥内的基本域。若数值群在该线性子空间上作用无限，也缺少本证明所用的有限核结论。非 $\mathbb Q$-阶乘时全体伪自同构的相对 Cartier 数值作用是独立问题。这里得到的是对连通纤维结论的严格归约。完整猜想仍需要绝对和连通纤维情形的实质证明。

[Li–Zhao v8，Proposition 3.3、Lemma 3.5、Propositions 4.4–4.5](https://arxiv.org/html/2206.13701v8) · [Li II v1，模型和收缩的约定](https://arxiv.org/html/2309.04673v1)
