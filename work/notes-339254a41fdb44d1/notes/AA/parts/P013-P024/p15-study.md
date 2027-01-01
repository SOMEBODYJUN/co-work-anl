## 物理第 15 页

### 共轭与内自同构

<!-- AA-P015-U001 -->
**Rem.**　等价于 $gH\subset Hg,\ \forall g\in G$。（蓝字，红线强调包含。）

> [!info] 衔接 · 第 14 页 Lemma 7
> 对所有 $g$ 有此包含，右乘 $g^{-1}$ 就得 $gHg^{-1}\subseteq H$，由 i）推出 iii）。反向由等号即得。

<!-- AA-P015-U002 -->
$G$ 群，$\varphi:G\longrightarrow G$ 是群同构。

<!-- AA-P015-U003 -->
$\operatorname{Auto}G=\{\varphi:G\to G\mid\varphi\text{ 是同构}\}$ 在映射下构成群，称 $G$ 的自同构群。

> [!info] 补证 · 运算
> 运算是映射复合。同构的复合仍为同构，复合满足结合律，恒等映射给出单位元。对任意同构 $f$，写 $x=f(a),y=f(b)$，则 $f^{-1}(xy)=ab=f^{-1}(x)f^{-1}(y)$，故逆映射也在群中。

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

> [!info] 补证 · 先验子群
> $i_e=\mathrm{id}$，且 $i_gi_k(x)=gkxk^{-1}g^{-1}=i_{gk}(x)$，结合逆公式得到子群。

<!-- AA-P015-U012 -->
$\forall\sigma\in\operatorname{Auto}G$，$(\sigma i_g\sigma^{-1})(a)=\sigma i_g(\sigma^{-1}(a))=\sigma(g\sigma^{-1}(a)g^{-1})$。

<!-- AA-P015-U013 -->
$=\sigma(g)\sigma(\sigma^{-1}(a))\sigma(g)^{-1}=\sigma(g)a\sigma(g)^{-1}=i_{\sigma(g)}(a)$。

<!-- AA-P015-U014 -->
有 $\sigma i_g\sigma^{-1}=i_{\sigma(g)}\in\operatorname{Int}G$。

> [!info] 说明 · 正规性
> 这里用到自同构保逆元。所得等式对所有 $a$ 成立，故两个映射相同，由第 14 页的共轭判别即得正规性。

<!-- AA-P015-U015 -->
**Lemma**　① $G$ 群，$H<G$，则 $H\triangleleft G\ \mathrm{iff}\ \forall g\in G,\ i_g(H)=H$。

<!-- AA-P015-U016 -->
其中 $i_g(H)=\{i_g(h)\mid h\in H\}$（等价到图 2）。

<!-- AA-P015-U017 -->
② $\forall H<G$，则 $i_g(H)<G$。蓝括线“$H$ 共轭子群”。

<!-- AA-P015-U018 -->
$gh_1g^{-1}(gh_2g^{-1})^{-1}=g(h_1h_2^{-1})g^{-1}$，箭头把 $h_1h_2^{-1}$ 标作 $H$ 中元素。

> [!info] 说明 · 与共轭判别的联系
> ① 就是 $gHg^{-1}=H$。② 中还有 $e=i_g(e)$，故可用非空和对 $xy^{-1}$ 封闭的子群判别。

### 指数与左右陪集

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

> [!info] 补证 · 为什么只剩一个陪集
> 取逆把左陪集 $aH$ 双射到右陪集 $Ha^{-1}$，故左右均有两个陪集。$a\in H$ 时两者均为 $H$。否则两者均为 $G\setminus H$。这里不要求 $G$ 有限。以下是原稿对左右数目相等的独立论证。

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

> [!info] 订正与补证 · 取逆保留不交性
> 首项按同一子群应写 $a_1H$。取每个左陪集唯一的代表元。若 $i\ne j$ 且交集非空，$x^{-1}$ 就同时在 $a_iH,a_jH$ 中，迫使两者相同。取逆再做一次回到原陪集，因此无限情形也有双射。

<!-- AA-P015-U031 -->
**eg 1**　$|A_4|$ 无 $6$ 阶群。

<!-- AA-P015-U032 -->
**proof.**　$H<G,\ |H|=|G|/2$。

<!-- AA-P015-U033 -->
$\forall a\in G,\ (aH)(aH)=a^2H\in H$，则 $a^2\in H$（否则 $aH=H$，矛盾）。

> [!info] 订正与补证 · $A_4$ 没有六阶子群
> $|A_4|=12$。若存在六阶子群 $H$，它的指数为 $2$，故正规。二阶商群中每个元素的平方是单位元，所以应写 $a^2H=H$。也可分情形，若 $a\in H$ 则显然，若 $a\notin H$ 且 $a^2H\ne H$，则 $a^2H=aH$，消去 $aH$ 得 $aH=H$，矛盾。每个三轮换 $c=(c^{-1})^2$ 都在 $H$。选出三个字母后有两种方向，共 $4\cdot2=8$ 个，已超过六个。

### 中心与共轭同态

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

> [!info] 补证 · 子群
> $e$ 与所有元素交换。若 $a,b$ 都在中心，则 $b^{-1}$ 也与任意 $x$ 交换，$ab^{-1}x=axb^{-1}=xab^{-1}$。

<!-- AA-P015-U039 -->
仅证 $gZ(G)g^{-1}$，$\forall g\in G$，属于 $Z(G)$。

<!-- AA-P015-U040 -->
$\forall x\in gZ(G)g^{-1},\quad x=gzg^{-1}=z\in Z(G)$。$\square$

> [!info] 订正 · 集合包含
> 应写 $gZ(G)g^{-1}\subseteq Z(G)$。共轭在中心上逐点固定，故还可直接写等号。

<!-- AA-P015-U041 -->
另起圆点。$\psi\quad i_{g_1}\circ i_{g_2}\quad i_{g_1g_2}$。

> [!info] 补证 · 同态等式
> 由本页前面的复合计算，$\psi(g_1)\psi(g_2)=i_{g_1g_2}=\psi(g_1g_2)$。其像就是全体内自同构，上文记作 $\operatorname{Int}G$，此处记作 $\operatorname{Inn}G$。

<!-- AA-P015-U042 -->
$\ker\psi=\{g\in G\mid\psi(g)=e_{\operatorname{Auto}(G)}\}$。

<!-- AA-P015-U043 -->
$i_g=\mathrm{id}\iff i_g(x)=x,\ \forall x\in G\iff gx=xg$。

<!-- AA-P015-U044 -->
得 $\ker(\psi)=Z(G)$。
