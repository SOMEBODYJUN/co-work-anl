# 微分几何 · 第 23 至 30 页保真转写

黑字保留原文、原注和图示关系。红字标记原稿明确留待完成的位置。中性编号指向辨读记录。

## 第 23 页

### 左栏　常高斯曲率、极小曲面和亏格

找有常数的高斯曲率。

为正，封闭凸曲面间差一个刚体运动。

为负。图上口是小椭圆，左右两条内凹的边线下展到宽口，口沿由上下两弧围成。

![负曲率例图](crops/p023-horn-260.jpg)

$H=0$，极小曲面。几何意义。

图中四条弯边围出一片曲面，右侧写「固定边界，找面积极小」。

![固定边界与极小曲面](crops/p023-boundary-fig-260.jpg)

亏格 $g$，描述洞。

左图球面，中间有前实后淡的一圈，下面标 $0$。

右图环面，内外两圈之间右下画一条绕管的小环，下面标 $1$。

![亏格为零和一的两张图](crops/p023-genus-two-260.jpg)

度量 1．正常值，球面度量。

2．$K=0$，欧氏度量。

3．$K<0$，双曲度量。

### 左栏下　活动标架

5　活动标架建立曲面论

记号 $(r(u,v),r_u,r_v,n)$。

向下的箭头指到 $r(u^1,u^2)$。

$r_a=\dfrac{\partial r}{\partial u_a}$。

Einstein 求和约定，$\sum a_i b_i=a_i b^i$。

### 右栏　接第 22 页练习

由 $n_u$ 与 $r_u,r_v$ 也为 $0$，则 $n_u=n_v=0$。

Rem　证明，$v$ 或 $u$ 固定时化为一元。$(u_1,v_1)$，$(u_2,v_2)$。

$f(u_1,v_1)=f(u_2,v_1)=f(u_2,v_2)$ 即可。

$d(r\cdot n)=dr\cdot n+r\cdot dn=dr\cdot n=0$。

$(r\cdot n)$ 是常值，$(r-r_0)\cdot\vec n_0=0$。

（2）proof　任意固定 $u,v$，$\mathrm{II}=c\mathrm I$。

$\Rightarrow dr\cdot(dn+c\,dr)=0$。

$=dr\cdot(n_u\,du+n_v\,dv+c\,r_u\,du+r_v\,dv)$。

$=dn\cdot\big(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+r_v)}_{b}\,dv\big)$。两组下画红线，标 $a,b$。

展开得
$$
(r_u\cdot a)\,du^2+(r_u\cdot b+r_v\cdot a)\,du\,dv+(r_v\cdot b)\,dv^2=0.
$$

得 $r_u\cdot a=0,\ r_v\cdot b=0$。

另 $r_u\cdot b=r_u\cdot n_v+c\,r_u\cdot r_v$。

依 $r_u\cdot n_v=r_v\cdot n_u$，

得 $r_u\cdot b=r_v\cdot a$。

得 $r_u\cdot b=0=r_v\cdot a$。

而由 $n\cdot a,\ n\cdot b$ 由计算 $=0$，

得 $a=b=0$。

得 $n_u=-c\,r_u,\quad n_v=-c\,r_v$。

## 第 24 页

### 左栏　矩阵与标架

$C=AB$。

$C^i_j=\displaystyle\sum_{k=1}^n A_{ik}B_{kj}$。

$C^i_j=A^i_kB^k_j$。

哑指标。

$\mathrm I=g_{\alpha\beta}\,du^\alpha du^\beta$。

$\mathrm{II}=b_{\alpha\beta}\,du^\alpha du^\beta$。

$g_{\alpha\beta}$ 有逆矩阵，记为 $g^{\alpha\beta}$。

以 $r_1,r_2,n$ 为基，则可以表示

$$
\frac{\partial r_\alpha}{\partial u^\beta}=\Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n.
$$

$\Gamma^\gamma_{\alpha\beta}r_\gamma$ 下方画线，注「求和」。

$$
\frac{\partial n}{\partial u^\beta}=D^\gamma_\beta r_\gamma+D_\beta\cdot n.
$$

$C_{\alpha\beta}$ 是 $\mathrm{II}$。

$D^\gamma_\beta=-b^\gamma_\beta=\mathrm{II}^{-1}$。

指标，下、上。

### 左栏下　升降指标

内积 $g_{\alpha\beta}$。

$X=\begin{pmatrix}x_1\\ \vdots\\ x^n\end{pmatrix}=(X^\alpha)$，向量。

