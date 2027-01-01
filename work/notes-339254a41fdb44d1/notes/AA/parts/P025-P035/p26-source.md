## 物理第 26 页

<!-- AA-P026-U001 -->
**续定理 10。** $\exists x\in G$，$P_2=xP_1x^{-1}$。

<!-- AA-P026-U002 -->
只有一条轨道。

<!-- AA-P026-U003 -->
$|\mathcal P|=|O_{P_1}|=\dfrac{|G|}{|G_{P_1}|}$。

<!-- AA-P026-U004 -->
**应用**

<!-- AA-P026-U005 -->
例。$|S_3|=6=2\times3$。

<!-- AA-P026-U006 -->
$S_3=\{(1),(12),(13),(23),(123),(132)\}$。

<!-- AA-P026-U007 -->
$r=3$（对换）。

<!-- AA-P026-U008 -->
**例 2**（红圈）。$S_4$。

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

<!-- AA-P026-U015 -->
**应用**

<!-- AA-P026-U016 -->
**定理 10。** $p$ 是素数，每个有限 $p$ 群是可解的。

<!-- AA-P026-U017 -->
由 Sylow 第一定理，$\exists H_i/H_{i-1}\simeq\mathbb Z_p$。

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

<!-- AA-P026-U023 -->
**定理 3。** 有限 $p$ 群中心非平凡（圈出「非平凡」）。

<!-- AA-P026-U024 -->
$|G|=p^n$，$|G|\equiv|Z(G)|\pmod p$。

<!-- AA-P026-U025 -->
$|Z(G)|\ge p$。

<!-- AA-P026-U026 -->
**引理 4**（红圈）。$G$ 群，$H\triangleleft G$，$K\triangleleft G$，$H\cap K=\{e\}$。

<!-- AA-P026-U027 -->
$G=HK\simeq H\times K$。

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
