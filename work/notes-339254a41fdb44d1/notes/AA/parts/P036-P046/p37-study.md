## 物理第 37 页

<!-- AA-P037-U001 -->
**Def**　将 $R$ 中的 unit 拉过来，构成一个，乘群 $G_n$。

<!-- AA-P037-U002 -->
**Thm 2　Euler 定理**　$(a,n)=1$，$a^{\phi(n)}\equiv1\pmod n$。

<!-- AA-P037-U003 -->
$a\in G_n$，则 $|G_n|=\phi(n)$，$(\bar a)^{\phi(n)}\equiv1\pmod n$。

> [!info] 补充说明
> 含幺环的可逆元对乘法构成群，因为 $1$ 可逆，$(uv)^{-1}=v^{-1}u^{-1}$ 且逆元仍可逆。这里取 $R=\mathbb Z_n$，$G_n=\mathbb Z_n^\times$，$\phi(n)$ 数模 $n$ 的互素剩余类。$\bar a$ 的阶整除群阶，故上式成立。以下均取正模数。

### 线性同余方程

<!-- AA-P037-U004 -->
**Thm 5**　$m\in\mathbb Z$，$\bar a\in\mathbb Z_m$，$(a,m)=1$，则 $\bar ax=\bar b$

<!-- AA-P037-U005 -->
红笔　$a\in G_m$。

<!-- AA-P037-U006 -->
在 $\mathbb Z_m$ 有唯一解 $x=\bar a^{-1}\bar b$。

<!-- AA-P037-U007 -->
**Cor 6**　$m\in\mathbb Z$，$(a,m)=1$，$\forall b\in\mathbb Z$，$ax\equiv b\pmod m$。

<!-- AA-P037-U008 -->
线性同余方程，所有解同一个模 $m$ 的剩余类。

<!-- AA-P037-U009 -->
有 $\bar a\cdot\bar a^{\phi(m)-1}=\bar1$，可以找出 $\bar a$ 的逆。

<!-- AA-P037-U010 -->
故 $ax\equiv b\pmod m$ 解集为 $\overline{(a^{\phi(m)-1})b}$。

<!-- AA-P037-U011 -->
用 Bézout 等式时，也可以推出来。

> [!info] 补证
> 若 $ua+vm=1$，则 $\bar u\bar a=\bar1$，所以 $x\equiv ub\pmod m$。将两解相减、乘 $\bar u$ 得差为零，故唯一。

<!-- AA-P037-U012 -->
**Rem**　若 $(a,m)$ 不互素。

<!-- AA-P037-U013 -->
红笔　① 解的判定　② 解数量。

<!-- AA-P037-U014 -->
**Thm 7**　设 $m\in\mathbb Z$，$a,b\in\mathbb Z$，$d=(a,m)$，则 $\bar a\bar x\equiv b\pmod m$

<!-- AA-P037-U015 -->
在 $(\mathbb Z_m,\ast)$ 有解 iff $d\mid b$，则恰好有 $d$ 个解。

<!-- AA-P037-U016 -->
证明　$\Rightarrow$　$\bar ax=b$ 在 $\mathbb Z_m$ 有解 $\bar c$，则

<!-- AA-P037-U017 -->
$m\mid ac-b\iff\overline{ac-b}\equiv0\pmod m$。

<!-- AA-P037-U018 -->
$ac-b=mq$，$a=da_1,\ m=dm_1$。

<!-- AA-P037-U019 -->
$b=ac-mq=d(a_1c-m_1q)$。

<!-- AA-P037-U020 -->
$d\mid b$。

<!-- AA-P037-U021 -->
$\Leftarrow$　$a=da_1,\ m=dm_1$，则 $(a_1,m_1)=1$。

<!-- AA-P037-U022 -->
$b=db_1$，$\bar a\bar x=\bar b$ 有解，$\exists\tilde x\in\mathbb Z$ 使

<!-- AA-P037-U023 -->
$m\mid a\tilde x-b$，$dm_1\mid d(a_1\tilde x-b_1)\iff m_1\mid a_1\tilde x-b_1$。

<!-- AA-P037-U024 -->
$\iff\overline{a_1\tilde x}=\bar b_1\pmod{m_1}$，有唯一解。

<!-- AA-P037-U025 -->
红笔　已经落入 $\mathbb Z_{m_1}$ 中。

<!-- AA-P037-U026 -->
$\overline{\tilde x}=\bar a_1^{-1}\bar b_1\in\mathbb Z_{m_1}$。

<!-- AA-P037-U027 -->
满足 $m_1\mid a_1\tilde x-b_1$ 的 $\tilde x$ 落在 $\mathbb Z_{m_1}$ 中一个剩余类，

<!-- AA-P037-U028 -->
$c+m_1\mathbb Z$。

<!-- AA-P037-U029 -->
$c+m_1,\ldots,c+(d-1)m_1$ 在 $\mathbb Z/m$ 中落在不同剩余类。

<!-- AA-P037-U030 -->
一定是不同的，因为相减 $\nmid m$，$(km_1)\nmid m$。

<!-- AA-P037-U031 -->
由 $m_1\mid a_1(c+km_1)-b_1$，

