## 物理第 14 页

### 自然映射的满性与核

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

> [!info] 说明 · 两个层次的 $N$
> 商群的单位元为陪集 $N=eN$，而 $\ker\pi$ 是 $G$ 的子集。$xN=N$ 等价于 $x\in N$，正好给出两个包含。每个核正规，反过来每个正规子群都是相应自然映射的核。

### 同态基本定理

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

> [!info] 说明 · 三个备注
> 等式中 $\varphi$ 的陪域取为像群，若仍取 $G'$ 则右端再接自然嵌入。各级商群要求 $G_i\triangleleft G_{i-1}$，其中 $G_0=G$。第三例中 $g\cdot v=\varphi(g)v$，同态性给出 $(gh)\cdot v=g\cdot(h\cdot v)$，恒等元作恒等变换。商去作用平凡的元素，所得群与这些线性变换组成的像群同构。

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

> [!info] 说明 · 单位元
> 这两行的 $e$ 指像群的单位元，下文记作 $e'$。等号左乘 $\varphi(b)$ 就得到代表元无关。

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

> [!info] 说明 · 单射判别
> “核为零”的群论说法是核只含单位元。这里套用第 13 页 Cor 8。图交换直接来自 $\psi(\pi(a))=\psi(a\ker\varphi)=\varphi(a)$。以下接右上角。

<!-- AA-P014-U025 -->
则由图表之性，$\varphi(x)=e'=\psi\circ\pi(x)$。

<!-- AA-P014-U026 -->
则 $x\in\ker\varphi$，$x\ker\varphi=\ker\varphi$。红线强调。

> [!info] 补证 · 单射结论
> $\ker\psi=\{\ker\varphi\}$，花括号内是商群的单位元。所以 $\psi$ 单，结合满性即为同构。

<!-- AA-P014-U027 -->
唯一性。若有 $\widetilde\psi$ 也使得图表交换，

<!-- AA-P014-U028 -->
记 $\widetilde\psi(a\ker\varphi)=b$，则 $a\ker\varphi=\pi(a)$。

<!-- AA-P014-U029 -->
$\widetilde\psi(a\ker\varphi)=\widetilde\psi\circ\pi(a)=\varphi(a)=\psi(a\ker\varphi)$。

<!-- AA-P014-U030 -->
由 $a\ker\varphi$ 任取，则 $\widetilde\psi=\psi$。圈“任取”，旁注“取定（证明唯一性）”。

### 投影的商群

<!-- AA-P014-U031 -->
**eg 1**　$(\mathbb Z_4\times\mathbb Z_2)/(\{0\}\times\mathbb Z_2)$。

<!-- AA-P014-U032 -->
看 $\varphi:\mathbb Z_4\times\mathbb Z_2\longrightarrow\mathbb Z_4,\quad(\bar a,\bar b)\longmapsto\bar a$，满射。

<!-- AA-P014-U033 -->
$\mathbb Z_4\cong(\mathbb Z_4\times\mathbb Z_2)/\ker\varphi$，而 $\ker\varphi=\{0\}\times\mathbb Z_2$。

> [!info] 补证 · 辨认四个陪集
> 投影保加法，$\bar a$ 有原像 $(\bar a,\bar0)$。核为 $(\bar0,\bar0),(\bar0,\bar1)$ 两个元素。第 $a$ 个陪集由 $(\bar a,\bar0),(\bar a,\bar1)$ 组成，其中 $a=0,1,2,3$。相加后第一分量按模 $4$ 相加。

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

> [!info] 说明 · 反向包含
> i）对 $g^{-1}$ 也成立，故括线内的元素属于 $H$。

<!-- AA-P014-U040 -->
ii）$\Rightarrow$ iii）设 $gHg^{-1}=H,\ \forall g\in G$，则

<!-- AA-P014-U041 -->
$\forall h\in H,\ gh=(ghg^{-1})g=h_1g\in Hg$，圈出 $g^{-1}g$。

<!-- AA-P014-U042 -->
$hg=g(g^{-1}hg)\in gH$。

> [!info] 补证 · 两边都要包含
> 第一式得 $gH\subseteq Hg$，第二式使用 ii）中 $g$ 换成 $g^{-1}$ 得 $Hg\subseteq gH$。

<!-- AA-P014-U043 -->
iii）$\Rightarrow$ i）由 $gH\subset Hg$，对 $\forall g,h\in H$ 有

<!-- AA-P014-U044 -->
$ghg^{-1}=h_1gg^{-1}=h_1\in H$。$gh$ 下方标 $gH$。

> [!info] 订正 · 量词
> 应取任意 $g\in G,\ h\in H$。由 $gh\in gH=Hg$ 可选到 $h_1\in H$ 使 $gh=h_1g$，右乘 $g^{-1}$ 即得 i）。
