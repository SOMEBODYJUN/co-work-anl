## 物理第 6 页

**AA-P006-U001｜对换分解和交错群。** Lemma，$(i_1,\ldots,i_s)=(i_1\,i_s)(i_1\,i_{s-1})\cdots(i_1\,i_2)$，有 $s-1$ 个对换。Prop，对 $\sigma\in S_n$，写成对换的个数之奇偶性不变。证明笔记说轨道条数的变化，写轮换分解后乘一个对换改变奇偶。Def 8，偶置换组成 $n$ 次交错群 $A_n$。圈标三条：$\sigma(i_1,\ldots,i_k)\sigma^{-1}=(\sigma(i_1),\ldots,\sigma(i_k))$；$S_n$ 可由 $\{(1,2),(1,\ldots,n)\}$ 生成；$A_n$ 可由所有 3 轮换生成。

**AA-P006-U002｜§3 陪集、Lagrange 定理。** $G$ 是群、$H<G$，记 $aH=\{ah:h\in H\}$ 为左陪集，同样有右陪集。Lemma 2，$aH\cap bH=\varnothing$ 或 $aH=bH$。设公共元 $c=bh_1=ah_2$，则 $ah=b(h_1h_2^{-1}h)\in bH$，对称得到相反包含；用代表集 $I$ 写 $G=\bigcup_{a\in I}aH$。Def 3 由此定义等价类。Lemma 4，$aH=bH$ iff $a^{-1}b\in H$（也写 $b^{-1}a\in H$）。圈标问右陪集相等的充要条件，蓝笔记 $(ab^{-1})$；又记 $aH=\bar a$。

**AA-P006-U003｜陪集例。** $G=\{\bar0,\bar1,\ldots,\bar5\}$、$H=\{\bar0,\bar2,\bar4\}$，另外一类为 $\{\bar1,\bar3,\bar5\}$。$G=S_3$，列 $(1),(12),(13),(23),(123),(132)$，取 $H=\{(1),(12)\}$。$G=GL_n(\mathbb R),H=SL_n(\mathbb R)$，$\det A=k$ 时，因 $A^{-1}B\in H$，$AH=\{B:\det B=k\}$，各 $\operatorname{diag}(k,1,\ldots,1)$ 为代表；又写正负行列式两部分。$O_n(\mathbb R)=SO_n(\mathbb R)\cup\operatorname{diag}(-1,1,\ldots,1)SO_n(\mathbb R)$，$SO_n$ 为行列式 1 的成员。

**AA-P006-U004｜Thm 5、Cor 8。** 有限群 $G$ 中，$H<G$ 的任意两左陪集有同样的大小，故 $|H|\mid |G|$。原证明列 $H=(c_1,\ldots,c_k)$，$aH=\{ac_1,\ldots,ac_k\}$，$|G|=\sum_i|a_iH|=m|H|$，红笔 $n=ck$。令 $o(a)=|\langle a\rangle|$，则 $o(a)\mid |G|$；红注「单个元素的子群」并有 $a^{ck}=(a^k)^c$。若 $|G|=p$ 为素数，任取 $a\ne e$ 则 $o(a)=p$，故 $G=\langle a\rangle\cong\mathbb Z_p$。定义 $H$ 在 $G$ 中的指数 $(G:H)$ 为左陪集个数，有限时为 $|G|/|H|$。

**AA-P006-U005｜Cor 9。** $K<H<G$、$G$ 有限，则 $(G:K)=(G:H)(H:K)$。原稿用 $G=\bigcup_{i=1}^m a_iH$、$H=\bigcup_{j=1}^n b_jK$ 得 $G=\bigcup_{i,j}a_ib_jK$。若两格相等，$a_ib_j=a_s b_t k$（$k\in K$），于是 $a_iH=a_sH$，即 $i=s$；消去 $a_i$ 再得 $j=t$。红注「左边有限 iff 右边有限」；蓝注「skill，…代表元」[中间压线]。

> [!info] 补证 · AA-P006-U001
> 一个对换的置换矩阵行列式为 $-1$，行列式的乘法性保证任意对换分解的奇偶一致。用 $(1,\ldots,n)$ 的幂共轭 $(1,2)$ 可得相邻对换，从而生成 $S_n$。偶置换可把对换两两配对，有公共点的一对给出一个 3 轮换；不交的一对用 $(ab)(cd)=(acb)(acd)$ 分解，故 3 轮换生成 $A_n$。

> [!info] 补充 · AA-P006-U002–U005
> $Ha=Hb\iff ab^{-1}\in H$；左陪集取反给出右陪集的双射。有限群中 $|G|$ 是 $o(a)$ 的倍数，因此 $a^{|G|}=e$。指数乘法的代表元证明只用各层陪集的分解，在有限指数时给出普通整数乘法。
