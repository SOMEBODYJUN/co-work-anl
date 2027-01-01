## 物理第 26 页

<!-- AA-P026-U001 -->
**续定理 10。** $\exists x\in G$，$P_2=xP_1x^{-1}$。

<!-- AA-P026-U002 -->
只有一条轨道。

<!-- AA-P026-U003 -->
$|\mathcal P|=|O_{P_1}|=\dfrac{|G|}{|G_{P_1}|}$。

> [!info] 补证｜轨道与正规化子
> 共轭作用下 $G_{P_1}=N_G(P_1)$。映射 $xN_G(P_1)\mapsto xP_1x^{-1}$ 是左陪集集到轨道的双射，因为两共轭子群相等恰当且仅当两代表元之商落在正规化子中。故 $r=[G:N_G(P_1)]\mid |G|$，并且 $P_1\le N_G(P_1)$ 还给出 $r\mid m$。

<!-- AA-P026-U004 -->
**应用**

<!-- AA-P026-U005 -->
例。$|S_3|=6=2\times3$。

<!-- AA-P026-U006 -->
$S_3=\{(1),(12),(13),(23),(123),(132)\}$。

<!-- AA-P026-U007 -->
$r=3$（对换）。

> [!info] 补充｜两种素数
> 三个对换分别生成三个不同的二阶子群，它们就是全部 Sylow $2$ 子群。两个三循环互逆，生成同一个 Sylow $3$ 子群。

<!-- AA-P026-U008 -->
**例 2**（红圈）。$S_4$。

> [!info] 补解｜$S_4$ 的计数
> $|S_4|=24=2^3\cdot3$。三循环有 $\binom43\cdot2=8$ 个，每个三阶子群有两个非单位元，故 $r_3=4$。四个点划为两对有三种方式。每种划分的稳定子有 $2^2\cdot2=8$ 个元素，来自各对内部的对换及两对的交换。三种稳定子不同，因为任一对内的单独对换会破坏另两种划分。又 $r_2\mid3$，所以 $r_2=3$。

<!-- AA-P026-U009 -->
**例。** 15 阶群一定不是单群。

<!-- AA-P026-U010 -->
证明。$|G|=15=3\times5$。

<!-- AA-P026-U011 -->
考虑 $G$ 的 Sylow 子群，$r=1$（红笔「据」）。

<!-- AA-P026-U012 -->
$G$ 中一个、一个，$\forall x\in G$，$x^{-1}Nx=N$。

<!-- AA-P026-U013 -->
$N\triangleleft G$。

<!-- AA-P026-U014 -->
同理 $|K|=3$，$K\triangleleft G$，$N\cap K=\{e\}$。

> [!info] 补证｜15 阶群
> $r_5\mid3$ 且 $r_5\equiv1\pmod5$，只能为 $1$。唯一的五阶子群 $N$ 的共轭子群仍为五阶，故 $N$ 正规，已足以判定 $G$ 非单。又 $r_3\mid5$ 且 $r_3\equiv1\pmod3$，也只能为 $1$。交的阶整除 3 和 5，故为 1。

<!-- AA-P026-U015 -->
**应用**

<!-- AA-P026-U016 -->
**定理 10。** $p$ 是素数，每个有限 $p$ 群是可解的。

<!-- AA-P026-U017 -->
由 Sylow 第一定理，$\exists H_i/H_{i-1}\simeq\mathbb Z_p$。

> [!info] 补证｜补足正规列
> 设 $|G|=p^n$，从 $H_0=\{e\}$ 出发。若 $|H_i|=p^i$ 且 $i<n$，则 $p\mid(G:H_i)$。按第 24–25 页提升子群的论证，存在 $H_{i+1}\le N_G(H_i)$，使 $H_i\trianglelefteq H_{i+1}$ 且 $[H_{i+1}:H_i]=p$。迭代到 $H_n=G$，各商均为素数阶循环群，因而可解。仅知各阶子群分别存在还需补上这一步嵌套与正规性。

<!-- AA-P026-U018 -->
**定义（类方程）。**

