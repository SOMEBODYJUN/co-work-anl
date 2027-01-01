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
