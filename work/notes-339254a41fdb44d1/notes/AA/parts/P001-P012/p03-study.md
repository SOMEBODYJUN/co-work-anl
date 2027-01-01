## 物理第 3 页

**AA-P003-U001｜续二面体群、辫群。** 原笔将 $D_n$ 写成含 $\sigma_k\tau$、$\sigma_k^n=1$、$\tau^2=1$ 的集合。ix) Braid 辫群，图画编号 $1,2,\ldots,d$ 的端点，$\sigma_i$、$\sigma_i^{-1}$ 在第 $i,i+1$ 根画相反穿越。$\sigma_i\sigma_{i+1}\sigma_i=\sigma_{i+1}\sigma_i\sigma_{i+1}$，旁署 Yang–Baxter 方程。圈注 $M\in GL_n(F)$，$W=\{A\in M_n:A^TMA=M\}$，$W<G$ [末 $G$ 的指向见本页前例]。

**AA-P003-U002｜幂和生成子群。** Rem，群中反复乘积记 $a^n$。Lemma 5，$G$ 是群、$a\in G$ 时 $H=\{a^n:n\in\mathbb Z\}$ 为包含 $a$ 的最小子群。证明记「证 $a^ma^{-n}\in H$ 即可」，任取包含 $a$ 的 $K<G$ 有 $a^n\in K$。Def 6，记上述 $H$ 为 $\langle a\rangle$，称循环子群。

**AA-P003-U003｜§1.5 循环群。** Prop 1，$\langle a\rangle$ 是 Abel 群。Prop 2，$\langle a\rangle$ 的子群也是循环群。证明记非平凡时考虑 $a^k$，$k\in\mathbb N^*$，用良序原理；Rem 一行写 $b=a^q$（$q\in\mathbb Z^+$）及「$n\mid q$，否则 $a^r\in H$，矛盾」。例 $(\mathbb Z_n,+_n)=\{\bar0,\bar1,\ldots,\overline{n-1}\}$。

**AA-P003-U004｜Thm 3 循环群的分类。** 无限循环群同构于 $\mathbb Z$，$n$ 阶循环群同构于 $\mathbb Z_n$。第一种无正整数 $n$ 使 $a^n=e$，故 $m\ne k\Rightarrow a^m\ne a^k$，映射 $a^n\mapsto n$ 为双射，保乘法结构和加法结构。第二种取使 $a^n=e$ 的最小正整数 $n$，$0\le k<\ell<n$ 有 $a^k\ne a^\ell$。设 $\varphi(a^r)=\bar r$；同一元素的指数差被 $n$ 整除，故取值良定义；同样，像相同则两指数模 $n$ 相同，且 $\varphi(a^ra^t)=\overline{r+t}=\bar r+\bar t$。Cor，$\mathbb Z$ 的子群形如 $\langle n\rangle=\{nk:k\in\mathbb Z\}$。

**AA-P003-U005｜Prop 5。** $G=\langle a\rangle$ 为 $n$ 阶时，$\langle a^s\rangle$ 的阶为 $n/\gcd(s,n)$；$\langle a^s\rangle=\langle a^t\rangle$ iff $\gcd(s,n)=\gcd(t,n)=d$。记 $n=dn_1$、$s=ds_1$、$\gcd(n_1,s_1)=1$，则 $(a^s)^{n/d}=a^{sn_1}=(a^n)^{s_1}=e$。若 $(a^s)^m=e$，则 $n\mid sm$，从而 $n_1\mid s_1m$、$n_1\mid m$。子群相同则阶相同而最大公因数相同。反之 $d\mid s$，$a^s=(a^d)^{s_1}$，故 $\langle a^s\rangle\subseteq\langle a^d\rangle$，二者阶都为 $n/d$，从而相等；$t$ 同理。蓝注星标 $\langle a^s\rangle=\langle a^{\gcd(n,s)}\rangle$，红线强调包含和阶数。

> [!info] 复习补证 · AA-P003-U001–U003
> 正 $n$ 边形的二面体群有 $\sigma^k,\sigma^k\tau$ 两类元素，$0\le k<n$，$\tau\sigma\tau=\sigma^{-1}$。幂子群用 $a^m(a^n)^{-1}=a^{m-n}$ 直接过子群判据。若 $H\le\langle a\rangle$ 非平凡，就从 $\{k>0:a^k\in H\}$ 取最小正元 $n$，将任意指数 $q$ 带余除为 $q=sn+r$（$0\le r<n$），推出 $a^r\in H$，故 $r=0$。平凡群由 $e$ 生成。