指标下降，用度量进行指标下降。

$X_\alpha=g_{\alpha\beta}X^\beta$，下接 $=(X_1\ X_2)$。

用 $g^{\alpha\beta}$ 提升指标。

同时提升 $b_{\alpha\beta\gamma}g^{\beta\xi}g^{\gamma\eta}=b_\alpha{}^{\xi\eta}$。

### 右栏　接上页练习（2）

再得 $n_{uv}=-(c_vr_u+c\,r_{uv})$，

$n_{vu}=-(c_ur_v+c\,r_{vu})$。

得 $c_vr_u-c_ur_v=0$，

则 $c_u=c_v=0$。

则得 $dn=-c\,dr$，

$d(n+cr)=0$。

$\exists\vec r_0$ s.t. $n+cr=cr_0$。

得 $(r-r_0)=-\dfrac1c n$，

$|r-r_0|=\dfrac1{|c|}$。

### 右栏下　主曲率与自伴随

主曲率，$k_n$ 的极大、极小值。

补充，自伴随线性变换。

定义，$f,g$ 都是二次型，$f$ 正定。

记 $f$ 为 $\langle\, ,\,\rangle$，$\exists$ 一个 $A$ s.t.

$A$ 是自伴变换，即 $\forall v,w\in V$，$\langle Av,w\rangle=\langle v,Aw\rangle$，

s.t. $g(v,w)=f(Av,w)$。旁列 $v,A,w$。

取一组基 $[e_1,\ldots,e_n]$。

任取 $X=(x_1,\ldots,x_n)$，$Y=(y_1,\ldots,y_n)$。

设 $g=XCY^T$，$f=XBY^T$。

$B$ 正定对称。

$g(v,w)=XCB^{-1}BY=(XCB^{-1})BY$。

$A=CB^{-1}$。

下证 $A$ 是 $f(Av,w)=f(v,Aw)$。

## 第 25 页

### 左栏　坐标与指标

坐标上下本质。

Def　内积诱导出 $V$ 到 $V^*$ 的正则同构。

$v\in V$，$g_v(w)=(v,w)$，

$g_v\in V^*$。

$g_{\alpha\beta}$ 指的是

$X^\beta\longrightarrow X_\alpha$，

$\vec v\longrightarrow g_v$，

导出 $V$ 与 $V^*$ 之间对应的坐标表示。

对前文。

回看，指标。

$\Gamma^\gamma_{\alpha\beta}$ 为 $g_{\alpha\beta}$ 的 Christoffel 记号。

### 左栏下　曲面的唯一性与基本方程

5.2　曲面唯一性定理

下由 $\mathrm I,\mathrm{II}$ 去找唯一曲面。

5.3　曲面论基本方程

$P(x,y),Q(x,y)$，找 $f(x,y)$，

$\dfrac{\partial f}{\partial x}=P,\quad\dfrac{\partial f}{\partial y}=Q$。

需排除有奇点。

复习，Green 公式。

### 右栏　两型的商

由此对 $\mathrm I(X,Y),\mathrm{II}(X,Y)$，

$\mathrm{II}(v,w)=\mathrm I(Sv,w)$，

$S$ 是自伴的。

$k_n=\dfrac{\mathrm{II}(v,v)}{\mathrm I(v,v)}$。

$S=\mathrm I^{-1}\mathrm{II}$，代表矩阵。

由 $S$ 自伴，$f$ 下 $\exists(v_1,\ldots,v_n)$ 正交归一。

基下写 $\lambda_1,\ldots,\lambda_n$。

s.t. $v=\sum_{i=1}^n x_i v_i$。

有 $f$ 正交归一，即 $f(v_i,v_j)=\delta_{ij}$，

$f(v,v)=\sum_{i=1}^n x_i^2$。

$$
f\left(\sum_{i=1}^n x_iv_i,\sum_{i=1}^n x_iv_i\right)=\sum_{j=1}^n\sum_{i=1}^n x_ix_j f(v_i,v_j)=\sum_{i=1}^n x_i^2.
$$

则 $\dfrac{g(v,v)}{f(v,v)}=\dfrac{f(Av,v)}{f(v,v)}$

$=\dfrac{f(\sum_{i=1}^n\lambda_i x_i v_i,\sum_{i=1}^n x_i v_i)}{\sum x_i^2}$

$=\dfrac{\sum\lambda_i x_i x_j f(v_i,v_j)}{\sum x_i^2}$

$=\dfrac{\sum_{i=1}^n\lambda_i x_i^2}{\sum x_i^2}$。

