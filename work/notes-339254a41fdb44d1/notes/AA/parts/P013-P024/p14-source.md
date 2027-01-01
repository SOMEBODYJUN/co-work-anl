## 物理第 14 页

<!-- AA-P014-U001 -->
$\pi$ 是满。$\forall aN\in G/N,\ \pi(a)=aN$。

<!-- AA-P014-U002 -->
$\ker\pi=N$。括号内红注“不在陪集”。

<!-- AA-P014-U003 -->
红笔在旁写 $N\leftarrow G/N=e$，并列“证明 $\ker\pi\subset G$”“$N\subset G$ 中”。

<!-- AA-P014-U004 -->
任取 $x\in\ker\pi$，$\pi(x)=N$，竖写 $\pi(x)=xN$，则 $x\in N$。

<!-- AA-P014-U005 -->
$\forall x\in N,\ \pi(x)=xN=N$，则 $x\in\ker\pi$。

<!-- AA-P014-U006 -->
**Rem**　$\ker$ 与 $H\triangleleft G$ 是一回事。

<!-- AA-P014-U007 -->
**Thm 6**（同态基本定理）

<!-- AA-P014-U008 -->
$\varphi:G\to G'$ 是群同态，则存在唯一群同构使 $\varphi=\psi\circ\pi$。

<!-- AA-P014-U009 -->
图中 $G\xrightarrow{\varphi}\operatorname{Im}\varphi$，$G\xrightarrow{\pi}G/\ker\varphi$，斜边由 $G/\ker\varphi$ 向上连至 $\operatorname{Im}\varphi$，标 $\cong$，另有虚线反向箭头及 $\exists !\,\psi$。

<!-- AA-P014-U010 -->
**Rem 1**　像与商群一回事。

<!-- AA-P014-U011 -->
**Rem 2**　$G\supset G_1\ \cdots\ G_n$，下列 $G/G_1,\ G_1/G_2,\ \ldots,\ G_{n-1}/G_n$。

<!-- AA-P014-U012 -->
**Rem 3**　$G\xrightarrow{\varphi}GL(V)$（作用）。

<!-- AA-P014-U013 -->
**proof.**　构造 $\psi:G/\ker\varphi\longrightarrow\operatorname{Im}\varphi,\quad a\ker\varphi\longmapsto\varphi(a)$。

<!-- AA-P014-U014 -->
若 $a\ker\varphi=b\ker\varphi$，故 $b^{-1}a\in\ker\varphi$。

<!-- AA-P014-U015 -->
$\varphi(b^{-1}a)=e$。

<!-- AA-P014-U016 -->
$\varphi(b^{-1}a)=\varphi(b^{-1})\varphi(a)=\varphi(b)^{-1}\varphi(a)=e$。

<!-- AA-P014-U017 -->
得 $\varphi(a)=\varphi(b)$，$\psi$ 是 well defined。

<!-- AA-P014-U018 -->
其次，$\psi$ 是群同态。

<!-- AA-P014-U019 -->
$\psi(a\ker\varphi\,b\ker\varphi)=\psi(a\ker\varphi)\psi(b\ker\varphi)$。

<!-- AA-P014-U020 -->
对齐下行 $\varphi(ab)=\varphi(a)\varphi(b)$，则图表交换。

<!-- AA-P014-U021 -->
$\psi$ 是同构。

<!-- AA-P014-U022 -->
$\psi$ 满，$\forall\varphi(a)\in\operatorname{Im}\varphi,\ \psi(a\ker\varphi)=\varphi(a)$。

<!-- AA-P014-U023 -->
$\psi$ 单，$\psi(x\ker\varphi)=e'$，需证 $x\in\ker\varphi$。

<!-- AA-P014-U024 -->
页脚红注“Cor 1 的技巧，若 $\ker$ 为零向”。

<!-- AA-P014-U025 -->
则由图表之性，$\varphi(x)=e'=\psi\circ\pi(x)$。

<!-- AA-P014-U026 -->
则 $x\in\ker\varphi$，$x\ker\varphi=\ker\varphi$。红线强调。

<!-- AA-P014-U027 -->
唯一性。若有 $\widetilde\psi$ 也使得图表交换，

<!-- AA-P014-U028 -->
记 $\widetilde\psi(a\ker\varphi)=b$，则 $a\ker\varphi=\pi(a)$。

<!-- AA-P014-U029 -->
$\widetilde\psi(a\ker\varphi)=\widetilde\psi\circ\pi(a)=\varphi(a)=\psi(a\ker\varphi)$。

<!-- AA-P014-U030 -->
由 $a\ker\varphi$ 任取，则 $\widetilde\psi=\psi$。圈“任取”，旁注“取定（证明唯一性）”。

<!-- AA-P014-U031 -->
**eg 1**　$(\mathbb Z_4\times\mathbb Z_2)/(\{0\}\times\mathbb Z_2)$。

<!-- AA-P014-U032 -->
看 $\varphi:\mathbb Z_4\times\mathbb Z_2\longrightarrow\mathbb Z_4,\quad(\bar a,\bar b)\longmapsto\bar a$，满射。

<!-- AA-P014-U033 -->
$\mathbb Z_4\cong(\mathbb Z_4\times\mathbb Z_2)/\ker\varphi$，而 $\ker\varphi=\{0\}\times\mathbb Z_2$。

<!-- AA-P014-U034 -->
**Lemma 7**　$G$ 是群，$H<G$，则以下等价。

<!-- AA-P014-U035 -->
i）$ghg^{-1}\in H$，对 $\forall g\in G,\ \forall h\in H$。

<!-- AA-P014-U036 -->
ii）$gHg^{-1}=H$，对 $\forall g\in G$。

<!-- AA-P014-U037 -->
iii）$gH=Hg,\ \forall g\in G$。

<!-- AA-P014-U038 -->
**proof.**　i）$\Rightarrow$ ii）由 i）$gHg^{-1}\subset H$，对任取 $h\in H$，

<!-- AA-P014-U039 -->
$h=g(g^{-1}hg)g^{-1}\in gHg^{-1}$，即 $H\subset gHg^{-1}$。中间 $g^{-1}hg$ 以括线、上箭头标 $H$。

<!-- AA-P014-U040 -->
ii）$\Rightarrow$ iii）设 $gHg^{-1}=H,\ \forall g\in G$，则

<!-- AA-P014-U041 -->
$\forall h\in H,\ gh=(ghg^{-1})g=h_1g\in Hg$，圈出 $g^{-1}g$。

<!-- AA-P014-U042 -->
$hg=g(g^{-1}hg)\in gH$。

<!-- AA-P014-U043 -->
iii）$\Rightarrow$ i）由 $gH\subset Hg$，对 $\forall g,h\in H$ 有

<!-- AA-P014-U044 -->
$ghg^{-1}=h_1gg^{-1}=h_1\in H$。$gh$ 下方标 $gH$。