<!-- AA-P037-U032 -->
故 $dm_1\mid d(a_1(c+km_1)-b_1)=a(c+km_1)-b$。（红笔 $m$）

<!-- AA-P037-U033 -->
则 $\bar a\,\overline{(c+km_1)}=\bar b$ 在 $\mathbb Z_m$ 中，$k=0,\ldots,d-1$。

<!-- AA-P037-U034 -->
$\bar c,\overline{c+m_1},\ldots,\overline{c+(d-1)m_1}$ 是所有互不相同的解，$\mathbb Z_m$ 中。

<!-- AA-P037-U035 -->
$\forall\bar a\bar y=\bar b\Rightarrow m_1\mid a_1y-b_1\Rightarrow\bar y$ 是 $\mathbb Z_{m_1}$ 中的解。

<!-- AA-P037-U036 -->
而 $\mathbb Z_{m_1}$ 中解唯一。

<!-- AA-P037-U037 -->
则 $\bar c+km_1=\bar y$。

<!-- AA-P037-U038 -->
$\bar y=\bar c+lm_1=c+(dq+r)m_1$。

<!-- AA-P037-U039 -->
$y=c+rm_1+qm$。

> [!info] 订正与补证
> 原稿相减处整除方向颠倒。若 $0\le i<j<d$，则 $0<(j-i)m_1<m$，所以 $m\nmid(j-i)m_1$。任意解可写 $y=c+lm_1$，将 $l$ 除以 $d$，余数 $0\le r<d$，上式就表明 $\bar y$ 位于所列第 $r+1$ 个类。若 $m_1=1$，降模后只有一个类，取 $c=0$，仍给出全部 $m=d$ 个类。

<!-- AA-P037-U040 -->
**Cor**　$m\in\mathbb Z^+$，$a,b\in\mathbb Z$，记 $d=(a,m)$。$ax\equiv b\pmod m$

<!-- AA-P037-U041 -->
有解 iff $d\mid b$，解构成 $\mathbb Z$ 模 $m$ 的 $d$ 个剩余类。

<!-- AA-P037-U042 -->
**例**　$15x\equiv27\pmod{18}$。

<!-- AA-P037-U043 -->
红笔　① $d=3$。

<!-- AA-P037-U044 -->
红笔　② $5x\equiv27\equiv3\pmod6$。

<!-- AA-P037-U045 -->
$5x\equiv3\pmod6$。

<!-- AA-P037-U046 -->
红笔　$x\equiv5^{\phi(6)}\times3\pmod6$。

<!-- AA-P037-U047 -->
$\bar c=3+6\mathbb Z$，故

<!-- AA-P037-U048 -->
红笔　$x\equiv1\times3\pmod6$。

<!-- AA-P037-U049 -->
$c=3,\ m_1=6,\ d=3$。

<!-- AA-P037-U050 -->
红笔　$\mathbb Z$ 中 $x\equiv3+6\mathbb Z$（下划线）。

<!-- AA-P037-U051 -->
$3+18\mathbb Z,\ 9+18\mathbb Z,\ 15+18\mathbb Z$。

<!-- AA-P037-U052 -->
红笔　$(3+6k)$，$k=1,2,\ldots,d-1$。

<!-- AA-P037-U053 -->
红笔　③ $3,9,15$，在 $\mathbb Z_{18}$ 中。

> [!info] 订正
> 约去 $3$ 后右端应为 $27/3=9$，它和 $27$ 恰好都余 $3$。求逆指数应为 $\phi(6)-1=1$，故 $x\equiv5\cdot3=15\equiv3\pmod6$。红笔转用 $1\cdot3$ 也得 $3$，但 $1$ 并非 $5$ 的逆元。连同起始解要取 $k=0,1,2$。

<!-- AA-P037-U054 -->
### Wilson 定理

<!-- AA-P037-U055 -->
$p\in\mathbb Z^+$，$p$ 是素数 iff $(p-1)!\equiv-1\pmod p$。

<!-- AA-P037-U056 -->
$\Rightarrow$　$x^2=1$，$x=\bar x$ 有两个，剩下的配对。

<!-- AA-P037-U057 -->
$\bar1,\ldots,\overline{p-1}$。

> [!info] 订正与补证
> 须设 $p>1$，否则 $p=1$ 时同余也成立。奇素数时由 $(x-1)(x+1)=0$ 得恰有 $\bar1,-\bar1$ 两个自逆元。其余元素与各自的逆元成对，乘积为 $1$，故总乘积是 $-1$。$p=2$ 只有一个自逆元，$1!=-1\bmod 2$ 按同余理解。

<!-- AA-P037-U058 -->
$\Leftarrow$　设 $(p-1)!\equiv-1\pmod p$。

<!-- AA-P037-U059 -->
$p\mid(p-1)!+1\Rightarrow(p-1)!+1=pk$。

<!-- AA-P037-U060 -->
$(-1)\cdot(p-1)!+(k)p=1$，Bézout 等式。

<!-- AA-P037-U061 -->
则 $((p-1)!,p)=1$。若 $p$ 不是素数，

<!-- AA-P037-U062 -->
$\exists\,1<a<p$ 使 $a\mid p$，

<!-- AA-P037-U063 -->
$a\mid(p-1)!$，矛盾。$\square$
