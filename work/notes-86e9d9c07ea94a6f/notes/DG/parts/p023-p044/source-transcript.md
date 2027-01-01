# 微分几何，物理页 23–44：保真转写（进行中）

原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`。以下依每页先左栏后右栏记录；蓝、红指原笔颜色。`DG-B-pNNN-XX` 是本页来源单元。第 22 页仅作接缝参照，不重复纳入正文。未提供对应旧稿。

## 物理第 23 页

### 左栏

**DG-B-p023-01** 找有常数的高斯曲率。为正：封闭凸回旋面；例如图示上窄下宽的曲面。$H=0$，极小曲面问题；图示四角翘起的曲面。同胚边界，故面积极小。[原句字形见 `images/p023/r11.jpg`，图形见同区。]

**DG-B-p023-02** 高斯—博内定理；球面、环面两图，下方分别标 $0$、$1$。度量、正定值：球面度量，$2K=0$，欧氏度量，$K<0$ 双曲度量。[原图首项“高斯—博内定理”与后面简写之间的逻辑联系待全稿复核；此处不替原稿改写。]

**DG-B-p023-03** `5 活动标架曲面论`。记号：$(r(u,v),r_u,r_v,n)$，箭头指向 $r(u^1,u^2)$；$r_a=\partial r/\partial u^a$。Einstein 求和约定：$\sum a_i b_i=a_i b^i$（末式上下指标依原图，见来源记录）。

### 右栏（蓝笔接第 22 页的证明）

**DG-B-p023-04** 由 $n_u$ 与 $r_u,r_v$ 也为 $0$，则 $n_u=n_v=0$。[红笔] Rem：证明 $v$、$u$ 固定时化为一元 $(u_1,v_1),(u_2,v_2)$；$f(u_1,v_1)=f(u_2,v_1)=f(u_2,v_2)$ 即可。[蓝笔] $d(r\cdot n)=dr\cdot n+r\,dn=dr\cdot n=0$；$(r\cdot n)$ 是常量，$(r-r_0)\cdot\vec n=0$。

**DG-B-p023-05** (2) proof：任意固定 $u,v$，$\mathrm{II}=c\,\mathrm I$，所以
$$
dr\cdot(dn+c\,dr)=0
=dr\cdot\bigl((n_u+c r_u)du+(n_v+c r_v)dv\bigr).
$$
以红笔在括号下标 $a,b$。展开得到 $(r_u\cdot a)du^2+(r_u\cdot b+r_v\cdot a)du,dv+(r_v\cdot b)dv^2=0$，于是 $r_u\cdot a=0$，$r_v\cdot b=0$。又 $r_u\cdot b=r_u\cdot n_v+c,r_u\cdot r_v$，类似 $r_u\cdot n_v=r_v\cdot n_u$，得 $r_u\cdot b=r_v\cdot a$；故 $r_u\cdot b=0=r_v\cdot a$。由于 $n\cdot a=n\cdot b=0$，得 $a=b=0$，即 $n_u=-c r_u$，$n_v=-c r_v$。[蓝笔原推导止于此；接第 24 页右栏。]

## 物理第 24 页

### 左栏

**DG-B-p024-01** $C=AB$，$C_{ij}=\sum_{k=1}^{n}A_{ik}B_{kj}$，$C^i{}_j=A^i{}_k B^k{}_j$。哑指标。

**DG-B-p024-02** $\mathrm I=g_{\alpha\beta}du^\alpha du^\beta$，$\mathrm{II}=b_{\alpha\beta}du^\alpha du^\beta$；$g_{\alpha\beta}$ 有逆矩阵，记为 $g^{\alpha\beta}$。以 $r_u,r_v,n$ 为基，则可表示
$$
\frac{\partial r_\alpha}{\partial u^\beta}=\Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n,
\qquad
\frac{\partial n}{\partial u^\beta}=D^\gamma_\beta r_\gamma+D_\beta n.
$$
$\Gamma$ 下方标“克氏”。$C_{\alpha\beta}$ 是 $\mathrm{II}$。$D^\gamma_\beta=-b^\gamma_\beta=-\mathrm{II}^{-1}$（末项照原图笔迹留存，数学订正见复习稿）；指标上升、内积 $g_{\alpha\beta}$。

**DG-B-p024-03** $X=(x_1,\ldots,x_n)^T=(X^\alpha)$ 向量；指标下降：用度量进行指标下降 $X_\alpha=g_{\alpha\beta}X^\beta=(X_1,X_2)$；用 $g^{\alpha\beta}$ 提升指标。同步提升 $b_{\alpha\beta}$，$g^{\beta\xi}g^{\alpha\eta}b_{\alpha\beta}=b^{\xi\eta}$。

### 右栏

**DG-B-p024-04** [蓝笔，续第 23 页] 再得 $n_{uv}=-(c_v r_u+c r_{uv})$，$n_{vu}=-(c_u r_v+c r_{vu})$，得 $c_vr_u-c_ur_v=0$，故 $c_u=c_v=0$。则得 $dn=-c,dr$，$d(n+cr)=0$，故 $n+cr=cr_0$，得 $(r-r_0)=-\frac1c n$，$|r-r_0|=1/|c|$。主曲率：$k_n$ 的极大极小值。

**DG-B-p024-05** 补充：向量空间线性变换。定义：$f,g$ 都是双型，$f$ 正定；记 $f$ 为 $\langle\cdot,\cdot\rangle$，存在 $A$，使 $\langle Av,w\rangle=\langle v,Aw\rangle$，使 $g(v,w)=f(Av,w)$。取一组基 $[e_1,\ldots,e_n]$，任取 $X=(x_1,\ldots,x_n)$、$Y=(y_1,\ldots,y_n)$。设 $g=XCY^T$，$f=XBY^T$，$B$ 正定对称；$g(v,w)=XCB^{-1}BY^T=(XCB^{-1})BY^T$，$A=CB^{-1}$；下略，$A$ 是 $f$-自伴，$f(Av,w)=f(v,Aw)$。[矩阵排列按原图，见 `images/p024/r32.jpg`；行/列约定需与坐标一致。]

## 物理第 25 页

### 左栏

**DG-B-p025-01** 线性上下指标。Def：内积诱导出 $V$ 到 $V^*$ 的正规同构。$v\in V$，$g_v(w)=(v,w)$，$g_v\in V^*$。$g_{\alpha\beta}$ 指的是 $X^\beta\mapsto X_\alpha$、$v\mapsto g_v$。写出 $V$ 与 $V^*$ 之间对应的坐标表示。对偶定义；[红笔] 问题：指标。

**DG-B-p025-02** $\Gamma^\gamma_{\alpha\beta}$ 为 $g_{\alpha\beta}$ Christoffel 记号。

**DG-B-p025-03** `5.2 曲面第一基本形式`：由 $\mathrm I,\mathrm{II}$ 去找唯一曲面。`5.3 曲面论基本定理`：$P(x,y),Q(x,y)$，找 $f(x,y)$，Weingarten 映射；$\partial f/\partial x=P$，$\partial f/\partial y=Q$。需确保奇点。[红笔] `知. green 公式`。[末行续第 26 页。]

### 右栏

**DG-B-p025-04** 由此对 $\mathrm I(X,Y)$、$\mathrm{II}(X,Y)$；$\mathrm{II}(v,w)=\mathrm I(Sv,w)$，$S$ 是自伴的。$k_n=\mathrm{II}(v,v)/\mathrm I(v,v)$；$S=\mathrm I^{-1}\mathrm{II}$ 代表矩阵。

**DG-B-p025-05** 由 $S$ 的对称性，存在一组 $(v_1,\ldots,v_n)$ 正交归一（原图另写 $x_1,\ldots,x_n$），使 $v=\sum_{i=1}^n x_i v_i$ 且有 $f(v_i,v_j)=\delta_{ij}$。于是 $f(v,v)=\sum x_i^2$，$f(Sv,v)=\sum_i\lambda_i x_i^2$，$g(v,v)/f(v,v)=\frac{\sum_i\lambda_i x_i^2}{\sum_i x_i^2}$。所以最大值 $\lambda_1$，对应方向是 $\ker(A-\lambda_1 I)$ 的特征向量；最小值 $\lambda_n$。[红笔旁注] 可在 $v_1,\ldots,v_n$ 下的 $B=I$，方便运算。

**DG-B-p025-06** Weingarten 映射：$\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$；$-(r_X,n_Y)=(W(X),r_Y)=-(r_Y,n_X)$，末行 $\mathrm{II}(X,Y)=-(r_X,n_Y)=$，未完，接第 26 页右栏。[原图末行保留未完等号。]

## 物理第 26 页

**DG-B-p026-01** 顶行：$\dfrac{\partial y^i}{\partial x^a}=f^i_a(x^1,\ldots,x^n,y^1,\ldots,y^n)$。对于曲面论，对应于 $b^\beta_\alpha,\Gamma^\sigma_{\alpha\beta},C^\delta_\alpha$ 如何变；红色空心圆旁写“推导 $\widetilde\Gamma^\delta_{\alpha\beta}$”。

**DG-B-p026-02** 存在性条件：已知 $r_1,r_2,n,n_1,n_2$，得 $r$ 与 $n$；由求解顺序，Riemann 记号 $R^\delta_{\alpha\beta\gamma}$；由两个路径得相等。大括号列 Gauss 方程、Codazzi 方程。条件、边界条件需相容；方程有对称性。详细推导：（一个方向如何化简指标）。[右栏无正文，页末空白。]

## 物理第 27 页

### 左栏

**DG-B-p027-01** $b_{11}b_{22}-(b_{12})^2=R_{1212}=$ 高斯曲率。列三件事：① $R_{\alpha\beta\gamma\delta}$ 的内蕴意义；② Gauss 方程说明内在与外在的关系；③ $\Gamma^\alpha_{\beta\gamma}$ 的内蕴性。

**DG-B-p027-02** `Gauss 定理`：$\det W=\det(\mathrm I^{-1}\mathrm{II})=K_{\mathrm{Gauss}}=\det\mathrm{II}/\det\mathrm I$；$K_g=R_{1212}/\det\mathrm I$，只依赖第一基本形式。高斯绝妙定理：$K_g$ 是保持变换下的不变量。设坐标系 $(u,v)$，$R_{1212}=$（原笔停在等号）。[蓝笔] proof：取等温坐标时 $\mathrm I=\lambda^2(du^2+dv^2)$，$K=-\lambda^{-2}(\partial_u^2+\partial_v^2)\ln\lambda$。

**DG-B-p027-03** 无脐点曲面是否可有的光滑等距变形？$K=0$。[蓝笔] proof 选设 $(u,v)$…… Cor（无脐点）$K=0\Longleftrightarrow$ 等温？[原笔此处连接符号与词组在 `r31`，尚需二读。] 但是不等于 $0$ 时，$K_g$ 一样不能有局部……；但若 $K_g$ 一样、内蕴距离相等，则可成……。[原行字迹与未完句保持原图定位，不把疑义补成定理。]

### 右栏

**DG-B-p027-04** 推导活动标架的方程：
$$
\frac{\partial r_\alpha}{\partial u^\beta}=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n,
\qquad
\frac{\partial n}{\partial u^\beta}=\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma+D_\beta n.
$$
下求 $\Gamma^\delta_{\alpha\beta},C_{\alpha\beta},D^\delta_\beta,D_\beta$。① 同 $n$，则 $C_{\alpha\beta}=\frac{\partial r_\alpha}{\partial u^\beta}\cdot n=b_{\alpha\beta}$；$b_{11}=L=r_{11}\cdot n$，类似 $M=b_{12}$、$N=b_{22}$。

**DG-B-p027-05** ② $D_\beta=\partial_\beta n\cdot n=\partial_\beta(n\cdot n)=0$。[红笔下划线旁注“微分技巧”。] ③ $\partial_\beta n\cdot r_\xi=\sum_{\gamma=1}^2 D^\gamma_\beta r_\gamma\cdot r_\xi$；记 $r_\gamma\cdot r_\xi=g_{\gamma\xi}$，为第一基本形式。由于 $n\cdot r_\xi=0$，得到 $b_{\beta\xi}=\partial_\beta n\cdot r_\xi$（此处原稿符号如此；下一页续以负号求 $D$）；$\sum_{\gamma=1}^2D^\gamma_\beta g_{\gamma\xi}=-b_{\beta\xi}$。已知 $\mathrm I,\mathrm{II}$ 时，续第 28 页右栏。

## 物理第 28 页

### 左栏

**DG-B-p028-01** “所以事先证明 高斯定理 不得已，用高斯曲率。”结论：$\mathrm{II}\ne0$；内蕴方面：与平面不等距；在外在曲面，内在与平面一样；用测地线理解平行移动。Gauss–Bonnet 公式、基本特征 $K_g$。$K=0$：圆柱（平面等距）、锥体（同层）；$K>0$，$K$ 为常值（球面）；$K<0$，$K$ 为常值（双曲几何）。旁边大括号记“外在：动机；内蕴：路径”。

**DG-B-p028-02** `6.1 测地线`：① 测地曲率为 $0$；② 最短曲线；③ 切向量沿曲线平行移动。图：曲面上点 $p$、切面、法向 $n$ 与夹角 $\beta$、曲线的切向方向；底式 $k_n=k\cos\theta$（图上两种角标见源图）。

### 右栏

**DG-B-p028-03** 逆矩阵：$g_{\alpha\beta}$，逆为 $g^{\delta\xi}$；$\sum_{\xi=1}^2 g^{\delta\xi}g_{\xi q}=\sum_{\xi=1}^2g_{\xi q}g^{\delta\xi}$。将 $D^\gamma_\beta$ 组成矩阵 $D$。由 $\sum_\gamma D^\gamma_\beta g_{\gamma\xi}=-b_{\beta\xi}$，乘 $g^{\xi q}$ 得 $D^q_\beta=-\sum_{\xi=1}^2b_{\beta\xi}g^{\xi q}$；类比 $D^\gamma_\beta=-\sum_\xi b_{\beta\xi}g^{\xi\gamma}$。将 $\sum_\xi b_{\beta\xi}g^{\xi\gamma}$ 记作 $b^\gamma_\beta$。

**DG-B-p028-04** [原红笔] Rem 升降指标。[原蓝笔] $G=(g_{ij})$；给定 $v^1,v^2$，定义 $w_1,w_2$，$w_i=\sum_{j=1}^2g_{ij}v^j$；$v^i$ 由 $(g_{ij})$ 降指标得到 $v_i$，同样有 $v_1,v_2$，定义 $v^i=\sum_{j=1}^2g^{ij}v_j$。[原红笔] 注意 $g$ 的记 $v_i^{(g)}$。则 $\sum_{\xi=1}^2g^{\gamma\xi}b_{\beta\xi}$ 是 $b$ 的混合型系数 $b^\gamma_\beta$。末行 $b^\gamma_\beta$；续下一页。

## 物理第 29 页

### 左栏

**DG-B-p029-01** 承前页：取 $k\sin\theta$：测地曲率，内蕴，定义是曲线在曲面上的弯曲程度。曲面参数 $(u^1,u^2)$；在正交参数网上，图中曲线 $C$ 与网格相交。$\theta(s)$ 是 $C$ 与 $u$ [坐标线] 的夹角；[旁注] 计算示公式。[“$u$”后两字笔形见 `r11`，不据此增添定义。]

**DG-B-p029-02** 同学有以曲线是测地线为例：$k_{g1}=-\dfrac{1}{2\sqrt G}\dfrac{\partial\log E}{\partial v}$。定义 $k_g=0\Rightarrow$ 测地线；最短路时不一定……，则直线 [后接一行] 曲线 $\Rightarrow$ 测地线。[原稿该段语序跳跃，未替换为证明。]

**DG-B-p029-03** 测地线 iff 主方向[?]，或是直线（$\vec n=\pm\vec\beta$）。图画球面、过点 $p$ 的大圆弧及两支方向箭头；下方写“经线是测地线，纬线不是”。[“iff”后一词难辨，以图定位。]

### 右栏

**DG-B-p029-04** 在一组非正交基变化的过程，如何从内积反推各项。eg 在 $e_1,e_2$ 不正交时，$V=\lambda^1e_1+\lambda^2e_2$；若正交，得 $V\cdot e_1=\lambda^1$，但不正交，则
$$
\binom{V\cdot e_1}{V\cdot e_2}=
\begin{pmatrix}e_1\cdot e_1&e_2\cdot e_1\\e_1\cdot e_2&e_2\cdot e_2\end{pmatrix}
\binom{\lambda^1}{\lambda^2},\quad G=\text{Gram 矩阵};
$$
由逆矩阵 $G^{-1}$ 可反取坐标。

**DG-B-p029-05** 进一步考虑随时间变化的 $e_1(t),e_2(t)$，得 $e_1'(t)=A_1^1e_1(t)+A_1^2e_2$。同将 $e_1'$ 与 $e_1,e_2$ 作内积成列，$\binom{e_1'\cdot e_1}{e_1'\cdot e_2}=G\binom{A_1^1}{A_1^2}$，于是系数列为 $G^{-1}\binom{e_1'\cdot e_1}{e_1'\cdot e_2}$。结尾：在已知 $\mathrm I,\mathrm{II}$ 下求 $r_\alpha,r_\beta,n$ 的相关导数和标架的 $D$；由已知 $n_\alpha\cdot r_\xi=-b_{\alpha\xi}$。[原行含速记，下一页续算。]

## 物理第 30 页

### 左栏

**DG-B-p030-01** 由变分求导法。$u^1,u^2$ 得 $k=0$；测地线方程：
$$\frac{d^2u^\gamma}{ds^2}+\Gamma^\gamma_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}=0.$$
可以作为平面的直线；引入多元的常微分方程。微分方程过程：$\dfrac{dx_i}{dt}=\sum_{j=1}^n a_{ij}(t)x_j$，给定初始值。

**DG-B-p030-02** 而一阶非线性，只有局部存在唯一；有局部的微小测地线，得出一条无自交的测地线。eg $S=k^2/0$ [末项原笔像 0；语义未判]；下画一条线与三个空心圆，蓝笔两侧圆圈和“不是”字样。[源图 `r31`。]

### 右栏

**DG-B-p030-03** 得到 $\binom{n_1r_1}{n_1r_2}=\mathrm I\binom{D_1^1}{D_1^2}=-\binom{b_{11}}{b_{12}}$，故 $\binom{D_1^1}{D_1^2}=-\mathrm I^{-1}\binom{b_{11}}{b_{12}}$。[这里的 $\mathrm I^{-1}$ 为第一基本形式矩阵的逆。]

**DG-B-p030-04** 对 $b^1_2$ 的推算与列式形式为 [原句略简]；给 $\beta=1,2$，$n_\beta\cdot r_\alpha=\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma\cdot r_\alpha$，$r_\alpha,r_\beta$ 因为 $G$ 成 $1,2$；
$$
\binom{n_\beta r_1}{n_\beta r_2}=
\begin{pmatrix}r_1r_1&r_1r_2\\r_1r_2&r_2r_2\end{pmatrix}
\binom{D_\beta^1}{D_\beta^2}=-\binom{b_{\beta1}}{b_{\beta2}},
\qquad D^\alpha_\beta=-\sum_{\eta=1}^2g^{\alpha\eta}b_{\beta\eta}.
$$
由升降指标 $b^\alpha_\beta=-D^\alpha_\beta$；$n_\beta=\sum_{\alpha=1}^2 b_\beta^\alpha r_\alpha$ [末行原稿未写负号，照录]。下面求 $\Gamma_{\alpha\beta}$，由只用 $g_{\alpha\beta},b_{\alpha\beta}$ 表示，即若不知道 $r_{\alpha\beta}$ 具体的…… [句止于页底]。

## 物理第 31 页

### 左栏

**DG-B-p031-01** eg 球面经线 / 子午线…… [球面图两幅：上图大圆和不同经线汇于极点，右题“无限多条此类”；下图一条小弧]；“多少小圆，不一样”。变分法：无穷维空间的极值问题，泛函的极值问题。方向导数链式规则，例 $\frac{d}{dt}f(x+tv)$、$\sum_{i=1}^n(\partial f/\partial x_i)v_i$；方向导数来自不同维元，在 $C^\infty$ 空间中的一般泛函 $F(f(x))$，$\left.\frac{d}{dt}F(f(x)+tu(x))\right|_{t=0}$。

### 右栏

**DG-B-p031-02** lemma 由 Gram 矩阵的导数推出其标量系数。$V$ 是带内积的线性空间，设 $e_1(u),\ldots,e_n(u)$ 是线性无关，$u=(u^1,\ldots,u^n)$，$G_{ij}=e_i\cdot e_j$。已知 $\partial_kG_{ij}=\partial_k(e_i\cdot e_j)$，已知 $\partial_je_i=\partial_ie_j$（对应 $r_{\alpha\beta}=r_{\beta\alpha}$）。令 $\partial_je_i\cdot e_k=A_{kij}$，由对称性 $A_{kij}=A_{kji}$；则
$$A_{kij}=\tfrac12(\partial_jG_{ik}+\partial_iG_{jk}-\partial_kG_{ij}),$$
并重写 $\partial_je_i\cdot e_k=\tfrac12[\partial_j(e_i\cdot e_k)+\partial_i(e_j\cdot e_k)-\partial_k(e_i\cdot e_j)]$。蓝笔 proof 展开 $\partial_jG_{ik}$ 等三个乘积项，红笔勾改消去交叉项，结尾“由对称性代入”。

**DG-B-p031-03** 最后已知系数：$\partial_je_i=\sum_{m=1}^n C_{ij}^m e_m$，$A_{kij}=\sum_{m=1}^n C_{ij}^m(e_m\cdot e_k)$。[接第 32 页的 Gram 逆矩阵求 $C$。]

## 物理第 32 页

### 左栏

**DG-B-p032-01** $F(f,f')\Rightarrow \left.\frac{dF(f+tu,f'+tu')}{dt}\right|_{t=0}$。特别在控制问题方程：$J(y)=\int_{x_1}^{x_2}L(x,y(x),y'(x))\,dx$；$\eta(x)$ 为扰动，$\eta(x_1)=\eta(x_2)=0$，记 $Y(x)=y(x)+\varepsilon\eta(x)$，驻点变量要求 $\left.dJ/d\varepsilon\right|_{\varepsilon=0}=0$，得 $\int(\partial L/\partial y\,\eta+\partial L/\partial y'\,\eta')dx=0$。分部积分得
$$\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}\right)\eta(x)dx=0,$$
不论取何 $\eta$，故 $\partial L/\partial y-(d/dx)(\partial L/\partial y')=0$。[原式中扰动字母在数行似写 $\eta$，前一行的 $y(x_1)=y(x_2)=0$ 照原笔，不能作为一般端点条件。]

### 右栏

**DG-B-p032-02** 承上 $A_{kij}=\sum_{m=1}^nC_{ij}^mG_{mk}$，以列向量写 $A=G C$、$C=G^{-1}A$，即 $C_{ij}^m=\sum_{\eta=1}^n g^{m\eta}A_{ij\eta}$。标题“Gauss–C 方程的完备推导”，以此矩阵推导；再讲指标下降。$1^\circ$ 向量的指标：$V^a$（$a=1,2$），$\binom{V_1}{V_2}=G\binom{V^1}{V^2}$，$V_i=\sum_{\eta=1}^2g_{i\eta}V^\eta$；即 $V_a=\sum_{\eta=1}^2g_{a\eta}V^\eta$。对 $V_a$，$\binom{V^1}{V^2}=G^{-1}\binom{V_1}{V_2}$，$V^i=\sum g^{i\eta}V_\eta$。[末行续第 33 页。]
