# 从参数曲面到曲面上的微分（物理页 8–14）

黑字保留手记，原彩笔另注。蓝框标明补充、辨析或订正，红字为原待填。

## 目录

1. [[#曲面论与曲纹坐标]]
2. [[#圆周的两张参数图]]
3. [[#微分怎样作用于向量]]
4. [[#从参数平面到切空间]]
5. [[#换参的雅可比矩阵]]
6. [[#换参后怎样检验正则性]]
7. [[#Monge 形式与反函数定理]]
8. [[#换参时的切基和法向]]
9. [[#许可换参与定向]]
10. [[#整体参数化和曲面上的曲线]]
11. [[#坐标与对偶基]]
12. [[#对偶基怎样取出分量]]
13. [[#导数与微分的坐标计算]]
14. [[#两端坐标同时改变]]
15. [[#新坐标里的微分矩阵]]
16. [[#内蕴切空间与外在标架]]
17. [[#随点变化的内积与联络图]]
18. [[#曲面上实函数的微分]]
19. [[#曲面上函数微分的分量]]
20. [[#抛物面上的最小值问题]]
21. [[#抛物面例题的解]]
22. [[#切平面的两种求法]]
23. [[#球面两张图的定向]]
24. [[#叉积与度量系数]]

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

## 换参后怎样检验正则性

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

> [!info] 补证·两种检验
> 上下两式表明 $\varphi$ 的输入及第二分量的两个自变量均应为 $(\tilde u,\tilde v)$。帽号和波浪号同指换参后的参数化。$D\varphi$ 在矩阵乘法中表示雅可比矩阵，故 $D\tilde r=(Dr\circ\varphi)D\varphi$。右乘可逆矩阵不改秩，秩仍为 $2$。若按共线性检验，应看两个偏导是否共线，或看其叉积是否为零。展开两列，用同向叉积为零、交换次序变号，得 $r_{\tilde u}\times r_{\tilde v}=(u_{\tilde u}v_{\tilde v}-u_{\tilde v}v_{\tilde u})(r_u\times r_v)$。系数即 $\det D\varphi\ne0$，故叉积与旧法向共线且非零。

## Monge 形式与反函数定理

Monge 形式细节。

$\bar r_u\times\bar r_v\ne0$ 时，

有 $\left(\dfrac{\partial x}{\partial u},\dfrac{\partial y}{\partial u},\dfrac{\partial z}{\partial u}\right)\times\left(\dfrac{\partial x}{\partial v},\dfrac{\partial y}{\partial v},\dfrac{\partial z}{\partial v}\right)$。

有，若 $J(x(u,v),y(u,v))\ne0$，

有 $u=u(x,y)$，$v=v(x,y)$。

——反函数定理。

> [!info] 补证·可选哪两个坐标
> 设 $J(a,b)=a_u b_v-a_v b_u$。叉积的三个分量依次为 $J(y,z),J(z,x),J(x,y)$，至少一个非零。选第三个非零的情形，局部反解后令 $h(x,y)=z(u(x,y),v(x,y))$，便得图形 $(x,y,h(x,y))$。若第三个为零，可选另一非零分量并轮换坐标。反向看，图形的两切向量叉积为 $(-h_x,-h_y,1)$，确实正则。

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

## 对偶基怎样取出分量

$e_i^*(u)=u_i$。

坐标，对偶基作用在 $u$。

$$
u=\sum_{i=1}^{n}e_i^*(u)e_i.
$$

$X$ 为一个切向量。

$$
X=du(X)r_u+dv(X)r_v.
$$

> [!info] 补证·读出坐标
> 对 $u=\sum_j u_j e_j$ 施以 $e_i^*$，得 $\sum_j u_j\delta_{ij}=u_i$。取基 $r_u,r_v$ 时，$du(r_u)=dv(r_v)=1$，$du(r_v)=dv(r_u)=0$，因而对 $X=ar_u+br_v$ 给出 $a,b$。

## 导数与微分的坐标计算

导数是 $J(\vec a)$，而微分是像。

换坐标，$dy=y'\,dx$。

$x=x(t)$，非线性。

$$
y'\frac{dx}{dt}\,dt=dy.
$$

① 矩阵变为 $y'\dfrac{dx}{dt}$。

② 按坐标。

此处和对偶基计算一样。

> [!info] 解释·两种读法
> 在点 $a$，导数由 $J(a)$ 表示。原话中的“像”指这个线性映射作用于给定增量所得的值。通常也把线性映射本身叫微分。第一种计算把两个导数矩阵相乘，第二种先写 $dx=x'(t)dt$，将它代入 $dy=y'(x)dx$，两者都给出 $(y\circ x)'(t)=y'(x(t))x'(t)$。

Proof

$\mathbb R^n\xrightarrow{f}\mathbb R^m$，

$(x_1,\dots,x_n)\mapsto(f_1(x_1,\dots,x_n),\dots,f_m(x_1,\dots,x_n))$。

$$
J(f)=df=
$$

<span style="color:red">原待填 · 雅可比矩阵等号后停笔。</span>

> [!info] 补全·微分矩阵
> $J(f)(p)=\left(\dfrac{\partial f_i}{\partial x_j}(p)\right)_{1\le i\le m,\ 1\le j\le n}$。第 $j$ 列是 $df_p(\partial_{x_j})$ 的坐标，因为对曲线 $p+t e_j$ 的各个像分量在 $0$ 处求导恰得这些偏导。

$$
dy=df\,dx.
$$

$X$ 在值域上。

在 $X\in T_pS$，$\{r_u,r_v\}$，

$$
X=r_u^*(X)r_u+r_v^*(X)r_v.
$$

> [!info] 辨析·取值空间
> 若在值域曲面 $S$ 展开切向量，$p$ 是该曲面上的点。对于刚才的 $f$，源空间基点若记为 $p$，则像向量应在 $T_{f(p)}\mathbb R^m$。

## 两端坐标同时改变

$\mathbb R^n\longrightarrow\mathbb R^m$。

$T_p\mathbb R^n\longrightarrow T_{f(p)}\mathbb R^m$。

基 $\begin{pmatrix}\partial/\partial x_1\\\vdots\\\partial/\partial x_n\end{pmatrix}$，$\begin{pmatrix}\partial/\partial y_1\\\vdots\\\partial/\partial y_m\end{pmatrix}$。

$x=x(\tilde x)$。

$y=y(\tilde y)$，值域换坐标。

$\begin{pmatrix}\partial/\partial\tilde x_1\\\vdots\\\partial/\partial\tilde x_n\end{pmatrix}$，$\begin{pmatrix}\partial/\partial\tilde y_1\\\vdots\\\partial/\partial\tilde y_m\end{pmatrix}$。

（诱导换基。）

## 新坐标里的微分矩阵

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

> [!info] 补解·两边换基
> 记坐标映射的导数为 $A=Dx(\tilde x)$、$B=Dy(\tilde y)$，分别是 $n$ 阶和 $m$ 阶可逆矩阵。将前两行代入第三行，得 $B\,d\tilde y=Df\,A\,d\tilde x$，左乘 $B^{-1}$，问号处应为 $B^{-1}Df\,A$。手记末式漏写 $Df$。当 $m\ne n$ 时 $B^{-1}A$ 的维数不合，即使两端是一维恒等换坐标，$f(x)=2x$ 也给出 $2$ 而非 $1$。

## 内蕴切空间与外在标架

内蕴定义的切空间。

$T_pS$ 是 $\partial/\partial u,\partial/\partial v$ 生成子空间，本身无任何的

外在描述。

$\dfrac{\partial}{\partial u}$ 定义为 $\dfrac{\partial}{\partial u}(f)=\dfrac{\partial f}{\partial u}$，易证满足线操。

> [!info] 释读·线性操作
> 设 $p=r(u_0,v_0)$，右边具体指 $(f\circ r)_u(u_0,v_0)$。对光滑函数 $f,h$ 和常数 $\lambda,\mu$，偏导的线性给出 $\partial_u(\lambda f+\mu h)=\lambda\partial_u f+\mu\partial_u h$。乘积法则给出 $\partial_u(fh)=h(p)\partial_u f+f(p)\partial_u h$，$\partial_v$ 同理。

内蕴 $\left(a\dfrac{\partial}{\partial u}+b\dfrac{\partial}{\partial v}\right)$ ＋外在曲面描述 $r(u,v)$，

$$
\Rightarrow a\frac{\partial r}{\partial u}+b\frac{\partial r}{\partial v}.
$$

> [!info] 解释·同一个方向
> 把这个算子分别作用于嵌入的三个坐标函数，结果组成 $ar_u+br_v$。反向用 $du,dv$ 读出系数 $a,b$，所以正则点上两种描述一一对应。

标架 $r(u,v)$。

[图] 弯曲四边形面片内同一点发出三根箭头，$r_u$ 指向右略向上，$r_v$ 指向右下，$\vec r_u\times\vec r_v$ 向上穿过面片轮廓。

![切基与法向](crops/p0011-75-2049-510-2440-300.png)

## 随点变化的内积与联络图

黎曼度量，切空间有不同内积。

内积对点变化光滑。

[图] 起伏的面片上由左向右画三处小四边形，一支略向下的长箭头依次穿过，右旁写“联络”。

![联络](crops/p0011-72-2830-725-3128-300.png)

在内积 $\left(\dfrac{\partial}{\partial u},\dfrac{\partial}{\partial v}\right)$ 下，$\begin{pmatrix}g_{11}&g_{12}\\g_{21}&g_{22}\end{pmatrix}$。

> [!info] 解释·度量与联络
> 记基为 $e_1=\partial_u,e_2=\partial_v$，则 $g_{ij}(p)=\langle e_i,e_j\rangle_p$。光滑的正定对称矩阵场给出度量，$X,Y$ 的坐标列为 $a,b$ 时，$\langle X,Y\rangle_p=a^\mathsf{T}g(p)b$。图中箭头提示沿曲线比较不同点的切向量，这需要指定联络。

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

## 曲面上函数微分的分量

对 $du,dv$ 解释，以对偶基为定义。

$du(X)=a$，$dv(X)=b$。

$$
df=\tilde f_u\,du.
$$

> [!info] 订正·缺第二项
> 手记这一行到 $du$ 为止。对任意 $X=ar_u+br_v$，上式右边取值只有 $\tilde f_u a$，还须加上 $\tilde f_v b$。故 $df=\tilde f_u\,du+\tilde f_v\,dv$，可分别代入两基检验。

## 抛物面上的最小值问题

例，$S:z=x^2+y^2$。

$f(x,y,z)=z-x-y$。

求 $\min f(x,y,z)$。

## 抛物面例题的解

[原蓝笔] $r(u,v)=(u,v,u^2+v^2)$。

$\tilde f(u,v)=f(r(u,v))$。

$\tilde f_u=2u-1$，$\tilde f_v=2v-1$。

$d\tilde f=0\iff u=\frac12,\ v=\frac12$。

> [!info] 补证·最小值
> 参数化覆盖整个抛物面。配方得 $\tilde f=(u-\tfrac12)^2+(v-\tfrac12)^2-\tfrac12$。两平方和非负且只在上述临界点为零，所以唯一最小值为 $-\tfrac12$，取于 $(\tfrac12,\tfrac12,\tfrac12)$。

## 切平面的两种求法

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

> [!info] 补证·法向与核
> 正则参数化下，叉积非零且垂直于两条基向量，过 $p$ 的仿射切平面就是第一式。对正则水平集 $F^{-1}(0)$ 上的曲线，$F(\gamma(t))=0$ 给出 $dF_p(\gamma'(0))=0$。反向，在 $dF_p$ 满秩时由隐函数定理，水平集局部维数等于环境维数减方程数，恰为核的维数，故包含即相等。单方程且 $\nabla f(p)\ne0$ 时，法线为 $p+t\nabla f(p)$，参数法中亦可用 $p+t(r_u\times r_v)$。这里 $\vec v$ 在最后一式指切向量。

## 球面两张图的定向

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

> [!info] 补解·调整一张图的方向
> 记 $s=u^2+v^2>0$。由两张图分别解得 $(u,v)=(x,y)/(1-z)$、$(\xi,\eta)=(x,y)/(1+z)$，代入即得原转移式。直接求导得
> $$
> D(\xi,\eta)=\frac1{s^2}\begin{pmatrix}v^2-u^2&-2uv\\-2uv&u^2-v^2\end{pmatrix},\qquad \det D=\frac{-(u^2-v^2)^2-4u^2v^2}{s^4}=-\frac1{s^2}.
> $$
> 这两张图给出的方向相反。把南图改为 $(\xi',\eta')\mapsto r_S(\xi',-\eta')$，重叠处转移行列式即为 $1/s^2>0$，因而球面可定向。也可直接取连续外单位法向 $n(p)=p$。

## 叉积与度量系数

[原红笔] 计算 $(r\times u)$。

$$
=|v|^2|u|^2-(u\cdot v)^2.
$$

$$
r_u\times r_v=\sqrt{EG-F^2}.
$$

> [!info] 订正·左边需取模
> 右端只出现 $u,v$，首式笔迹近 $r$ 的字母按 $v$ 理解。首式应算 $|v\times u|^2$，末式左边应为 $|r_u\times r_v|$，否则向量与标量无法相等。展开三个分量，得
> $$
> \sum_{i<j}(v_i u_j-v_j u_i)^2=\left(\sum_i v_i^2\right)\left(\sum_j u_j^2\right)-\left(\sum_i v_i u_i\right)^2.
> $$
> 令 $E=r_u\cdot r_u$、$F=r_u\cdot r_v$、$G=r_v\cdot r_v$，代入取非负平方根即得结论。
