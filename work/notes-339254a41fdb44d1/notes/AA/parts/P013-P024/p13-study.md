## 物理第 13 页

### 正规子群、核与单射

<!-- AA-P013-U001 -->
**Def 6**　$G$ 是群，$H<G$，$\forall a\in G,\ aH=Ha$。

<!-- AA-P013-U002 -->
称 $H$ 为 $G$ 的正规子群，记 $H\triangleleft G$。

<!-- AA-P013-U003 -->
**Cor 7**　$\ker\varphi\triangleleft G$。

> [!info] 补证 · 核的左右陪集相同
> 对群同态 $\varphi:G\to G'$，$e\in\ker\varphi$，且 $x,y\in\ker\varphi$ 时 $\varphi(xy^{-1})=e'$。故核是子群。第 12 页 Lemma 5 给出 $a\ker\varphi=\varphi^{-1}(\{\varphi(a)\})=(\ker\varphi)a$。

<!-- AA-P013-U004 -->
**Cor 8**　$\varphi:G\to G'$ 群同态，$\mathrm{iff}\ \ker\varphi=\{e\}$。

> [!info] 订正 · 补出原句省略的性质
> 由下一行的“原像唯一”，应读为群同态 $\varphi$ **是单射**当且仅当核平凡。群同态本身无须核平凡。

<!-- AA-P013-U005 -->
**proof.**　$\forall a'\in\operatorname{Im}\varphi$，$\varphi^{-1}(a')=a\ker\varphi$，$\varphi(a)=a'$。

<!-- AA-P013-U006 -->
于是 $a'$ 的原像唯一 $\mathrm{iff}\ \ker\varphi=\{e\}$。

> [!info] 补证 · 双向核对
> 核平凡时每个非空原像恰为 $\{a\}$。反过来，若 $\varphi$ 单射，$e'$ 的原像中已有 $e$，故核就是 $\{e\}$。

### 满同态下的子群对应

<!-- AA-P013-U007 -->
**Lemm 9**　$\varphi$ 是满同态。

<!-- AA-P013-U008 -->
记 $\Gamma=\{H<G\mid\ker\varphi\subset H\}$。

<!-- AA-P013-U009 -->
$\Sigma:=\{H'\mid H'<G'\}$。

<!-- AA-P013-U010 -->
两处蓝笔在包含号和子群号上方补写 $\triangleleft$。

<!-- AA-P013-U011 -->
$\varphi$ 可诱导一一对应，$\Phi:\Gamma\to\Sigma,\ H\longmapsto\varphi(H)$。

> [!info] 说明 · 对应的范围
> 黑字的包含允许相等。取全部含核子群与全部像群子群，或只取两侧的正规子群，都有此对应。$\ker\varphi\triangleleft H$ 在 $H$ 含核时自动成立，若取右侧蓝注的正规限制，左侧还须 $H\triangleleft G$。

<!-- AA-P013-U012 -->
**proof.**　$\Gamma\to\Sigma,\ H\to\varphi H$。

<!-- AA-P013-U013 -->
构造 $\Sigma\to\Gamma$，$\psi(L)$，$L\longmapsto\varphi^{-1}(L)$，$L\in G$。

<!-- AA-P013-U014 -->
① $\Phi$ 是良定义，$\forall H\in\Gamma,\ \varphi(H)\in\Sigma$。

<!-- AA-P013-U015 -->
$\psi$ 是良定义，$\forall L\in B,\ \varphi^{-1}(L)\in\Gamma$。

<!-- AA-P013-U016 -->
$\{e'\}\in L$，则 $\ker\varphi=\varphi^{-1}(e')\subset\varphi^{-1}(L)\in\Gamma$。

> [!info] 订正与补证 · 良定义
> 构造处的 $L\in G$ 和证明处的 $L\in B$ 都应为 $L\in\Sigma$。应写 $e'\in L$ 或 $\{e'\}\subseteq L$。由第 12 页的像与逆像引理，两者均为子群。又 $\ker\varphi\subseteq\varphi^{-1}(L)$。若 $H\triangleleft G$，任取 $g'\in G'$，由满性写成 $\varphi(g)$，则 $g'\varphi(H)g'^{-1}=\varphi(gHg^{-1})=\varphi(H)$。若 $L\triangleleft G'$，对 $x\in\varphi^{-1}(L)$ 有 $\varphi(gxg^{-1})=\varphi(g)\varphi(x)\varphi(g)^{-1}\in L$，故逆像正规。

<!-- AA-P013-U017 -->
② $\psi\Phi=\Phi\psi=I|_\Gamma$。

<!-- AA-P013-U018 -->
红注“作用在不同一个空间！”

<!-- AA-P013-U019 -->
要证明 $H\in\Gamma$，$\Phi(\psi(H))=H$。

<!-- AA-P013-U020 -->
旁注“单”（见高代相同手段）。

> [!info] 订正 · 先看定义域
> 两式分别是 $\psi\circ\Phi=I_\Gamma$ 与 $\Phi\circ\psi=I_\Sigma$。对 $H\in\Gamma$ 应先取像再取逆像，即证明 $\psi(\Phi(H))=H$，从而 $\Phi$ 单射。

<!-- AA-P013-U021 -->
$\forall h\in H,\ \varphi(h)\in\varphi(H)$。红注“因为 $\ker\subset H$”。

<!-- AA-P013-U022 -->
设 $\varphi(H)\subset W$，$\varphi(H)$ 的原像集定义为 $\varphi^{-1}(\varphi(H))$。