则 $\max=\lambda_1$。

对应方向是 Pencil $(A,B)$ 的特征值。

$\min=\lambda_n$。

可见 $f$ 在 $v_1,\ldots,v_n$ 下的 $B=I$，为标准正交基。

### 右栏末　Weingarten 映射

Weigarten 映射

$\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$。

$-\langle r_X,n_Y\rangle=\langle W(r_X),r_Y\rangle=-\langle r_Y,n_X\rangle$。

$\mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle={}$ <span style="color:#c62828">〔原式止于等号〕</span>

## 第 26 页

### 方程与换基

$$
\frac{\partial y^i}{\partial x^a}=f_a^i(x^1,\ldots,x^m,y^1,\ldots,y^n).
$$

对于基变换，对引入的 $b_\alpha^\beta,\ \Gamma^\sigma_{\alpha\beta},\ C_\alpha^\delta$，如何变？

左边有一个红色空圈。

<span style="color:#c62828">推导</span> $\widetilde\Gamma^\gamma_{\alpha\beta}$。

### 存在性条件

存在性条件

已知 $r_1,r_2,n_1,n_2$，得 $r$ 与 $n$。

由求导顺序无关。

Riemann 记号，$R^\delta_{\alpha\beta\gamma}$。

则由两个混合偏导相等，

左大括号上列 Gauss 方程，

下列 Codazzi 方程。

条件，要求混合偏导相等，

方程有对称性。

详细推导（一个方向如何化简指标）。

## 第 27 页

### 左栏　Gauss 定理

$b_{11}b_{22}-(b_{12})^2=R_{1212}=$ 黎曼曲率。

① $R_{\alpha\beta\gamma\delta}$ 的几何意义。

② Gauss 方程几何，内在与外在的关系。

③ $\Gamma^\alpha_{\beta\gamma}$ 的几何。

Gauss 定理

$\det W=(\mathrm I^{-1}\mathrm{II})=k_{\rm gauss}=\dfrac{\det\mathrm{II}}{\det\mathrm I}$。

$k_g=\dfrac{R_{1212}}{\det\mathrm I}$，只依赖第 I 基本形式。

高斯绝妙定理

$k_g$ 是保长变换下的不变量。

正交坐标表示的 $(u,v)$，$R_{1212}={}$。

<span style="color:#c62828">proof〔原等号与证明待续〕</span>

取等温坐标时，$\mathrm I=\lambda^2(du^2+dv^2)$，

$K=-\dfrac{1}{\lambda^2}\left(\dfrac{\partial^2}{\partial u^2}+\dfrac{\partial^2}{\partial v^2}\right)\ln\lambda$。（式末又有一右括号。）

无脐点，曲面是可展的充要条件是 $K\equiv0$。

<span style="color:#c62828">proof　选设</span> $(u,v)$ ……

Cor　（无脐点）$K\equiv0\Longleftrightarrow$ 与平面等距。

但是不等于 $0$ 时，$k_g$ 一样不能有等距。

但若 $k_g$ 一样且是常值下，就可以建立。

### 右栏　推导活动标架细节

推导活动标架细节

左大括号合并以下两式。

$$
\frac{\partial r_\alpha}{\partial u^\beta}=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}\vec r_\gamma+C_{\alpha\beta}\vec n,
$$

$$
\frac{\partial n}{\partial u^\beta}=\sum_{\gamma=1}^2 D^\gamma_\beta r_\gamma+D_\beta\vec n.
$$

下求 $\Gamma^\gamma_{\alpha\beta}, C_{\alpha\beta},D^\gamma_\beta,D_\beta$。

① 同乘 $\vec n$，则 $C_{\alpha\beta}=\dfrac{\partial r_\alpha}{\partial u^\beta}\cdot\vec n=b_{\alpha\beta}$。

$b_{11}=L=r_{11}\cdot n$。

类似 $M=b_{21}-b_{12}$，$b_{22}=N$。（两项间是一横。）

得 $\mathrm{II}$。

② $D_\beta=\dfrac{\partial n}{\partial u^\beta}\cdot\vec n=\dfrac{\partial(n\cdot n)}{2\partial u^\beta}=0$。

两中间式下有红线，旁注「配凑技巧」。

$\xi$ 是 $1,2$。

$$
\frac{\partial n}{\partial u^\beta}\cdot\vec r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma\cdot r_\xi.
$$

记 $r_\gamma\cdot r_\xi=g_{\gamma\xi}$ 为第一基本量。

