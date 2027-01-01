# 从参数曲面到曲面上的微分（物理页 8–14）

黑字保留手记，原彩笔另注。蓝框标明补充、辨析或订正，红字为原待填。

## 目录

1. [[#曲面论与曲纹坐标]]
2. [[#圆周的两张参数图]]
3. [[#微分怎样作用于向量]]
4. [[#从参数平面到切空间]]
5. [[#换参的雅可比矩阵]]
6. [[#换参时的切基和法向]]
7. [[#许可换参与定向]]
8. [[#整体参数化和曲面上的曲线]]
9. [[#坐标与对偶基]]
10. [[#曲面上实函数的微分]]
11. [[#抛物面上的最小值问题]]

## 曲面论与曲纹坐标

曲面论

1. 参数化 $r=(x(u,v),y(u,v),z(u,v))$。

2. 曲纹坐标。定 $(u_0,v_0)$。

[图] 左为三横七纵的直线网，右为两族相交的曲线网。

![曲纹网格](crops/p0008-68-740-1130-1140-300.png)

3. 正则条件。

[图] 曲面片上的两条坐标曲线交于一点，由交点向右上画 $r_u$，向上画 $r_v$。

![正则曲面片](crops/p0008-60-1255-855-1800-300.png)

$$
r_u\times r_v\ne0.
$$

> [!info] 补充·判别正则性
> 两个偏导是参数化的微分矩阵的两列。叉积非零等价于两列线性无关，也就是这个矩阵的秩为 $2$。

## 圆周的两张参数图

6. 在圆周参数化，流形。

[图] 单独一个圆，未标端点。

![圆周](crops/p0008-100-3048-355-3290-300.png)

以 $(0,2\pi)$ 为参数化，同时 $(-\pi,\pi)$。

> [!info] 补充·接缝
> 取 $r(t)=(\cos t,\sin t)$。前一张图漏掉 $(1,0)$，后一张漏掉 $(-1,0)$，两图合起来覆盖圆周。由前图换到后图，在 $(0,\pi)$ 上取 $t$，在 $(\pi,2\pi)$ 上取 $t-2\pi$，两支的导数都是 $1$。

## 微分怎样作用于向量

微分是向量 $\overset{J}{\Longrightarrow}$ 向量。

$F:M\to N$，$p\in M$，$v\in T_pM$。

即 $\gamma(t)$ 过 $p$、在 $M$ 上，$\gamma(0)=p$，$\gamma'(0)=v$。

$$
dF_p(v)=\left.\frac{d}{dt}\right|_{t=0}F(\gamma(t))=
$$

<span style="color:red">原待填 · 等号后停笔。</span>

> [!info] 补全·曲线速度
> $dF_p(v)=(F\circ\gamma)'(0)\in T_{F(p)}N$。在局部坐标中对复合曲线用链式法则，结果是坐标表示的雅可比矩阵作用于 $v$ 的坐标。因此不同曲线只要初点和初速度相同，所得向量就相同。

[图] 三根坐标轴。下方曲线上向右上方的箭头标 $v$，竖直的 $dF$ 箭头由下方的点指向上层曲面片，片上再向右上方画一支切向箭头，旁记 $r'_v$。

![微分箭头](crops/p0008-1320-700-1875-1120-300.png)

$F:\mathbb R^n\to\mathbb R^m$。

$$
dF_p(\vec h)=J_F(p).
$$

> [!info] 订正·矩阵与向量
> $J_F(p)$ 表示线性映射 $dF_p$ 的矩阵，代入向量时应写 $dF_p(\vec h)=J_F(p)\vec h$。将 $\gamma(t)=p+t\vec h$ 代入定义，逐分量求导即得。原式右边少乘 $\vec h$。

$m=1$ 时，$df_p(h)=\nabla f(p)\cdot h$。

## 从参数平面到切空间

$r:U\subset\mathbb R^2\to\mathbb R^3$，$r(u,v)$。

$q=(u,v)\in U$，$p=r(q)$。

$T_qU$ 中有 $\partial_u=(1,0)$，$\partial_v=(0,1)$。

$r_u=dr_q(\partial_u)$。

$r_v=dr_q(\partial_v)$。

$\forall X=a\partial_u+b\partial_v$，

$$
dr_q(X)=ar_u+br_v.
$$

同时，$T_pS=\operatorname{Im}(dr_q)=\operatorname{span}\{r_u,r_v\}$。

> [!info] 补证·两个包含
> 对任意 $X$，参数直线 $q+tX$ 的像曲线在 $p$ 的速度就是 $dr_q(X)$。反向，任一通过 $p$ 的曲面曲线在这张正则局部参数图中写成 $r(u(t),v(t))$，求导得到 $u'(0)r_u+v'(0)r_v$。若只给了浸入，这里固定包含 $q$ 的局部分支。

## 换参的雅可比矩阵

$\varphi:\bar U\to U$，$\varphi(\bar u,\bar v)=(u(\bar u,\bar v),v(\bar u,\bar v))$。

$d\varphi_q:T_q\bar U\to T_{\varphi(q)}U$。

$$
J\varphi_q=d\varphi|_q=\begin{pmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{pmatrix}.
$$

$\partial_{\bar u}=(1,0)$，$\partial_{\bar v}=(0,1)$。

$$
d\varphi_q\binom ab=(u_{\bar u}a+u_{\bar v}b,\ v_{\bar u}a+v_{\bar v}b).
$$

$$
d\varphi_q(\partial_{\bar u})=(u_{\bar u},v_{\bar u})=u_{\bar u}\partial_u+v_{\bar u}\partial_v.
$$

> [!info] 辨析·基向量
> 第一列左侧的手写符号近 $u_{\bar u}$，按紧前的标准基、取 $(a,b)=(1,0)$ 及下一页对应的第二列恢复为 $\partial_{\bar u}$。此处 $q$ 已指新参数域的点。

## 换参时的切基和法向

$$
d\varphi_q(\partial_{\bar v})=u_{\bar v}\partial_u+v_{\bar v}\partial_v.
$$

[原蓝、红笔图] 同一曲面片同一点向右上、右下画蓝箭头，另一对红箭头一支在两蓝箭头间，一支向下。标注为原基及带波浪号的新基，下方红下标有重笔。

![两组切基](crops/p0009-1975-265-2410-645-300.png)

$\bar r=r\circ\varphi$。

$$
d\bar r_q(\partial_{\bar u})=dr_{\varphi(q)}\,d\varphi_q(\partial_{\bar u})
$$

$$
=dr_{\varphi(q)}(u_{\bar u}\partial_u+v_{\bar u}\partial_v).
$$

$r_{\bar u}=u_{\bar u}r_u+v_{\bar u}r_v$，

$r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v$。

[原红笔并列式] $\begin{pmatrix}u_{\bar u}&v_{\bar u}\\u_{\bar v}&v_{\bar v}\end{pmatrix}\binom{r_u}{r_v}$。

> [!info] 订正·第二行首项
> $d\varphi_q(\partial_{\bar v})$ 的第一项是 $u_{\bar v}\partial_u$，再作用 $dr$ 得到 $u_{\bar v}r_u$。故 $r_{\bar v}=u_{\bar v}r_u+v_{\bar v}r_v$，与旁边红色矩阵相符。

$$
r_{\bar u}\times r_{\bar v}=\begin{vmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{vmatrix}r_u\times r_v.
$$

（涉及叉乘的双线性。）

> [!info] 补证·四个乘积
> 同向量的两项 $u_{\bar u}u_{\bar v}(r_u\times r_u)$、$v_{\bar u}v_{\bar v}(r_v\times r_v)$ 为零。另两项为 $u_{\bar u}v_{\bar v}(r_u\times r_v)$ 和 $v_{\bar u}u_{\bar v}(r_v\times r_u)$。交换后者的次序产生负号，系数之差就是上式行列式。

[原蓝笔] 从上得出的是，已知原参数 $u,v$ 的切向量下的坐标，得到 $\bar u,\bar v$ 下同一个、不同参数下的坐标。

> [!info] 辨析·基与分量
> 对应同一向量，设旧基分量为 $c$，新基分量为 $\bar c$，则 $[r_{\bar u}\ r_{\bar v}]=[r_u\ r_v]J\varphi_q$。把两种展开相等并用 $r_u,r_v$ 线性无关，得 $c=J\varphi_q\bar c$。由旧坐标求新坐标要取逆矩阵。

## 许可换参与定向

4. 允许参数变化，满足三次可微。

$$
F:\begin{cases}u=u(\tilde u,\tilde v),\\v=v(\tilde u,\tilde v).\end{cases}
$$

满足 $|dF|\ne0$。

$$
\Rightarrow r_{\tilde u}\times r_{\tilde v}\ne0.
$$

5. 定向。

每个参数化，$\mathbb R^2\times\{0\}$，均有 $r_u\times r_v$。

在相交处，满足所有相交的 $\dfrac{\partial(u_1,v_1)}{\partial(u_2,v_2)}>0$。

> [!info] 补充·方向的选择
> 这里的竖线表示行列式。每张图的有序切基确定一个局部法向。下文用叉积展开式证明，若重叠处行列式为正，单位法向一致，若为负则方向相反。定向要求能选取前一种图册。

## 整体参数化和曲面上的曲线

整体参数化。若干局部参数化，加局部重叠参数变换。

例，球极坐标，正螺旋面。

切平面与法线。

流形上曲线。

① $\begin{cases}u=u(t),\\v=v(t).\end{cases}$ 内蕴。

② $r=r(u(t),v(t))$，外在。

$$
\frac{dr}{dt}=\frac{du}{dt}r_u+\frac{dv}{dt}r_v.
$$

$$
dr=du\,r_u+dv\,r_v.
$$

简化，$du,dv$ 坐标。

$dr,\delta r$ 表示不同的切向量。

> [!info] 解释·两个方向
> 当 $dr,\delta r$ 指两个位移时，后一向量为 $\delta u\,r_u+\delta v\,r_v$。沿着曲线求速度，则取 $(du/dt,dv/dt)$ 作分量。作为线性映射的 $dr$ 作用于指定方向后，才得到那个方向上的切向量。

## 坐标与对偶基

7. $du$ 的含义。

① 在 $(r_u,r_v)$ 下的坐标（切向量）。

② $\{r_u,r_v\}$ 的对偶基。

对偶基，$V^*$。

取一组 $\{e_1,\dots,e_n\}$，

有 $\{e_1^*,\dots,e_n^*\}$，

$$
e_i^*(e_j)=\delta_{ij}.
$$

$V=T_pS$，$\{r_u,r_v\}$。

$V^*=T_pS^*$，$\{r_u^*,r_v^*\}$。

$du=r_u^*$，$dv=r_v^*$。

$u\in V$，$u=\sum u_i e_i$。

## 曲面上实函数的微分

$f:S\to\mathbb R$。

$df_p:T_pS\to\mathbb R$。

$$
df_p(X):=\left.\frac{d}{dt}\right|_0 f(\gamma(t)),\qquad\gamma'(t)=X.
$$

> [!info] 订正·初速度
> 在 $\gamma(0)=p$ 处要求 $\gamma'(0)=X$ 即可。若把 $\gamma'(t)=X$ 理解为在整个区间速度不变，会把曲面上的一般曲线误限为直线。

$p=r(u,v)$。

$\tilde f(u,v)=f\circ r(u,v)$，若 $X=ar_u+br_v$，

由上有 $df_p(X)=d\tilde f_{(u,v)}(a,b)=\tilde f_u a+\tilde f_v b$。

[原蓝笔] 此处给的是一个点已知，将定义域参数化。此处无坐标变换下。

[原蓝笔图] 中间为 $S$，曲线上切箭头 $X$ 向右上；经 $r^{-1}$ 向左到带曲线及切箭头的平面 $(u,v)$，从 $S$ 向右到 $\mathbb R$，从平面下绕至 $\mathbb R$ 的弧箭头标 $(f\circ r)(u,v)=\tilde f(u,v)$，曲面下另有带箭头的 $x$。

![拉回实函数](crops/p0009-1215-2052-2280-2475-300.png)

[原蓝笔] 将曲面上的 $f$ 看成平面上的 $\tilde f$。

$$
df(\tilde X)=d\tilde f_{(u,v)}\binom ab.
$$

[原蓝笔] $(a,b)$ 是平面参数。

[原蓝笔] $dr\binom ab=(r_u,r_v)\binom ab$

[续] $=ar_u+br_v$。

> [!info] 辨析·微分的作用点
> 这里把左边的 $\tilde X$ 理解为图上曲面切向量 $X$。参数平面的基点是 $(u,v)$，$(a,b)$ 是该点的切向量分量。由 $d(f\circ r)_{(u,v)}=df_p\circ dr_{(u,v)}$，在 $(a,b)$ 上取值就回到上式。

## 抛物面上的最小值问题

例，$S:z=x^2+y^2$。

$f(x,y,z)=z-x-y$。

求 $\min f(x,y,z)$。
