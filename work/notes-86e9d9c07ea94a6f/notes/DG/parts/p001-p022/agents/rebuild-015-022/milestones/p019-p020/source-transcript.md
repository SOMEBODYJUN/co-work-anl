# 微分几何原序转写 · 物理页 15–22

## 第 19 页

### 19A 曲线的两种微分

求微分 $ds$ 与 $dn$。
$$
dr\cdot dr=(ds)^2,\qquad -dr\,d\vec n=
$$
<span style="color:red">〔等号后未填〕</span>

$dn=d\beta=\beta' ds=-k\alpha ds$，曲率 $k$ 是外在弯曲。曲线内蕴几何是直线。

### 19B 4.1 法曲率、法截线与夹角

① $k_n=\dfrac{\mathrm{II}}{\mathrm I}$ 是 $\left(\dfrac{du}{dv}\right)^2$，一个切方向的函数。需点 $(x,\vec v)$。

② 这个是法截线的曲率。

〔图〕两条向上凹的黑弧首尾相交。在下弧右部，红斜线交叉，红弧下凹，向上有窄三角形，红箭头由交点向右标“法曲线”。

③ 〔图〕大弧下的小弧过 $P$，切方向箭头朝右上，曲线法向左上，曲面法向近竖直向上，两法线夹角 $\theta$。$k$ 为曲率，$k_n=\cos\theta\,k$。

### 19C 4.3 高斯映射与圆柱例

$n(u,v)$ 是单位法向量。$r\to S^2$，将点 $\to$ 球面点的映射。

eg 〔图〕圆柱上下画椭圆，中部另画弧，右边在两个高度向右引箭头。右侧圆形画成椭圆，由中心向外有六支箭头。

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

### 19E 曲面法向的变化

曲面的法曲率（曲线），$r(s)$ 在曲面上，
$$
k_n=\frac{d\vec\alpha}{ds}\vec n=-\vec\alpha\frac{dn}{ds}
$$
为曲线法曲率。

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

## 第 20 页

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

### 20D 法截面和法截线

例，选 $(du,dv)$ 切方向 $\Rightarrow r_u\,du+r_v\,dv$，其中 $du,dv$ 是定量。

〔图〕弯曲面片处一竖向上标 $\vec n(u,v)$，水平向右画 $Dr(\vec v)$，下方参数向量向右标 $\vec v(a,b)$。$\Rightarrow$ 决定了法截面。

法截线的 $\beta=\pm n$，$|k_n|=k$。〔蓝笔〕因为法截线是平面曲线。

〔蓝图〕波状曲线切向朝右上，过切点一直线的两端箭头一向左上标 $\pm\vec\beta$，一向右下标 $\vec n$。

〔红笔 Rem〕由于 $\vec n$ 与 $\vec v(du,dv)$ 决定法截面，上述结论对一个点有效。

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