<!-- AA-P026-U019 -->
考虑 $G\times G\longrightarrow G$。

<!-- AA-P026-U020 -->
〔红注压在箭头上〕$gxg^{-1}=x$，不动点。

<!-- AA-P026-U021 -->
$|G|=Z(G)+\displaystyle\sum_{i=1}^{s}|O_{x_i}|$，$Z(G)$ 下有红线。

<!-- AA-P026-U022 -->
$=Z(G)+\displaystyle\sum_{j=s+1}^{r}(G:G_{x_j})$。

> [!info] 订正｜类方程的指标和基数
> 若 $x_1,\dots,x_r$ 为共轭类代表，前 $s$ 个对应单点类，便有 $s=|Z(G)|$，因为对一切 $g$ 都有 $gxg^{-1}=x$ 等价于 $x$ 与一切 $g$ 交换。稳定子 $G_x=C_G(x)$。分割为各共轭类后得到
> $$
> |G|=|Z(G)|+\sum_{j=s+1}^r |O_{x_j}|=|Z(G)|+\sum_{j=s+1}^r [G:C_G(x_j)].
> $$
> 两处加号后都只计非单点类。原式的 $Z(G)$ 应取基数。

<!-- AA-P026-U023 -->
**定理 3。** 有限 $p$ 群中心非平凡（圈出「非平凡」）。

<!-- AA-P026-U024 -->
$|G|=p^n$，$|G|\equiv|Z(G)|\pmod p$。

<!-- AA-P026-U025 -->
$|Z(G)|\ge p$。

> [!info] 补证｜非平凡的有限 $p$ 群
> 须有 $n\ge1$。每个非单点共轭类的大小是大于 1 的 $p$ 幂，故 $p\mid |Z(G)|$。又 $e\in Z(G)$，所以中心至少有 $p$ 个元素。

<!-- AA-P026-U026 -->
**引理 4**（红圈）。$G$ 群，$H\triangleleft G$，$K\triangleleft G$，$H\cap K=\{e\}$。

<!-- AA-P026-U027 -->
$G=HK\simeq H\times K$。

> [!info] 订正与补证｜内部直积
> 要得 $G=HK$ 还需假定二者生成 $G$ 或验证 $|HK|=|G|$。例如在 $\mathbb Z_2^3$ 中取不同的两个坐标轴，乘积只有四个元素。对 $h\in H,k\in K$，$hkh^{-1}k^{-1}$ 同时属于 $H$ 和 $K$，只能等于 $e$。所以乘法映射 $H\times K\to HK$ 为满同态。若 $hk=e$，则 $h=k^{-1}\in H\cap K$，核平凡，故为同构。下文用到 $|HK|=|H||K|/|H\cap K|$，因为 $hk=h'k'$ 等价于 $h^{-1}h'=kk'^{-1}\in H\cap K$，每个积恰有 $|H\cap K|$ 种表示。

<!-- AA-P026-U028 -->
**定理 5。** $p$ 素，$p^2$ 阶群都是 Abel 群。

<!-- AA-P026-U029 -->
证明。$G$ 不是循环群，$\forall a\in G$，$a\ne e$。

<!-- AA-P026-U030 -->
$|\langle a\rangle|\mid |G|=p^2$。

<!-- AA-P026-U031 -->
则 $o(a)=p$。

<!-- AA-P026-U032 -->
$o(a)\simeq\mathbb Z_p$，且

<!-- AA-P026-U033 -->
$\langle a\rangle\triangleleft G$。

<!-- AA-P026-U034 -->
$\exists b\in G$，$b\notin\langle a\rangle$。

<!-- AA-P026-U035 -->
$\langle b\rangle$ 是 $G$ 的 $p$ 子群，$\langle b\rangle\triangleleft G$。

<!-- AA-P026-U036 -->
断言 $\langle a\rangle\cap\langle b\rangle=\{e\}$。

<!-- AA-P026-U037 -->
〔红注〕拉格朗日。

<!-- AA-P026-U038 -->
若不然，交群的阶数 $=p$（矛盾）。

