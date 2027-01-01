## 物理第 38 页

<!-- AA-P038-U001 -->
### §4 整环的分式域

<!-- AA-P038-U002 -->
$\mathbb Z\to\mathbb Q$，嵌入。

<!-- AA-P038-U003 -->
$D$ 是整环。

<!-- AA-P038-U004 -->
Step 1　$D\hookrightarrow F=\{\tfrac ab\mid a,b\in D,\ b\ne0\}$。

<!-- AA-P038-U005 -->
Step 2　$\dfrac ab+\dfrac dc=\dfrac{ac+bd}{bc}$，$\dfrac ab\ast\dfrac dc=\dfrac{ad}{bc}$。

<!-- AA-P038-U006 -->
Step 3　$(F,+,\ast)$ 满足域公理。

<!-- AA-P038-U007 -->
Step 4　$D$ 到 $F$ 有个单同态。

<!-- AA-P038-U008 -->
Step 1　$D^*=D\setminus\{0\}$，$D\times D^*=\{(a,b)\mid a\in D,\ b\in D^*\}$。

<!-- AA-P038-U009 -->
定义 $\sim$，$(a,b)\sim(c,d)$，$ad=bc$。

<!-- AA-P038-U010 -->
$F:=(D\times D^*)/{\sim}$。

> [!info] 补证
> 自反、对称来自乘法交换性和等式对称性。若 $ad=bc,\ cf=de$，则 $adf=bcf=bde$，因 $d\ne0$ 可消去得到 $af=be$，故关系传递。以下 $\tfrac ab$ 表示这个等价类。这里 $D^*$ 指非零元集合。

<!-- AA-P038-U011 -->
Step 2　well defined。

> [!info] 补证
> 设 $ab'=a'b$，$dc'=d'c$，且分母非零。整环中 $bc,b'c'$ 非零。展开并代换得 $(ac+bd)b'c'=(a'c'+b'd')bc$，$ad\,b'c'=a'd'bc$，所以两种运算都与代表元无关。

<!-- AA-P038-U012 -->
Step 3

<!-- AA-P038-U013 -->
i）$(F,+)$ 满足结合律、交换律。

<!-- AA-P038-U014 -->
ii）$\dfrac01+\dfrac ab=\dfrac ab$。

<!-- AA-P038-U015 -->
iv）$\dfrac ab+\dfrac{-a}b=0$。

<!-- AA-P038-U016 -->
v）乘法，结合律。

<!-- AA-P038-U017 -->
vii）$\dfrac11$ 幺元。

<!-- AA-P038-U018 -->
viii）分配律。

<!-- AA-P038-U019 -->
ix）若 $a\ne0,\ b\in D^*$，则 $\frac ab$ 在 $F$ 中可逆。

> [!info] 补证
> 对 $a/b,c/d,e/f$，加法两种括号都给 $(adf+bcf+bde)/(bdf)$，乘法两种括号都给 $ace/(bdf)$，交换律由 $D$ 中的交换律给出。$a/b$ 乘后两项之和及先乘后加通分后同为 $a(cf+de)/(bdf)$。$\frac01\ne\frac11$ 由 $0\ne1$；若 $a\ne0$，则 $\frac ba$ 有定义，乘积为 $\frac{ab}{ba}=\frac11$。

<!-- AA-P038-U020 -->
Step 4　$\iota:D\to F$，则 $\iota$ 是一个环单同态，

<!-- AA-P038-U021 -->
$a\longmapsto\dfrac a1$。

<!-- AA-P038-U022 -->
**Thm 1**　整环 $D$ 均可嵌入到域 $F$ 中。

> [!info] 补证
> $\iota(a)+\iota(b)=\iota(a+b)$，$\iota(a)\iota(b)=\iota(ab)$，且 $\iota(a)=\iota(b)$ 等价于 $a\cdot1=b\cdot1$。据此把 $D$ 与其像认同。

