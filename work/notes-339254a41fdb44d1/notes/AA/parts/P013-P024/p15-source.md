## 物理第 15 页

<!-- AA-P015-U001 -->
**Rem.**　等价于 $gH\subset Hg,\ \forall g\in G$。（蓝字，红线强调包含。）

<!-- AA-P015-U002 -->
$G$ 群，$\varphi:G\longrightarrow G$ 是群同构。

<!-- AA-P015-U003 -->
$\operatorname{Auto}G=\{\varphi:G\to G\mid\varphi\text{ 是同构}\}$ 在映射下构成群，称 $G$ 的自同构群。

<!-- AA-P015-U004 -->
$\forall g\in G$，考虑 $i_g:G\to G,\ h\longmapsto ghg^{-1}$。蓝笔“内自同构”，箭头“共轭”指向 $ghg^{-1}$。

<!-- AA-P015-U005 -->
则 $i_g\in\operatorname{Auto}G$。

<!-- AA-P015-U006 -->
$i_g(h_1h_2)=i_g(h_1)i_g(h_2)$。

<!-- AA-P015-U007 -->
$=i_g(h_1g^{-1}gh_2)=gh_1g^{-1}gh_2g^{-1}=gh_1g^{-1}\,gh_2g^{-1}$。两竖等号对齐右端两因子。

<!-- AA-P015-U008 -->
$i_g$ 是单的，由消去律。

<!-- AA-P015-U009 -->
$i_g$ 是满的，$\forall a\in G,\ \exists g^{-1}ag\in G$ 使 $i_g(g^{-1}ag)=a$。

<!-- AA-P015-U010 -->
**Rem.**　$(i_g)^{-1}=i_{g^{-1}}$。

<!-- AA-P015-U011 -->
$\operatorname{Int}G:=\{i_g\mid g\in G\}\triangleleft\operatorname{Auto}G$。

<!-- AA-P015-U012 -->
$\forall\sigma\in\operatorname{Auto}G$，$(\sigma i_g\sigma^{-1})(a)=\sigma i_g(\sigma^{-1}(a))=\sigma(g\sigma^{-1}(a)g^{-1})$。

<!-- AA-P015-U013 -->
$=\sigma(g)\sigma(\sigma^{-1}(a))\sigma(g)^{-1}=\sigma(g)a\sigma(g)^{-1}=i_{\sigma(g)}(a)$。

<!-- AA-P015-U014 -->
有 $\sigma i_g\sigma^{-1}=i_{\sigma(g)}\in\operatorname{Int}G$。

<!-- AA-P015-U015 -->
**Lemma**　① $G$ 群，$H<G$，则 $H\triangleleft G\ \mathrm{iff}\ \forall g\in G,\ i_g(H)=H$。

<!-- AA-P015-U016 -->
其中 $i_g(H)=\{i_g(h)\mid h\in H\}$（等价到图 2）。

<!-- AA-P015-U017 -->
② $\forall H<G$，则 $i_g(H)<G$。蓝括线“$H$ 共轭子群”。

<!-- AA-P015-U018 -->
$gh_1g^{-1}(gh_2g^{-1})^{-1}=g(h_1h_2^{-1})g^{-1}$，箭头把 $h_1h_2^{-1}$ 标作 $H$ 中元素。

<!-- AA-P015-U019 -->
**Lemm 7**　$G$ 群，$H<G$，若 $(G:H)=2$，则 $H\triangleleft G$。旁记 $|G|<+\infty$。

<!-- AA-P015-U020 -->
**proof.**　要证 $\forall a\in G,\ aH\subset Ha$。

<!-- AA-P015-U021 -->
若 $a\in H$ 显然，$a\notin H$ 则 $Ha\ne H$。

<!-- AA-P015-U022 -->
$G=H\cup aH=H\cup Ha$（由陪集）。

<!-- AA-P015-U023 -->
$H\cap aH=\varnothing,\quad H\cap Ha=\varnothing$。

<!-- AA-P015-U024 -->
有 $aH=Ha$。

<!-- AA-P015-U025 -->
**Lemma**　左右陪集的数是一样，或者都是无限个。

<!-- AA-P015-U026 -->
**proof**　$a_1H_1,\ldots,a_mH$，$G=\bigcup_{i=1}^m a_iH$。

<!-- AA-P015-U027 -->
$Ha_1^{-1},\ldots,Ha_m^{-1}$，则 $G=\bigcup_{i=1}^m Ha_i^{-1}$。

<!-- AA-P015-U028 -->
**proof**　$\forall g^{-1}\in G,\ \exists !\,a_i$ 使 $g^{-1}=a_i h_i,\ h_i\in H$。蓝注“运用不交并性质”。

<!-- AA-P015-U029 -->
$g=h_i^{-1}a_i^{-1}\in Ha_i^{-1}$。

<!-- AA-P015-U030 -->
反设 $x\in Ha_i^{-1}\cap Ha_j^{-1}$，得 $a_iH=a_jH$，矛盾。

<!-- AA-P015-U031 -->
**eg 1**　$|A_4|$ 无 $6$ 阶群。

<!-- AA-P015-U032 -->
**proof.**　$H<G,\ |H|=|G|/2$。

<!-- AA-P015-U033 -->
$\forall a\in G,\ (aH)(aH)=a^2H\in H$，则 $a^2\in H$（否则 $aH=H$，矛盾）。

<!-- AA-P015-U034 -->
**eg 2**　$Z(G):=\{z\in G\mid\forall g\in G,\ zg=gz\}$。

<!-- AA-P015-U035 -->
$Z(G)\triangleleft G$。

<!-- AA-P015-U036 -->
$\psi:G\to\operatorname{Aut}G,\quad g\longmapsto i_g$。

<!-- AA-P015-U037 -->
则 $\ker\psi=Z(G),\quad\operatorname{Im}\psi=\operatorname{Inn}G$。

<!-- AA-P015-U038 -->
**proof**　易证 $ab^{-1}\in Z(G)$。

<!-- AA-P015-U039 -->
仅证 $gZ(G)g^{-1}$，$\forall g\in G$，属于 $Z(G)$。

<!-- AA-P015-U040 -->
$\forall x\in gZ(G)g^{-1},\quad x=gzg^{-1}=z\in Z(G)$。$\square$

<!-- AA-P015-U041 -->
另起圆点。$\psi\quad i_{g_1}\circ i_{g_2}\quad i_{g_1g_2}$。

<!-- AA-P015-U042 -->
$\ker\psi=\{g\in G\mid\psi(g)=e_{\operatorname{Auto}(G)}\}$。

<!-- AA-P015-U043 -->
$i_g=\mathrm{id}\iff i_g(x)=x,\ \forall x\in G\iff gx=xg$。

<!-- AA-P015-U044 -->
得 $\ker(\psi)=Z(G)$。
