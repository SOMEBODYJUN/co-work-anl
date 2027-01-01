# 微分几何原稿保真转写 · 物理第 7–10 页 · Boss-DG-A

接 `p005-p006-source-transcript.md`。物理页码按 PDF；同页左右栏分开。黑、蓝、红均为原稿。`〔DG-Pxxx-Qnn〕` 保留字形或公式不稳之处；定位见同段原图表。

## 第 7 页

左栏全白。右栏上部蓝笔四行：$E_2=A E_1$；$E_2E_1^{-1}=A$；“求 $b=\gamma_2(\phi(0))-A\gamma_1(0)$”，下行 $=(2,-1,3)$。其下至页底留白。第 6 页右下两个初始标架元组在此收束，下一页另起“曲面论”。

## 第 8 页

### 左栏：曲面论提纲

“曲面论”。1. 参数化 $r=(x(u,v),y(u,v),z(u,v))$。2. 曲线坐标；点 $(u_0,v_0)$，旁绘一张直角网格及变形网格。3. 正则条件；画曲面片及从一点伸出的 $r_u,r_v$ 箭头，写 $r_u\times r_v\ne0$。4. 与参数变换，满足 3 次可微〔DG-P008-Q01：标题第 4 项及“3 次”前字待核〕；旁有 $F$ 的两分量 $u=u(\tilde u,\tilde v)$、$v=v(\tilde u,\tilde v)$ 与 $|dF|\ne0$。5. 定向：每一参数化，$r_u\times r_v$ 有向；在相交、满足条件有相容的 $\frac{d(u,v)}{d(\tilde u,\tilde v)}>0$。6. 左圆周参数化／流形，以 $(0,2\pi)$ 为参数化，同时 $(-\pi,\pi)$〔DG-P008-Q02：圆周前缀字形待核〕。

### 右栏：微分、切空间和坐标图

“微分：是向量 $\xrightarrow{J}$ 向量”。$F:M\to N$，$p\in M$，$V\in T_pM$。即 $\gamma(t)$ 过 $p\in M$，$\gamma(0)=p$、$\gamma'(0)=V$；$dF_p(V)=\left.\frac d{dt}\right|_{t=0}F(\gamma(t))=$〔右端止于等号〕。旁画一条底部曲线及映入上方曲面的箭头，标 $V$ 与 $dF$。

$F:\mathbb R^n\to\mathbb R^m$，$dF_p(\vec h)=J_F(p)$〔原稿右端只写矩阵而未明确作用于 $h$〕。$m=1$ 时 $df_p(h)=\nabla f(p)\cdot h$。

$r:U\subset\mathbb R^2\to\mathbb R^3$，$r(u,v)$，$q=(u,v)\in U$，$p=r(q)$。$T_qU$ 中有 $\partial_u=(1,0)$、$\partial_v=(0,1)$；$r_u=dr_q(\partial_u)$、$r_v=dr_q(\partial_v)$；$\forall X=a\partial_u+b\partial_v$，$dr_q(X)=a r_u+b r_v$；同时 $T_pS=\operatorname{Im}(dr_q)=\operatorname{span}\{r_u,r_v\}$。

$\phi:\widetilde U\to U$，$\phi(\tilde u,\tilde v)=(u(\tilde u,\tilde v),v(\tilde u,\tilde v))$，$d\phi_q:T_q\widetilde U\to T_{\phi(q)}U$，$J\phi_q=d\phi|_q=\begin{pmatrix}u_{\tilde u}&u_{\tilde v}\\v_{\tilde u}&v_{\tilde v}\end{pmatrix}$。列出 $\partial_{\tilde u}=(1,0)$、$\partial_{\tilde v}=(0,1)$，以及 $d\phi_q(a,b)=(u_{\tilde u}a+u_{\tilde v}b,v_{\tilde u}a+v_{\tilde v}b)$、$d\phi_q(\partial_{\tilde u})=(u_{\tilde u},v_{\tilde u})=u_{\tilde u}\partial_u+v_{\tilde u}\partial_v$。

## 第 9 页

### 左栏：整体参数化、切平面和 $du$

“整体参数化：若干局部参数化＋局部重叠参数变换”。eg. 球极坐标、正螺旋面〔DG-P009-Q01：例子第二项字形待核〕。标题“切平面与法线”；“流形上曲线”。① $u=u(t),v=v(t)$，标“内在”。② $r=r(u(t),v(t))$，标“外在”。$dr/dt=(du/dt)r_u+(dv/dt)r_v$；$dr=du\,r_u+dv\,r_v$；“简化，$du,dv$ 坐标”，$dr,\delta r$ 表示不同的切向量。

“7. $du$ 的含义”：① 在 $\{r_u,r_v\}$ 下的坐标（切向量）；② $\{r_u,r_v\}$ 的对偶基。对偶基 $V^*$，取一组 $\{e_1,\ldots,e_n\}$，有 $\{e_1^*,\ldots,e_n^*\}$，$e_i^*(e_j)=\delta_{ij}$；$V=T_pS$，$V^*=T_p^*S$，$du=r_u^*$、$dv=r_v^*$；$u\in V$，$u=\sum u_i e_i$〔原稿此处 $u$ 也用作向量，照录〕。

