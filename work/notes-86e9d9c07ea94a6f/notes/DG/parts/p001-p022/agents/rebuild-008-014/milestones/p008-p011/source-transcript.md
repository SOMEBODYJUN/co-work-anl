# 微分几何 · 原序转写（物理页 8–14）

原文保留笔记次序与未完式。方括号内记图、笔色或恢复依据。红字只标原待填，普通留白另录。

## 第 8 页

### 曲面论与曲纹坐标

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

### 许可换参与定向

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

### 圆周的两张参数图

6. 在圆周参数化，流形。

[图] 单独一个圆，未标端点。

![圆周](crops/p0008-100-3048-355-3290-300.png)

以 $(0,2\pi)$ 为参数化，同时 $(-\pi,\pi)$。

### 微分怎样作用于向量

微分是向量 $\overset{J}{\Longrightarrow}$ 向量。

$F:M\to N$，$p\in M$，$v\in T_pM$。

即 $\gamma(t)$ 过 $p$、在 $M$ 上，$\gamma(0)=p$，$\gamma'(0)=v$。

$$
dF_p(v)=\left.\frac{d}{dt}\right|_{t=0}F(\gamma(t))=
$$

<span style="color:red">原待填 · 等号后停笔。</span>

[图] 三根坐标轴。下方曲线上向右上方的箭头标 $v$，竖直的 $dF$ 箭头由下方的点指向上层曲面片，片上再向右上方画一支切向箭头，旁记 $r'_v$。

![微分箭头](crops/p0008-1320-700-1875-1120-300.png)

$F:\mathbb R^n\to\mathbb R^m$。

$$
dF_p(\vec h)=J_F(p).
$$

$m=1$ 时，$df_p(h)=\nabla f(p)\cdot h$。

### 从参数平面到切空间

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

### 换参的雅可比矩阵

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

## 第 9 页

### 整体参数化和曲面上的曲线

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

### 坐标与对偶基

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

### 换参时的切基和法向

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

