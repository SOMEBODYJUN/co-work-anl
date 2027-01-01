## 物理第 5 页

**AA-P005-U001｜Chapter 2 群结构（一），§1 置换群。** $\sigma:X\to X$ 是一个置换，$S_X=\{\sigma:\sigma\text{ 是 }X\text{ 上的置换}\}$，定义乘法，$|S_n|=n!$。$\operatorname{Hom}(G,G')$ 为 $\varphi:G\to G'$ 且 $\varphi$ 是同态的集合。

**AA-P005-U002｜Lemma 4。** $\varphi\in\operatorname{Hom}(G,G')$ 时 $\operatorname{Im}\varphi=\{\varphi(a):a\in G\}<G'$，若 $\varphi$ 单射则 $G\cong\operatorname{Im}\varphi$。取 $\xi=\varphi(a),\eta=\varphi(b)$。设 $e'$、$e$ 分别是 $G'$、$G$ 的幺元，$\varphi(e)=e'\varphi(e)=\varphi(ee)=\varphi(e)\varphi(e)$，得 $\varphi(e)=e'$；$e'=\varphi(bb^{-1})=\eta\varphi(b^{-1})$，得 $\eta^{-1}=\varphi(b^{-1})$（原蓝注为同态性质）。于是 $\xi\eta^{-1}=\varphi(ab^{-1})\in\operatorname{Im}\varphi$。

**AA-P005-U003｜Cayley 定理。** 有限群一定同构于置换群。设 $|G|=n$，定义 $\ell_g:G\to G,\ x\mapsto gx$。由消去知单，由 $\ell_g(g^{-1}h)=h$ 知满，故 $\ell_g\in S_G$。定义 $\varphi:G\to S_G,\ g\mapsto\ell_g$（原红字「左正则表示」）。因 $\ell_{gh}=\ell_g\ell_h$（代入 $x$ 得），$\varphi(gh)=\varphi(g)\varphi(h)$；$\varphi(g)=\varphi(h)$ 时消去得 $g=h$。原蓝注 $\ell_g$ 是 $G\to G$ 的双射，把群的元素作为映射使用。

**AA-P005-U004｜核与右乘。** 圈标 $\ker\varphi=\{a\in G:\varphi(a)=e'\}<G$，旁写同态对逆元的性质。用右乘 $r_g$，则 $\varphi:G\to S_G,\ g\mapsto r_{g^{-1}}$；圈标「证明 $\varphi$ 是单同态」。

**AA-P005-U005｜§2 轨道、轮换、交错群。** 对 $\sigma\in S_n$ 和 $X=\{1,\ldots,n\}$，当存在 $m\in\mathbb Z$ 使 $j=\sigma^m(i)$ 时记 $i\sim j$。原稿写 $\sigma^0(i)=i$，$j=\sigma^m(i)$ 则 $\sigma^{-m}(j)=i$；因有 $N$ 使 $\sigma^N=e$，可取非负指数，最后列「传递」。$i$ 的轨道为 $\{\sigma^m(i):m\in\mathbb N\}$，其大小为轨道长度。轮换仅有一条长度大于 1 的轨道，长度 $k$ 叫 $k$ 轮换，2 轮换为对换。简记 $(i,\sigma(i),\sigma^2(i),\ldots,\sigma^{k-1}(i))$。Thm 2，$\sigma\ne e$ 可写成互不相交轮换之积（蓝注列轨道、每个非平凡轨道给出一个轮换）；Rem，不相交轮换可换。

> [!info] 补证 · AA-P005-U003–U005
> Cayley 的像是 $S_G$ 的子群，原稿的左正则嵌入当然也能用于无限群。对 $r_g(x)=xg$，有 $r_{g^{-1}}\circ r_{h^{-1}}(x)=xh^{-1}g^{-1}=r_{(gh)^{-1}}(x)$，在 $e$ 处取值可见单射。核非空，若 $a,b$ 的像均为 $e'$，则 $\varphi(ab^{-1})=e'$。轨道关系的传递性来自 $\sigma^k(\sigma^m(i))=\sigma^{k+m}(i)$。不同轨道不交，故对应轮换在对方支集上恒等并可交换。