### 右栏：坐标变换续页和函数微分

$d\phi_q(\partial_{\tilde v})=u_{\tilde v}\partial_u+v_{\tilde v}\partial_v$。画曲面上一点的两组切向 $r_u,r_v$（蓝）及 $r_{\tilde u},r_{\tilde v}$（红）。$\tilde r=r\circ\phi$，$d\tilde r_q(\partial_{\tilde u})=dr_{\phi(q)}d\phi_q(\partial_{\tilde u})=dr_{\phi(q)}(u_{\tilde u}\partial_u+v_{\tilde u}\partial_v)$；$r_{\tilde u}=u_{\tilde u}r_u+v_{\tilde u}r_v$，$r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v$。矩阵旁画两列坐标乘 $(r_u,r_v)$；$r_{\tilde u}\times r_{\tilde v}=\det J\phi\,(r_u\times r_v)$（“涉及定向的双线性”）。蓝笔旁注：从上述出发只知不同坐标的切向量线性组合，不同参数的系数不一样。

$f:S\to\mathbb R$，$df_p:T_pS\to\mathbb R$，$df_p(X)=\left.\frac d{dt}\right|_0 f(\gamma(t))$、$\gamma'(0)=X$；$p=r(u,v)$，$\tilde f(u,v)=f\circ r(u,v)$，若 $X=a r_u+b r_v$，$df_p(X)=d\tilde f_{(u,v)}(a,b)=\tilde f_u a+\tilde f_v b$。蓝字：“此处给的某一个点已知，将定义域参数化；此处无坐标变换下”，图示参数域、曲面及函数值。$df(\tilde X)=d\tilde f_{(u,v)}(a,b)$；$(a,b)$ 是“一个坐标”；$dr_q(a,b)=ar_u+br_v$。

例：$S:z=x^2+y^2$，$f(x,y,z)=z-x-y$，$\min f(x,y,z)$〔原稿到这里，计算续第 10 页〕。

## 第 10 页

### 左栏：对偶基、切向与坐标微分

$e_i^*(u)=u_i$，坐标对偶基给出 $u=\sum_{i=1}^n e_i^*(u)e_i$。$X$ 为一切向量，$X=du(X)r_u+dv(X)r_v$；导数是 $J(\vec a)$，而微分是值〔DG-P010-Q01：原句字形与语意待复核〕。变坐标：$dy=y'(x)dx$，$x=x(t)$，$y'(dx/dt)dt=dy$；① 矩阵表达 $y'(dx/dt)$，② 换坐标，函数和对偶基计算一样。

proof：$f:\mathbb R^n\to\mathbb R^m$，$(x_1,\ldots,x_n)\mapsto(f_1(x),\ldots,f_m(x))$；$J(f)=df=$，$dy=df\,dx$。$X$ 在定义域上，$X\in T_pS$，$X= r_u^*(X)r_u+r_v^*(X)r_v$。页底画 $\mathbb R^n\to\mathbb R^m$ 与 $T_p\mathbb R^n\to T_{f(p)}\mathbb R^m$，标准偏导列、$x=x(\tilde x)$、$y=y(\tilde y)$ 的坐标变换。

### 右栏：临界点、曲面正则值与球面图

蓝笔写 $r(u,v)=(u,v,u^2+v^2)$，$\tilde f(u,v)=f(r(u,v))$，$\tilde f_u=2u-1$、$\tilde f_v=2v-1$，$df=0$ iff $u=1/2,v=1/2$。对 $du,dv$ 的解释，以对偶基为定义：$du(X)=a,dv(X)=b$，$df=\tilde f_u du$〔原稿此行只写 $du$，下项未展开〕。

“在 $\mathbb R^n$ 中切平面之变化”：① $r(u,v)$ 参数化，$(r_u\times r_v)\cdot(\vec x-\vec p)=0$；② 隐函数 $F(\vec v)=0$，$T_pS=\ker dF_p$；当是等高线 $F=f$，$\nabla f\cdot\vec v=0$。球面图标 $S_1^2:\{x^2+y^2+z^2=1\}$。右下两张有理参数式，第一张标 $r_N(u,v)$，第二张标 $r_S(\xi,\eta)$；极点 $S^2\setminus\{(0,0,1)\}$ 与 $S^2\setminus\{(0,0,-1)\}$；$r_N(u,v)=r_S(\xi,\eta)$，$\xi=u/(u^2+v^2)$、$\eta=v/(u^2+v^2)$，下面写“算 $\partial(\xi,\eta)/\partial(u,v)$”〔DG-P010-Q02：两张分式的各分子及极点和 $N/S$ 对应需放大复核，切勿照复习惯例改原图〕。