$$
r_{\bar u}\times r_{\bar v}=\begin{vmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{vmatrix}r_u\times r_v.
$$

（涉及叉乘的双线性。）

[原蓝笔] 从上得出的是，已知原参数 $u,v$ 的切向量下的坐标，得到 $\bar u,\bar v$ 下同一个、不同参数下的坐标。

### 曲面上实函数的微分

$f:S\to\mathbb R$。

$df_p:T_pS\to\mathbb R$。

$$
df_p(X):=\left.\frac{d}{dt}\right|_0 f(\gamma(t)),\qquad\gamma'(t)=X.
$$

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

### 抛物面上的最小值问题

例，$S:z=x^2+y^2$。

$f(x,y,z)=z-x-y$。

求 $\min f(x,y,z)$。

## 第 10 页

### 对偶基怎样取出分量

$e_i^*(u)=u_i$。

坐标，对偶基作用在 $u$。

$$
u=\sum_{i=1}^{n}e_i^*(u)e_i.
$$

$X$ 为一个切向量。

$$
X=du(X)r_u+dv(X)r_v.
$$

### 导数与微分的坐标计算

导数是 $J(\vec a)$，而微分是像。

换坐标，$dy=y'\,dx$。

$x=x(t)$，非线性。

$$
y'\frac{dx}{dt}\,dt=dy.
$$

① 矩阵变为 $y'\dfrac{dx}{dt}$。

② 按坐标。

此处和对偶基计算一样。

Proof

$\mathbb R^n\xrightarrow{f}\mathbb R^m$，

$(x_1,\dots,x_n)\mapsto(f_1(x_1,\dots,x_n),\dots,f_m(x_1,\dots,x_n))$。

$$
J(f)=df=
$$

<span style="color:red">原待填 · 雅可比矩阵等号后停笔。</span>

$$
dy=df\,dx.
$$

$X$ 在值域上。

在 $X\in T_pS$，$\{r_u,r_v\}$，

$$
X=r_u^*(X)r_u+r_v^*(X)r_v.
$$

### 两端坐标同时改变

$\mathbb R^n\longrightarrow\mathbb R^m$。

$T_p\mathbb R^n\longrightarrow T_{f(p)}\mathbb R^m$。

基 $\begin{pmatrix}\partial/\partial x_1\\\vdots\\\partial/\partial x_n\end{pmatrix}$，$\begin{pmatrix}\partial/\partial y_1\\\vdots\\\partial/\partial y_m\end{pmatrix}$。

$x=x(\tilde x)$。

$y=y(\tilde y)$，值域换坐标。

$\begin{pmatrix}\partial/\partial\tilde x_1\\\vdots\\\partial/\partial\tilde x_n\end{pmatrix}$，$\begin{pmatrix}\partial/\partial\tilde y_1\\\vdots\\\partial/\partial\tilde y_m\end{pmatrix}$。

（诱导换基。）

### 抛物面例题的解

[原蓝笔] $r(u,v)=(u,v,u^2+v^2)$。

$\tilde f(u,v)=f(r(u,v))$。

$\tilde f_u=2u-1$，$\tilde f_v=2v-1$。

$d\tilde f=0\iff u=\frac12,\ v=\frac12$。

### 曲面上函数微分的分量

对 $du,dv$ 解释，以对偶基为定义。

$du(X)=a$，$dv(X)=b$。

$$
df=\tilde f_u\,du.
$$

### 切平面的两种求法

复习两种切平面求法。

① $r(u,v)$ 参数化。

$$
(r_u\times r_v)\cdot(\vec x-\vec p)=0.
$$

② 隐函数，$F(\vec v)=0$。

$$
T_pS=\ker dF_p.
$$

当是单方程 $F=f$，$\nabla f\cdot\vec v=0$。

### 球面两张图的定向

可定向计算。

$S^2=\{x^2+y^2+z^2=1\}$。

[图] 圆形球面轮廓内画椭圆状赤道，从上、下极各引两条斜线，交穿球面和赤道后延长，上极有小弧记号。

![两极投影](crops/p0010-1260-2060-1665-2468-300.png)

$$
r_N(u,v)=\left(\frac{2u}{u^2+v^2+1},\frac{2v}{u^2+v^2+1},\frac{u^2+v^2-1}{u^2+v^2+1}\right).
$$

$S^2\setminus\{(0,0,1)\}$。

$$
r_S(\xi,\eta)=\left(\frac{2\xi}{\xi^2+\eta^2+1},\frac{2\eta}{\xi^2+\eta^2+1},\frac{1-\xi^2-\eta^2}{\xi^2+\eta^2+1}\right).
$$

$S^2\setminus\{(0,0,-1)\}$。

重叠部分 $S^2\setminus(\{(0,0,1)\}\cup\{(0,0,-1)\})$。

$r_N(u,v)=r_S(\xi,\eta)$。

$\xi=\dfrac{u}{u^2+v^2}$，$\eta=\dfrac{v}{u^2+v^2}$。

<span style="color:red">原待填 · 算</span> $\dfrac{\partial(\xi,\eta)}{\partial(u,v)}$。

## 第 11 页

### 新坐标里的微分矩阵

$d\tilde y=(\text{?})\,d\tilde x$。<span style="color:red">原待填 · 问号处的矩阵。</span>

$$
dy(\tilde y)\,d\tilde y=dy.
$$

$$
dx(\tilde x)\,d\tilde x=dx.
$$

$$
dy=Df\,dx.
$$

$$
(dy(\tilde y))^{-1}dx(\tilde x)\,d\tilde x=d\tilde y.
$$

### 内蕴切空间与外在标架

内蕴定义的切空间。

$T_pS$ 是 $\partial/\partial u,\partial/\partial v$ 生成子空间，本身无任何的

外在描述。

$\dfrac{\partial}{\partial u}$ 定义为 $\dfrac{\partial}{\partial u}(f)=\dfrac{\partial f}{\partial u}$，易证满足线操。

内蕴 $\left(a\dfrac{\partial}{\partial u}+b\dfrac{\partial}{\partial v}\right)$ ＋外在曲面描述 $r(u,v)$，

$$
\Rightarrow a\frac{\partial r}{\partial u}+b\frac{\partial r}{\partial v}.
$$

标架 $r(u,v)$。

[图] 弯曲四边形面片内同一点发出三根箭头，$r_u$ 指向右略向上，$r_v$ 指向右下，$\vec r_u\times\vec r_v$ 向上穿过面片轮廓。

![切基与法向](crops/p0011-75-2049-510-2440-300.png)

### 随点变化的内积与联络图

黎曼度量，切空间有不同内积。

内积对点变化光滑。

[图] 起伏的面片上由左向右画三处小四边形，一支略向下的长箭头依次穿过，右旁写“联络”。

![联络](crops/p0011-72-2830-725-3128-300.png)

在内积 $\left(\dfrac{\partial}{\partial u},\dfrac{\partial}{\partial v}\right)$ 下，$\begin{pmatrix}g_{11}&g_{12}\\g_{21}&g_{22}\end{pmatrix}$。

### 换参后怎样检验正则性

容许参数变换不改变正则性。

$$
\vec r(u(\tilde u,\tilde v),v(\tilde u,\tilde v)).
$$

$$
\varphi\colon (u,v)\Rightarrow(u(\tilde u,\tilde v),v(\tilde u,v)).
$$

$$
\vec r\circ\varphi=\hat r(\tilde u,\tilde v).
$$

$D\hat r=Dr\circ D\varphi$，直接套用。

然后验证 $r_{\tilde u}\times r_{\tilde v}$ 是否共线。

[原红笔] $Dr=(r_u,r_v)$。

$D\varphi=\dfrac{\partial(u,v)}{\partial(\tilde u,\tilde v)}$。

$D\tilde r=(r_{\tilde u},r_{\tilde v})$。

### Monge 形式与反函数定理

Monge 形式细节。

$\bar r_u\times\bar r_v\ne0$ 时，

有 $\left(\dfrac{\partial x}{\partial u},\dfrac{\partial y}{\partial u},\dfrac{\partial z}{\partial u}\right)\times\left(\dfrac{\partial x}{\partial v},\dfrac{\partial y}{\partial v},\dfrac{\partial z}{\partial v}\right)$。

有，若 $J(x(u,v),y(u,v))\ne0$，

有 $u=u(x,y)$，$v=v(x,y)$。

——反函数定理。

### 叉积与度量系数

[原红笔] 计算 $(r\times u)$。

$$
=|v|^2|u|^2-(u\cdot v)^2.
$$

$$
r_u\times r_v=\sqrt{EG-F^2}.
$$
