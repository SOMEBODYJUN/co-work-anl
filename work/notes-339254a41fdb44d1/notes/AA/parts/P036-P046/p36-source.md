## 物理第 36 页

<!-- AA-P036-U001 -->
**Def 4**　$R$ 是含幺环，$a\in R$，$\exists b$ 使 $ab=ba=1$。

<!-- AA-P036-U002 -->
$a$ 为 $R$ 中的可逆元，称为 unit。

<!-- AA-P036-U003 -->
若除了 $0$ 元外，其他都可逆，称为除环，或斜域。

<!-- AA-P036-U004 -->
域，交换除环。

<!-- AA-P036-U005 -->
### §2 整环

<!-- AA-P036-U006 -->
**Lemma 1**　$\mathbb Z_n$ 中 $\bar m$ 是零因子 iff $\bar m$ 与 $n$ 不互素。

<!-- AA-P036-U007 -->
证明　$d=(m,n)$，$n>d>1$。

<!-- AA-P036-U008 -->
$m=dm_1,\ n=dn_1,\ (m_1,n_1)=1$。

<!-- AA-P036-U009 -->
$\bar m\bar n_1=\underbrace{\bar n}_{0}\bar m_1=0\Rightarrow\bar m$ 是零因子。

<!-- AA-P036-U010 -->
反过来，$(m,n)=1$。

<!-- AA-P036-U011 -->
由 $um+vn=1$，则 $\bar u\bar m=1$，$\bar m$ 是单位。

<!-- AA-P036-U012 -->
（单位）一定不是零因子。

<!-- AA-P036-U013 -->
**Cor 2**　$\mathbb Z_p$ 中无零因子。

<!-- AA-P036-U014 -->
**Thm 4**　环 $R$ 没左（右）零因子 iff 有（左）（右）消去律。

<!-- AA-P036-U015 -->
$ab=ac\Rightarrow a(b-c)=0$。

<!-- AA-P036-U016 -->
$R$ 中有消去律，反过来。

<!-- AA-P036-U017 -->
**Def 5**　$D$ 是含幺交换环，并且 $1\ne0$，若 $D$ 无零因子，

<!-- AA-P036-U018 -->
则 $D$ 为一个整环。

<!-- AA-P036-U019 -->
**Th 6**　域是整环。

<!-- AA-P036-U020 -->
两个相交的大圆，左为交换环，右为含幺环。交集中画“整环”椭圆，再在整环中画“域”圆。

<!-- AA-P036-U021 -->
**Thm 7**　有限整环（除环）是域。

<!-- AA-P036-U022 -->
$D=\{0,1,a_1,\ldots,a_n\}$，整环。

<!-- AA-P036-U023 -->
$1,\ a_1,\ldots,a_n$。

<!-- AA-P036-U024 -->
$a,\ aa_1,\ldots,aa_n$ 不相同。

<!-- AA-P036-U025 -->
则是 $a_1,\ldots,a_n$ 的一个重排。

<!-- AA-P036-U026 -->
$\exists i\in\{1,\ldots,n\}$ 使 $aa_i=1$，则 $a_i=a^{-1}$。

<!-- AA-P036-U027 -->
**Def 9**　$a$ 的特征 $=\min\{n\mid na=0,\ a\in R,\ \exists n\in\mathbb Z^+\}$。

<!-- AA-P036-U028 -->
不存在 $n$ 则特征为零。环的特征即取 $\forall a\in R$，使 $na=0$，

<!-- AA-P036-U029 -->
取 $\min$，记为 $\operatorname{ch}R$。

<!-- AA-P036-U030 -->
**Lemma 10**　$R$ 是无零因子的环，$\operatorname{ch}R=0$ 或一个素数。

<!-- AA-P036-U031 -->
$\forall a,b,\ a\ne b$。

<!-- AA-P036-U032 -->
$na=0$。

<!-- AA-P036-U033 -->
$0b=0=(nab)=a(nb)=0$。

<!-- AA-P036-U034 -->
则 $nb=0$，则 $\operatorname{ch}a=\operatorname{ch}b$。

<!-- AA-P036-U035 -->
设 $\operatorname{ch}R\ne0$，若 $\operatorname{ch}R=n\ne p$，

<!-- AA-P036-U036 -->
$n=n_1n_2$。

<!-- AA-P036-U037 -->
$0=na^2=(n_1a)(n_2a)$，无零因子，或者 $n_1a=0$。

<!-- AA-P036-U038 -->
则 $\exists a$ 使 $n_1<n$，与 $\operatorname{ch}R$ 矛盾（任何元特征都一样）。

<!-- AA-P036-U039 -->
**Lemma 11**　设 $R$ 为一个含幺环，则 $\operatorname{ch}R=\operatorname{ch}1$。

<!-- AA-P036-U040 -->
红笔　$m=\operatorname{ch}1$。

<!-- AA-P036-U041 -->
$na=1a+\cdots+1a=(n\cdot1)a=0$。$\operatorname{ch}R=0$ 时。

<!-- AA-P036-U042 -->
若 $\operatorname{ch}R$ 是有限个，$n\cdot1=0$，则 $\operatorname{ch}1\le n$。

<!-- AA-P036-U043 -->
$\operatorname{ch}1=m<n$，$m\cdot1$，$\forall a\in R$。

<!-- AA-P036-U044 -->
$ma=(m\cdot1)a=0$。

<!-- AA-P036-U045 -->
则 $\operatorname{ch}R\le m<n$，矛盾。$\square$

<!-- AA-P036-U046 -->
### §3 Fermat 小定理，Euler 定理

<!-- AA-P036-U047 -->
**Thm 1**　$a^p\equiv a\pmod p$，$\forall n\in\mathbb Z$。

<!-- AA-P036-U048 -->
$\gcd(a,p)=1$，则 $a^{p-1}\equiv1\pmod p$。

<!-- AA-P036-U049 -->
用 $\mathbb Z_p^*$ 为 $p-1$ 阶群，互素保证 $a\ne0$。$\square$

<!-- AA-P036-U050 -->
**例 1**　$13$ 除 $8^{103}$ 的余数。

<!-- AA-P036-U051 -->
红笔　$64\equiv-1\pmod{13}$，$(-1)^3\cdot8=-8$。

<!-- AA-P036-U052 -->
$8^{12}\equiv1\pmod p$。

<!-- AA-P036-U053 -->
$(8^{12})^8\times8^7\equiv8^7\equiv8^{2\times3+1}\equiv-8\equiv5\pmod{13}$。红勾。

<!-- AA-P036-U054 -->
**例 2**　证明 $11\nmid 2^{11213}-1$。

<!-- AA-P036-U055 -->
$(2,11)$。

<!-- AA-P036-U056 -->
$(2^{11-1}\equiv1\pmod{11})$。

<!-- AA-P036-U057 -->
$2^{11213}-1\equiv\underbrace{(2^{10})}_{1}{}^{1121}\cdot2^3-1\equiv7\pmod{11}$。