<!-- AA-P038-U023 -->
**Thm 2**　$D$ 是一个整环，$F$ 是 $D$ 分式域，$L$ 是含 $D$ 的一个域，$\exists F\to L$，$\psi:F\to L$ 使 $\psi|_D=\mathrm{id}_D$。

<!-- AA-P038-U024 -->
即 $\psi(a)=a$，$\forall a\in D$。

<!-- AA-P038-U025 -->
证明　$\psi:F\to L$，$a,b\in D$，

<!-- AA-P038-U026 -->
$a/_{F}b\longmapsto a/_{L}b$。

<!-- AA-P038-U027 -->
$\psi$ 是 well defined 且 $\psi$ 是同态。

<!-- AA-P038-U028 -->
$\psi(a/_{F}1)=a/_{L}1=a$。

> [!info] 补证
> $b\ne0$ 时在 $L$ 中可取 $b^{-1}$，且 $ad=bc$ 等价于 $ab^{-1}=cd^{-1}$，故定义良好且单射。两种运算同用上面的通分、相乘公式，故保运算。任何固定 $D$ 的同态都须将 $b^{-1}$ 送到 $b$ 的逆，因而延拓唯一。

<!-- AA-P038-U029 -->
**Cor**　每一个含 $D$ 的域都含与 $F$（分式域）同构的子域。

<!-- AA-P038-U030 -->
**Cor 9**　分式域都同构。

<!-- AA-P038-U031 -->
证明　由 $F\to F'$，$\psi|_D=\mathrm{id}_D$。