<!-- AA-P013-U023 -->
由 $\varphi(h)\in\varphi(H)$，则 $h\in\varphi^{-1}(\varphi(h))\in\varphi^{-1}(\varphi(H))$。

<!-- AA-P013-U024 -->
$H\subset\varphi^{-1}(\varphi(H))$。

> [!info] 订正 · 集合层次
> 这里 $W$ 可取 $G'$。应写 $h\in\varphi^{-1}(\{\varphi(h)\})\subseteq\varphi^{-1}(\varphi(H))$。这个包含只用像的定义，红注的含核条件用于下一方向。

<!-- AA-P013-U025 -->
$x\in\varphi^{-1}(\varphi(H))$，则 $\varphi(x)=\varphi(h)$。$\varphi(x)\in\varphi(H)$。两式下有红线。

<!-- AA-P013-U026 -->
右栏上端红注“本节 Lemma 5 技巧”。

<!-- AA-P013-U027 -->
$\varphi(xh^{-1})=e'$，$xh^{-1}\in\ker\varphi$。红线及红注 $\ker\varphi\subset H$。

<!-- AA-P013-U028 -->
则 $xh^{-1}\in H$，而 $h\in H$，故 $x\in H$，即 $\varphi^{-1}(\varphi(H))\subseteq H$。

> [!info] 补证 · 逆向包含
> 上面 $h$ 是由 $\varphi(x)\in\varphi(H)$ 选出的 $H$ 中的元素。因 $x=(xh^{-1})h$，由子群封闭性得结论。

<!-- AA-P013-U029 -->
③ 再证 $\Phi\psi=I|_\Sigma$，证明 $L\in\Sigma$，$\varphi(\varphi^{-1}(L))=L$。红注“满”“因为 $\varphi$ 是满”。

<!-- AA-P013-U030 -->
☆ $\forall y\in\varphi(\varphi^{-1}(L))$，$\exists x\in\varphi^{-1}(L)$，使 $y=\varphi(x)$（定义）。红箭头从像内的逆像集指向所取 $x$，旁注“自我改正”。

<!-- AA-P013-U031 -->
$x\in\varphi^{-1}(L)$，由定义，$\varphi(x)\in L\Rightarrow y\in L$。

<!-- AA-P013-U032 -->
则 $\varphi(\varphi^{-1}(L))\subseteq L$。（打回去的，一定能回去。）

<!-- AA-P013-U033 -->
$\forall l\in L$，$\varphi$ 是满的，$\exists v\in\Gamma$ 使 $\varphi(v)=l$。“满”圈出，红线标等式。

<!-- AA-P013-U034 -->
而 $v\in\varphi^{-1}(L)$，则 $l=\varphi(v)\in\varphi(\varphi^{-1}(L))$。红箭头旁圈注“的定义”。

<!-- AA-P013-U035 -->
证明了 $L\subseteq\varphi(\varphi^{-1}(L))$。

> [!info] 订正 · 满性用在哪里
> 取的是元素 $v\in G$，$\Gamma$ 的成员是子群。第一个包含由定义直接成立。第二个包含要求每个 $l\in L$ 有原像，正是满性保证了这一步。

<!-- AA-P013-U036 -->
### §2 商群

<!-- AA-P013-U037 -->
**Thm 1**　$G$ 群，$H<G$，则在 $G/H$ 中定义

<!-- AA-P013-U038 -->
$(aH)(bH)=abH$ 是 well defined $\mathrm{iff}\ H\triangleleft G$。

> [!info] 补证 · 陪集乘法为何与代表元无关
> 若 $H$ 正规，另取 $ah_1,bh_2$，则 $(ah_1)(bh_2)=ab(b^{-1}h_1b)h_2\in abH$。反过来若乘法良定义，以 $e$ 或 $h\in H$ 表示 $H$，得 $hgH=gH$，从而 $g^{-1}Hg\subseteq H$。再以 $g^{-1}$ 代 $g$ 得反向包含，所以 $gH=Hg$。

<!-- AA-P013-U039 -->
**Def 2**　$N\triangleleft G$，$G/N$ 在 $(*)$ 下构成一个群，称为商群。

> [!info] 补证 · 群公理
> $(*)$ 指上面的陪集乘法。三个陪集两种结合都得到 $abcN$，单位元是 $N$，$aN$ 的逆是 $a^{-1}N$。

<!-- AA-P013-U040 -->
**eg**　i）$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$。

<!-- AA-P013-U041 -->
ii）$\varphi:G\to G'$ 是群同态，$G/\ker\varphi$ 是群。

> [!info] 说明 · 两个例子
> 当 $n\ge1$ 时，$a+n\mathbb Z\mapsto\bar a$ 保加法，且两边相等都等价于代表元之差被 $n$ 整除，故为双射。第二例用 Cor 7。

<!-- AA-P013-U042 -->
**Thm 2**　$N\triangleleft G$，$\pi:G\to G/N,\ a\longmapsto aN$，则 $\pi$ 是群满同态。

<!-- AA-P013-U043 -->
蓝注“自然诱导”。

<!-- AA-P013-U044 -->
且 $\ker\pi=N$。

<!-- AA-P013-U045 -->
**proof.**　$\pi(ab)=\pi(a)\pi(b)$。

<!-- AA-P013-U046 -->
下行 $abN=aN\,bN$，竖等号将 $\pi(a),\pi(b)$ 与 $aN,bN$ 对齐。

> [!info] 说明 · 证明接下页
> 商群乘法的定义给出 $\pi(ab)=abN=(aN)(bN)=\pi(a)\pi(b)$。第 14 页接着验证满射与核。
