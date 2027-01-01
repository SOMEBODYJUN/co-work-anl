# 微分几何 · 物理第 23–44 页保真转写

原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`。由三段实际独立首读成果按页序汇合；每段的逐项行号、疑字依据与计算记录仍以对应 `agents/rebuild-*/` 原文件为准。此为 B 页段首轮稿，整份二读和终审由协调者安排。

## 第 23–30 页

黑字保留原文、原注和图示关系。红字标记原稿明确留待完成的位置。中性编号指向辨读记录。

### 第 23 页

#### 左栏　常高斯曲率、极小曲面和亏格

找有常数的高斯曲率。

为正，封闭凸曲面间差一个刚体运动。

为负。图上口是小椭圆，左右两条内凹的边线下展到宽口，口沿由上下两弧围成。

![负曲率例图](agents/rebuild-023-030/crops/p023-horn-260.jpg)

$H=0$，极小曲面。几何意义。

图中四条弯边围出一片曲面，右侧写「固定边界，找面积极小」。

![固定边界与极小曲面](agents/rebuild-023-030/crops/p023-boundary-fig-260.jpg)

亏格 $g$，描述洞。

左图球面，中间有前实后淡的一圈，下面标 $0$。

右图环面，内外两圈之间右下画一条绕管的小环，下面标 $1$。

![亏格为零和一的两张图](agents/rebuild-023-030/crops/p023-genus-two-260.jpg)

度量 1．正常值，球面度量。

2．$K=0$，欧氏度量。

3．$K<0$，双曲度量。

#### 左栏下　活动标架

5　活动标架建立曲面论

记号 $(r(u,v),r_u,r_v,n)$。

向下的箭头指到 $r(u^1,u^2)$。

$r_a=\dfrac{\partial r}{\partial u_a}$。

Einstein 求和约定，$\sum a_i b_i=a_i b^i$。

#### 右栏　接第 22 页练习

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

### 第 24 页

#### 左栏　矩阵与标架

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

#### 左栏下　升降指标

内积 $g_{\alpha\beta}$。

$X=\begin{pmatrix}x_1\\ \vdots\\ x^n\end{pmatrix}=(X^\alpha)$，向量。

指标下降，用度量进行指标下降。

$X_\alpha=g_{\alpha\beta}X^\beta$，下接 $=(X_1\ X_2)$。

用 $g^{\alpha\beta}$ 提升指标。

同时提升 $b_{\alpha\beta\gamma}g^{\beta\xi}g^{\gamma\eta}=b_\alpha{}^{\xi\eta}$。

#### 右栏　接上页练习（2）

再得 $n_{uv}=-(c_vr_u+c\,r_{uv})$，

$n_{vu}=-(c_ur_v+c\,r_{vu})$。

得 $c_vr_u-c_ur_v=0$，

则 $c_u=c_v=0$。

则得 $dn=-c\,dr$，

$d(n+cr)=0$。

$\exists\vec r_0$ s.t. $n+cr=cr_0$。

得 $(r-r_0)=-\dfrac1c n$，

$|r-r_0|=\dfrac1{|c|}$。

#### 右栏下　主曲率与自伴随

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

### 第 25 页

#### 左栏　坐标与指标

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

#### 左栏下　曲面的唯一性与基本方程

5.2　曲面唯一性定理

下由 $\mathrm I,\mathrm{II}$ 去找唯一曲面。

5.3　曲面论基本方程

$P(x,y),Q(x,y)$，找 $f(x,y)$，

$\dfrac{\partial f}{\partial x}=P,\quad\dfrac{\partial f}{\partial y}=Q$。

需排除有奇点。

复习，Green 公式。

#### 右栏　两型的商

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

#### 右栏末　Weingarten 映射

Weigarten 映射

$\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$。

$-\langle r_X,n_Y\rangle=\langle W(r_X),r_Y\rangle=-\langle r_Y,n_X\rangle$。

$\mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle={}$ <span style="color:#c62828">〔原式止于等号〕</span>

### 第 26 页

#### 方程与换基

$$
\frac{\partial y^i}{\partial x^a}=f_a^i(x^1,\ldots,x^m,y^1,\ldots,y^n).
$$

对于基变换，对引入的 $b_\alpha^\beta,\ \Gamma^\sigma_{\alpha\beta},\ C_\alpha^\delta$，如何变？

左边有一个红色空圈。

<span style="color:#c62828">推导</span> $\widetilde\Gamma^\gamma_{\alpha\beta}$。

#### 存在性条件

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

### 第 27 页

#### 左栏　Gauss 定理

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

#### 右栏　推导活动标架细节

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

### 第 28 页

#### 左栏　内在与外在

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

#### 左栏下　测地线

6.1　测地线

① 测地曲率为 $0$。

② 最短曲线。

③ 切向量沿曲线平行移动。

记曲率。

图中曲面片上有弯曲线经过 $P$，$P$ 向右画短箭头，右下标「切向」。

从 $P$ 竖直向上画 $\vec n$，向右上斜画 $\beta$，两方向之间标角 $\theta$。

![沿曲线的切向、主法向与曲面法向](agents/rebuild-023-030/crops/p028-N-angle-260.jpg)

$k_n=k\cos\theta$。

#### 右栏　续求标架系数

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

#### 右栏下　指标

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

### 第 29 页

#### 左栏　测地曲率

取 $k\sin\theta$，测地曲率，内在，定义是外在。

曲面参数 $(u^1,u^2)$。

在正交参数网上。

图中两条近横、两条近竖的弯曲参数线交织，右侧标 $u,v$；粗曲线 $C$ 由左下往右上穿网，在与 $u$ 线交会处画小角。

![坐标网格、曲线及其夹角](agents/rebuild-023-030/crops/p029-grid-and-u-260.jpg)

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

![球面方向示意](agents/rebuild-023-030/crops/p029-s-curves-full-260.jpg)

经线是测地线，纬线不是。

#### 右栏　由内积反推系数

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

### 第 30 页

#### 左栏　测地线方程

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

![穿孔平面上分置原点两侧的两点](agents/rebuild-023-030/crops/p030-puncture-fig-260.jpg)

#### 右栏　法向导数的分量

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

## 第 31–37 页

原稿文字与公式用正文色。〔〕标示图形、可见改写和接缝。红色标出原稿明确要求补写的位置。 原有误写与重复照录，疑项及恢复依据见对照表。

### 第 31 页

#### 左栏

**例 2**　无限条测地线。〔球面外轮廓中横画一圈，数条纵弧交于上下两极，下极加粗。〕

**例 3**　〔大圆顶上有两钩，顶点沿圆内短弧向左下画箭头，弧再向下延伸。〕多绕几圈，不一样。

**变分法**　无穷维空间的极值问题。泛函的极值问题。

方向导数、微分。

$$
\left\{\begin{aligned}&\frac{df(x+tv)}{dt}\\&\sum_{i=1}^n\frac{\partial f}{\partial x_i}\cdot v_i.\end{aligned}\right.
$$

方向导数本身不依赖于基。

在 $(f,C^\infty)$ 空间中，对一般泛函 $F(f(x))$，

$$
\left.\frac{dF(f(x)+tu(x))}{dt}\right|_{t=0}.
$$

#### 右栏

**Lemma**　由 Gram 矩阵的导数反推出基底变化系数。

$V$ 是带内积的线性空间，设 $e_1(u),\ldots,e_n(u)$ 线性无关，$u=(u^1,\ldots,u^n)$。

$G_{ij}=e_i\cdot e_j$。已知 $\partial_kG_{ij}=\partial_k(e_i\cdot e_j)$，

且已知 $\partial_j e_i=\partial_i e_j$（对应 $r_{\alpha\beta}=r_{\beta\alpha}$）。

将 $\partial_j e_i\cdot e_k$ 记为 $A(k\ i\ j)$。〔$k,i,j$ 下三箭依次指向 $e_k$、原项、导数，右缘有红色方块。〕

则由对称性，$A_{kij}=A_{kji}$。

$$
A_{kij}=\tfrac12(\partial_jG_{ik}+\partial_iG_{jk}-\partial_kG_{ij}).
$$

$$
\partial_j e_i\cdot e_k=\tfrac12\big[\partial_j(e_i\cdot e_k)+\partial_i(e_j\cdot e_k)-\partial_k(e_i\cdot e_j)\big].
$$

**Proof**　$G_{ik}=e_i\cdot e_k$，

$$
\partial_jG_{ik}=(\partial_j e_i)\cdot e_k+e_i\cdot(\partial_j e_k).
$$

$$
\partial_jG_{ik}=A_{kij}+A_{ikj}\qquad(P=X+Y),
$$

$$
\partial_iG_{jk}=A_{kji}+A_{jki}\qquad(Q=X+Z),
$$

$$
\partial_kG_{ij}=A_{jik}+A_{ijk}\qquad(R=Z+Y).
$$

〔三式字母以红笔叠写。〕由对称性，代入 $X=\tfrac12(P+Q-R)$，得结论。

最后，升降指标。$\displaystyle \partial_j e_i=\sum_{m=1}^n C^m_{ij}e_m$，

$$
A_{kij}=\left(\sum_{m=1}^n C^m_{ij}(e_m\cdot e_k)\right).
$$

### 第 32 页

#### 左栏

$$
F(f,f')\ \Rightarrow\ \left.\frac{dF(f+tu,(f+tu)')}{dt}\right|_{t=0}.
$$

**欧拉–拉格朗日方程**

$$
J[y]=\int_{x_1}^{x_2}L(x,y(x),y'(x))\,dx.
$$

$\eta(x)$ 为扰动，$\varepsilon$。

$y(x_1)=y_2(x_2)=0$，端点固定，

$\eta(x_1)=\eta(x_2)=0$。

$Y(x)=y(x)+\varepsilon\eta(x)$。

$\left.\dfrac{dJ}{d\varepsilon}\right|_{\varepsilon=0}=0$，临界点，〔沿扰动变量求导〕。

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}\eta+\frac{\partial L}{\partial y'}\eta'\right)dx=0.
$$

〔积分号下双短线接〕$\delta J$，记为一阶变分。

分部积分，得

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y}\right)\right)\eta(x)\,dx=0.
$$

不妨取 $\displaystyle\eta(x)=\frac{\partial}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)$，

得 $\displaystyle\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)=0$。

#### 右栏

$$
A_{kij}=\sum_{m=1}^n C^m_{ij}(e_m\cdot e_k).
$$

$$
\begin{pmatrix}A_{ij1}\\A_{ij2}\\\vdots\\A_{ijn}\end{pmatrix}=G\begin{pmatrix}C^1_{ij}\\C^2_{ij}\\\vdots\\C^n_{ij}\end{pmatrix}.
$$

$$
\begin{pmatrix}C^1_{ij}\\\vdots\\C^n_{ij}\end{pmatrix}=G^{-1}\begin{pmatrix}A_{ij1}\\\vdots\\A_{ijn}\end{pmatrix}.
$$

$$
C^m_{ij}=\sum_{\eta=1}^n g^{m\eta}A_{ij\eta}.
$$

**Gauss-C 方程的完整推导**

以纯矩阵推导。

再讲指标下降。

$1^\circ$ 向量的升标，$V^\alpha$（$\alpha=1,2$）。

$$
\binom{V_1}{V_2}=G\binom{V^1}{V_2}.
$$

$\displaystyle V_1=\sum_{\alpha=1}^2 g_{1\eta}V^\eta$，

即 $\displaystyle V_\alpha=\sum_{\eta=1}^2g_{\alpha\eta}V^\eta$。

对 $V_\alpha$，$\displaystyle\binom{V^1}{V_2}=G^{-1}\binom{V_1}{V_2}$。

$\displaystyle V^1=\sum_{\eta=1}^2 g^{1\eta}V_\eta$，

即 $\displaystyle V_\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta$。

### 第 33 页

#### 左栏

**应用到测地线**

曲面上 $r(u^1,u^2)$，$u^i(s)$ 为一个曲线。

对一族曲线，$[a,b]\times(-\varepsilon,\varepsilon)$〔右端上标注 $t$〕，

$u^\alpha(s,t)$，同样有

$$
L(c)=\int_a^b\sqrt{\sum g_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}}\,ds.
$$

$u^\alpha(s,t)=u^\alpha(s)+V^\alpha(s)$。

$V^\alpha$ 是 $s$ 的向量场。

直接套方程。

得第一变分为〔末尾交叉覆笔，按驻定条件读为零〕，

$$
\frac{d^2u^\beta}{ds^2}+\Gamma^\beta_{\gamma\delta}\frac{du^\gamma}{ds}\frac{du^\delta}{ds}=0.
$$

得出，测地线是最短线的必要不充分条件。

Frechet 导数〔下记“强导”〕。

Gateaux 导数〔下记“弱导数”〕。

#### 右栏

**2．对矩阵**　实际上是固定一个，升一个。

如 $\displaystyle (b_{\alpha\beta})=\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}$。

若要升第一个，就是 $b^\delta{}_\beta$。

$$
\begin{pmatrix}b^1{}_1&b^1{}_2\\ b^2{}_1&b^2{}_2\end{pmatrix}=G^{-1}\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}.
$$

对列向量改变的，所以 $\binom{b_{11}}{b_{21}}$ 右边是固定。

$G^{-1}\binom{b_{11}}{b_{21}}$，升动的那个。

$\displaystyle b^2{}_1=\sum_{\eta=1}^2g^{2\eta}b_{\eta1}$。

$\displaystyle b^\delta{}_\beta=\sum_{\eta=1}^2g^{\delta\eta}b_{\eta\beta}$，对固定 $\beta$。

对第二个指标 $b_\alpha{}^\delta$，

固定 $\alpha$，$(b_{\alpha1}\ b_{\alpha2})$，

做升指标，行向量。

$$
(V_1\ V_2)G^{-1}=(V^1\ V^2).
$$

$\displaystyle\sum_{\eta=1}^2 V_\eta g^{\eta1}=V^1$。

$\displaystyle\sum_{\eta=1}^2 V_{\alpha\eta}g^{\eta1}=b_\alpha{}^1$。

$\displaystyle\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta\beta}=b_\alpha{}^\beta$。

### 第 34 页

#### 左栏

**极小曲面方程**

〔图为四条弧围出的曲面片，左上、左下、下方和右上各有一尖角，下边向上凹，右边向左凹。〕

$z=u(x,y)$ 是一个曲面。

$$
A(u)=\iint_\Omega\sqrt{1+u_x^2+u_y^2}\,dx\,dy.
$$

若 $u$ 是一个极小曲面，且 $\partial\Omega=L$ 是不变，

$u_\varepsilon(x,y)=u(x,y)+\varepsilon\eta(x,y)$，

$\eta(\partial\Omega)=0$。

高维的分部积分 <span style="color:#c62828">（补）</span>

得

$$
(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0.
$$

与平均曲率的关系，$\Longleftrightarrow H=0$。

★ 变分法，研究高斯曲率。

取 $g_0$ 是度量。

$g=e^{2u}g_0$，〔由 $e^{2u}$ 斜箭指“共形因子”〕。

要求 $k$ 是常数，$\Rightarrow\ \Delta_0u-k_0+\lambda e^{2u}=0$。

得出方程，为临界的，可以得出利维尔泛函。

#### 右栏

**对矩阵的指标，升 1、2**

$b_{\alpha\beta}\nearrow\ \displaystyle b^\delta{}_\beta=\sum_{\eta=1}^2 g^{\delta\eta}b_{\eta\beta}$。

$\phantom{b_{\alpha\beta}}\searrow\ \displaystyle b_\alpha{}^\delta=\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta\delta}$。

〔蓝笔〕写对顺序再使升降。

升两个指标，$b^{uv}$，可以分别升。

$$
(b^{uv})=G^{-1}\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}G^{-1}.
$$

如 $\displaystyle b^{21}=G^{-1} b_2{}^1=\sum_{\eta=1}^2g^{2\eta}b_\eta{}^1$，

$\displaystyle=\sum_{\eta=1}^2g^{2\eta}b_\eta{}^1$。

$\displaystyle b_\eta{}^1=b_{\eta1}\cdot G^{-1}=\sum_{\xi=1}^2 b_{\eta\xi}g^{\xi1}$。

$$
b^{21}=\sum_{\eta=1}^2g^{2\eta}\sum_{\xi=1}^2b_{\eta\xi}g^{\xi1}
$$

$$
=\sum_{\eta=1}^2\sum_{\xi=1}^2 g^{2\eta}b_{\eta\xi}g^{\xi1}.
$$

则 $\displaystyle b^{uv}=\sum_{\eta,\xi=1}^2(g^{u\eta}b_{\eta\xi}g^{\xi v})$。

同样两个下降，$\displaystyle b_{uv}=\sum g_{u\eta}b^{\eta\xi}g_{\xi v}$。

### 第 35 页

#### 左栏

**描述力学**

$$
F(t,x,x')=m\frac{dx^2}{dt^2}.
$$

初值 $\begin{cases}\dot x(0)=x_0,\\x(0)=y_0.\end{cases}$

**拉格朗日表述**

〔左点 $p$、右点 $q$ 之间有上下两条弧线，下弧旁标 $x_i(t)$。〕

$$
J(x)=\int L(t,x,x')\,dt.
$$

〔积分式下方左箭向下，右箭从“牛二”上方向上指回积分式。〕

$$
mx''=-\nabla V=F\quad\text{（保守力）}.
$$

**例 2　麦克斯韦方程**

$E$ 电场，$B$ 磁场。

$E_i=E_i(t,x,y,z)$，

$B_j=B_j(t,x,y,z)$。

$$
\nabla\cdot E=\frac{\rho}{\varepsilon_0},
$$

$$
\nabla\times B=\mu_0j+\frac1{c^2}\frac{\partial E}{\partial t},
$$

$$
\nabla\cdot B
$$

$$
\nabla\times E+\frac{\partial B}{\partial t}=0.
$$

#### 右栏

固定 $F=(r_1,r_2,n)$。

$$
\partial_\beta r_\alpha=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
$$

$$
\partial_\beta n=-\sum_{\gamma=1}^2 b^\gamma{}_\beta r_\gamma.
$$

$\partial_\beta F=FA_\beta$，

$$
A_\beta=\begin{pmatrix}C_\beta&-P_\beta\\q_\beta^T&0\end{pmatrix}.
$$

$\partial_\beta F=FA_\beta$。

对可微矩阵有 $\partial_\gamma\partial_\beta=\partial_\beta\partial_\gamma$（对矩阵）。

$$
\partial_\gamma A_\beta+A_\gamma A_\beta=\partial_\beta A_\gamma+A_\beta A_\gamma.
$$

$$
A_\gamma=\begin{pmatrix}C_\gamma&-P_\gamma\\q_\gamma^T&0\end{pmatrix},
$$

$$
A_\beta=\begin{pmatrix}C_\beta&-P_\beta\\q_\beta^T&0\end{pmatrix}.
$$

$C_\beta=(\Gamma^\gamma_{\alpha\beta})$，

$q_\beta=\binom{b_{1\beta}}{b_{2\beta}}$，

$P_\beta=\binom{b^1{}_\beta}{b^2{}_\beta}$，由 $b_{1\beta}$ 与 $b_{2\beta}$ 下降指标求得。

代入就有 Gauss 方程矩阵版。

$$
\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma=P_\gamma q_\beta^T-P_\beta q_\gamma^T.
$$

是个 $2\times 2$ 的矩阵。

### 第 36 页

#### 左栏

**$\Gamma^\gamma_{\alpha\beta}$ 的物理意义**

〔圆内画一条下凹弧线，一条双向斜箭穿过圆的右上边界，向右上和左下分别伸出。〕$F$，受力沿法线方向。

或是内蕴二维不受力。

$$
F=m\vec a=m\frac{d^2r}{dt^2}.
$$

$F\perp\vec v$，$F\cdot\vec v=0$。

$(v^2)'=0$。

得 $|\vec v|=a$，此时 $t$ 与 $s$ 成比例。

$s=at$，由 Frenet，〔有下箭〕

则 $r''(t)$ 是主法向量，且 $F$ 是法向量。

Rem（是运动，有初速度）。

$m\vec a=F$。

$$
\frac Fm=-\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'.
$$

〔旁记〕背后是所受外力。

$\Gamma^\gamma_{\alpha\beta}\ne0\Longleftrightarrow$ 是外力。

#### 右栏

$$
\begin{pmatrix}\Gamma^1_{1\beta}&\Gamma^1_{2\beta}\\\Gamma^2_{1\beta}&\Gamma^2_{2\beta}\end{pmatrix}.
$$

看 $(11)$ 元素。

$$
\frac{\partial F^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\sum_{\eta=1}^2\Gamma^1_{\eta\gamma}\Gamma^\eta_{1\beta}
$$

$$
-\sum_{\eta=1}^2\Gamma^1_{\eta\beta}\Gamma^\eta_{1\gamma}.
$$

$$
\frac{\partial F^1_{1\beta}}{\partial u^\gamma}-\frac{\partial F^1_{2\gamma}}{\partial u^\beta}+\Gamma^1_{1\gamma}\Gamma^1_{1\beta}+\Gamma^1_{2\gamma}\Gamma^2_{1\beta}
$$

$$
-\Gamma^1_{1\beta}\Gamma^1_{1\gamma}-\Gamma^1_{2\beta}\Gamma^2_{1\gamma}
$$

$$
=R^1{}_{1\beta\gamma}.
$$

右边 $\displaystyle(P_\gamma q_\beta^T)_{11}-(P_\beta q_\gamma^T)_{11}$

$$
=b^1{}_\gamma b_{1\beta}-b_{1\gamma}b^1{}_\beta.
$$

下降 $\displaystyle\sum g^{1\eta}(b^\eta{}_\gamma b_{1\beta}-b^\eta{}_\beta b_{1\gamma})=b_{1\gamma}b_{1\beta}-b\ldots$〔纸边截断〕。

直接对 $R^1{}_{1\beta\gamma}$ 下降。

$R^1{}_{1\beta\gamma}$ 是 $r_1$ 方向分量，约定下降指标。

$$
\sum_{\eta=1}^2g_{1\eta}R^\eta{}_{1\beta\gamma}=R_{11\beta\gamma}.
$$

是矩阵 $K=GR^1{}_{1\beta\gamma}$ 中的 $(\delta,\alpha)$ 元，是反一下的。

### 第 37 页

#### 左栏

以 ① 二维空间看（内蕴弯曲），不受外力，反之是测地线，非直线。

② 二维当为欧氏平面，走一条非直线，

受外力 $F=\left(-m\sum\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'\right)$。

〔“外力”下有一箭头向左下指向“误以为。”〕

该力与 $m$ 无关，$\dfrac F{m_1}$ 与 $\dfrac F{m_2}$ 一样。

$g$ 引力质量 $m$，$a$ 是惯性质量。

$n$ 维测地线，即将 $\alpha,\beta,\gamma$ 换成 $1$ 至 $n$。

**$n$ 维闵可夫斯基空间**　$\mathbb R^n+$ 原点可移 $+$ 度量，

$$
\begin{pmatrix}-1&&&\\&1&&\\&&\ddots&\\&&&1\end{pmatrix}.
$$

〔左缘残式，续 p036 右栏〕$\,{}_{\beta}b_{1\gamma}$。

两向量，$(v-w)^T A(v-w)$，时空距离

$$
=-t^2+\sum_{i=1}^3 x_i^2.
$$

世界线 $(t,x(t),y(t),z(t))$。

位矢 $(t,a_1t,a_2t,a_3t)$。

若 $-t^2+\sum_{i=1}^3 x_i^2=0$，

若时空距离平方 $0=$〔疑 DG37a，斜长笔后接 $t$〕$\ \Rightarrow v=1$。

#### 右栏

$(\beta,\gamma)$ 是指〔句到此〕。

$(\delta,\alpha)$ 是曲率矩阵的坐标。

**解的充分性**

**1．特殊的 PDE 解法**

$$
\begin{cases}\dfrac{\partial Y}{\partial t}=A(t,s)Y,\\[4pt]\dfrac{\partial Y}{\partial s}=B(t,s)Y.\end{cases}
$$

$Y(t,s)\in\mathbb R^m$。

〔曲面片内两族弯曲网线，上行箭旁有 $s$，右行箭所在网线附近有 $t$。〕

固定 $s_0\ \Rightarrow\ \dfrac{dY}{dt}=A(t,s_0)Y$，

给定 $Y(t_0,s_0)=P_0$，

由 ODE 法解出 $Y(t,s_0)$，用处是下〔接 p038 左缘“步初值”〕。

对每一个固定的 $t$ 以 $Y(t,s_0)$ 为初值，

由 $B(t,s)$ 解出 $Y(t,s)$。

## 第 38–44 页

按各页栏序录入。〔图〕、〔边〕、〔承〕标示图像、边注与接缝，〔据文〕标示以邻行恢复的读法。图中重叠或极淡处保留局部图依据。

### 第 38 页

#### 左栏　光速与图

以 $C_{\text{光}}=1$。是推基，光速不变原理。洛仑兹度量，内蕴的度量。

〔图〕两条长曲线相交，由交点向上标 $X_u$，向右下标 $X_v$ 并划线，另有右上箭头。下部同一长线旁套画多圈，旁写 $(f\cos\theta,f\sin\theta,u)$〔据文〕，右上另有极淡的两行数字样笔迹。下图两条弯线旁有向右延展的轮廓，由交点向右上作一条黑直线。〔边〕左下短横，纸边“步初值”〔首字有缺，承上页右下“用处是下”〕。

#### 右栏　解的完备性续

〔承第 37 页右下〕

$$
F(t,s)=Y_t-A(t,s)Y.
$$

〔下箭头〕由第二步，$\forall$ 固定 $t$ 解的。

$$
F(t,s_0)=Y_t(t,s_0)-A(t,s_0)Y(t,s_0)=0.
$$

而这是系统相容性条件，由定义得出，是

$$
A_s-B_t+AB-BA=0.
$$

代入得 $F_s=BF\Rightarrow$ 有一个 $F=0$ 解。$F(t,s_0)=0$。

路线

1. 固定 $s=s_0$ 得 $Y(t,s_0)$，对这一个 $s$ 成立。
2. $\forall t\in\Omega$，以初值 $Y(t,s_0)$ 得 $Y(t,s)$，在 $t,s\in\widetilde\Omega$ 成立。〔图〕一条横基线右标 $s_0$，从六处各作向上箭头。
3. 验证满足方程 $Y_t$ 与 $Y_s$。对 $Y_s$，由 $Y_s=BY$ 得出，在 $\forall t\in S$〔原笔似 $S$〕。则两步。
4. 对 $Y_t=AY$，只有当 $s=s_0$ 成立。下将 $s_0$ 拓展到 $s$ 上。
5. 由相容性，$E_s=QS$，$E_s(t,s_0)=0$〔原记号形如是〕。
6. 由唯一性可以拓展。

因为只给了一个初值，只能从 $s_0$ 开始！

### 第 39 页

#### 左栏　与测地线有关的坐标系

〔图〕两族弯曲的坐标线，交会处成排标直角。箭头指向 $\Sigma$，测地线。$\Sigma_1$（不一定）。

$$
C:\begin{cases}u(s)\\v(s)\end{cases}
\qquad I=E\,du^2+G\,dv^2.
$$

（与 $u$ 的夹角 $\theta$，可算 $k_{C,\text{测地}}$ 的表达。）得

$$
k_{ug}=0=-\frac{1}{2\sqrt G}\frac{\partial\ln E}{\partial v}.
$$

$\Downarrow$ $E$ 与 $u$ 有关，故 $E(u)$。

将 $E$ 单位化，$d\widetilde u=\sqrt{E(u)}\,du$。

$$
\widetilde u=\int_{u_0}^u\sqrt{E(u)}\,du,\qquad \widetilde v=v,
$$
$$
I=d\widetilde u^2+\widetilde G(\widetilde u,\widetilde v)\,d\widetilde v^2.
$$

可得 Cor.　$\Sigma_1$ 中任两条截出弧长〔据图补读〕。

〔图〕两条近竖线属 $\Sigma_1$，左侧 $u=u_2$、右侧 $u_1=u$ 各用箭头标出。两条横线属 $\Sigma$，上、下向下标 $v_1,v_1'$。两段弧分别由花括号标 $L_1,L_2$。

$$
L_1=L_2,\qquad
\left.\int_{u_2}^{u_1}\sqrt I\right|_{\widetilde v=v_0}=u_2-u_1.
$$

#### 右栏　正交参数下的活动标架

$(\Gamma_{\xi\alpha\beta})\Rightarrow$ 固定 $\alpha\beta$。

$$
\begin{pmatrix}\Gamma^1_{\alpha\beta}\\ \Gamma^2_{\alpha\beta}\end{pmatrix}
=\begin{pmatrix}\Gamma_{1\alpha\beta}\\ \Gamma_{2\alpha\beta}\end{pmatrix}G^{-1},
\qquad
\Gamma^\xi_{\alpha\beta}=\sum_{\eta=1}^2\Gamma_{\eta\alpha\beta}g^{\eta\xi}.
$$

如有 $\Gamma^1_{11}=\dfrac1E\cdot\dfrac12E_u=\dfrac12\dfrac{\partial\log E}{\partial u}$。

$$
K=-\frac1{\sqrt{EG}}\left[
\left(\frac{(\sqrt E)_v}{\sqrt G}\right)_v+
\left(\frac{(\sqrt G)_u}{\sqrt E}\right)_u
\right].
$$

在曲线上取〔据文〕

$$
X\begin{cases}
\vec e_1=\dfrac{dr}{ds},\\
\vec e_2=e_3\times e_1,\\
e_3=\vec n(s).
\end{cases}
\qquad \vec X'(s)=A X(s),
$$
$$
A=\begin{pmatrix}0&k_g&k_n\\-k_g&0&\tau_0\\-k_n&-\tau_n&0\end{pmatrix}.
$$

〔原矩阵第二、三行的挠率下标分别形似 $0,n$。〕

### 第 40 页

#### 左栏　最短线与测地线

最短线不一定存在。

〔图〕一条黑直线上挖去一小圆点。其左右各有红点，上、下两条红弧分别绕过空点，连接这两个端点。

变分法，最短线 $\Rightarrow$ 测地线〔箭下补“存在”〕。

测地线（短）$\Rightarrow$ 最短线。

〔图〕$\Sigma$ 中由 $p$ 向右上到 $q$，下方粗弧 $C$ 旁记 $k_g=0$、$\widetilde v=0$，其上画稍弯曲的 $\widetilde C$，上下另有数条同向细线。

嵌入一个覆盖区域 $D$ 的 $\Sigma$ 测地线族，则 $pq$ 是最短线。

$$
\widetilde C:\begin{cases}\widetilde u(t)\\\widetilde v(t)\end{cases},
\qquad L(\widetilde C)=\int_p^q\left.\sqrt I\right|_{\widetilde C}\,dt.
$$

$\widetilde G_t>0$，分析。

$$
L(\widetilde C)\geq\int_0^\ell\left|\frac{du}{dt}\right|dt\geq L=C_{\text{测地}}.
$$

这是证明平面上直线最短。

#### 右栏　曲率、挠率与测地线方程

对 $k_n=\dfrac{de_1(s)}{ds}\cdot e_3=\dfrac{d^2r(s)}{ds^2}\cdot\vec n(s)=d^2r\cdot n$，是法曲率。

$k_g$ 为测地曲率，$\tau_g$ 为测地挠率。

$$
k_g=(r'(s),r''(s),\vec n(s)),\qquad
\tau_g=(r'(s),\vec n(s),\vec n'(s)).
$$

〔原红星及红字〕Rem. 正交等温参数下的测地线方程计算。

$$
r=(x^1,x^2),\quad (x^1(s),x^2(s))=\widetilde r(s),
$$
$$
(x^\gamma)''+\Gamma^\gamma_{ij}(x^i)'(x^j)'=0.
$$

$s$ 是弧长参量。

例 1　$I=v^2du^2+c^2dv^2$。

算 $g_{11}=v^2,\ g_{22}=c^2,\ g_{12}=0$，

$$
\Gamma^1_{12}=\sum_{\eta=1}^2g^{1\eta}\Gamma_{\eta12},
\qquad
\Gamma_{\eta12}=\frac12\left(
\frac{\partial g_{\eta1}}{\partial u^2}+
\frac{\partial g_{\eta2}}{\partial u^1}-
\frac{\partial g_{12}}{\partial u^\eta}
\right).
$$

### 第 41 页

#### 左栏　测地平行坐标系

一般区域 $D$ 不一定存在。足够小，可以。

测地平行坐标系。充分小邻域内，$k_g=0$。

〔图〕沿长曲线画一列向右的短弧，跨过旁边两根弧。根部有点，纵向标 $\Sigma_1$，横箭头旁标 $\Sigma$。局部存在，$\Sigma$ 作到真正的测地线族。两两正交就得到坐标系了。

$\Sigma$ 是测地线族。$\widetilde u=0$ 处，换元 $G(0,\widetilde v)=1$。

$$
G_u(0,v)=0.
$$

是有，一个点 $p$ 充分小邻域内，$p$ 对应 $u=0,\ v=0$，

$$
I=du^2+G(u,v)dv^2,\qquad
G(0,v)=1,\quad G_u(0,v)=0.
$$

〔第二次下标据文。由导数条件向上画箭头〕$u=0$ 轴是测地。

常曲率曲面。$K_{\rm Gauss}=0$ 加上测地平行坐标系下，$\swarrow$

$$
K=-\frac1{\sqrt G}(\sqrt G)_{uu}.
$$

#### 右栏　例 1 续

此处 $\dfrac{\partial g_{11}}{\partial u}=0$，$\dfrac{\partial g_{11}}{\partial v}=2v$，其余为 $0$。

$$
\Gamma^1_{12}=g^{1\eta}\Gamma_{\eta12},\qquad
\Gamma_{\eta12}=\frac12\left(
\frac{\partial g_{1\eta}}{\partial u^2}+
\frac{\partial g_{2\eta}}{\partial u^1}-
\frac{\partial g_{12}}{\partial u^\eta}
\right),
$$
$$
\Gamma_{112}=\frac12(2v)=v,\qquad
g^{11}=\frac1{v^2},\qquad \Gamma^1_{12}=\frac1v.
$$

由低指标对称，$\Gamma^1_{21}=\dfrac1v$。

$$
\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11},\qquad
\Gamma_{\eta11}=\frac12\left(
\frac{\partial g_{1\eta}}{\partial u^1}+
\frac{\partial g_{1\eta}}{\partial u^1}-
\frac{\partial g_{11}}{\partial u^\eta}
\right).
$$

$\eta=2$，

$$
\Gamma_{211}=\frac12\times(-2v)=-v,\qquad
\Gamma^2_{11}=g^{2\eta}=\frac1{c^2}\cdot(-v)=-\frac v{c^2}.
$$

〔原红字〕Rem. 记忆 $ds^2=E\,du^2+G\,dv^2$，

$$
\Gamma^1_{12}=\frac{E_v}{2E},\qquad
\Gamma^2_{11}=-\frac{E_v}{2G}.
$$

〔红字指标据上方同两项恢复。〕

### 第 42 页

#### 左栏　常曲率曲面续

得 $(\sqrt G)_{uu}+K\sqrt G=0$。

解 $u$ 的线性微分方程，用特征方程代算，得 $\sqrt G$ 的表达式，代入初始条件，确认参数。

有 $I$ 三种〔负曲率的根号据文〕

$$
I=\begin{cases}
du^2+\cos^2(\sqrt K\,u)\,dv^2,&K>0,\\
du^2+dv^2,&K=0,\\
du^2+\cosh^2(\sqrt{-K}\,u)\,dv^2,&K<0.
\end{cases}
$$

有常高斯曲率的任意曲面在局部上能保长映射。

#### 左栏　法坐标系

normal coordinate

指数映射 $\exp_p:T_pS\to S$。

$\forall p$，〔图〕一段弯曲弧下记 $p$，上记 $\gamma(s)$，唯一测地线。

$$
\gamma(s)=\gamma(s,v),\qquad v=\gamma'(0).
$$

固定 $v$，

$$
\gamma(\lambda t;v)=\gamma(t;\lambda v).
$$

可以定义 $\exp_p(v)=\gamma(1;v)$。

〔图〕曲面片内从 $p$ 分两路，一支箭头斜向右上标 $v$，一支沿曲面向右标 $\gamma(1)$。

#### 右栏　例 1 续及可展曲面

代入

$$
\begin{cases}
u''+\dfrac{2v'}v u'=0\ \Rightarrow\ (u'v^2)'=0,\\
v''-\dfrac{v}{c^2}(u')^2=0.
\end{cases}
$$

2. 可展曲面，将直线还原。

如 $I=v^2du^2+c^2dv^2$。$\rho=cv,\ \theta=\dfrac uc$，变换

$$
d\rho^2+\rho^2d\theta^2,\qquad \theta\in[0,2\pi/c).
$$

$u$ 对应的角度 $[0,2\pi)$。

对一般的 $Ax+By+C=0$，

$$
A\rho\cos\theta+B\rho\sin\theta+C=0,\qquad
\rho\sin(\theta-\theta_0)=p.
$$

表示极坐标的。〔下箭头〕回去后参数限制，$v\sin(\dfrac uc+C_1)-C_2$。

$$
L=v\sin\left(\frac uc+C_1\right)=C_2.
$$

$r\circ L=\widetilde r$ 是测地线。

3. 等温坐标

$$
ds^2=\lambda(u,v)(du^2+dv^2).
$$

### 第 43 页

#### 左栏　指数映射与法坐标

所有方向参数均变为 $1$。

〔图〕上方斜平面 $T_pS$ 内有一实点，点外围一不规则波浪状轮廓。由此斜向左下作箭头，写 $\exp$，再一个向左下的箭头。下方画弯曲面片，里面一圈小轮廓，中央向外作多条辐线。

切空间上 $(v^1,v^2)$。

〔图〕从 $p$ 引出两弧，上弧斜向右上止于一点，旁记 $\exp(v_2)$，下弧向右下至另一点，旁记 $\exp v_1$。

〔图，原红黑两色〕左上有红色平面网格，四纵三横，内加一直角与右箭头。下方黑线勾球和弧线，上部叠画红色弯曲网格，箭头沿横弧向右，另沿中央纵弧向下和右缘斜向下。

法坐标下，经过 $p$ 点的参数线。测地线是 $t$ 线性函数。因为 $\exp$，用定义域里的标记测地线。

还可以 $\Gamma^\alpha_{\beta\gamma}(p)=0$。

将 $I=\underline{1}$，归零后〔末短语近读，见局部图〕。

#### 右栏　求和

注意，测地线

$$
(x^\alpha)''+\Gamma^\alpha_{ij}(x^i)'(x^j)'=0.
$$

是求和。

$$
(u^1)''+\Gamma^1_{11}((u^1)')^2+2\Gamma^1_{12}(u^1)'(u^2)'+\Gamma^1_{22}((u^2)')^2
$$
$$
(u^2)''+\Gamma^2_{11}((u^1)')^2+2\Gamma^1_{12}(u^1)'(u^2)'+\Gamma^2_{22}((u^2)')^2
$$

〔展开行指标沿首式排齐。第二行混合项上标形似 $1$。两行末未见等号。〕

### 第 44 页

#### 左栏　法坐标续与测地极坐标

则 $\forall p$，从法坐标之下，度量的二阶导有几何意义。

测地极坐标。仍从 $\exp$ 来。

$$
v^1=s\cos\theta,\qquad v^2=s\sin\theta.
$$

球面坐标

1. 标准球坐标（测地极坐标）
2. 测地平行坐标
3. 球极投影的等温坐标
4. 其他

测地圆。$T_p\Sigma\to$ 中圆 $\to$ 由 $\exp$ 过去的测地圆。

〔图〕斜置的不规则闭合轮廓，右下有一处凹入，内有五条细线在近中心处交叉，右上两线之间标 $s$。

测地圆和 $s$ 测地线正交。