<!-- AA-P038-U032 -->
$\forall a/_{F'}b$ 有 $\varphi(a/_{F}b)$。

> [!info] 补证
> 对同一整环 $D$ 的两个分式域，上一行的 $\varphi$ 取为固定 $D$ 的映射 $\psi$。任意 $a/_{F'}b$ 都是 $a/_{F}b$ 的像，故单射也是满射。

<!-- AA-P038-U033 -->
### §6 多项式环

<!-- AA-P038-U034 -->
**Def**　$R$，$x$（未定元）。

<!-- AA-P038-U035 -->
$f(x)=\displaystyle\sum_{k=0}^n a_0x^k$，环 $R$ 上多项式。

> [!info] 订正
> 一般系数应随 $k$ 变，即 $f(x)=\sum_{k=0}^n a_kx^k$，$a_k\in R$。乘积的 $x^k$ 系数为 $\sum_{i+j=k}a_i b_j$。

<!-- AA-P038-U036 -->
与 $F$ 上的 $F[x]$ 区别。

<!-- AA-P038-U037 -->
**Rem 1**　$f(x)g(x)\ne g(x)f(x)$，$R$ 不是交换，很可能。

<!-- AA-P038-U038 -->
为 $R$ 上的一元多项式环。

<!-- AA-P038-U039 -->
2）不一定有单位元。

<!-- AA-P038-U040 -->
$\deg$ 的 $(+,\times)$ 沿用以前的习惯。

> [!info] 补充条件
> 约定 $x$ 与系数交换。常数多项式就能体现系数环的非交换性。对和有 $\deg(f+g)\le\max(\deg f,\deg g)$，对积一般只有 $\deg(fg)\le\deg f+\deg g$，约定 $\deg0=-\infty$。首项系数乘积非零时积的次数才相加。

<!-- AA-P038-U041 -->
$D[x]$（下划线），$\mathbb Z[x]\longrightarrow\mathbb Q[x]$。

<!-- AA-P038-U042 -->
也有 Eisenstein 判别。

<!-- AA-P038-U043 -->
不可约　i）素数　ii）整系数本原不可约多项式。

> [!info] 补充说明
> 在 $\mathbb Z[x]$ 中按相差单位 $\pm1$ 归类。正次数不可约元必须本原，否则其内容给出非平凡因子。本原多项式的积仍本原，因为若某素数整除全部积系数，模该素数后两个非零多项式相乘为零，矛盾。由此，若本原多项式在 $\mathbb Q[x]$ 有正次数分解，清分母并提取内容便得它是两个本原整系数多项式之积的有理倍，比较内容可知该倍数为 $\pm1$。所以只需在 $\mathbb Q[x]$ 判定其不可约性。
> Eisenstein 判别指存在素数 $p$ 整除所有非首项系数，$p$ 不整除首项系数且 $p^2$ 不整除常数项。若能分解成两正次数整系数因子，模 $p$ 后两因子都保持次数，乘积为单项式，故各自都是正次数单项式，常数项均被 $p$ 整除，矛盾。

<!-- AA-P038-U044 -->
$\mathbb Z_2$ 上 $x^2+x+\bar1$，$x^5+x+\bar1$。

<!-- AA-P038-U045 -->
多项式上不一样，函数一样。

> [!info] 补证
> $\bar0$ 与 $\bar1$ 的任意正次幂都等于自身，故代入后两个函数恒为 $\bar1$，但两个形式多项式次数不同。

<!-- AA-P038-U046 -->
$F$ 域，$F\subset E$，$E$ 域，固定 $a\in E$。

<!-- AA-P038-U047 -->
$\phi_a:F[x]\longrightarrow E$，赋值同态。

<!-- AA-P038-U048 -->
$\displaystyle\sum a_ix^i\longmapsto f(a)$。

<!-- AA-P038-U049 -->
若 $f(a)=0$，称 $a$ 在 $E$ 中为根。

> [!info] 补证
> 按项代入保加法，又有 $\sum_k(\sum_{i+j=k}a_i b_j)a^k=(\sum_i a_i a^i)(\sum_j b_j a^j)$，故保乘法。

<!-- AA-P038-U050 -->
### Chapter 5　理想与商环

<!-- AA-P038-U051 -->
#### §1 同态与商环

<!-- AA-P038-U052 -->
**Def 1**　$R,R'$ 环，环同态，没硬将 $1$ 送到 $1'$。

<!-- AA-P038-U053 -->
**Thm 2**（红圈）　$\varphi:R\to R'$ 环同态，$\varphi(0)$ 是 $R'$ 的零元。

<!-- AA-P038-U054 -->
$\varphi(-a)=-\varphi(a)$，$\forall a\in R$。

<!-- AA-P038-U055 -->
$S<R$（红下划线），则

<!-- AA-P038-U056 -->
$\varphi(S):\{\varphi(s)\mid s\in R\}<R'$。

<!-- AA-P038-U057 -->
$S'<R'$ 则 $\varphi^{-1}(S')<R$。

<!-- AA-P038-U058 -->
若 $1$ 是 $R$ 的幺元，则 $\varphi(1)$ 是 $\operatorname{Im}\varphi$ 的幺元。

<!-- AA-P038-U059 -->
<span style="color:red">proof（原稿待填）</span>

> [!info] 订正与补证
> $<$ 表子环。像的集合限定应为 $s\in S$。由 $\varphi(0)=\varphi(0)+\varphi(0)$ 消去得 $\varphi(0)=0'$。$\varphi(a)+\varphi(-a)=\varphi(0)$ 给出负元公式。对于 $s,t\in S$，$\varphi(s)-\varphi(t)=\varphi(s-t)$ 和 $\varphi(s)\varphi(t)=\varphi(st)$ 均在像内；若 $\varphi(s),\varphi(t)\in S'$，等式又说明 $s-t,st\in\varphi^{-1}(S')$。像和原像都含零，故均为子环。最后 $\varphi(1)\varphi(a)=\varphi(a)=\varphi(a)\varphi(1)$ 对所有 $a$ 成立。

<!-- AA-P038-U060 -->
**例**　$\mathbb Z_2\longrightarrow\mathbb Z_6$。

<!-- AA-P038-U061 -->
$\bar0\longmapsto\bar0$。

<!-- AA-P038-U062 -->
$\bar1\longmapsto\bar3$。

> [!info] 补证
> $3+3\equiv0$、$3^2\equiv3\pmod6$，涉及零的加、乘也都保持。$\bar3$ 是像 $\{\bar0,\bar3\}$ 的幺元，整个 $\mathbb Z_6$ 的幺元是 $\bar1$。
