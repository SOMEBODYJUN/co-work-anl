## 物理第 1 页

**AA-P001-U001｜Chapter 1 群与子群，§1 二元运算。** Def 1，$S\times S\to S$ 是二元运算。Def 2，$(S,*)$ 是二元结构。Def 3，在 $(S,*)$ 上，$H\subset S$，若 $\forall a,b\in H$ 有 $a*b\in H$（封闭），称 $(H,*_H)$ 为子结构。Def 4，对 $(S,*)$ 有 (i) $a*b=b*a$；(ii) $(a*b)*c=a*(b*c)$。

**AA-P001-U002｜§2 同构与二元结构。** $(S,*)$、$(T,\circ)$，若 $\varphi:S\to T$ 是双射且 $\varphi(a*b)=\varphi(a)\circ\varphi(b)$，称为同构。原笔又写「若 $\varphi$ 不是双射，则为同态」。对 $(S,*)$、$(U,\circ)$，记 $\varphi:S\to U$ 满足同一个保运算式；(i) $\varphi$ 是单射，$\varphi$ 是一个嵌入；(ii) $\varphi$ 是满，$\varphi$ 是满同态。Def 3，$e*a=a*e=a$，幺元。Prop 4，只有一个幺元 $e$。

**AA-P001-U003｜Thm 5。** $\varphi$ 是 $(S,*)$ 到 $(T,\circ)$ 的一个满同态，$e\in S$ 为幺元，则 $\varphi(e)$ 是 $T$ 的幺元。原蓝笔取任意 $a\in T$，选 $b\in S$ 使 $a=\varphi(b)$，写
$$
a\circ\varphi(e)=\varphi(b)\varphi(e)=\varphi(b*e)=\varphi(b)=a
=\varphi(e*b)=\varphi(e)\circ a.
$$
原红注「此外仅有 $e$ 可换性质，$\varphi$ 下不一定可换」[「仅」及后半句近读]。幺元定义右侧有红底色方块，无可辨字。

**AA-P001-U004｜§3 群（度量对称）。** Def 1，结合律、单位、逆元，群。原蓝注逆映射 $f$ 是双射。Rem，(i) $(G,*)$ 满足结合律即半群；(ii) 若有 (i) 与单位，则是含幺半群（monoid）。Def 2，群 + 交换律，Abel 群。蓝笔举 $(V,+)$、$(GL(V),\cdot)$（一般线性群），旁有紫笔「对称矩阵」；又记半群 $(\mathbb Z^+,+)$，含幺群 [近读] $(\mathbb N,+)$。

**AA-P001-U005｜消去律与方程。** Lemma 3，群满足消去律，侧注「⇒ 证明逆唯一」。Cor，$(G,*)$ 是群，则 $a*x=b$、$y*a=c$ 有唯一解。原蓝字又记 $(G,*)$ 是半群，且对 $a,b\in G$，$a*x=b$ 和 $y*a=b$ 在 $G$ 中有唯一解，则 $G$ 是群。原蓝证明「$a*x=b$，对 $b*y=a$，$a*x*y=a$」「有右幺元；对 $e$ 有 $a*x=e$，则 $G$ 有右逆；由 Thm 7 得」。有红色线箭标到 Cor。

**AA-P001-U006｜Lemm 6、Thm 7。** $(ab)^{-1}=b^{-1}a^{-1}$。若 $G$ 为半群，存在 $e\in G$ 使任意 $a$ 有 $ea=a$，且存在 $b\in G$ 使 $ba=e$，则 $G$ 是群。蓝笔令 $a'a=e$、$a''a'=e$，写
$$
aa'=e(aa')=(a''a'aa')=a''ea'=a''a'=e,
\qquad ae=a(a'a)=ea.
$$

**AA-P001-U007｜小阶群与表。** 蓝注 $G=\{e\}$、$\{e,a\}$，后者同构于 $\{\bar 0,\bar 1;+\}$。画一未填乘法表，行、列标 $a_1,\ldots,a_n$，旁注「表中一行均不相等」。三元情形 $\{e,a,b\}$ 对应 $\{\bar0,\bar1,\bar2\}$；四元有 $\mathbb Z_2\times\mathbb Z_2$（Klein 四元群），以及 $\{\bar0,\bar1,\bar2,\bar3\}$。
