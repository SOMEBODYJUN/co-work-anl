## 物理第 25 页

<!-- AA-P025-U001 -->
**续定理 8，归纳步。** 在群 $N(H)/H$ 用柯西定理，$\exists K'<N(H)/H$，

<!-- AA-P025-U002 -->
且 $|K'|=p$。

<!-- AA-P025-U003 -->
〔红注〕柯西能做每一阶提升。

<!-- AA-P025-U004 -->
$\pi:N(H)\longrightarrow N(H)/H$。

<!-- AA-P025-U005 -->
$x\longmapsto xH$（红注「自然」）。

<!-- AA-P025-U006 -->
$\Gamma\longrightarrow\Sigma$。

<!-- AA-P025-U007 -->
〔红括号合并三行〕对应定理。

<!-- AA-P025-U008 -->
$\Gamma=\{M<N(H)\mid H<M\}$，$H<M$ 下有红线。

<!-- AA-P025-U009 -->
$\Sigma=\{M'\mid M'<N(H)/H\}$，双射。商群处有红线。

<!-- AA-P025-U010 -->
$\exists K<N(H)$，$\pi(K)=K'=K/H$。

<!-- AA-P025-U011 -->
$|K'|=p=\dfrac{|K|}{|H|}=\dfrac{|K|}{p^i}\Rightarrow |K|=p^{i+1}$。

<!-- AA-P025-U012 -->
$K$ 是 $N(H)$ 中包含 $H$ 的 $p^{i+1}$ 阶子群。

<!-- AA-P025-U013 -->
$H\lneq K\lneq N(H)$，因 $H\triangleleft N(H)$，故 $H\lneq K$。$\square$

<!-- AA-P025-U014 -->
〔红笔夹注〕「抽象」，一斜线，$|-|a||+$。

<!-- AA-P025-U015 -->
**定义 9。** $|G|=p^n m$，$p$ 素，$(p,m)=1$。

<!-- AA-P025-U016 -->
$G$ 中任一 $p^n$ 阶子群称为 Sylow-$p$ 子群。

<!-- AA-P025-U017 -->
〔红笔另记〕Frattini 子群。

<!-- AA-P025-U018 -->
**定理 9（Sylow 第二定理）。** $G$ 群，$|G|=p^n m$，$p$ 素，

<!-- AA-P025-U019 -->
$(p,m)=1$，则 $G$ 中任两个 Sylow $p$ 子群相互共轭（下画线）。

<!-- AA-P025-U020 -->
**定理 10。** $p\mid |G|$，$p$ 是素数，$G$ 中 Sylow $p$ 子群个数为 $r$，使得

<!-- AA-P025-U021 -->
① $r\equiv 1\pmod p$；

<!-- AA-P025-U022 -->
② $r\mid |G|$。

<!-- AA-P025-U023 -->
〔红注〕个数估计。

<!-- AA-P025-U024 -->
**定理 9 的证明。** 任取 $P_1,P_2$ 为 Sylow $p$ 子群。

<!-- AA-P025-U025 -->
$|P_1|=p^n$。

<!-- AA-P025-U026 -->
考虑 $L$ 为 $G$ 关于 $P_1$ 的左陪集集。

<!-- AA-P025-U027 -->
$L=\{xP_1\mid x\in G\}$。

<!-- AA-P025-U028 -->
$P_2\times L\longrightarrow L$。

<!-- AA-P025-U029 -->
$(g,xP_1)=(gx)P_1$。

<!-- AA-P025-U030 -->
则 $|L_{P_2}|\equiv |L|\pmod p$。

<!-- AA-P025-U031 -->
$|L|=(G:P_1)=m$。

<!-- AA-P025-U032 -->
$p\nmid |L|$。

<!-- AA-P025-U033 -->
则 $|L_{P_2}|\ge 1$，$L_{P_2}\ne\varnothing$。

<!-- AA-P025-U034 -->
即 $\exists xP_1\in L_{P_2}$，$x\in G$，使 $\forall g\in P_2$，恒有

<!-- AA-P025-U035 -->
$(gx)P_1=xP_1$。

<!-- AA-P025-U036 -->
即 $x^{-1}gx\in P_1$，$\forall g\in P_2$。

<!-- AA-P025-U037 -->
〔红圈〕即 $x^{-1}P_2x\subset P_1$，但 $|x^{-1}P_2x|=|P_1|$。

<!-- AA-P025-U038 -->
（因为 $P_2\longrightarrow x^{-1}P_2x$ 双射，「双射」圈出。）

<!-- AA-P025-U039 -->
则 $P_1$ 与 $P_2$ 共轭。

<!-- AA-P025-U040 -->
〔红注〕$g(x)$ 双射，$g^{-1}xg\to$ 同构。

<!-- AA-P025-U041 -->
**定理 10 的证明。** 任取 $P$ 是 $G$ 的 Sylow $p$ 子群。

<!-- AA-P025-U042 -->
$\mathcal P=\{H\mid H<G,\ |H|=p^n\}$。

<!-- AA-P025-U043 -->
$P\times\mathcal P\longrightarrow\mathcal P$（不一定是传递的）。

<!-- AA-P025-U044 -->
$(x,H)\longmapsto xHx^{-1}$。

<!-- AA-P025-U045 -->
由引理 1，$|\mathcal P|=r\equiv|\mathcal P_P|\pmod p$。

<!-- AA-P025-U046 -->
〔红注〕固定 $P$，$|P|=p^n$，群作用。

<!-- AA-P025-U047 -->
设 $T\in\mathcal P_P$。

<!-- AA-P025-U048 -->
即 $\forall x\in P$（圈出全称量词），$xTx^{-1}=T$。

<!-- AA-P025-U049 -->
即 $x\in N(T)$，得 $P\subset N(T)$（圈出），$T\subset N(T)$。

<!-- AA-P025-U050 -->
则 $T\triangleleft N(T)$。

<!-- AA-P025-U051 -->
则 $T\triangleleft N(T)<G$。

<!-- AA-P025-U052 -->
$|N(T)|=p^n k$，$(p,k)=1$。

<!-- AA-P025-U053 -->
故 $P,T$ 都是 $N(T)$ 的 Sylow $p$ 子群。

<!-- AA-P025-U054 -->
故 $\exists z\in N(T)$ 使 $zTz^{-1}=P$（红圈）。

<!-- AA-P025-U055 -->
〔红注〕Sylow $p$ 都共轭；式下另写 $T$，「是由正规性」。

<!-- AA-P025-U056 -->
则 $T=P$，这样 $\mathcal P_P$ 的不动点就是 $P$。

<!-- AA-P025-U057 -->
$|\mathcal P_P|=1$。

<!-- AA-P025-U058 -->
$G\times\mathcal P\longrightarrow\mathcal P$。

<!-- AA-P025-U059 -->
$(x,H)\longmapsto xHx^{-1}$。

<!-- AA-P025-U060 -->
$\mathcal P$ 有传递作用。

<!-- AA-P025-U061 -->
$\forall P\in\mathcal P$，即

<!-- AA-P025-U062 -->
$\forall P_1,P_2\in\mathcal P$，……
