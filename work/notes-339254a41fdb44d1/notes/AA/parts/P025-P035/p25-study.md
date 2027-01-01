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

> [!info] 补证与订正｜正规化子中的提升
> 上页取 $|H|=p^i$，且 $p\mid (N(H):H)$。商群中取 $p$ 阶子群 $K'$，令 $K=\pi^{-1}(K')$。若 $x\in K$，则 $xHx^{-1}=H$，因此 $H\trianglelefteq K$，而 $K/H\simeq K'$。阶数增加一倍因子 $p$，故 $H$ 真包含于 $K$。$K$ 可以等于 $N(H)$，例如 $G$ 为 $p^2$ 阶循环群、$|H|=p$ 时。对应定理应允许子群取等号，严格包含不能由正规性单独推出。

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

> [!info] 补充｜两次使用的计数公式
> 有限 $p$ 群 $Q$ 作用于有限集 $X$。轨道大小为稳定子的指数，是 $p$ 的幂。单点轨道恰是全体不动点 $X_Q$，其余轨道大小都能被 $p$ 整除，所以 $|X|\equiv|X_Q|\pmod p$。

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

> [!info] 补证｜从固定陪集到共轭
> 若 $xP_1=yP_1$，则 $y=xh$，其中 $h\in P_1$，所以 $(gy)P_1=(gx)P_1$，左乘作用良定义。由 $gxP_1=xP_1$ 得 $(x^{-1}gx)P_1=P_1$，反向也成立。固定 $x$，共轭映射 $g\mapsto x^{-1}gx$ 的逆为 $u\mapsto xux^{-1}$。像与 $P_1$ 同阶且包含于其中，故 $x^{-1}P_2x=P_1$。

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

> [!info] 补证｜唯一性和存在性
> 因为 $P\le N(T)\le G$，$p^n\mid |N(T)|$ 且 $|N(T)|\mid p^nm$，所以 $N(T)$ 的阶里 $p$ 的最高幂仍为 $p^n$。将定理 9 用在 $N(T)$ 内得到 $P=zTz^{-1}=T$。反过来 $P$ 中每个元素都正规化 $P$，所以 $P$ 确为不动点。故 $r\equiv1\pmod p$。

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
