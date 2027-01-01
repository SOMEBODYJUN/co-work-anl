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

<!-- AA-P038-U011 -->
Step 2　well defined。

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

<!-- AA-P038-U020 -->
Step 4　$\iota:D\to F$，则 $\iota$ 是一个环单同态，

<!-- AA-P038-U021 -->
$a\longmapsto\dfrac a1$。

<!-- AA-P038-U022 -->
**Thm 1**　整环 $D$ 均可嵌入到域 $F$ 中。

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

<!-- AA-P038-U029 -->
**Cor**　每一个含 $D$ 的域都含与 $F$（分式域）同构的子域。

<!-- AA-P038-U030 -->
**Cor 9**　分式域都同构。

<!-- AA-P038-U031 -->
证明　由 $F\to F'$，$\psi|_D=\mathrm{id}_D$。

<!-- AA-P038-U032 -->
$\forall a/_{F'}b$ 有 $\varphi(a/_{F}b)$。

<!-- AA-P038-U033 -->
### §6 多项式环

<!-- AA-P038-U034 -->
**Def**　$R$，$x$（未定元）。

<!-- AA-P038-U035 -->
$f(x)=\displaystyle\sum_{k=0}^n a_0x^k$，环 $R$ 上多项式。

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

<!-- AA-P038-U041 -->
$D[x]$（下划线），$\mathbb Z[x]\longrightarrow\mathbb Q[x]$。

<!-- AA-P038-U042 -->
也有 Eisenstein 判别。

<!-- AA-P038-U043 -->
不可约　i）素数　ii）整系数本原不可约多项式。

<!-- AA-P038-U044 -->
$\mathbb Z_2$ 上 $x^2+x+\bar1$，$x^5+x+\bar1$。

<!-- AA-P038-U045 -->
多项式上不一样，函数一样。

<!-- AA-P038-U046 -->
$F$ 域，$F\subset E$，$E$ 域，固定 $a\in E$。

<!-- AA-P038-U047 -->
$\phi_a:F[x]\longrightarrow E$，赋值同态。

<!-- AA-P038-U048 -->
$\displaystyle\sum a_ix^i\longmapsto f(a)$。

<!-- AA-P038-U049 -->
若 $f(a)=0$，称 $a$ 在 $E$ 中为根。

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

<!-- AA-P038-U060 -->
**例**　$\mathbb Z_2\longrightarrow\mathbb Z_6$。

<!-- AA-P038-U061 -->
$\bar0\longmapsto\bar0$。

<!-- AA-P038-U062 -->
$\bar1\longmapsto\bar3$。