由于 $n\cdot r_\xi=0$，求导，得 $b_{\beta\xi}=-\dfrac{\partial n}{\partial u^\beta}\cdot r_\xi$。

$\sum_{\gamma=1}^2 D^\gamma_\beta g_{\gamma\xi}=-b_{\beta\xi}$。

已知 $\mathrm I,\mathrm{II}$ 时

## 第 28 页

### 左栏　内在与外在

可以严格证明平面与球面不等距。

用高斯曲率。

外在弯曲，$\mathrm{II}\ne0$。

内在弯曲，与平面不等距。

柱，外在弯曲，内在与平面一样。

用测地线理解

平行移动，

Gauss–Bonnet 公式，

来理解 $k_g$。

$K\equiv0$，分叉上支「内在（平面等距）」，

下支「外在（可展）」。

$K>0$，$K$ 为常值（球面）。

$K<0$，$K$ 为常值（双曲几何）。

右分叉上支「外在，伪球面」，

下支「内在，洛〔DG-028-L〕」。

### 左栏下　测地线

6.1　测地线

① 测地曲率为 $0$。

② 最短曲线。

③ 切向量沿曲线平行移动。

记曲率。

图中曲面片上有弯曲线经过 $P$，$P$ 向右画短箭头，右下标「切向」。

从 $P$ 竖直向上画 $\vec n$，向右上斜画 $\beta$，两方向之间标角 $\theta$。

![沿曲线的切向、主法向与曲面法向](crops/p028-N-angle-260.jpg)

$k_n=k\cos\theta$。

### 右栏　续求标架系数

逆矩阵。$g_{\xi a}$，逆是 $g^{\gamma\xi}$。

$$
\sum_{\xi=1}^2g^{\gamma\xi}g_{\xi a}=\sum_{\xi=1}^2g_{\xi a}g^{\gamma\xi}.
$$

将 $D^\gamma_\beta$ 看成矩阵，$b_{\beta\xi}$。

$$
\sum_{\xi=1}^2\left(\sum_{\gamma=1}^2D^\gamma_\beta g_{\gamma\xi}\right)g^{\xi a}=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi a}.
$$

$$
\sum_{\gamma=1}^2D^\gamma_\beta\left(\sum_{\xi=1}^2g_{\gamma\xi}g^{\xi a}\right)=\sum_{\gamma=1}^2D^\gamma_\beta\delta_\gamma^a=D^a_\beta.
$$

$D^a_\beta=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi a}$。

向下箭头旁写「等价于」。

$D^\gamma_\beta=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$。

将 $\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$ 记作 $b^\gamma_\beta$。

### 右栏下　指标

Rem　升降指标。

$G=(g_{ij})$。

$v^1,v^2$。

定义 $w_1,w_2$，$w_i=\sum_{i=1}^2 g_{ij}v^j$。

$v^i$ 由 $(g_{ij})$ 降指标得到 $v_i$。

同样有 $v_1,v_2$，定义 $u^i=\sum_{i=1}^2 g^{ij}v_i$。

依赖于 $g$ 的，记 $v_i^{(g)}$。

则 $\sum_{\xi=1}^2 g^{\xi\gamma}b_{\beta\xi}={}$

「上升的是 $b$ 的求和位置」，

$b^\gamma_\beta$。

## 第 29 页

### 左栏　测地曲率

取 $k\sin\theta$，测地曲率，内在，定义是外在。

曲面参数 $(u^1,u^2)$。

在正交参数网上。

图中两条近横、两条近竖的弯曲参数线交织，右侧标 $u,v$；粗曲线 $C$ 由左下往右上穿网，在与 $u$ 线交会处画小角。

![坐标网格、曲线及其夹角](crops/p029-grid-and-u-260.jpg)

$\theta(s)$ 是 $C$ 与 $u$ 的夹角。

刘维尔公式

同时有 $u$ 曲线是测地线有

$$
k_{g1}=-\frac{1}{2\sqrt G}\frac{\partial\log E}{\partial v}.
$$

定义 1　$k_g=0\Rightarrow$ 测地线。

等距映射不改变 $\mathrm I$，则直接 $f$ 将测地线 $\Rightarrow$ 测地线。

2　测地线 $\iff$ 主法向量与法向量处处

或是直线（$\vec n=\pm\vec\beta$）。

球上画经纬圈，背后的弧用虚线，球心向右连至球面点并延长。

该点右向有两个同线箭头，标 $\vec n,\beta$，另有向右上的斜箭头。

![球面方向示意](crops/p029-s-curves-full-260.jpg)