<!-- AA-P026-U039 -->
〔红箭头向上〕$a\cap b=\{e\}$，$=1$、$=|p|$；若 $=p$，则有 $a=b=\cdots$（右缘截断）。

<!-- AA-P026-U040 -->
$G=\langle a\rangle\langle b\rangle\simeq\langle a\rangle\times\langle b\rangle\simeq\mathbb Z_p\times\mathbb Z_p$。$\square$

> [!info] 补证与订正｜阶为 $p^2$ 的两种情形
> 若 $G$ 循环，已经交换。否则任意非单位元的阶只能为 $p$，故应写 $\langle a\rangle\simeq\mathbb Z_p$，阶数 $o(a)$ 是整数。对任一 $p$ 阶子群 $A$，由第 24 页正规化子引理，$A$ 真包含于 $N_G(A)$，后者的阶只能是 $p^2$，所以 $A$ 正规。于是两子群都正规，若交非平凡，交就有 $p$ 个元素，迫使二者相等，与 $b$ 的选取矛盾。乘积有 $p^2$ 个元素，应用引理 4 即得结论。

<!-- AA-P026-U041 -->
**定理 6。** $p<q$ 都是素数，$|G|=pq$，则 $G$ 中有唯一

<!-- AA-P026-U042 -->
$q$ 阶子群，进一步 $G\simeq\mathbb Z_{pq}$（$q\not\equiv1\pmod p$）。

<!-- AA-P026-U043 -->
证明。$r\equiv1\pmod q$，$r\mid pq$。

<!-- AA-P026-U044 -->
$1<p<q<pq$（下画红线并圈 $p$，旁记 $p+1$）。

<!-- AA-P026-U045 -->
得 $r=1$（红圈）。

<!-- AA-P026-U046 -->
即只有一个 $H\triangleleft G$。

<!-- AA-P026-U047 -->
$G$ 的 Sylow $p$ 子群，$t\equiv1\pmod p$，$t\mid pq$，$t=1$。

<!-- AA-P026-U048 -->
$K\triangleleft G$。

<!-- AA-P026-U049 -->
$K\cap H=e$。

<!-- AA-P026-U050 -->
$G=HK=H\times K$。

> [!info] 补证｜第二个唯一性需要额外条件
> $r$ 与 $q$ 互素且 $r\mid pq$，故 $r\in\{1,p\}$，而 $1<p<q$，只能 $r=1$。同理 $t\in\{1,q\}$，在 $q\not\equiv1\pmod p$ 时才可排除 $t=q$。二者均唯一便都正规，交平凡，乘积阶为 $pq$。两组生成元交换，若 $(hk)^d=e$，则 $h^d=k^{-d}\in H\cap K$，所以 $q\mid d$、$p\mid d$，从而 $hk$ 的阶为 $pq$。

<!-- AA-P026-U051 -->
**引理 7。** $G$ 有限群，$H<G$，$K<G$，$HK=\{hk\mid h\in H,k\in K\}$。

<!-- AA-P026-U052 -->
则 $|HK|=\dfrac{|H||K|}{|H\cap K|}$（红注「估计」）。

<!-- AA-P026-U053 -->
$H=\{x_1,\ldots,x_m\}$，$K=\{y_1,\ldots,y_n\}$。

<!-- AA-P026-U054 -->
〔乘积表，顶行右端只写 $y$，左上积的下标看似 $n$〕
$$
\begin{array}{c|ccc} & y_1&\cdots& y \\ \hline x_1&x_1y_n&&x_1y_n\\ \vdots&\vdots&&\vdots\\ x_m&x_my_1&&x_my_n\end{array}
$$

<!-- AA-P026-U055 -->
记 $H\cap K=\{z_1,\ldots,z_\ell\}$。

<!-- AA-P026-U056 -->
$x_i y_j=x_s y_t$。

> [!info] 订正｜乘积表
> 以 $x_i$ 标行、$y_j$ 标列，第 $(i,j)$ 格应填 $x_i y_j$。右端列头补 $y_n$，左上积应为 $x_1y_1$。同一积对应的全部格子由交集元素标记，续见下一页。
