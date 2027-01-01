# 微分几何复习 · 物理页 15–22

[[#19A 曲线的两种微分]] · [[#19B 4.1 法曲率、法截线与夹角]] · [[#19C 4.3 高斯映射与圆柱例]] · [[#19D Frenet 公式与曲线曲率]] · [[#19E 曲面法向的变化]] · [[#19F 一般参数与两种投影]] · [[#20A 对高斯映射求导]] · [[#20B Weingarten 映射与自伴性]] · [[#20C 法曲率的投影与方向]] · [[#20D 法截面和法截线]] · [[#20E 曲率向量分解与大小圆]]

### 19A 曲线的两种微分

求微分 $ds$ 与 $dn$。
$$
dr\cdot dr=(ds)^2,\qquad -dr\,d\vec n=
$$
<span style="color:red">〔等号后未填〕</span>

$dn=d\beta=\beta' ds=-k\alpha ds$，曲率 $k$ 是外在弯曲。曲线内蕴几何是直线。

> [!info] 补算与适用范围
> 取 $s$ 为弧长，$dr=\alpha ds$。此处用主法向 $\beta$ 作 $n$。在平面曲线的 Frenet 标架中 $d\beta=-k\alpha ds$，所以 $-dr\cdot d\beta=k(ds)^2$。空间曲线还要在 $d\beta$ 中加上 $\tau\gamma ds$，因 $\alpha\cdot\gamma=0$，内积结果不变。内蕴度量局部等同于区间上的 $ds^2$，闭曲线未必全局等同于直线。

### 19B 4.1 法曲率、法截线与夹角

① $k_n=\dfrac{\mathrm{II}}{\mathrm I}$ 是 $\left(\dfrac{du}{dv}\right)^2$，一个切方向的函数。需点 $(x,\vec v)$。

② 这个是法截线的曲率。

〔图〕两条向上凹的黑弧首尾相交。在下弧右部，红斜线交叉，红弧下凹，向上有窄三角形，红箭头由交点向右标“法曲线”。

③ 〔图〕大弧下的小弧过 $P$，切方向箭头朝右上，曲线法向左上，曲面法向近竖直向上，两法线夹角 $\theta$。$k$ 为曲率，$k_n=\cos\theta\,k$。

> [!info] 订正与几何意义
> 固定点与单位法向，给定非零切向量 $V=r_u\,du+r_v\,dv$。由 $-dr\cdot dn$ 和 $ds^2$ 的比值得
> $$
> k_n(V)=\frac{L\,du^2+2M\,du\,dv+N\,dv^2}{E\,du^2+2F\,du\,dv+G\,dv^2}.
> $$
> 分子分母同为二次齐次式，故伸缩 $V$ 不影响比值。若 $dv\ne0$，设 $q=du/dv$，即 $(Lq^2+2Mq+N)/(Eq^2+2Fq+G)$，通常不能只看 $q^2$。当 $dv=0$ 时为 $L/E$。
> 过该点、由 $V$ 和 $n$ 张成的平面截曲面得法截线，其弧长加速度在截平面内，又垂直于 $V$，故沿 $n$，有向系数即 $k_n$，通常的无符号曲率是 $|k_n|$。一般截线则取曲率向量在 $n$ 上的有向投影。

### 19C 4.3 高斯映射与圆柱例

$n(u,v)$ 是单位法向量。$r\to S^2$，将点 $\to$ 球面点的映射。

eg 〔图〕圆柱上下画椭圆，中部另画弧，右边在两个高度向右引箭头。右侧圆形画成椭圆，由中心向外有六支箭头。

> [!info] 读图
> 半径 $R$ 的直圆柱取外法向，$r(\theta,z)=(R\cos\theta,R\sin\theta,z)$ 对应 $n=(\cos\theta,\sin\theta,0)$。每条竖母线上的点送到同一点，整个像是单位球赤道。

### 19D Frenet 公式与曲线曲率

从曲线的法向量开始，$\forall r(s)$，由 Frenet，
$$
\frac{d\alpha}{ds}=k\beta,\qquad
\frac{d\beta}{ds}=-k\alpha+\tau\gamma,\qquad
\frac{d\gamma}{ds}=-\tau\beta.
$$
$$
-\frac{d\beta}{ds}\alpha=k\alpha^2-\tau\gamma\cdot\alpha,\qquad
-\frac{d\beta}{ds}\alpha=k,\qquad
k(s)=-\vec\alpha\frac{d\beta}{ds}.
$$

> [!info] 记号
> 在 $k>0$ 处，$\alpha,\beta,\gamma$ 依次为单位切向、主法向、副法向。并列向量在这里表示内积，$\alpha^2=1$。

### 19E 曲面法向的变化

曲面的法曲率（曲线），$r(s)$ 在曲面上，
$$
k_n=\frac{d\vec\alpha}{ds}\vec n=-\vec\alpha\frac{dn}{ds}
$$
为曲线法曲率。

> [!info] 证明
> 此处 $n$ 换为曲面的单位法向。微分 $\alpha\cdot n=0$，得到两个等号间的关系。又 $\alpha=dr/ds$，故 $k_n=-dr\cdot dn/ds^2=\mathrm{II}/\mathrm I$。

### 19F 一般参数与两种投影

对于一般参数 $t$，
$$
ds=|r'(t)|dt,\qquad T=\frac{dr}{ds}=\frac{r'(t)}{|r'(t)|}.
$$
$k_n=\dfrac{dT}{ds}\cdot n=\dfrac d{ds}$ 〔止此，下行重写〕
$$
k_n=\frac{d}{ds}\frac{r'(t(s))}{|r'(t(s))|}\cdot\vec n(s).
$$
结合链式可得〔红圈〕
$$
k_n(s)=\frac{r''(t(s))\cdot\vec n}{|r'(t)|^2}.
$$
〔红弧从 $ds$ 换参式引下〕$(r''(s),\vec n)$，对任 $t$〔中间字读法存疑〕。

而对一般曲线 $k=\dfrac{r''(t)\cdot\vec\beta}{|r'(t)|^2}$。对比，$k_n=\cos\theta\,k$，$\cos\theta=\vec\beta\cdot\vec n$，即对同一个 $\dfrac{d\alpha}{ds}$，投影到 $\beta$ 上为 $k$，投影到 $\vec n$ 为 $k_n$。

> [!info] 链式法则中的消项
> 记 $v(t)=|r'(t)|>0$，取 $ds/dt=v$。则
> $$
> \frac{dT}{ds}=\frac1v\frac{d}{dt}\frac{r'}v=\frac{r''}{v^2}-\frac{v'}{v^3}r'.
> $$
> $r'$ 同时垂直于 $n$ 和 $\beta$，第二项投影后皆为零。红字的 $r''(s)$ 是对弧长的二阶导数，一般 $t$ 下要用红圈中的分母。若 $k=0$，$k_n=0$ 可直接由 $dT/ds=0$ 得出，毋须定义 $\theta$。

### 20A 对高斯映射求导

对高斯映射求导。$T_xS\to T_{f(p)}\Sigma$。

〔图〕曲面小片上的 $p$ 引出右上短箭头和向右长箭头，标 $dr/dt$。右图球心处有点，向上斜出穿过球面和小四边形切平面的箭头，旁标 $\vec n$。

$T_pS$ 中选基 $r_u,r_v$；$T_{f(p)}S$〔原下标简写〕中选基 $n_u,n_v$。〔蓝笔〕$t\xrightarrow{\phi}(u,v)$。
$$
g(r(u(t),v(t)))=n(u(t),v(t)).
$$
$$
\frac{dn}{dt}=n_u\frac{du}{dt}+n_v\frac{dv}{dt},
\qquad
\frac{dr}{dt}=r_u\frac{du}{dt}+r_v\frac{dv}{dt}.
$$
〔$Dg$ 双线箭头由下式指向上式。蓝笔〕$Dg\,Dr\circ D\phi=Dn\cdot D\phi$。
$$
Dg(r_u)=n_u,\qquad Dg(r_v)=n_v.
$$
$T_p(S)$ 与 $T_{g(p)}\Sigma$ 可以等同，$Dg$ 是 $T_p(S)$ 的线性变换。

> [!info] 订正与检验
> 将记号统一为 $g:S\to\Sigma=S^2$，$g(p)=n(p)$。两切空间平移到原点都是 $n(p)^\perp$。由 $g\circ r=n$ 的链式法则得 $Dg_p\circ Dr=Dn$，分别作用于 $(1,0),(0,1)$ 即得两个像。$n_u,n_v$ 仅在 $Dg_p$ 满秩时才是基。反例是平面法向为常量，两像都为零。上页圆柱也有一个像为零。

### 20B Weingarten 映射与自伴性

定义 $W=-Dg:T_pS\to T_pS$ 为 Weingarten 映射。

$\mathrm{II}=W(dr)dr$，线性变换。

$W$ 是双线性型映射。
$$
W(dr)(\delta r)=dr\,W(\delta r).
$$

$V$，内积，自伴算子。
$$
(\alpha,W(\beta))=(W(\alpha),\beta).
$$
写作〔中间短字潦草〕有 $(T(\alpha),\beta)=(\alpha,T^*(\beta))$。

则 $W$ 是 $T=T^*$，称为自伴。矩阵表示下，变成是对称矩阵。实对称矩阵本质是标准正交基下的自伴算子。

> [!info] 区分映射和形式
> $W$ 是线性算子，双线性型为 $\mathrm{II}(X,Y)=\langle WX,Y\rangle$。令 $r_1=r_u,r_2=r_v$，由 $\langle n,r_j\rangle=0$ 得
> $$
> \langle Wr_i,r_j\rangle=-\langle n_i,r_j\rangle=\langle n,r_{ij}\rangle=\langle n,r_{ji}\rangle=\langle r_i,Wr_j\rangle.
> $$
> 线性延拓到一切切向量得 $W^*=W$。若基的 Gram 矩阵为 $G_1$，$W$ 在该基下的矩阵为 $A$，第二型矩阵为 $B$，则 $A^TG_1=G_1A=B$。取标准正交基时 $G_1=I_2$，才可直接由此推出 $A^T=A$。

### 20C 法曲率的投影与方向

〔图〕黑色曲线向右上弯，上方另记 $\beta$ 形字。切向 $\alpha$ 斜向右上，$\beta$ 斜向右下，$n$ 朝下。红垂线与横底线成直角，斜边旁注 $k,\ d\alpha/ds$，红括弧标 $k_n$，与竖直线夹角 $\theta$。〔右红笔〕
$$
\frac{k_n}k=\cos\theta,\qquad \theta=\angle(\beta,\vec n).
$$

对法曲率，和方向选择 $+$ 曲面本身有关。直接算，$r(u(t),v(t))$，以 $s$ 为参数时，
$$
k_n=L\left(\frac{du}{ds}\right)^2+2M\frac{du}{ds}\frac{dv}{ds}+N\left(\frac{dv}{ds}\right)^2.
$$
可见与 $u(t),v(t)$ 无关，只与 $\left(\dfrac{du}{dt},\dfrac{dv}{dt}\right)$ 有关。

> [!info] 补足条件
> 这里固定点和法向，$L,M,N$ 在该点取值。求 $r_{ss}$ 时，二阶参数导数项 $r_u u_{ss}+r_v v_{ss}$ 垂直于 $n$，取内积后只剩图中三项。说“无关”是指不依赖所选曲线的其他信息。一般参数下须将对应的 $t$ 导数二次型除以速度平方。比值 $k_n/k$ 要求 $k>0$。

### 20D 法截面和法截线

例，选 $(du,dv)$ 切方向 $\Rightarrow r_u\,du+r_v\,dv$，其中 $du,dv$ 是定量。

〔图〕弯曲面片处一竖向上标 $\vec n(u,v)$，水平向右画 $Dr(\vec v)$，下方参数向量向右标 $\vec v(a,b)$。$\Rightarrow$ 决定了法截面。

法截线的 $\beta=\pm n$，$|k_n|=k$。〔蓝笔〕因为法截线是平面曲线。

〔蓝图〕波状曲线切向朝右上，过切点一直线的两端箭头一向左上标 $\pm\vec\beta$，一向右下标 $\vec n$。

〔红笔 Rem〕由于 $\vec n$ 与 $\vec v(du,dv)$ 决定法截面，上述结论对一个点有效。

> [!info] 逐点理解
> 这里用的是 $p+\operatorname{span}\{n(p),Dr_p(\vec v)\}$ 与曲面的交线。在 $p$ 处主法向在此平面内且垂直于切向，所以在 $k>0$ 时 $\beta=\pm n$。沿交线走到别处，新的曲面法向未必仍在原截平面内。

### 20E 曲率向量分解与大小圆

由 $\vec n$，$\mathbb R^3=T_pS\oplus\operatorname{span}(\vec n)$。

$\forall v$，对
$$
\begin{aligned}
\frac{d\alpha}{ds}
&=\left(\frac{d\alpha}{ds}\cdot\vec n\right)\vec n+
\left(\frac{d\alpha}{ds}-\left(\frac{dn}{ds}\cdot n\right)n\right)\\
&=k_n\vec n+k_g e.
\end{aligned}
$$
〔减项内导数分子末字形近 $n$。〕

法截线，$k_g=0$。

大圆小圆的法曲率一样，但 Frenet 标架中的 $w$ 一样。

> [!info] 订正与检验
> 令 $A=d\alpha/ds$，$e=n\times\alpha$。因 $A\perp\alpha$，有
> $$
> A=(A\cdot n)n+\bigl(A-(A\cdot n)n\bigr)=k_n n+(A\cdot e)e,
> \qquad k_g=A\cdot e.
> $$
> 减项必须与先取的法分量相同。若改用 $n'\cdot n$ 则恒为零，无法减掉法分量。法截线在取截面处 $k_g=0$。
> 半径 $R$ 的球面取外法向，任一单位速曲线有 $n'=\alpha/R$，故 $k_n=-1/R$。大圆与半径 $\rho<R$ 的小圆的 Frenet 曲率分别为 $1/R,1/\rho$，挠率皆为零，$|k_g|$ 分别是 $0,\sqrt{1/\rho^2-1/R^2}$。原字 $w$ 未在此定义。若表示 Frenet 标架对弧长的转动向量 $\tau\alpha+k\gamma$，模长随半径而变，“一样”不成立。