经线是测地线，纬线不是。

### 右栏　由内积反推系数

在一个非正交、会变化的基底里，如何从内积反推系数？

eg. 在 $e_1,e_2$ 不正交，

$v=x^1e_1+x^2e_2$。

若 $e_1,e_2$ 正交，得 $v\cdot e_1=x^1$。

但不正交，得出

$$
\binom{v\cdot e_1}{v\cdot e_2}=\begin{pmatrix}e_1\cdot e_1&e_2\cdot e_1\\ e_1\cdot e_2&e_2\cdot e_2\end{pmatrix}\binom{x^1}{x^2}.
$$

$G=$ Gram 矩阵。

则真实坐标 $=G^{-1}\cdot$ 内积，读取了。

进一步若标架是移动的 $e_1(t),e_2(t)$，

得 $e'_1(t)=A^1_1e_1(t)+A^2_1e_2$。

同样 $e'_1\cdot e_1=A^1_1(e_1\cdot e_1)+A^2_1(e_2\cdot e_1)$，

左括号并列第二式，$e'_1\cdot e_2=A^1_1(e_1\cdot e_2)+A^2_1(e_2\cdot e_2)$。

$$
\binom{e'_1\cdot e_1}{e'_1\cdot e_2}=G\binom{A^1_1}{A^2_1},
$$

$$
\binom{A^1_1}{A^2_1}=G^{-1}\binom{e'_1\cdot e_1}{e'_1\cdot e_2}.
$$

综上就是在已知 $\mathrm I,\mathrm{II}$ 下求 3 个等式未知量的看法，

已知在 $\mathbb R^3$ 下 $(e_1,e_2,e_3)$，$r_\alpha,r_\beta,r_{\alpha\beta},n$ 的坐标。

如求 $D^\gamma_\beta$，用向量 $r_\xi$ 做内积，

由已知 $n_\alpha\cdot r_\xi=-b_{\alpha\xi}$。

## 第 30 页

### 左栏　测地线方程

由活动标架法，

$u^1,u^2$ 得出 $k\equiv0$。

测地线方程

$$
\frac{d^2u^\gamma}{ds^2}+\Gamma^\gamma_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}=0.
$$

可以！拿平面的直线。

引入参数化为一阶常微分。

微分方程定理。

$$
\frac{dx_i}{dt}=\sum_{j=1}^n a_{ij}(t)x_j.
$$

系数 $\Longleftrightarrow$ 解存在。

而一阶非线性，只有局部存在唯一。

有局部的满足该方程，

得出一条充分短的测地线。

eg 1　$S=\mathbb R^2/0$。

图中略向右上倾的黑直线穿过左右两个蓝圈，中间空出一个黑圈，圈上方蓝字「不存在」。

![穿孔平面上分置原点两侧的两点](crops/p030-puncture-fig-260.jpg)

### 右栏　法向导数的分量

得到了
$$
\binom{n_1r_1}{n_2r_2}=\mathrm I\cdot\binom{D^1_1}{D^2_1}=-\binom{b_{11}}{b_{12}}.
$$

$$
\binom{D^1_1}{D^1_2}=-\mathrm I^{-1}\binom{b_{11}}{b_{12}}.
$$

用直观的理解，上升下降，$\mathrm I^{-1}\binom{b_{11}}{b_{12}}$。

写成指标形式为

$n_\beta\cdot r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta\cdot r_\gamma\cdot r_\xi$，$\beta$ 固定，

$\xi$ 取 $1,2$。

$$
\binom{n_\beta r_1}{n_\beta r_2}=\begin{pmatrix}r_1\cdot r_1&r_1\cdot r_2\\r_1\cdot r_2&r_2\cdot r_2\end{pmatrix}\binom{D_\beta^1}{D_\beta^2}=-\binom{b_{\beta1}}{b_{\beta2}}.
$$

$$
\binom{D_\beta^1}{D_\beta^2}=-\mathrm I^{-1}\binom{b_{\beta1}}{b_{\beta2}}.
$$

$D_\beta^a=-\sum_{\eta=1}^2 g^{a\eta}b_{\beta\eta}$。

由升降指标，$b_\beta{}^a=D_\beta{}^a$。

$n_\beta=\sum_{a=1}^2 b_\beta{}^a r_a$。

下面推论 $\Gamma_{\alpha\beta}$，

也只用 $g_{\alpha\beta},b_{\xi\eta}$ 表示，

即若并不知道 $r_{\alpha\beta}$ 具体的，
