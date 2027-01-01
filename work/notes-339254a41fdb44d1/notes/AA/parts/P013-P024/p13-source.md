## 物理第 13 页

<!-- AA-P013-U001 -->
**Def 6**　$G$ 是群，$H<G$，$\forall a\in G,\ aH=Ha$。

<!-- AA-P013-U002 -->
称 $H$ 为 $G$ 的正规子群，记 $H\triangleleft G$。

<!-- AA-P013-U003 -->
**Cor 7**　$\ker\varphi\triangleleft G$。

<!-- AA-P013-U004 -->
**Cor 8**　$\varphi:G\to G'$ 群同态，$\mathrm{iff}\ \ker\varphi=\{e\}$。

<!-- AA-P013-U005 -->
**proof.**　$\forall a'\in\operatorname{Im}\varphi$，$\varphi^{-1}(a')=a\ker\varphi$，$\varphi(a)=a'$。

<!-- AA-P013-U006 -->
于是 $a'$ 的原像唯一 $\mathrm{iff}\ \ker\varphi=\{e\}$。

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

<!-- AA-P013-U017 -->
② $\psi\Phi=\Phi\psi=I|_\Gamma$。

<!-- AA-P013-U018 -->
红注“作用在不同一个空间！”

<!-- AA-P013-U019 -->
要证明 $H\in\Gamma$，$\Phi(\psi(H))=H$。

<!-- AA-P013-U020 -->
旁注“单”（见高代相同手段）。

<!-- AA-P013-U021 -->
$\forall h\in H,\ \varphi(h)\in\varphi(H)$。红注“因为 $\ker\subset H$”。

<!-- AA-P013-U022 -->
设 $\varphi(H)\subset W$，$\varphi(H)$ 的原像集定义为 $\varphi^{-1}(\varphi(H))$。

<!-- AA-P013-U023 -->
由 $\varphi(h)\in\varphi(H)$，则 $h\in\varphi^{-1}(\varphi(h))\in\varphi^{-1}(\varphi(H))$。

<!-- AA-P013-U024 -->
$H\subset\varphi^{-1}(\varphi(H))$。

<!-- AA-P013-U025 -->
$x\in\varphi^{-1}(\varphi(H))$，则 $\varphi(x)=\varphi(h)$。$\varphi(x)\in\varphi(H)$。两式下有红线。

<!-- AA-P013-U026 -->
右栏上端红注“本节 Lemma 5 技巧”。

<!-- AA-P013-U027 -->
$\varphi(xh^{-1})=e'$，$xh^{-1}\in\ker\varphi$。红线及红注 $\ker\varphi\subset H$。

<!-- AA-P013-U028 -->
则 $xh^{-1}\in H$，而 $h\in H$，故 $x\in H$，即 $\varphi^{-1}(\varphi(H))\subseteq H$。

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

<!-- AA-P013-U036 -->
### §2 商群

<!-- AA-P013-U037 -->
**Thm 1**　$G$ 群，$H<G$，则在 $G/H$ 中定义

<!-- AA-P013-U038 -->
$(aH)(bH)=abH$ 是 well defined $\mathrm{iff}\ H\triangleleft G$。

<!-- AA-P013-U039 -->
**Def 2**　$N\triangleleft G$，$G/N$ 在 $(*)$ 下构成一个群，称为商群。

<!-- AA-P013-U040 -->
**eg**　i）$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$。

<!-- AA-P013-U041 -->
ii）$\varphi:G\to G'$ 是群同态，$G/\ker\varphi$ 是群。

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
