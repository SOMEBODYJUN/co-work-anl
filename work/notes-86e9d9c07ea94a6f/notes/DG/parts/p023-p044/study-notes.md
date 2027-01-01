# 微分几何 · 物理第 23–44 页复习稿

原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`。由三段实际独立首读成果按页序汇合；每段的逐项行号、疑字依据与计算记录仍以对应 `agents/rebuild-*/` 原文件为准。此为 B 页段首轮稿，整份二读和终审由协调者安排。

页段目录： [23–30](#第-2330-页) · [31–37](#第-3137-页) · [38–44](#第-3844-页)。各段下有原作者的细目。

## 第 23–30 页

黑字保留原文、原注和图示关系。红字标记原稿明确留待完成的位置。中性编号指向辨读记录。蓝色信息框给出补证、订正或新增解释。

### 目录

- [[#一　从两基本形式判定平面与球面]]
- [[#二　活动标架、度量与指标]]
- [[#三　自伴随变换、主方向与主曲率]]
- [[#四　如何由内积求标架的导数]]
- [[#五　换坐标、相容条件与曲面基本定理]]
- [[#六　高斯曲率与内在几何]]
- [[#七　常曲率、极小曲面与亏格]]
- [[#八　测地曲率、测地线与初值问题]]
- [[#九　用测地极坐标比较两个常曲率曲面]]

### 一　从两基本形式判定平面与球面

> [!info] 接题与约定
> 接第 22 页练习，设 $r(u,v)$ 是连通域上的光滑正则曲面，$n$ 是单位法向量。把 $dr(X)$ 简写为 $r_X$，$n_X=dn(X)$。度量 $\mathrm I(X,Y)=r_X\cdot r_Y$ 正定。微分 $n\cdot r_i=0$ 得
> $$
> b_{ij}=n\cdot r_{ij}=-r_i\cdot n_j=b_{ji},\qquad\mathrm{II}(X,Y)=b_{ij}X^iY^j.
> $$
> 故 $\mathrm{II}(X,X)=-dr(X)\cdot dn(X)$。下文重复出现的一上一下指标默求和，曲面坐标取 $1,2$。这里的 $r_0$ 在两道题分别指平面上一点和球心。

> [!info] 练习一　第二基本形式恒为零
> 若 $\mathrm{II}=0$，则 $L=M=N=0$。对单位法向量求导得 $n\cdot n_i=0$，故 $n_u,n_v$ 都是切向量。上式还给出它们与两个切基向量的四个内积都为零。

由 $n_u$ 与 $r_u,r_v$ 也为 $0$，则 $n_u=n_v=0$。

Rem　证明，$v$ 或 $u$ 固定时化为一元。$(u_1,v_1)$，$(u_2,v_2)$。 $f(u_1,v_1)=f(u_2,v_1)=f(u_2,v_2)$ 即可。

$d(r\cdot n)=dr\cdot n+r\cdot dn=dr\cdot n=0$。 $(r\cdot n)$ 是常值，$(r-r_0)\cdot\vec n_0=0$。

> [!info] 补证　两段折线的适用范围
> 先在小矩形内取两点。沿固定 $v$ 的横线用 $f_u=0$，沿固定 $u$ 的竖线用 $f_v=0$，得到原注等式。连通域用相交小矩形把局部常值接起来。对 $n$ 的三个分量应用这一步得 $n=n_0$，再对 $r\cdot n_0$ 应用一次，即得平面方程。

> [!info] 练习二　第二基本形式处处正比于第一基本形式
> 先允许 $c=c(u,v)$。判断曲面何时落在球面上，关键在于先证 $dn=-c\,dr$，再证 $c$ 为常数。

（2）proof　任意固定 $u,v$，$\mathrm{II}=c\mathrm I$。 $\Rightarrow dr\cdot(dn+c\,dr)=0$。

$=dr\cdot(n_u\,du+n_v\,dv+c\,r_u\,du+r_v\,dv)$。 $=dn\cdot\big(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+r_v)}_{b}\,dv\big)$。两组下画红线，标 $a,b$。

> [!info] 订正　按微分展开核对两组系数
> 原稿连续两次在 $r_v$ 前漏写 $c$，分组行首因子也要从 $dn$ 改为 $dr$。应取
> $$
> a=n_u+c r_u,\qquad b=n_v+c r_v,\qquad dr\cdot(a\,du+b\,dv)=0.
> $$
> 把旧写法 $b=n_v+r_v$ 代入页末结论得到 $(1-c)r_v$，不能恒为零。

展开得
$$
(r_u\cdot a)\,du^2+(r_u\cdot b+r_v\cdot a)\,du\,dv+(r_v\cdot b)\,dv^2=0.
$$
得 $r_u\cdot a=0,\ r_v\cdot b=0$。

另 $r_u\cdot b=r_u\cdot n_v+c\,r_u\cdot r_v$。 依 $r_u\cdot n_v=r_v\cdot n_u$，得 $r_u\cdot b=r_v\cdot a$。 得 $r_u\cdot b=0=r_v\cdot a$。

而由 $n\cdot a,\ n\cdot b$ 由计算 $=0$，得 $a=b=0$。 得 $n_u=-c\,r_u,\quad n_v=-c\,r_v$。

> [!info] 补证　为什么两个向量都消失
> 二次式对所有 $du,dv$ 为零。分别代入 $(1,0),(0,1),(1,1)$ 确定纯项和混合项都为零。对称性给 $r_u\cdot b=r_v\cdot a$，而两项之和为零，故各为零。再由 $n\cdot n_i=n\cdot r_i=0$，$a,b$ 分别与 $r_u,r_v,n$ 全部正交。

再得 $n_{uv}=-(c_vr_u+c\,r_{uv})$，$n_{vu}=-(c_ur_v+c\,r_{vu})$。 得 $c_vr_u-c_ur_v=0$，则 $c_u=c_v=0$。

则得 $dn=-c\,dr$，$d(n+cr)=0$。 $\exists\vec r_0$ s.t. $n+cr=cr_0$。 得 $(r-r_0)=-\dfrac1c n$，$|r-r_0|=\dfrac1{|c|}$。

> [!info] 补证　除以常数以前先分情况
> 因为 $r_u,r_v$ 线性无关，$c_u=c_v=0$，故 $c$ 在连通域上为常数。$c=0$ 时即练习一。$c\ne0$ 时 $n+cr$ 是常向量，除以 $c$ 得球心，半径为 $1/|c|$。结论首先是平面片或球面片。反过来球面上 $n=\pm(r-r_0)/R$，于是 $c=\mp1/R$，取相反法向量只改变 $c$ 的符号。

### 二　活动标架、度量与指标

5　活动标架建立曲面论 记号 $(r(u,v),r_u,r_v,n)$。 向下的箭头指到 $r(u^1,u^2)$。 $r_a=\dfrac{\partial r}{\partial u_a}$。 Einstein 求和约定，$\sum a_i b_i=a_i b^i$。

$C=AB$。 $C^i_j=\displaystyle\sum_{k=1}^n A_{ik}B_{kj}$。 $C^i_j=A^i_kB^k_j$。 哑指标。

> [!info] 订正　自由指标与哑指标
> 把曲面参数写成 $u^1=u,u^2=v$ 时，$r_a=\partial r/\partial u^a$。缩并写成 $\sum_i a_i b^i=a_i b^i$。$C^i_j=A^i_kB^k_j$ 保留自由指标 $i,j$，求和用 $k$。普通矩阵分量都写成下标时应同时把左端写成 $C_{ij}$。

$\mathrm I=g_{\alpha\beta}\,du^\alpha du^\beta$。 $\mathrm{II}=b_{\alpha\beta}\,du^\alpha du^\beta$。 $g_{\alpha\beta}$ 有逆矩阵，记为 $g^{\alpha\beta}$。

内积 $g_{\alpha\beta}$。 $X=\begin{pmatrix}x_1\\ \vdots\\ x^n\end{pmatrix}=(X^\alpha)$，向量。 指标下降，用度量进行指标下降。 $X_\alpha=g_{\alpha\beta}X^\beta$，下接 $=(X_1\ X_2)$。

用 $g^{\alpha\beta}$ 提升指标。 同时提升 $b_{\alpha\beta\gamma}g^{\beta\xi}g^{\gamma\eta}=b_\alpha{}^{\xi\eta}$。

坐标上下本质。 Def　内积诱导出 $V$ 到 $V^*$ 的正则同构。 $v\in V$，$g_v(w)=(v,w)$，$g_v\in V^*$。

$g_{\alpha\beta}$ 指的是 $X^\beta\longrightarrow X_\alpha$，$\vec v\longrightarrow g_v$，导出 $V$ 与 $V^*$ 之间对应的坐标表示。 对前文。 回看，指标。

> [!info] 解释　把向量对应到线性泛函
> 在固定点令度量矩阵 $G_0=(g_{\alpha\beta})=(r_\alpha\cdot r_\beta)$，其逆是 $(g^{\alpha\beta})$。任取非零坐标列 $x$，$x^TG_0x=\|\sum x^\alpha r_\alpha\|^2>0$，故矩阵可逆。$v\mapsto g_v$ 的核只有零向量，因为 $g_v(v)=0$ 迫使 $v=0$。有限维下两边维数相同，故为同构。向量坐标统一写作 $x^1,\ldots,x^n$，对偶坐标满足 $x_\alpha=g_{\alpha\beta}x^\beta$。每升一个指标就把对应的槽与逆度量缩并一次。

Rem　升降指标。 $G=(g_{ij})$。 $v^1,v^2$。 定义 $w_1,w_2$，$w_i=\sum_{i=1}^2 g_{ij}v^j$。

$v^i$ 由 $(g_{ij})$ 降指标得到 $v_i$。 同样有 $v_1,v_2$，定义 $u^i=\sum_{i=1}^2 g^{ij}v_i$。 依赖于 $g$ 的，记 $v_i^{(g)}$。

则 $\sum_{\xi=1}^2 g^{\xi\gamma}b_{\beta\xi}={}$ 「上升的是 $b$ 的求和位置」，$b^\gamma_\beta$。

> [!info] 订正　固定的是输出位置
> 固定 $i$，降指标为 $w_i=\sum_{j=1}^2g_{ij}v^j$，升指标为 $u^i=\sum_{j=1}^2g^{ij}v_j$。原稿第二式末因子与求和号下标都要配合修改。反算得 $\sum_{j,k}g^{ij}g_{jk}v^k=\sum_k\delta^i_kv^k=v^i$。若更换度量，写 $v_i^{(g)}$ 可避免混淆。

### 三　自伴随变换、主方向与主曲率

主曲率，$k_n$ 的极大、极小值。 补充，自伴随线性变换。 定义，$f,g$ 都是二次型，$f$ 正定。

记 $f$ 为 $\langle\, ,\,\rangle$，$\exists$ 一个 $A$ s.t. $A$ 是自伴变换，即 $\forall v,w\in V$，$\langle Av,w\rangle=\langle v,Aw\rangle$，s.t. $g(v,w)=f(Av,w)$。旁列 $v,A,w$。

取一组基 $[e_1,\ldots,e_n]$。 任取 $X=(x_1,\ldots,x_n)$，$Y=(y_1,\ldots,y_n)$。 设 $g=XCY^T$，$f=XBY^T$。 $B$ 正定对称。

$g(v,w)=XCB^{-1}BY=(XCB^{-1})BY$。 $A=CB^{-1}$。 下证 $A$ 是 $f(Av,w)=f(v,Aw)$。

> [!info] 补证与订正　行坐标与列坐标
> 实二次型 $q$ 所指的对称双线性型由 $(q(v+w)-q(v)-q(w))/2$ 给出。设 $B,C$ 分别表示 $f,g$，其中 $B$ 正定。原稿按行坐标计算时，两处 $BY$ 应写成 $BY^T$。若 $Av$ 的坐标是 $XA$，则
> $$
> XCY^T=XCB^{-1}BY^T,\qquad A=CB^{-1},\qquad AB=C=BA^T.
> $$
> 所以 $f(Av,w)=XABY^T=XB A^T Y^T=f(v,Aw)$。若另有 $A'$，对每个 $w$ 都有 $f((A-A')v,w)=0$，取 $w=(A-A')v$ 得唯一性。列坐标下的矩阵为 $A^T=B^{-1}C$，下一页用这种约定。

由此对 $\mathrm I(X,Y),\mathrm{II}(X,Y)$，$\mathrm{II}(v,w)=\mathrm I(Sv,w)$，$S$ 是自伴的。 $k_n=\dfrac{\mathrm{II}(v,v)}{\mathrm I(v,v)}$。 $S=\mathrm I^{-1}\mathrm{II}$，代表矩阵。

由 $S$ 自伴，$f$ 下 $\exists(v_1,\ldots,v_n)$ 正交归一。 基下写 $\lambda_1,\ldots,\lambda_n$。 s.t. $v=\sum_{i=1}^n x_i v_i$。

> [!info] 补证　为什么可以选正交归一特征基
> 在 $f(v,v)=1$ 的紧椭球上取 $g(v,v)$ 最大值点 $v_1$。沿任意 $f$ 垂直方向 $w$，将 $v_1+tw$ 重新单位化，在 $t=0$ 求导得 $2f(Av_1,w)=0$，故 $Av_1=\lambda_1v_1$。自伴性使 $v_1^\perp$ 不变，因 $f(Aw,v_1)=\lambda_1 f(w,v_1)=0$。在该正交补内重复，按 $\lambda_1\ge\cdots\ge\lambda_n$ 排列。

有 $f$ 正交归一，即 $f(v_i,v_j)=\delta_{ij}$，$f(v,v)=\sum_{i=1}^n x_i^2$。
$$
f\left(\sum_{i=1}^n x_iv_i,\sum_{i=1}^n x_iv_i\right)=\sum_{j=1}^n\sum_{i=1}^n x_ix_j f(v_i,v_j)=\sum_{i=1}^n x_i^2.
$$

则 $\dfrac{g(v,v)}{f(v,v)}=\dfrac{f(Av,v)}{f(v,v)}$ $=\dfrac{f(\sum_{i=1}^n\lambda_i x_i v_i,\sum_{i=1}^n x_i v_i)}{\sum x_i^2}$

$=\dfrac{\sum\lambda_i x_i x_j f(v_i,v_j)}{\sum x_i^2}$ $=\dfrac{\sum_{i=1}^n\lambda_i x_i^2}{\sum x_i^2}$。

则 $\max=\lambda_1$。 对应方向是 Pencil $(A,B)$ 的特征值。 $\min=\lambda_n$。 可见 $f$ 在 $v_1,\ldots,v_n$ 下的 $B=I$，为标准正交基。

> [!info] 订正　矩阵束的方向与数值
> 商中 $v\ne0$，中间一行分子为 $\sum_{i,j}\lambda_i x_i x_j f(v_i,v_j)$。正交归一性留下 $\sum_i\lambda_i x_i^2$。各 $\lambda_i$ 的权重 $x_i^2/\sum_j x_j^2$ 非负且和为一，所以极值就是两端的特征值，取等的向量在相应特征子空间内。按上面约定，矩阵束是 $C-\lambda B$，特征方向由 $(C-\lambda B)x=0,\ x\ne0$ 给出，特征值解 $\det(C-\lambda B)=0$。原记 Pencil $(A,B)$ 若沿用，$A$ 此处应专指分子矩阵。两主曲率相同时，每个非零切向量都是主方向。

Weigarten 映射 $\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$。 $-\langle r_X,n_Y\rangle=\langle W(r_X),r_Y\rangle=-\langle r_Y,n_X\rangle$。

$\mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle={}$ <span style="color:#c62828">〔原式止于等号〕</span>

> [!info] 补齐　Weingarten 映射
> 由 $r_X\cdot n=0$ 及二阶偏导可交换，有
> $$
> \mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle=-\langle n_X,r_Y\rangle=\langle W(r_X),r_Y\rangle,\qquad W(r_X)=-n_X.
> $$
> 这里用 $dr$ 识别参数方向与切向量。$n_X$ 垂直于 $n$，因而也在切平面内。由上节唯一性，$W=S$，列坐标矩阵是 $\mathrm I^{-1}\mathrm{II}$。原题头 Weigarten 通常拼作 Weingarten。

### 四　如何由内积求标架的导数

在一个非正交、会变化的基底里，如何从内积反推系数？ eg. 在 $e_1,e_2$ 不正交，$v=x^1e_1+x^2e_2$。 若 $e_1,e_2$ 正交，得 $v\cdot e_1=x^1$。 但不正交，得出

$$
\binom{v\cdot e_1}{v\cdot e_2}=\begin{pmatrix}e_1\cdot e_1&e_2\cdot e_1\\ e_1\cdot e_2&e_2\cdot e_2\end{pmatrix}\binom{x^1}{x^2}.
$$
$G=$ Gram 矩阵。 则真实坐标 $=G^{-1}\cdot$ 内积，读取了。

> [!info] 订正　正交基也要除以长度平方
> 固定向量 $e_i$，对 $v=\sum x^je_j$ 做内积得到 $p_i=\sum_j(e_i\cdot e_j)x^j$。独立性保证 Gram 矩阵可逆，故 $x=G^{-1}p$。若基仅正交，则 $x^1=(v\cdot e_1)/(e_1\cdot e_1)$。例如 $e_1=(2,0),v=e_1$，内积是 $4$，坐标是 $1$。

进一步若标架是移动的 $e_1(t),e_2(t)$，得 $e'_1(t)=A^1_1e_1(t)+A^2_1e_2$。 同样 $e'_1\cdot e_1=A^1_1(e_1\cdot e_1)+A^2_1(e_2\cdot e_1)$，左括号并列第二式，$e'_1\cdot e_2=A^1_1(e_1\cdot e_2)+A^2_1(e_2\cdot e_2)$。

$$
\binom{e'_1\cdot e_1}{e'_1\cdot e_2}=G\binom{A^1_1}{A^2_1},
$$
$$
\binom{A^1_1}{A^2_1}=G^{-1}\binom{e'_1\cdot e_1}{e'_1\cdot e_2}.
$$

> [!info] 解释　移动基与投影
> 在固定二维空间内，任一时刻都能按上式反解 $e'_1$ 的两个系数。若二维平面在三维空间中移动，两个内积只确定切向投影，还要再求法向分量。曲面标架为此补入 $n$。

以 $r_1,r_2,n$ 为基，则可以表示
$$
\frac{\partial r_\alpha}{\partial u^\beta}=\Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n.
$$
$\Gamma^\gamma_{\alpha\beta}r_\gamma$ 下方画线，注「求和」。
$$
\frac{\partial n}{\partial u^\beta}=D^\gamma_\beta r_\gamma+D_\beta\cdot n.
$$

$C_{\alpha\beta}$ 是 $\mathrm{II}$。 $D^\gamma_\beta=-b^\gamma_\beta=\mathrm{II}^{-1}$。 指标，下、上。

$\Gamma^\gamma_{\alpha\beta}$ 为 $g_{\alpha\beta}$ 的 Christoffel 记号。

> [!info] 订正　需要求逆的是第一基本形式
> 采用列坐标，$D=(D^\gamma_\beta)$，$B_0=(b_{\alpha\beta})$。由 $n_\beta\cdot r_\xi=-b_{\beta\xi}$ 得 $G_0D=-B_0$，故 $D=-G_0^{-1}B_0$。原稿末尾的 $\mathrm{II}^{-1}$ 一般不存在，例如平面上 $B_0=0$，$D=0$ 仍处处有定义。

推导活动标架细节 左大括号合并以下两式。

$$
\frac{\partial r_\alpha}{\partial u^\beta}=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}\vec r_\gamma+C_{\alpha\beta}\vec n,
$$
$$
\frac{\partial n}{\partial u^\beta}=\sum_{\gamma=1}^2 D^\gamma_\beta r_\gamma+D_\beta\vec n.
$$
下求 $\Gamma^\gamma_{\alpha\beta}, C_{\alpha\beta},D^\gamma_\beta,D_\beta$。

① 同乘 $\vec n$，则 $C_{\alpha\beta}=\dfrac{\partial r_\alpha}{\partial u^\beta}\cdot\vec n=b_{\alpha\beta}$。 $b_{11}=L=r_{11}\cdot n$。 类似 $M=b_{21}-b_{12}$，$b_{22}=N$。（两项间是一横。） 得 $\mathrm{II}$。

> [!info] 订正　混合系数
> 由 $r_{12}=r_{21}$ 得 $M=b_{21}=b_{12}$。若把原来的一横当减号就会得到 $M\equiv0$。例如 $r=(u,v,uv)$ 在原点取朝上的法向量，$r_{12}=n=(0,0,1)$，故 $M=1$。

② $D_\beta=\dfrac{\partial n}{\partial u^\beta}\cdot\vec n=\dfrac{\partial(n\cdot n)}{2\partial u^\beta}=0$。 两中间式下有红线，旁注「配凑技巧」。

$\xi$ 是 $1,2$。
$$
\frac{\partial n}{\partial u^\beta}\cdot\vec r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma\cdot r_\xi.
$$
记 $r_\gamma\cdot r_\xi=g_{\gamma\xi}$ 为第一基本量。

由于 $n\cdot r_\xi=0$，求导，得 $b_{\beta\xi}=-\dfrac{\partial n}{\partial u^\beta}\cdot r_\xi$。 $\sum_{\gamma=1}^2 D^\gamma_\beta g_{\gamma\xi}=-b_{\beta\xi}$。 已知 $\mathrm I,\mathrm{II}$ 时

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

向下箭头旁写「等价于」。 $D^\gamma_\beta=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$。 将 $\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$ 记作 $b^\gamma_\beta$。

> [!info] 解释　消去一个求和号
> 固定 $\beta$，内积方程正好有两行。乘 $g^{\xi a}$ 后对 $\xi$ 求和，利用 $\sum_\xi g_{\gamma\xi}g^{\xi a}=\delta_\gamma^a$，得到 $D_\beta^a=-b_\beta{}^a$。再乘 $g_{a\mu}$ 求和即还原 $-b_{\beta\mu}$，也核定了负号。

综上就是在已知 $\mathrm I,\mathrm{II}$ 下求 3 个等式未知量的看法，已知在 $\mathbb R^3$ 下 $(e_1,e_2,e_3)$，$r_\alpha,r_\beta,r_{\alpha\beta},n$ 的坐标。 如求 $D^\gamma_\beta$，用向量 $r_\xi$ 做内积，由已知 $n_\alpha\cdot r_\xi=-b_{\alpha\xi}$。

得到了
$$
\binom{n_1r_1}{n_2r_2}=\mathrm I\cdot\binom{D^1_1}{D^2_1}=-\binom{b_{11}}{b_{12}}.
$$
$$
\binom{D^1_1}{D^1_2}=-\mathrm I^{-1}\binom{b_{11}}{b_{12}}.
$$
用直观的理解，上升下降，$\mathrm I^{-1}\binom{b_{11}}{b_{12}}$。

> [!info] 订正　保持同一列的下指标固定
> 求 $n_1$ 的两个系数时，先与 $r_1$、再与 $r_2$ 点乘。原首式的 $n_2r_2$ 应为 $n_1\cdot r_2$，求逆行的 $D^1_2$ 应为 $D^2_1$。同页的一般式取 $\beta=1$ 可反查这两处。

写成指标形式为 $n_\beta\cdot r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta\cdot r_\gamma\cdot r_\xi$，$\beta$ 固定，$\xi$ 取 $1,2$。

$$
\binom{n_\beta r_1}{n_\beta r_2}=\begin{pmatrix}r_1\cdot r_1&r_1\cdot r_2\\r_1\cdot r_2&r_2\cdot r_2\end{pmatrix}\binom{D_\beta^1}{D_\beta^2}=-\binom{b_{\beta1}}{b_{\beta2}}.
$$
$$
\binom{D_\beta^1}{D_\beta^2}=-\mathrm I^{-1}\binom{b_{\beta1}}{b_{\beta2}}.
$$

$D_\beta^a=-\sum_{\eta=1}^2 g^{a\eta}b_{\beta\eta}$。 由升降指标，$b_\beta{}^a=D_\beta{}^a$。 $n_\beta=\sum_{a=1}^2 b_\beta{}^a r_a$。

> [!info] 订正　升指标本身不带负号
> $b_\beta{}^a=g^{a\eta}b_{\beta\eta}$，因此末两行应写为
> $$
> b_\beta{}^a=-D_\beta{}^a,\qquad n_\beta=-\sum_{a=1}^2 b_\beta{}^a r_a.
> $$
> 反算 $n_\beta\cdot r_\xi=-b_{\beta\xi}$。球面外法向量 $n=r/R$ 给 $b=-G_0/R$，于是 $n_\beta=r_\beta/R$，与直接求导相符。

下面推论 $\Gamma_{\alpha\beta}$，也只用 $g_{\alpha\beta},b_{\xi\eta}$ 表示，即若并不知道 $r_{\alpha\beta}$ 具体的，

> [!info] 补证　只用度量确定 Christoffel 记号
> 把 $r_{\alpha\beta}\cdot r_\xi$ 写作 $\Gamma_{\alpha\beta,\xi}$。对 $g_{\alpha\xi}=r_\alpha\cdot r_\xi$ 求导，得 $\partial_\beta g_{\alpha\xi}=\Gamma_{\alpha\beta,\xi}+\Gamma_{\xi\beta,\alpha}$。互换 $\alpha,\beta$ 加一次，再减去 $\partial_\xi g_{\alpha\beta}$，利用下两指标对称，余下 $2\Gamma_{\alpha\beta,\xi}$。故
> $$
> \Gamma^\gamma_{\alpha\beta}=\tfrac12g^{\gamma\xi}(\partial_\beta g_{\alpha\xi}+\partial_\alpha g_{\beta\xi}-\partial_\xi g_{\alpha\beta}).
> $$
> 这一项仅需 $\mathrm I$ 的一阶导数和逆矩阵。$\mathrm{II}$ 另给法向分量。沿坐标方向求切向量场的普通导数并投影回切平面，得到协变导数 $\nabla_\beta$，有 $\nabla_\beta r_\alpha=\Gamma^\gamma_{\alpha\beta}r_\gamma$。

### 五　换坐标、相容条件与曲面基本定理

对于基变换，对引入的 $b_\alpha^\beta,\ \Gamma^\sigma_{\alpha\beta},\ C_\alpha^\delta$，如何变？ 左边有一个红色空圈。 <span style="color:#c62828">推导</span> $\widetilde\Gamma^\gamma_{\alpha\beta}$。

> [!info] 补推　带波浪号的 Christoffel 记号
> 设旧参数 $u^i=u^i(\tilde u)$，记 $J^i_a=\partial u^i/\partial\tilde u^a$，$P^c_k=\partial\tilde u^c/\partial u^k$，$P=J^{-1}$。保持同一法向量，$\tilde r_a=J^i_a r_i$，再求导有
> $$
> \tilde r_{ab}=\big(\partial_{\tilde b}J^k_a+J^i_aJ^j_b\Gamma^k_{ij}\big)r_k+J^i_aJ^j_b b_{ij}n.
> $$
> 比较两种基底的切向分量，得到
> $$
> \widetilde\Gamma^c_{ab}=P^c_k\left(J^i_aJ^j_b\Gamma^k_{ij}+\frac{\partial^2 u^k}{\partial\tilde u^a\partial\tilde u^b}\right).
> $$
> $g,b$ 的两个下指标各乘一个 $J$，故 $\tilde b_a{}^c=P^c_k b_i{}^kJ^i_a$。若 $C$ 表示一上一下的张量，按同式变换。若指原分解的 $C_{ij}=b_{ij}$，则用两下标规则。反向求导 $PJ=1$ 得 $(\partial P)J+P(\partial J)=0$，恰好消去再换回来时的非齐次项。

5.2　曲面唯一性定理 下由 $\mathrm I,\mathrm{II}$ 去找唯一曲面。 5.3　曲面论基本方程

$P(x,y),Q(x,y)$，找 $f(x,y)$，$\dfrac{\partial f}{\partial x}=P,\quad\dfrac{\partial f}{\partial y}=Q$。 需排除有奇点。 复习，Green 公式。

> [!info] 复习　何时由偏导得到函数
> 若 $P,Q$ 连续可微，$df=P\,dx+Q\,dy$ 必有 $P_y=Q_x$。在小矩形取
> $$
> f(x,y)=c+\int_{x_0}^x P(t,y_0)\,dt+\int_{y_0}^y Q(x,t)\,dt.
> $$
> 对 $y$ 求导即为 $Q$。对 $x$ 求导得 $P(x,y_0)+\int_{y_0}^y P_y(x,t)\,dt=P(x,y)$。Green 公式给正向简单闭曲线 $\partial D$ 上的积分 $\oint_{\partial D}P\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dx\,dy$。在单连通域上可以用闭路收缩推广到全域。穿孔平面上 $(-y\,dx+x\,dy)/(x^2+y^2)$ 的交叉偏导相等，但沿单位圆积分为 $2\pi$，故不能只看域内是否逐点光滑。

$$
\frac{\partial y^i}{\partial x^a}=f_a^i(x^1,\ldots,x^m,y^1,\ldots,y^n).
$$

> [!info] 解释　复合函数的相容条件
> 令 $\mathcal D_a=\partial_{x^a}+\sum_i f_a^i\partial_{y^i}$。沿解对 $f_a^i(x,y(x))$ 关于 $x^b$ 求导，得到 $\mathcal D_b f_a^i$，交换顺序要求 $\mathcal D_b f_a^i=\mathcal D_a f_b^i$。以下把这个检验用于标架方程。

存在性条件 已知 $r_1,r_2,n_1,n_2$，得 $r$ 与 $n$。 由求导顺序无关。 Riemann 记号，$R^\delta_{\alpha\beta\gamma}$。

则由两个混合偏导相等，左大括号上列 Gauss 方程，下列 Codazzi 方程。 条件，要求混合偏导相等，方程有对称性。 详细推导（一个方向如何化简指标）。

> [!info] 补证　交换两次求导
> 记 $R(\partial_\beta,\partial_\gamma)=\nabla_\beta\nabla_\gamma-\nabla_\gamma\nabla_\beta$，令 $R^\delta_{\alpha\beta\gamma}$ 为它作用于 $\partial_\alpha$ 的第 $\delta$ 个分量。下标全降时规定 $R_{i j k l}=g_{i\delta}R^\delta_{jkl}$。把 $\partial_\gamma r_\alpha=\Gamma^\eta_{\alpha\gamma}r_\eta+b_{\alpha\gamma}n$ 再对 $\beta$ 求导，切、法向分量分别是
> $$
> \begin{aligned}T^\delta_{\beta\gamma}&=\partial_\beta\Gamma^\delta_{\alpha\gamma}+\Gamma^\eta_{\alpha\gamma}\Gamma^\delta_{\eta\beta}-b_{\alpha\gamma}b_\beta{}^\delta,\\N_{\beta\gamma}&=\partial_\beta b_{\alpha\gamma}+\Gamma^\eta_{\alpha\gamma}b_{\eta\beta}.\end{aligned}
> $$
> 从各式减去交换 $\beta,\gamma$ 后的式子，第一式前两项的差正是 $R^\delta_{\alpha\beta\gamma}$。移项降指标得 Gauss 方程，第二式用 $\Gamma^\eta_{\beta\gamma}=\Gamma^\eta_{\gamma\beta}$ 补上抵消的一项得 Codazzi 方程。
> $$
> \begin{aligned}R_{i\alpha\beta\gamma}&=b_{i\beta}b_{\alpha\gamma}-b_{i\gamma}b_{\alpha\beta},\\\nabla_\beta b_{\alpha\gamma}&=\nabla_\gamma b_{\alpha\beta},\\\nabla_\beta b_{\alpha\gamma}&=\partial_\beta b_{\alpha\gamma}-\Gamma^\eta_{\alpha\beta}b_{\eta\gamma}-\Gamma^\eta_{\gamma\beta}b_{\alpha\eta}.\end{aligned}
> $$
> 在法向量方程中交换两次偏导，切向部分是 Codazzi 升一指标，法向差是 $-b_\gamma{}^i b_{i\beta}+b_\beta{}^i b_{i\gamma}=0$，因为 $B_0G_0^{-1}B_0$ 对称。

> [!info] 补证　局部存在及唯一性
> 给定光滑正定 $G_0$ 和对称 $B_0$，由上式生成 $\Gamma,b_i{}^j$。以三列 $F=(r_1,r_2,n)$ 组成标架，置
> $$
> A_i=\begin{pmatrix}\Gamma^1_{1i}&\Gamma^1_{2i}&-b_i{}^1\\\Gamma^2_{1i}&\Gamma^2_{2i}&-b_i{}^2\\b_{1i}&b_{2i}&0\end{pmatrix},\qquad\partial_i F=F A_i.
> $$
> 上一框的相容性即 $\partial_1 A_2-\partial_2 A_1+A_1A_2-A_2A_1=0$。在矩形底边解第一组线性常微分方程，再沿每根竖线解第二组。误差 $Z=\partial_1F-FA_1$ 满足 $\partial_2Z=ZA_2$，底边 $Z=0$，故全域 $Z=0$。这里线性初值问题可由连续系数的积分方程在短区间作压缩映射，再逐段延拓，唯一性由同一估计得出。
>
> 取起始标架满足 $F^TF=\operatorname{diag}(G_0,1)$。两边都满足 $\partial_i H=A_i^TH+HA_i$，右边的度量块由 Christoffel 公式验证，交叉块由 $G_0(b_i{}^j)_j=(b_{ki})_k$ 消去，故始终相等。$\partial_1r_2=\partial_2r_1$ 由对称性得到，逐分量积分即可恢复 $r$。另一组初始标架与第一组相差一个固定正交矩阵，位置相差平移，解的唯一性把这层关系保持到全片。若同时固定标架定向，正交矩阵取行列式 $+1$。在单连通域上沿路径逐片延拓，同伦可分割为上述小矩形，绕每个矩形返回相同解，因而结果与路径无关。

### 六　高斯曲率与内在几何

$b_{11}b_{22}-(b_{12})^2=R_{1212}=$ 黎曼曲率。 ① $R_{\alpha\beta\gamma\delta}$ 的几何意义。 ② Gauss 方程几何，内在与外在的关系。 ③ $\Gamma^\alpha_{\beta\gamma}$ 的几何。

Gauss 定理 $\det W=(\mathrm I^{-1}\mathrm{II})=k_{\rm gauss}=\dfrac{\det\mathrm{II}}{\det\mathrm I}$。 $k_g=\dfrac{R_{1212}}{\det\mathrm I}$，只依赖第 I 基本形式。 高斯绝妙定理 $k_g$ 是保长变换下的不变量。

> [!info] 订正与解释　高斯绝妙定理
> $\Gamma$ 描述基向量导数的切向分量，$R$ 衡量沿两个坐标方向先后协变求导的差。Gauss 方程把这种内在的量写成外在的第二基本形式的组合。用 $(i,\alpha,\beta,\gamma)=(1,2,1,2)$ 得
> $$
> R_{1212}=b_{11}b_{22}-b_{12}^2,\qquad K=\det W=\det(\mathrm I^{-1}\mathrm{II})=\frac{R_{1212}}{\det\mathrm I}.
> $$
> 原式矩阵前少一个行列式号。本页和下一页前部的 $k_g$ 表高斯曲率，以下补证用 $K$。测地线一节的 $k_g$ 另指测地曲率。局部等距把度量拉回原度量，在对应坐标下 $g,\Gamma,R$ 的表达式逐项相同，故 $K$ 不变。

正交坐标表示的 $(u,v)$，$R_{1212}={}$。 <span style="color:#c62828">proof〔原等号与证明待续〕</span>

> [!info] 补证　正交坐标的曲率公式
> 写 $\mathrm I=A^2du^2+B^2dv^2$，$A,B>0$。令 $e_1=r_u/A,e_2=r_v/B$，记 $\nabla e_1=\omega e_2$，由正交归一性 $\nabla e_2=-\omega e_1$。取 $\partial_v(Ae_1)=\partial_u(Be_2)$ 的切向分量，分别比较 $e_1,e_2$，得 $A_v=-B\omega(\partial_u)$ 与 $A\omega(\partial_v)=B_u$。因此
> $$
> \omega=-\frac{A_v}{B}\,du+\frac{B_u}{A}\,dv,\qquad R(\partial_u,\partial_v)e_2=-d\omega(\partial_u,\partial_v)e_1.
> $$
> 最后一个等式来自两次展开协变导数，沿 $e_2$ 的两项相消。两侧分别配上 $r_v=B e_2,r_u=A e_1$ 得
> $$
> R_{1212}=-AB\left[\partial_u\!\left(\frac{B_u}{A}\right)+\partial_v\!\left(\frac{A_v}{B}\right)\right].
> $$

取等温坐标时，$\mathrm I=\lambda^2(du^2+dv^2)$，$K=-\dfrac{1}{\lambda^2}\left(\dfrac{\partial^2}{\partial u^2}+\dfrac{\partial^2}{\partial v^2}\right)\ln\lambda$。（式末又有一右括号。）

> [!info] 验算　等温特例
> 代 $A=B=\lambda>0$，有 $B_u/A=(\log\lambda)_u$、$A_v/B=(\log\lambda)_v$。除以 $\det\mathrm I=\lambda^4$，便得原稿的等温坐标公式，式末多出的右括号可略。

无脐点，曲面是可展的充要条件是 $K\equiv0$。 <span style="color:#c62828">proof　选设</span> $(u,v)$ ……

> [!info] 补证　无脐点曲面局部可展
> 这里用可沿直母线保持切平面的直纹曲面这一含义。$K=0$ 且无脐点时，两个不同主曲率为 $0,h$，$h\ne0$。可局部选择单位主标架 $e_1,e_2$，$W e_1=0,W e_2=h e_2$。取 $e_1$ 的积分曲线为 $u$ 线，再取一条横截曲线定 $v$。Codazzi 给 $(\nabla_{e_1}W)e_2=(\nabla_{e_2}W)e_1$。两边与 $e_1$ 作内积，得到 $h\langle\nabla_{e_1}e_2,e_1\rangle=0$，故 $\nabla_{e_1}e_1=0$。普通导数的法向分量也为 $\mathrm{II}(e_1,e_1)=0$，所以这些单位速曲线是空间直线。又 $dn(e_1)=0$，一条母线上法向量恒定。反过来若切平面沿母线不变，则 $dn$ 的核含该方向，$\det W=0$。

Cor　（无脐点）$K\equiv0\Longleftrightarrow$ 与平面等距。 但是不等于 $0$ 时，$k_g$ 一样不能有等距。 但若 $k_g$ 一样且是常值下，就可以建立。

> [!info] 订正　「不能有」的逻辑范围
> 一般情形不能只凭 $K$ 的值相同保证等距。若曲率是同一个常数，可以证明局部等距。证明安排在测地线初值问题之后。

> [!info] 补证　零曲率与局部平面度量
> 取局部正交归一标架。在任意坐标下同样展开协变导数得 $d\omega=-K\,dA$，其中 $dA$ 为定向面积形式。$K=0$ 时局部解 $d\phi=-\omega$。把标架旋转 $\phi$ 后新联络形式为 $\omega+d\phi=0$，两向量均平行。其对偶形式 $\theta^i(X)=\langle e_i,X\rangle$ 满足 $d\theta^i(X,Y)=\langle e_i,\nabla_XY-\nabla_YX-[X,Y]\rangle=0$。局部积分为 $\theta^1=dx,\theta^2=dy$，度量就是 $dx^2+dy^2$。逆向直接用绝妙定理。这里无需无脐点条件，也不能据此断言全局可无重叠地铺到平面。

可以严格证明平面与球面不等距。 用高斯曲率。 外在弯曲，$\mathrm{II}\ne0$。 内在弯曲，与平面不等距。 柱，外在弯曲，内在与平面一样。

用测地线理解 平行移动，Gauss–Bonnet 公式，来理解 $k_g$。

$K\equiv0$，分叉上支「内在（平面等距）」，下支「外在（可展）」。 $K>0$，$K$ 为常值（球面）。 $K<0$，$K$ 为常值（双曲几何）。 右分叉上支「外在，伪球面」，下支「内在，洛〔DG-028-L〕」。

> [!info] 解释　同一内在度量可以有不同外形
> 平面 $K=0$，半径 $R$ 的球面 $K=1/R^2$，故二者在开片上也不等距。圆柱参数 $r=(R\cos(u/R),R\sin(u/R),v)$ 给 $\mathrm I=du^2+dv^2$，但 $r_{uu}\cdot n=-1/R$。平行移动的向量若与 $e_1$ 成角 $\psi$，则 $\psi'=-\omega(T)$。沿小正向闭曲线角度增量为 $-\oint\omega=\int K\,dA$，这也说明为何原稿把平行移动、测地线和 Gauss–Bonnet 列在一起。常负曲率的内在例子是上半平面 $v>0$ 上的 $(du^2+dv^2)/v^2$，代等温公式得 $K=-1$。原分支的「伪球面」指外在曲面模型。内在分支的末字见原图，保留中性编号，不用模型名称代替原笔。
>
> ![常负曲率的两条分支](agents/rebuild-023-030/crops/p028-negative-800.jpg)

### 七　常曲率、极小曲面与亏格

找有常数的高斯曲率。 为正，封闭凸曲面间差一个刚体运动。 为负。图上口是小椭圆，左右两条内凹的边线下展到宽口，口沿由上下两弧围成。

![负曲率例图](agents/rebuild-023-030/crops/p023-horn-260.jpg)

> [!info] 补证　常正曲率的闭凸情形
> 原句须比较同一常数 $K=c^2>0$ 下的光滑闭凸曲面，$c>0$。以内部一点为原点，取外法向量，支撑函数 $p=r\cdot n>0$。本框为便于取正主曲率，临时用 $A=dn=-W$，$h=\operatorname{tr}A/2$。凸性及 $K>0$ 使 $A$ 两特征值皆正，故 $h\ge c$。置切向量场 $X=r-pn$，其协变导数为 $\mathrm{Id}-pA$。Codazzi 缩并得 $\operatorname{div}A=\nabla(2h)$，故 $P=2h\,\mathrm{Id}-A$ 的散度为零。取迹得
> $$
> \operatorname{div}X=2(1-ph),\qquad\operatorname{div}(PX)=2(h-pK).
> $$
> 后一式用 $PA=K\,\mathrm{Id}$，可在主基中直接验算。闭面上两散度积分均为零，故 $\int h\,dA=c^2\int p\,dA\le c\int ph\,dA=c\int dA$。由 $h\ge c$ 知处处取等，故 $A=c\,\mathrm{Id}$，第一节即给半径 $1/c$ 的球面。曲面紧致且在球面中局部开，像是整个球面，因此两者只差刚体运动。

$H=0$，极小曲面。几何意义。 图中四条弯边围出一片曲面，右侧写「固定边界，找面积极小」。

![固定边界与极小曲面](agents/rebuild-023-030/crops/p023-boundary-fig-260.jpg)

> [!info] 解释　固定边界时面积的一阶变化
> 用原约定 $W=-dn$，$H=\tfrac12\operatorname{tr}W$。对法向变分 $r_t=r+t\varphi n$，令 $\varphi$ 在边界为零，得 $\dot g_{ij}=-2\varphi b_{ij}$，故 $\dot{dA}=\frac12 g^{ij}\dot g_{ij}dA=-2\varphi H\,dA$。对所有内部支撑的 $\varphi$ 面积一阶变化均为零，等价于 $H=0$。这给出面积极小的必要条件，不能仅靠它判断全局最小。

亏格 $g$，描述洞。 左图球面，中间有前实后淡的一圈，下面标 $0$。 右图环面，内外两圈之间右下画一条绕管的小环，下面标 $1$。

![亏格为零和一的两张图](agents/rebuild-023-030/crops/p023-genus-two-260.jpg)

度量 1．正常值，球面度量。 2．$K=0$，欧氏度量。 3．$K<0$，双曲度量。

> [!info] 解释　图里的两个整数
> 对闭、连通、可定向曲面，亏格计把手数，球面的 $g=0$，环面的 $g=1$。图后的三种度量按常曲率符号排列。这里的度量指内在长度规则，常零曲率的环面例子可以由平面矩形粘合对边得到，不能由图上环面的外观直接推出它在三维欧氏空间中的诱导度量平坦。

### 八　测地曲率、测地线与初值问题

6.1　测地线 ① 测地曲率为 $0$。 ② 最短曲线。 ③ 切向量沿曲线平行移动。

记曲率。 图中曲面片上有弯曲线经过 $P$，$P$ 向右画短箭头，右下标「切向」。 从 $P$ 竖直向上画 $\vec n$，向右上斜画 $\beta$，两方向之间标角 $\theta$。

![沿曲线的切向、主法向与曲面法向](agents/rebuild-023-030/crops/p028-N-angle-260.jpg)

$k_n=k\cos\theta$。

取 $k\sin\theta$，测地曲率，内在，定义是外在。

> [!info] 解释　法曲率与测地曲率的分解
> 设曲线以弧长 $s$ 参数化，$T=dr/ds$，$J T=n\times T$。由 $T\cdot T=1$，可写 $dT/ds=k_n n+k_g JT$。若 $k=\|dT/ds\|\ne0$，令主法向量为 $\beta=(dT/ds)/k$。取从 $n$ 朝 $JT$ 量到 $\beta$ 的有向角 $\theta$，便有 $k_n=k\cos\theta$ 与 $k_g=k\sin\theta$。若只量无向夹角，则后一式左边应为 $|k_g|$。$k=0$ 时两分量均为零，无须定义 $\beta$。

曲面参数 $(u^1,u^2)$。 在正交参数网上。 图中两条近横、两条近竖的弯曲参数线交织，右侧标 $u,v$；粗曲线 $C$ 由左下往右上穿网，在与 $u$ 线交会处画小角。

![坐标网格、曲线及其夹角](agents/rebuild-023-030/crops/p029-grid-and-u-260.jpg)

$\theta(s)$ 是 $C$ 与 $u$ 的夹角。

刘维尔公式 同时有 $u$ 曲线是测地线有
$$
k_{g1}=-\frac{1}{2\sqrt G}\frac{\partial\log E}{\partial v}.
$$

> [!info] 补证　刘维尔公式
> 参数网的 $\theta$ 改指曲线切向量与正向 $u$ 线的有向角，这里记为 $\phi$ 以免和上一图混淆。在 $A=\sqrt E,B=\sqrt G$ 的正交坐标下，取 $e_2=n\times e_1$ 与 $v$ 正向一致。令 $T=\cos\phi\,e_1+\sin\phi\,e_2$。沿 $s$ 求协变导数得 $\nabla_T T=(\phi'+\omega(T))JT$。使用第六节的 $\omega$，并代入 $u'=\cos\phi/A,\ v'=\sin\phi/B$，得
> $$
> k_g=\phi'-\frac{\partial_v\log E}{2\sqrt G}\cos\phi+\frac{\partial_u\log G}{2\sqrt E}\sin\phi.
> $$
> 故正向 $u$ 曲线的测地曲率为原稿 $k_{g1}$，它为测地线当且仅当沿线 $E_v=0$。这也表明测地曲率只用度量与曲线数据。反向定向会使有符号量变号，零值不变。

定义 1　$k_g=0\Rightarrow$ 测地线。 等距映射不改变 $\mathrm I$，则直接 $f$ 将测地线 $\Rightarrow$ 测地线。 2　测地线 $\iff$ 主法向量与法向量处处 或是直线（$\vec n=\pm\vec\beta$）。

球上画经纬圈，背后的弧用虚线，球心向右连至球面点并延长。 该点右向有两个同线箭头，标 $\vec n,\beta$，另有向右上的斜箭头。

![球面方向示意](agents/rebuild-023-030/crops/p029-s-curves-full-260.jpg)

经线是测地线，纬线不是。

> [!info] 订正　主法向条件与赤道例外
> $k_g=0$ 等价于 $\nabla_T T=0$，即切向量沿自身平行移动。$k\ne0$ 的点上主法向量与曲面法向量共线，$\vec n=\pm\vec\beta$，补足原稿「处处」后缺的条件。直线段的主法向量未定义，单独判定即可。等距保协变导数，故把测地线送到测地线。球面经线和赤道都是大圆，主法向量指向球心。其余非退化纬圈的主法向量指向该圈的圆心，与球面法向量不共线。

由活动标架法，$u^1,u^2$ 得出 $k\equiv0$。 测地线方程
$$
\frac{d^2u^\gamma}{ds^2}+\Gamma^\gamma_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}=0.
$$
可以！拿平面的直线。

> [!info] 补证与订正　从标架法到测地线方程
> 原稿写 $k\equiv0$，此处应取 $k_g\equiv0$。球面大圆的普通曲率是 $1/R$。由 $T=r_\alpha\dot u^\alpha$ 及标架方程得
> $$
> \frac{dT}{ds}=\big(\ddot u^\gamma+\Gamma^\gamma_{\alpha\beta}\dot u^\alpha\dot u^\beta\big)r_\gamma+b_{\alpha\beta}\dot u^\alpha\dot u^\beta n.
> $$
> 两切向分量同时为零便得到原方程。平面直角坐标下 $\Gamma=0$，解是仿射直线。这里的参数为弧长，也可用其非退化仿射变换。

引入参数化为一阶常微分。 微分方程定理。
$$
\frac{dx_i}{dt}=\sum_{j=1}^n a_{ij}(t)x_j.
$$
系数 $\Longleftrightarrow$ 解存在。 而一阶非线性，只有局部存在唯一。

有局部的满足该方程，得出一条充分短的测地线。

> [!info] 补证　先给出点与初速度
> 原稿用线性系统作比较，连续系数可保证给定初值的解在系数定义区间内存在唯一。测地线方程应引入 $v^\gamma=\dot u^\gamma$，化成
> $$
> \dot u^\gamma=v^\gamma,\qquad\dot v^\gamma=-\Gamma^\gamma_{\alpha\beta}(u)v^\alpha v^\beta.
> $$
> 右端 $F(u,v)$ 光滑，在初值附近闭球上有界并有 Lipschitz 常数 $L$。取时长 $h$ 使 $hL<1$ 且 $h\sup\|F\|$ 小于球半径，积分算子 $z\mapsto z_0+\int_0^s F(z(t))\,dt$ 保持该球内的连续曲线路径并为压缩映射，故有唯一局部解。度量相容给 $d\|T\|^2/ds=2\langle\nabla_TT,T\rangle=0$，单位初速度始终对应弧长。$y'=y^2,y(0)=1$ 的解 $1/(1-t)$ 说明光滑非线性系统也可能有限时发散。

> [!info] 补证　为何只能先说局部最短
> 固定 $p$，把初速度 $v$ 的测地线在时刻 $1$ 的终点记为 $\exp_p v$。取小初速即等价于走短时间。光滑常微分方程的解对初值光滑依赖，可由积分方程对初值求导得到线性变分方程。将初速度缩放为 $tv$ 得 $\exp_p(tv)=\gamma_v(t)$，故 $d(\exp_p)_0=\mathrm{Id}$。由逆函数定理，可在小邻域以初方向 $\phi$ 和弧长 $\rho$ 为极坐标。令 $T=\partial_\rho,J=\partial_\phi$，则 $\nabla_TJ=\nabla_JT$，$\partial_\rho\langle T,J\rangle=\frac12\partial_\phi\langle T,T\rangle=0$，起点 $J=0$，故 $\langle T,J\rangle=0$。任一从中心出发的曲线在此邻域的长度至少是 $\int|\rho'|\,dt$，进而至少是终点半径。先离开小球再返回会至少走到球的半径，故足够短的径向测地线最短。反向若弧长曲线局部最短，它在这种邻域中必须取等，只沿径向走，因而满足测地线方程。

eg 1　$S=\mathbb R^2/0$。 图中略向右上倾的黑直线穿过左右两个蓝圈，中间空出一个黑圈，圈上方蓝字「不存在」。

![穿孔平面上分置原点两侧的两点](agents/rebuild-023-030/crops/p030-puncture-fig-260.jpg)

> [!info] 例一　穿孔平面的两个点
> 斜线记号按 $\mathbb R^2\setminus\{0\}$ 理解。图示两点若在同一直线上、原点分隔两点，连接它们的平面直线段一定通过缺点。平直度量的测地线只能是直线，故没有连接两点的测地线。绕半径 $\varepsilon$ 的小半圆，长度比直线距离多 $(\pi-2)\varepsilon$，距离下确界仍为欧氏距离，却不能取到。

### 九　用测地极坐标比较两个常曲率曲面

> [!info] 订正　相同曲率能推出什么
> 两曲面的 $K$ 相同本身通常不足以判断等距，原句「不能有」也排除了曲面与自身的恒等映射。例如在 $0<u<1$，取 $A(u)=e^{u^2}$，$B(u)=A(u)(1+\int_0^u e^{-2t^2}\,dt)$。直接微分得 $B^{\prime\prime}/B=A^{\prime\prime}/A=2+4u^2$，故 $du^2+A^2dv^2$ 和 $du^2+B^2dv^2$ 的曲率同为 $-2-4u^2$。若有局部等距，曲率对 $u$ 的单调性迫使它形如 $(u,v)\mapsto(u,V(u,v))$。交叉项给 $V_u V_v=0$，可逆性给 $V_v\ne0$，故 $V$ 只依赖 $v$，但 $|V_v|=A/B$ 严格依赖 $u$，矛盾。若要实际曲面片，可同时把 $A,B$ 缩小同一常数倍使导数绝对值小于一。缩小后的函数 $f$ 可作回转半径，取高度导数 $\sqrt{1-(f^\prime)^2}$ 即得这些局部度量。
>
> 若两者有同一常曲率 $K_0$，可在对应点取以弧长 $\rho$ 和初方向角 $\phi$ 为坐标的局部测地极坐标。初值与极坐标的存在性已在第八节证明。设 $T=\partial_\rho,J=\partial_\phi$，则 $\nabla_TT=0$，$\nabla_TJ=\nabla_JT$，故 $\partial_\rho\langle T,J\rangle=\frac12\partial_\phi\langle T,T\rangle=0$。起点 $J=0$，故始终正交。由曲率定义 $\nabla_T^2J=R(T,J)T=-K_0J$，把 $J$ 写作垂直平行单位向量的 $f(\rho)$ 倍，得 $f''+K_0 f=0,\ f(0)=0,\ f'(0)=1$，末个初值来自单位初方向对角度的导数。两边同一初值给同一 $f$，所以两度量均为 $d\rho^2+f(\rho)^2d\phi^2$。在中心用两切平面间的线性等距及指数映射接合，得到局部等距。

## 第 31–37 页

原稿文字与公式用正文色。〔〕标示图形、可见改写和接缝。红色标出原稿明确要求补写的位置。 蓝色说明框给出订正、推导或必要条件。每一条原式与补证可由来源表反查。

### 目录

1. [[#测地线可以有多少条|测地线可以有多少条]]
2. [[#方向导数与第一变分的准备|方向导数与第一变分的准备]]
3. [[#固定端点与欧拉–拉格朗日方程|固定端点与欧拉–拉格朗日方程]]
4. [[#如何从内积求基底的变化|如何从内积求基底的变化]]
5. [[#长度驻定与测地线方程|长度驻定与测地线方程]]
6. [[#从面积变分到平均曲率|从面积变分到平均曲率]]
7. [[#共形度量与常高斯曲率|共形度量与常高斯曲率]]
8. [[#牛顿方程与作用量|牛顿方程与作用量]]
9. [[#电磁场的四个方程|电磁场的四个方程]]
10. [[#测地运动与坐标加速度|测地运动与坐标加速度]]
11. [[#闵可夫斯基空间与零间隔|闵可夫斯基空间与零间隔]]
12. [[#向量的升标和降标|向量的升标和降标]]
13. [[#矩阵的行指标和列指标|矩阵的行指标和列指标]]
14. [[#活动标架的相容条件|活动标架的相容条件]]
15. [[#逐项展开曲率矩阵|逐项展开曲率矩阵]]
16. [[#沿两族坐标线求解|沿两族坐标线求解]]

### 测地线可以有多少条

**例 2**　无限条测地线。〔球面外轮廓中横画一圈，数条纵弧交于上下两极，下极加粗。〕

**例 3**　〔大圆顶上有两钩，顶点沿圆内短弧向左下画箭头，弧再向下延伸。〕多绕几圈，不一样。

> [!info] 补充 · 圈数与最短性
> 在半径 $R$ 的球面上，过一对对径点的每个大圆都给出连接它们的半圆。沿大圆作弧长参数化时，加速度 $-r/R^2$ 沿球面法向，故为测地线。沿同一方向多绕一整圈，端点相同，长度却增加 $2\pi R$。这两图分别提醒我们区分路径的选择与参数曲线的绕行次数。


### 方向导数与第一变分的准备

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

> [!info] 补充 · 导数的取值点
> 若 $f$ 在 $x$ 可微，第一式在 $t=0$ 取值就得到第二式 $df_x(v)$。换一组基时，微分的坐标与向量分量按互逆的变换配对，结果不变。函数空间中可把上式记为 $DF[f](u)$，其中 $f$ 是基点，$u$ 是允许的扰动。

$$
F(f,f')\ \Rightarrow\ \left.\frac{dF(f+tu,(f+tu)')}{dt}\right|_{t=0}.
$$

Frechet 导数〔下记“强导”〕。

Gateaux 导数〔下记“弱导数”〕。

> [!info] 术语补充
> 这里对应 Fréchet 导数与 Gâteaux 导数。赋范空间中，Fréchet 可微要求有有界线性算子 $A$ 使 $F(f+h)-F(f)-Ah=o(\|h\|)$。取 $h=tu$ 即得每个固定方向的 Gâteaux 导数 $Au$。只逐方向取极限不保证对全部小增量有同一余项估计。原旁注中“弱导数”意指逐方向求导，需与偏微分方程里用分部积分定义的弱导数区分。


### 固定端点与欧拉–拉格朗日方程

**欧拉–拉格朗日方程**

$$
J[y]=\int_{x_1}^{x_2}L(x,y(x),y'(x))\,dx.
$$

$\eta(x)$ 为扰动，$\varepsilon$。

$y(x_1)=y_2(x_2)=0$，端点固定，

$\eta(x_1)=\eta(x_2)=0$。

$Y(x)=y(x)+\varepsilon\eta(x)$。

> [!info] 说明 · 端点与正则性
> 第二个 $y$ 旁有小尾笔。这里只有同一条曲线，按 $y(x_1)=y(x_2)=0$ 理解。两端固定于任意给定值时，扰动仍取两端为零。以下设 $L$ 在所涉三元组的邻域内为 $C^2$，$y$ 为 $C^2$，$\eta$ 为 $C^1$，参数足够小时沿曲线及其扰动的积分可在紧区间上求导。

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

> [!info] 订正与补证 · 为什么能去掉积分号
> 上两处分别应为 $L_{y'}$ 和 $L_y$。因为 $\int L_{y'}\eta'\,dx=[L_{y'}\eta]_{x_1}^{x_2}-\int(dL_{y'}/dx)\eta\,dx$，边界项为零。设 $H=L_y-dL_{y'}/dx$。直接取 $\eta=H$ 未必满足端点条件和正则性。若 $H$ 在某内点为正，由连续性可取内含于 $(x_1,x_2)$ 的闭区间 $[a,b]$ 上 $H>0$。取区间内 $\eta=(x-a)^2(b-x)^2$，其余处取零，则 $\eta$ 为允许扰动且 $\int H\eta\,dx>0$，矛盾。负值同理，故内点上 $H=0$，由连续性及于端点。反代可得一阶变分皆为零，只能说明驻定。


### 如何从内积求基底的变化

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

> [!info] 补充 · 展开范围
> 此处需有对称性 $\partial_j e_i=\partial_i e_j$。对 $C^2$ 参数曲面的坐标标架，混合偏导可交换，故满足它。换成任意活动标架就需另行验证。线性无关本身保证 Gram 矩阵可逆，因为对 $a\ne0$ 有 $a^TGa=\lVert\sum a^ie_i\rVert^2>0$。若 $e_m$ 不张满环境空间，最后的等式应把 $\partial_j e_i$ 换成其到 $\operatorname{span}(e_1,\ldots,e_n)$ 的正交投影。所余正交项与各 $e_k$ 点乘均为零，因而 $A$ 的公式不变。曲面上所余的正是法向分量。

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

> [!info] 订正 · 固定哪两个指标
> 从第 31 页定义出发，$A$ 的第一位表示作内积的基向量。列式应为 $(A_{1ij},\ldots,A_{nij})^T$，故 $C^m_{ij}=\sum_\eta g^{m\eta}A_{\eta ij}$，其中 $(g^{m\eta})=G^{-1}$。若将配对指标改记在末位，需另定义 $\widetilde A_{ij\eta}=A_{\eta ij}$，原列式才成立。末两位的对称性不允许任意循环换位。


### 长度驻定与测地线方程

**应用到测地线**

曲面上 $r(u^1,u^2)$，$u^i(s)$ 为一个曲线。

对一族曲线，$[a,b]\times(-\varepsilon,\varepsilon)$〔右端上标注 $t$〕，

$u^\alpha(s,t)$，同样有

$$
L(c)=\int_a^b\sqrt{\sum g_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}}\,ds.
$$

$u^\alpha(s,t)=u^\alpha(s)+V^\alpha(s)$。

$V^\alpha$ 是 $s$ 的向量场。

> [!info] 订正 · 先选变分族
> 在坐标片中取 $u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$，$V(a)=V(b)=0$。原式漏写 $t$，故按字面在 $t=0$ 不能回到原曲线。设基准曲线正则、$C^2$，$s$ 是其弧长。扰动后的曲线沿用同一个 $s$，无须也以弧长为参数。

直接套方程。

得第一变分为〔末尾交叉覆笔，按驻定条件读为零〕，

> [!info] 补证 · 长度的一阶变分
> 设 $v^\alpha=du^\alpha/ds$，$F=\sqrt{g_{\alpha\beta}v^\alpha v^\beta}$，重复上下指标求和。在基准曲线上 $F=1$，于是 $F_{u^\mu}=\tfrac12\partial_\mu g_{\alpha\beta}v^\alpha v^\beta$，$F_{v^\mu}=g_{\mu\beta}v^\beta$。按第 32 页逐分量作分部积分，得 $0=d(g_{\mu\beta}v^\beta)/ds-\tfrac12\partial_\mu g_{\alpha\beta}v^\alpha v^\beta$。展开导数并对 $\alpha,\beta$ 对称化，得到 $g_{\mu\beta}\dot v^\beta+\tfrac12(\partial_\gamma g_{\mu\delta}+\partial_\delta g_{\mu\gamma}-\partial_\mu g_{\gamma\delta})v^\gamma v^\delta=0$。乘 $g^{\rho\mu}$，由 Gram 引理第二项的系数就是 $\Gamma^\rho_{\gamma\delta}$。

$$
\frac{d^2u^\beta}{ds^2}+\Gamma^\beta_{\gamma\delta}\frac{du^\gamma}{ds}\frac{du^\delta}{ds}=0.
$$

得出，测地线是最短线的必要不充分条件。

> [!info] 说明 · 反例
> 球面大圆上两点间长于半圆的那段仍满足测地线方程，而同一大圆上的另一段更短。


### 从面积变分到平均曲率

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

> [!info] 补证 · 高维分部积分
> 设 $\Omega$ 有界且边界分段光滑，$u\in C^2(\overline\Omega)$，$\eta\in C^1(\overline\Omega)$ 在边界取零。记 $W=\sqrt{1+u_x^2+u_y^2}$，$P=\nabla u/W$，外单位法向为 $\nu$。面积求导得 $0=A'(0)=\iint_\Omega P\cdot\nabla\eta\,dx\,dy$，这里 $A'(0)$ 指 $A(u_\varepsilon)$ 在零处的导数。将 $\operatorname{div}(\eta P)=P\cdot\nabla\eta+\eta\operatorname{div}P$ 积分，边界项 $\int_{\partial\Omega}\eta P\cdot\nu\,d\ell=0$，故 $\iint_\Omega\eta\operatorname{div}P=0$。若散度在某点非零，取其同号小圆盘，令 $\eta=(\rho^2-|x-x_0|^2-|y-y_0|^2)_+^2$ 支在盘内，积分不为零，矛盾。故 $\partial_x(u_x/W)+\partial_y(u_y/W)=0$。

得

$$
(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0.
$$

与平均曲率的关系，$\Longleftrightarrow H=0$。

> [!info] 订正 · 展开并回代
> 因 $W_x=(u_xu_{xx}+u_yu_{xy})/W$，$W_y=(u_xu_{xy}+u_yu_{yy})/W$，将散度乘以 $W^3$ 后得到 $(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0$。前一版合稿把首项的平方、二阶下标和末项下标抄错；本行已按原图核正。向上法向取 $(-u_x,-u_y,1)/W$，第一基本形式矩阵为 $I_2+\nabla u(\nabla u)^T$，第二基本形式矩阵为 $\operatorname{Hess}u/W$，用第一矩阵的逆 $I_2-\nabla u(\nabla u)^T/W^2$ 左乘第二矩阵，取迹即 $2H=\operatorname{div}P$。换向只反转符号。对同边界图形，取 $v=u$ 于 $\partial\Omega$，由柯西不等式有 $|(1,\nabla v)|\ge W+P\cdot\nabla(v-u)$，积分再用相同分部积分，得 $A(v)\ge A(u)$。


### 共形度量与常高斯曲率

★ 变分法，研究高斯曲率。

取 $g_0$ 是度量。

$g=e^{2u}g_0$，〔由 $e^{2u}$ 斜箭指“共形因子”〕。

要求 $k$ 是常数，$\Rightarrow\ \Delta_0u-k_0+\lambda e^{2u}=0$。

得出方程，为临界的，可以得出利维尔泛函。

> [!info] 补证 · 从曲率方程反求泛函
> 用 $\Delta_0=\operatorname{div}_{g_0}\nabla_{g_0}$，以 $\lambda$ 为目标曲率。取 $g_0$ 的局部正交单位余标架 $\theta^1,\theta^2$，约定 $d\theta^1=-\omega\wedge\theta^2$，$d\theta^2=\omega\wedge\theta^1$，$d\omega=k_0\,dA_0$。设 $*\theta^1=\theta^2$、$*\theta^2=-\theta^1$。将新余标架 $e^u\theta^i$ 代入前两式，得 $\widetilde\omega=\omega-*du$。又 $*du=\iota_{\nabla_0u}dA_0$，故 $d*du=(\Delta_0u)dA_0$。比较 $d\widetilde\omega=k e^{2u}dA_0$ 即得原方程。对光滑闭曲面，或对有光滑边界的紧曲面并固定边值，取 $\mathcal L(u)=\int(\tfrac12|\nabla_0u|^2+k_0u-\tfrac\lambda2e^{2u})\,dA_0$，沿 $\eta$ 求导并分部积分，得 $\delta\mathcal L=\int(-\Delta_0u+k_0-\lambda e^{2u})\eta\,dA_0$。这给出临界点方程，未断言解总存在。


### 牛顿方程与作用量

**描述力学**

$$
F(t,x,x')=m\frac{dx^2}{dt^2}.
$$

初值 $\begin{cases}\dot x(0)=x_0,\\x(0)=y_0.\end{cases}$

> [!info] 记号订正
> 分子上的 $2$ 写在 $x$ 右上，按下文 $mx''$ 应写成 $m\,d^2x/dt^2$。这里以原来的字母 $x_0,y_0$ 分别指初速度和初位置。

**拉格朗日表述**

〔左点 $p$、右点 $q$ 之间有上下两条弧线，下弧旁标 $x_i(t)$。〕

$$
J(x)=\int L(t,x,x')\,dt.
$$

〔积分式下方左箭向下，右箭从“牛二”上方向上指回积分式。〕

$$
mx''=-\nabla V=F\quad\text{（保守力）}.
$$

> [!info] 补证 · 两种表述的联系
> 对固定起止时刻和端点的路径，取 $L=\tfrac12m|x'|^2-V(x)$。逐分量代入欧拉–拉格朗日方程，$dL_{x'}/dt=mx''$，$L_x=-\nabla V$，正得牛顿第二定律。反过来，满足该方程时一阶变分为零。图示固定两端与上方给定位置和速度的初值问题须分清。


### 电磁场的四个方程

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

> [!info] 补全 · 第三式
> 原稿第三式到 $B$ 为止，应补成 $\nabla\cdot B=0$。局部若 $B=\nabla\times A$，混合偏导的交换给出这个恒等式。第四式取散度只给出 $\partial_t(\nabla\cdot B)=0$，仍需给定起始时为零。


### 测地运动与坐标加速度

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

> [!info] 说明 · 曲线法向与曲面法向
> 设 $m>0$，$F=m\ddot r$ 只有曲面法向分量。因速度切于曲面，$d|\dot r|^2/dt=2F\cdot\dot r/m=0$。若常速 $a>0$ 且 $s(0)=0$，则 $s=at$。在曲率 $\kappa>0$ 处，$\ddot r=a^2\kappa N$，方向沿曲线的主法向 $N$，一般并非单位向量。若 $\kappa=0$，加速度为零，不能由它指定主法向。仅有 $F\perp\dot r$ 不足以判定 $F$ 垂直曲面。

$m\vec a=F$。

$$
\frac Fm=-\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'.
$$

〔旁记〕背后是所受外力。

$\Gamma^\gamma_{\alpha\beta}\ne0\Longleftrightarrow$ 是外力。

> [!info] 订正 · 坐标加速度
> 沿 $r(u(t))$ 求导两次，切向系数为 $\ddot u^\gamma+\Gamma^\gamma_{\alpha\beta}\dot u^\alpha\dot u^\beta$，法向系数为 $b_{\alpha\beta}\dot u^\alpha\dot u^\beta$。若仅有法向约束力，前者为零，故原式右端实际给出 $\ddot u^\gamma$。平面极坐标有 $\Gamma^r_{\theta\theta}=-r$，但直线匀速运动无需外力。反向看，平面直角坐标中所有 $\Gamma$ 都为零，仍可施加外力。原双向断言只可用作等效惯性项的比喻。

以 ① 二维空间看（内蕴弯曲），不受外力，反之是测地线，非直线。

② 二维当为欧氏平面，走一条非直线，

受外力 $F=\left(-m\sum\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'\right)$。

〔“外力”下有一箭头向左下指向“误以为。”〕

该力与 $m$ 无关，$\dfrac F{m_1}$ 与 $\dfrac F{m_2}$ 一样。

$g$ 引力质量 $m$，$a$ 是惯性质量。

> [!info] 辨析 · 力与加速度
> 内蕴自由运动可以在坐标平面上呈弯曲轨迹，平直情形也可以恰为直线。这里比较相同位置、相同速度的自由运动。坐标加速度 $-\Gamma^\gamma_{\alpha\beta}\dot u^\alpha\dot u^\beta$ 与质量无关，相应的等效力 $F_i$ 与 $m_i$ 成正比，故应比较 $F_1/m_1$ 与 $F_2/m_2$。若 $F$ 按字面指同一个非零力，则两质量不等时两商不等。区分引力质量 $m_g$ 和惯性质量 $m_i$，写 $m_i a=m_g g$，当 $m_g/m_i$ 为统一常数时自由落体加速度与物体无关。$a,g$ 本身表示加速度和引力场强。

$n$ 维测地线，即将 $\alpha,\beta,\gamma$ 换成 $1$ 至 $n$。


### 闵可夫斯基空间与零间隔

**$n$ 维闵可夫斯基空间**　$\mathbb R^n+$ 原点可移 $+$ 度量，

$$
\begin{pmatrix}-1&&&\\&1&&\\&&\ddots&\\&&&1\end{pmatrix}.
$$

两向量，$(v-w)^T A(v-w)$，时空距离

$$
=-t^2+\sum_{i=1}^3 x_i^2.
$$

世界线 $(t,x(t),y(t),z(t))$。

位矢 $(t,a_1t,a_2t,a_3t)$。

若 $-t^2+\sum_{i=1}^3 x_i^2=0$，

若时空距离平方 $0=$〔疑 DG37a，斜长笔后接 $t$〕$\ \Rightarrow v=1$。

> [!info] 补证 · 光速单位
> 这里 $A=\operatorname{diag}(-1,1,1,1)$。平移原点不改变 $v-w$。二次型可负，两点不同也可为零，宜称“时空间隔的平方”。以 $c=1$ 为单位，沿直线 $x_i=a_it$，若 $t\ne0$ 且间隔为零，则 $t^2(\sum_i a_i^2-1)=0$，故速率 $v=\sqrt{\sum_i a_i^2}=1$。反代立即得零间隔。若 $t=0$ 则不能由此推出速度。对一般世界线，瞬时速率为 1 应由切向量 $(1,\dot x,\dot y,\dot z)$ 的闵氏平方为零得出。


### 向量的升标和降标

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

> [!info] 订正 · 上下标与求和字母
> 记 $V=V^1r_1+V^2r_2$，则 $V_\alpha=V\cdot r_\alpha$。两列分别为 $(V^1,V^2)^T$ 和 $(V_1,V_2)^T$。取内积即降标，用逆矩阵升标。第一分量的求和字母应统一为 $\eta$，末行左端应为 $V^\alpha$。代回后 $\sum_\eta g^{\alpha\eta}g_{\eta\beta}=\delta^\alpha_\beta$。


### 矩阵的行指标和列指标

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

> [!info] 订正 · 左升与右升
> 倒数第二式 $V_{\alpha\eta}$ 应按末式读作 $b_{\alpha\eta}$。令 $B=(b_{\alpha\beta})$。升第一指标为 $G^{-1}B$，升第二指标为 $BG^{-1}$。若 $B$ 对称，两者互为转置，未必相等。此页升标本身不带负号，法向导数中的负号须单独处理。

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

> [!info] 说明 · 记号的维数
> 原式 $G^{-1}b_2{}^1$ 表示先左乘整列再取第 2 项，$b_{\eta1}\cdot G^{-1}$ 表示先右乘整行再取第 1 项。直接把矩阵与单个数的乘积当分量会造成维数错误。左、右各乘回 $G$ 即复原 $B$。


### 活动标架的相容条件

固定 $F=(r_1,r_2,n)$。

$$
\partial_\beta r_\alpha=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
$$

$$
\partial_\beta n=-\sum_{\gamma=1}^2 b^\gamma{}_\beta r_\gamma.
$$

> [!info] 说明 · 符号
> $b_{\alpha\beta}=r_{\alpha\beta}\cdot n$，$b^\gamma{}_\beta=\sum_\eta g^{\gamma\eta}b_{\eta\beta}$。对 $n\cdot n=1$、$n\cdot r_\alpha=0$ 求导，得 $n_\beta$ 切向且 $n_\beta\cdot r_\alpha=-b_{\alpha\beta}$。故升标不含负号，法向导数前另写负号。若前文以 $D^\gamma_\beta$ 表示实际展开系数，则 $D^\gamma_\beta=-b^\gamma{}_\beta$。

$C_\beta=(\Gamma^\gamma_{\alpha\beta})$，

$q_\beta=\binom{b_{1\beta}}{b_{2\beta}}$，

$P_\beta=\binom{b^1{}_\beta}{b^2{}_\beta}$，由 $b_{1\beta}$ 与 $b_{2\beta}$ 下降指标求得。

> [!info] 订正与补证 · 分块前的准备
> 这里要**升**第一个指标，$P_\beta=G^{-1}q_\beta$。$C_\beta$ 以 $\gamma$ 为行、$\alpha$ 为列。标架三列线性无关，因此 $F$ 可逆。令 $F$ 为 $C^2$，单有一次可微并不足以交换二阶导。由乘积法则，$\partial_\gamma\partial_\beta F=F(A_\gamma A_\beta+\partial_\gamma A_\beta)$，交换 $\gamma,\beta$ 后两式左乘 $F^{-1}$ 即得相容式。左上块 $(A_\gamma A_\beta)_{11\text{块}}=C_\gamma C_\beta-P_\gamma q_\beta^T$。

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

代入就有 Gauss 方程矩阵版。

$$
\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma=P_\gamma q_\beta^T-P_\beta q_\gamma^T.
$$

是个 $2\times 2$ 的矩阵。

> [!info] 补证 · 其余三个块
> 左下块给出 $\partial_\gamma q_\beta^T+q_\gamma^TC_\beta=\partial_\beta q_\gamma^T+q_\beta^TC_\gamma$。右上块两边同时去负号得到 $\partial_\gamma P_\beta+C_\gamma P_\beta=\partial_\beta P_\gamma+C_\beta P_\gamma$。这两式分别写出 Codazzi 条件及其升标形式。确实，由 $\partial_\gamma G=C_\gamma^TG+GC_\gamma$ 和 $q_\beta=GP_\beta$，左下块转置并代入后，含 $C_\gamma^TG P_\beta$ 与 $C_\beta^TG P_\gamma$ 的项在两边抵消。右下块要求 $q_\gamma^TP_\beta=q_\beta^TP_\gamma$，由 $G^{-1}$ 对称立得。


### 逐项展开曲率矩阵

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

〔左缘残式，续 p036 右栏〕$\,{}_{\beta}b_{1\gamma}$。

直接对 $R^1{}_{1\beta\gamma}$ 下降。

$R^1{}_{1\beta\gamma}$ 是 $r_1$ 方向分量，约定下降指标。

$$
\sum_{\eta=1}^2g_{1\eta}R^\eta{}_{1\beta\gamma}=R_{11\beta\gamma}.
$$

是矩阵 $K=GR^1{}_{1\beta\gamma}$ 中的 $(\delta,\alpha)$ 元，是反一下的。

> [!info] 订正与补证 · 按矩阵的行列核对
> 按上一页次序定义 $R^\delta{}_{\alpha\beta\gamma}=(\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma)_{\delta\alpha}$。因此两次写的第二个分子都应为 $\partial\Gamma^1_{1\gamma}$；偏导分子中的 $F$ 形笔画对应矩阵里的 $\Gamma$。乘积展开中 $\Gamma^1_{1\gamma}\Gamma^1_{1\beta}$ 与其交换次序的一项抵消。降标应乘 $g_{1\eta}$，且先取完整一列，不能只乘一个 $R^1$。利用 $GP_\gamma=q_\gamma$，得 $R_{\delta\alpha\beta\gamma}=b_{\delta\gamma}b_{\alpha\beta}-b_{\delta\beta}b_{\alpha\gamma}$，第一指标为行，第二指标为列。故右缘截式接下页左缘，完整的差为 $b_{1\gamma}b_{1\beta}-b_{1\beta}b_{1\gamma}=0$。这只说明降标后的对角元为零，原来的混合分量未必为零。

> [!info] 辨析 · 矩阵与高斯曲率的号数
> 原稿用 $K$ 表示下降后的矩阵，右侧却只写了一个分量。应对固定的 $\beta,\gamma$ 取整个矩阵 $R_{\beta\gamma}=(R^\delta{}_{\alpha\beta\gamma})_{\delta,\alpha}$ 再左乘 $G$。设 $B=(b_{\alpha\beta})$。按本页次序，$R_{1221}=b_{11}b_{22}-b_{12}b_{21}=\det B$，$R_{1212}=-\det B$。形算子矩阵为 $G^{-1}B$，故标量高斯曲率 $K_{\mathrm G}=\det(G^{-1}B)=R_{1221}/\det G=-R_{1212}/\det G$。若交换定义中的最后两个指标，符号同时翻转。

$(\beta,\gamma)$ 是指〔句到此〕。

$(\delta,\alpha)$ 是曲率矩阵的坐标。

> [!info] 说明 · 哪两个指标固定
> 接第 36 页。每固定一对 $(\beta,\gamma)$，就有一个矩阵，行、列坐标依次为 $(\delta,\alpha)$。二者对换时，降标后的矩阵分量变号。


### 沿两族坐标线求解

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

> [!info] 补证 · 为什么第二步保持第一式
> 在小矩形上设 $A,B$ 为 $C^1$ 的 $m\times m$ 矩阵。由线性 ODE 解的唯一性和对参数的可微性，两步确定一个候选函数，已知它满足第二个方程。置 $D=Y_t-AY$，沿第二步有 $D_s=B D+(B_t+BA-A_s-AB)Y$，而第一步给出 $D(t,s_0)=0$。若 $A_s+AB=B_t+BA$，则零初值唯一性推出 $D\equiv0$。反向若有一支解，交换混合偏导只能得到 $(A_s+AB-B_t-BA)Y=0$。若对所有初值都可解，令初值依次为一组基，所得解矩阵起初为单位阵，缩小矩形后仍可逆，才可消去它得到矩阵等式。

> [!info] 说明 · 矩阵乘在何处
> 第 35 页的标架方程中 $A_\beta$ 乘在右边。将 $F$ 转置得 $\partial_\beta F^T=A_\beta^TF^T$。对 $F^T$ 的每一列应用本页方法时，取 $t=u^\beta,s=u^\gamma$，$A=A_\beta^T,B=A_\gamma^T$。将本页相容式转置，就回到第 35 页的乘法顺序。

## 第 38–44 页

黑色保留课堂内容，蓝框标明补充、订正和证明。原红笔提示以文字标注。页码为 PDF 物理页。

### 目录

1. [[#1 光速与相容系统]]
2. [[#2 正交参数和活动标架]]
3. [[#3 测地线方程与可展曲面]]
4. [[#4 坐标单位化与局部最短性]]
5. [[#5 常曲率的三种度量]]
6. [[#6 从初速度到法坐标]]
7. [[#7 测地极坐标与测地圆]]

### 1 光速与相容系统

#### 单位与图示（38）

以 $C_{\text{光}}=1$。是推基，光速不变原理。洛仑兹度量，内蕴的度量。

〔图〕两条长曲线相交，由交点向上标 $X_u$，向右下标 $X_v$ 并划线，另有右上箭头。下部同一长线旁套画多圈，旁写 $(f\cos\theta,f\sin\theta,u)$〔据文〕，右上另有极淡的两行数字样笔迹。下图两条弯线旁有向右延展的轮廓，由交点向右上作一条黑直线。〔边〕左下短横，纸边“步初值”〔首字有缺，承上页右下“用处是下”〕。

> [!info] 解释 · 两种度量语境
> 取光速为一，平直时空的一种符号约定为 $-dt^2+dx^2+dy^2+dz^2$。光线满足该式为零。后文讨论的曲面第一基本形式为正定。图旁的三分量若按回转面 $X=(f(u)\cos\theta,f(u)\sin\theta,u)$ 读，直接点乘得 $X_u\cdot X_\theta=0$、$I=(1+f'^2)du^2+f^2d\theta^2$，须避开 $f=0$ 的坐标退化点。

#### 固定一条线，再向外延拓（37–38）

> [!info] 解释 · 初值与工具
> 在含 $(t_0,s_0)$ 的小矩形上取 $C^1$ 矩阵 $A,B$。用线性常微分方程的局部存在唯一性和对参数的可微依赖，先令 $Y(t_0,s_0)=P_0$，解 $Y_t=AY$ 得 $Y(t,s_0)$。以每个值为相应初值，再固定 $t$ 解 $Y_s=BY$。第二步虽定义了邻域内的 $Y$，第一式此时只在起始线上得到验证。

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

> [!info] 补证 · 求导时保留乘法顺序
> 可先将第二步的积分式对 $t$ 求导，再对 $s$ 求导，得到 $(Y_t)_s=B_tY+BY_t$。于是
> $$
> \begin{aligned}
> F_s&=B_tY+BY_t-A_sY-ABY\\
> &=BF-(A_s-B_t+AB-BA)Y.
> \end{aligned}
> $$
> 相容时 $F_s=BF$，初值为零。零解存在，加上唯一性才有 $F\equiv0$。任何别的共同解在第一条线上由唯一性相等，再逐条定 $t$ 的线相等。这证明小矩形内的存在与唯一性。

路线

1. 固定 $s=s_0$ 得 $Y(t,s_0)$，对这一个 $s$ 成立。
2. $\forall t\in\Omega$，以初值 $Y(t,s_0)$ 得 $Y(t,s)$，在 $t,s\in\widetilde\Omega$ 成立。〔图〕一条横基线右标 $s_0$，从六处各作向上箭头。

3. 验证满足方程 $Y_t$ 与 $Y_s$。对 $Y_s$，由 $Y_s=BY$ 得出，在 $\forall t\in S$〔原笔似 $S$〕。则两步。
4. 对 $Y_t=AY$，只有当 $s=s_0$ 成立。下将 $s_0$ 拓展到 $s$ 上。
5. 由相容性，$E_s=QS$，$E_s(t,s_0)=0$〔原记号形如是〕。
6. 由唯一性可以拓展。

因为只给了一个初值，只能从 $s_0$ 开始！

> [!info] 订正 · 第 5 步的初值
> 按上方定义统一成 $F_s=BF,\ F(t,s_0)=0$。若只给 $F_s(t,s_0)=0$，取 $B=0$，任意非零常向量仍满足齐次式与该导数条件。初值必须给在 $F$ 上。

### 2 正交参数和活动标架

#### 从度量算联络与曲率（39）

> [!info] 解释 · 下标顺序
> 在光滑正则参数片 $r(u^1,u^2)$ 上，记 $r_i=\partial_i r$，$g_{ij}=\langle r_i,r_j\rangle$，度量矩阵为 $g$。由三次乘积求导相加减，
> $$
> \Gamma_{kij}=\langle r_{ij},r_k\rangle
> =\tfrac12(\partial_jg_{ki}+\partial_i g_{kj}-\partial_k g_{ij}).
> $$
> 把 $r_{ij}$ 投影到切平面，写成 $\sum_\ell\Gamma^\ell_{ij}r_\ell$，便有 $\Gamma_{kij}=\sum_\ell g_{k\ell}\Gamma^\ell_{ij}$，且 $i,j$ 对称。

$(\Gamma_{\xi\alpha\beta})\Rightarrow$ 固定 $\alpha\beta$。

$$
\begin{pmatrix}\Gamma^1_{\alpha\beta}\\ \Gamma^2_{\alpha\beta}\end{pmatrix}
=\begin{pmatrix}\Gamma_{1\alpha\beta}\\ \Gamma_{2\alpha\beta}\end{pmatrix}G^{-1},
\qquad
\Gamma^\xi_{\alpha\beta}=\sum_{\eta=1}^2\Gamma_{\eta\alpha\beta}g^{\eta\xi}.
$$

如有 $\Gamma^1_{11}=\dfrac1E\cdot\dfrac12E_u=\dfrac12\dfrac{\partial\log E}{\partial u}$。

> [!info] 订正 · 左乘逆矩阵
> 上面 $G^{-1}$ 指度量矩阵的逆。按列写时应为 $\Gamma^\bullet_{\alpha\beta}=g^{-1}\Gamma_{\bullet\alpha\beta}$。原逐分量求和正确。设 $u^1=u,u^2=v$，正交时 $g=\operatorname{diag}(E,G)$，$E,G>0$，逐项为
> $$
> \begin{array}{lll}
> \Gamma^1_{11}=E_u/(2E),&\Gamma^1_{12}=E_v/(2E),&\Gamma^1_{22}=-G_u/(2E),\\
> \Gamma^2_{11}=-E_v/(2G),&\Gamma^2_{12}=G_u/(2G),&\Gamma^2_{22}=G_v/(2G).
> \end{array}
> $$

$$
K=-\frac1{\sqrt{EG}}\left[
\left(\frac{(\sqrt E)_v}{\sqrt G}\right)_v+
\left(\frac{(\sqrt G)_u}{\sqrt E}\right)_u
\right].
$$

> [!info] 补证 · 用正交单位标架计算
> 写 $a=\sqrt E,b=\sqrt G,U=r_u/a,V=r_v/b,n=U\times V$。设 $\omega=\langle dU,V\rangle$，$\alpha=\langle dU,n\rangle$，$\beta=\langle dV,n\rangle$。由 $(aU)_v=(bV)_u$ 分别与 $U,V$ 点乘，得
> $$
> \omega=-\frac{a_v}{b}du+\frac{b_u}{a}dv.
> $$
> 单位正交性给出 $dU=V\omega+n\alpha,\ dV=-U\omega+n\beta,\ dn=-U\alpha-V\beta$。从 $d^2U=0$ 的 $V$ 分量得 $d\omega=-\alpha\wedge\beta$。由形算子 $-dn$ 的行列式为 $K$，有 $\alpha\wedge\beta=Kab\,du\wedge dv$。展开 $d\omega$ 即得原式。

#### 曲线上的三种量（39–40）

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

对 $k_n=\dfrac{de_1(s)}{ds}\cdot e_3=\dfrac{d^2r(s)}{ds^2}\cdot\vec n(s)=d^2r\cdot n$，是法曲率。

$k_g$ 为测地曲率，$\tau_g$ 为测地挠率。

$$
k_g=(r'(s),r''(s),\vec n(s)),\qquad
\tau_g=(r'(s),\vec n(s),\vec n'(s)).
$$

> [!info] 订正与补证 · 定向和符号
> 记 $T=e_1=r'(s)$，$N=e_3=n$，$W=e_2=N\times T$，$s$ 为弧长。由 $T,W,N$ 正交归一，导数矩阵反对称。设 $T'=k_gW+k_nN$，$W'\cdot N=\tau_g$，则
> $$
> W'=-k_gT+\tau_gN,\qquad N'=-k_nT-\tau_gW.
> $$
> 故原矩阵第 $(2,3)$、$(3,2)$ 项分别应为 $\tau_g,-\tau_g$。混合积按 $(a,b,c)=(a\times b)\cdot c$ 定义，立得 $(T,T',N)=k_g$ 与 $(T,N,N')=\tau_g$。原式 $d^2r\cdot n$ 若当作二次微分，应读 $k_n=(d^2r\cdot n)/ds^2$。
> 令 $T=U\cos\theta+V\sin\theta$。投影到 $W=-U\sin\theta+V\cos\theta$ 得
> $$
> k_g=\theta'-\frac{a_v}b u'+\frac{b_u}a v'.
> $$

### 3 测地线方程与可展曲面

#### 求和怎样展开（40、43）

〔原红星及红字〕Rem. 正交等温参数下的测地线方程计算。

$$
r=(x^1,x^2),\quad (x^1(s),x^2(s))=\widetilde r(s),
$$
$$
(x^\gamma)''+\Gamma^\gamma_{ij}(x^i)'(x^j)'=0.
$$

$s$ 是弧长参量。

> [!info] 补证 · 方程从何而来
> 写曲面片 $r(x^1,x^2)$，曲线为 $r(x^1(s),x^2(s))$。二次求导得到 $\sum_k r_k(x^k)''+\sum_{ij}r_{ij}(x^i)'(x^j)'$。以切向投影定义协变导数 $\nabla$，用第 2 节的投影式，切向分量为零恰好给出上式。单位速情形这也就是 $k_g=0$。方程还允许其他仿射参数，因为速度平方的导数 $2\langle\nabla_sT,T\rangle$ 为零。光滑系数下，写成位置和速度的一阶系统，初值唯一决定局部解，且解光滑依赖初值。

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

> [!info] 订正 · 混合项
> 令 $u^i=x^i$。对固定 $\alpha$，四项 $(i,j)=(1,1),(1,2),(2,1),(2,2)$ 中，中间两项由低指标对称可合并。两行都应等于零，第二行须为
> $$
> (u^2)''+\Gamma^2_{11}((u^1)')^2+2\Gamma^2_{12}(u^1)'(u^2)'+\Gamma^2_{22}((u^2)')^2=0.
> $$

#### 例 1 的第一条路线（40–42）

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

> [!info] 订正 · 核对两个分量
> 在 $v>0,c>0$ 的坐标片上，$g^{-1}=\operatorname{diag}(1/v^2,1/c^2)$。上式应写 $\Gamma^2_{11}=\sum_\eta g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}$。其余独立分量 $\Gamma^1_{11},\Gamma^1_{22},\Gamma^2_{12},\Gamma^2_{22}$ 均为零。

代入

$$
\begin{cases}
u''+\dfrac{2v'}v u'=0\ \Rightarrow\ (u'v^2)'=0,\\
v''-\dfrac{v}{c^2}(u')^2=0.
\end{cases}
$$

> [!info] 补证 · 守恒量
> 第一式乘 $v^2$ 即 $(v^2u')'=0$。令 $J=v^2u'$，单位速给出 $c^2(v')^2+J^2/v^2=1$。第二式独立给出 $v''=J^2/(c^2v^3)$，在转折点 $v'=0$ 也成立。

#### 例 1 的第二条路线（42）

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

> [!info] 补证 · 在展开图中求直线
> 令 $x=\rho\cos\theta,\ y=\rho\sin\theta$，则 $dx^2+dy^2=d\rho^2+\rho^2d\theta^2=c^2dv^2+v^2du^2$。这个局部等距把测地线化为直线。令 $D=\sqrt{A^2+B^2}>0$，取 $-\sin\theta_0=A/D,\ \cos\theta_0=B/D$，得 $p=-C/D$。回代后 $C_1=-\theta_0,\ C_2=p/c$。原来带减号的一行是方程左侧，令其为零即下一行。
> 取直线单位速参数 $(x,y)=(a,b)+t(d,e)$，$d^2+e^2=1$。反解
> $$
> v=\sqrt{x^2+y^2}/c,\qquad u=c\arg(x+iy).
> $$
> 取不经过原点的一段及连续角支，遇扇区边界另换支。这里 $L$ 在 $r\circ L$ 中表示按参数写的曲线。反算 $v^2u'=(xe-yd)/c$ 为常数，$v''=(xe-yd)^2/(c\rho^3)=v(u')^2/c^2$。$p=0$ 时保留不穿过退化点的径向直线段。

#### 等温坐标（42）

3. 等温坐标

$$
ds^2=\lambda(u,v)(du^2+dv^2).
$$

> [!info] 补算 · 完成红字所提示的计算
> 设 $\lambda>0$ 且 $\phi=\tfrac12\log\lambda$。代 $E=G=\lambda$ 入第 2 节六项，有
> $$
> \begin{aligned}
> u''+\phi_u[(u')^2-(v')^2]+2\phi_vu'v'&=0,\\
> v''+\phi_v[(v')^2-(u')^2]+2\phi_uu'v'&=0.
> \end{aligned}
> $$

### 4 坐标单位化与局部最短性

#### 两族正交曲线（39）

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

> [!info] 补证 · 这里选择增大的 $u$ 方向
> $v$ 不变的曲线有 $\theta=0,\ u'=1/\sqrt E$，代入第 2 节角度公式得 $k_g=-a_v/(ab)$。测地条件等价于 $E_v=0$。因此可在小矩形上把 $E$ 写成 $E(u)$，允许它为常数。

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

> [!info] 订正 · 端点次序与长度
> 在新坐标中 $\widetilde G=G(u(\widetilde u),\widetilde v)$。因为 $d\widetilde u/du>0$，这给出合法换元。图中若以 $u_i$ 简记两个新横坐标，固定任一 $\widetilde v$ 时，$L_1=L_2=|u_1-u_2|$。从 $u_2$ 到 $u_1$ 的有向积分 $\int_{u_2}^{u_1}d\widetilde u=u_1-u_2$，取绝对值方得长度。若 $u_i$ 指旧坐标，则长度为 $\left|\int_{u_2}^{u_1}\sqrt{E(u)}\,du\right|$。

#### 构造测地平行坐标（41）

一般区域 $D$ 不一定存在。足够小，可以。

测地平行坐标系。充分小邻域内，$k_g=0$。

〔图〕沿长曲线画一列向右的短弧，跨过旁边两根弧。根部有点，纵向标 $\Sigma_1$，横箭头旁标 $\Sigma$。局部存在，$\Sigma$ 作到真正的测地线族。两两正交就得到坐标系了。

> [!info] 补证 · 为什么小邻域内可以构造
> 取单位速测地线 $c(v)$ 经过 $p=c(0)$，沿它取切平面内与 $c'$ 正交的光滑单位向量 $N(v)$。记 $R(u,v)$ 为从 $c(v)$ 出发、初速 $N(v)$ 的测地线在参数 $u$ 时的点。由第 3 节的解对初值的光滑依赖及 $R_u(0,0),R_v(0,0)$ 线性无关，逆函数定理给出局部坐标。恒有 $E=|R_u|^2=1$，且
> $$
> \partial_u\langle R_u,R_v\rangle=0+\langle R_u,R_{vu}\rangle=\tfrac12\partial_v E=0.
> $$
> 首项为零是因为 $R_{uu}$ 法向。初始内积为零，故处处正交。即使起始曲线只要求单位速、未要求测地，上述构造与正交性仍成立。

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

> [!info] 解释 · 区分两个初值
> 第一条 $G(0,v)=1$ 来自 $v$ 沿起始曲线按弧长计。它只能推出 $G_v(0,v)=0$。第二条来自起始曲线也为测地线，令 $u=0,\ v'=1$，其第一分量给 $\Gamma^1_{22}(0,v)=-G_u(0,v)/2=0$。反过来，在第一条成立时，第二条与 $G_v(0,v)=0$ 合起来就保证该轴为测地线。其余 $u=$ 常数的曲线无此保证。

#### 哪些弧最短（40）

最短线不一定存在。

〔图〕一条黑直线上挖去一小圆点。其左右各有红点，上、下两条红弧分别绕过空点，连接这两个端点。

变分法，最短线 $\Rightarrow$ 测地线〔箭下补“存在”〕。

测地线（短）$\Rightarrow$ 最短线。

> [!info] 补证 · 下确界和变分
> 在 $\mathbb R^2\setminus\{0\}$ 中，$(-1,0),(1,0)$ 间若能取长 $2$，等号迫使曲线沿直线单调前进，必过原点。以半径 $\epsilon$ 的半圆绕开，长度为 $2+(\pi-2)\epsilon$，趋向 $2$，故无最短弧。
> 对端点固定的光滑变分，设变分场为 $W$，原曲线为单位速，切向量为 $T$。将长度在原曲线处求导并分部积分得
> $$
> \delta L=\int\langle T,\nabla_s W\rangle ds=-\int\langle \nabla_sT,W\rangle ds.
> $$
> 边界项因 $W$ 在端点为零消失。若为光滑正则极小弧，可在参数片内任取紧支的切变分场，故 $\nabla_sT=0$。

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

> [!info] 订正与补证 · 先在坐标片内比较
> 给定测地线，取与它在 $p$ 正交的单位速测地线作 $c(v)$。由唯一性，原测地线恰为 $\widetilde v=0$ 这一条。在覆盖比较曲线的片内，要求 $\widetilde G(\widetilde u(t),\widetilde v(t))>0$，并不要求它对 $t$ 的导数为正。对同端点分段光滑曲线，
> $$
> L(\widetilde C)=\int_a^b\sqrt{\dot{\widetilde u}^2+\widetilde G\dot{\widetilde v}^2}\,dt
> \ge\int_a^b|\dot{\widetilde u}|\,dt
> \ge|\widetilde u(q)-\widetilde u(p)|=L(C).
> $$
> 等号要求 $\widetilde v$ 恒定且 $\widetilde u$ 单调。若要排除绕出坐标片的曲线，在片内取以 $p$ 为中心、闭包仍在片内的坐标圆盘，半径 $r$，度量最小特征值在闭盘有正下界 $m$。从 $p$ 到首次出盘至少花 $\sqrt m\,r$ 的长度。把原弧缩短至小于此值，即可和所有竞争弧比较。

### 5 常曲率的三种度量

常曲率曲面。$K_{\rm Gauss}=0$ 加上测地平行坐标系下，$\swarrow$

$$
K=-\frac1{\sqrt G}(\sqrt G)_{uu}.
$$

得 $(\sqrt G)_{uu}+K\sqrt G=0$。

解 $u$ 的线性微分方程，用特征方程代算，得 $\sqrt G$ 的表达式，代入初始条件，确认参数。

> [!info] 补证 · 先区分一般公式和零曲率
> 第 2 节的公式取 $E=1$，即得 $K=-h_{uu}/h$，其中 $h=\sqrt G>0$。这一步对变曲率也成立。原记 $K_{\rm Gauss}=0$ 仅为下列三种情况之一。以第 4 节的两条初值给出
> $$
> h(0,v)=1,\qquad h_u(0,v)=G_u(0,v)/(2h(0,v))=0.
> $$
> 固定 $v$，设 $K$ 为常数，特征方程为 $z^2+K=0$。若 $K=k^2>0$，通解 $A(v)\cos ku+B(v)\sin ku$。若 $K=0$，通解 $A(v)+B(v)u$。若 $K=-k^2<0$，通解 $A(v)\cosh ku+B(v)\sinh ku$。取 $k>0$，三者由两初值同得 $A=1,\ B=0$。度量系数 $G=h^2$，这解释了下一行中的平方。

有 $I$ 三种〔负曲率的根号据文〕

$$
I=\begin{cases}
du^2+\cos^2(\sqrt K\,u)\,dv^2,&K>0,\\
du^2+dv^2,&K=0,\\
du^2+\cosh^2(\sqrt{-K}\,u)\,dv^2,&K<0.
\end{cases}
$$

有常高斯曲率的任意曲面在局部上能保长映射。

> [!info] 订正与检验 · 必须是相同的常数
> 三种解分别满足 $h_{uu}=-k^2h,0,k^2h$，故由 $-h_{uu}/h$ 还原 $K$。正曲率取 $|u|<\pi/(2k)$ 并限制在原坐标片内，避免 $h=0$。在两张具有相同常曲率的曲面上，分别在任意指定点构造上述坐标片 $R_1,R_2$，缩小到公共参数域。因为两度量相同，$R_2\circ R_1^{-1}$ 保一切曲线的长度。不同常数不能这样等距，因为 $K$ 由度量确定。结论是局部的。

### 6 从初速度到法坐标

#### 指数映射（42–43）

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

所有方向参数均变为 $1$。

〔图〕上方斜平面 $T_pS$ 内有一实点，点外围一不规则波浪状轮廓。由此斜向左下作箭头，写 $\exp$，再一个向左下的箭头。下方画弯曲面片，里面一圈小轮廓，中央向外作多条辐线。

> [!info] 解释与补证 · 固定时刻，改变初速度
> 给定 $p$ 和 $v\in T_pS$ 才确定 $\gamma_v(0)=p,\ \gamma_v'(0)=v$ 的唯一局部测地线。把 $t$ 替为 $\lambda t$，测地线方程每项同乘 $\lambda^2$，新初速度为 $\lambda v$。由唯一性，在共同定义区间内 $\gamma_v(\lambda t)=\gamma_{\lambda v}(t)$。所以 $\exp_p(tv)=\gamma_v(t)$。原“均变为 1”指统一取参数值 $1$，速度大小仍为 $|v|$。
> 指数映射的自然定义域为解可延至 $1$ 的那些初向量。常值解及初值依赖保证它含零向量的小邻域，测地完备时才可对各点写整个切空间。

切空间上 $(v^1,v^2)$。

〔图〕从 $p$ 引出两弧，上弧斜向右上止于一点，旁记 $\exp(v_2)$，下弧向右下至另一点，旁记 $\exp v_1$。

〔图，原红黑两色〕左上有红色平面网格，四纵三横，内加一直角与右箭头。下方黑线勾球和弧线，上部叠画红色弯曲网格，箭头沿横弧向右，另沿中央纵弧向下和右缘斜向下。

> [!info] 补证 · 为什么能用初向量作点的坐标
> 由 $\exp_p(0)=p$ 及
> $$
> (d\exp_p)_0w=\left.\frac d{dt}\right|_{t=0}\exp_p(tw)=\gamma_w'(0)=w
> $$
> 可用逆函数定理选取零点的小圆盘，使 $\exp_p$ 在其上微分同胚。取 $T_pS$ 的正交单位基 $e_1,e_2$，把 $\exp_p^{-1}(q)=v^1e_1+v^2e_2$ 的分量作为 $q$ 的法坐标。图中的两个向量 $v_1,v_2$ 与分量 $v^1,v^2$ 要分开。

#### 中心点能消掉哪些项（43–44）

法坐标下，经过 $p$ 点的参数线。测地线是 $t$ 线性函数。因为 $\exp$，用定义域里的标记测地线。

还可以 $\Gamma^\alpha_{\beta\gamma}(p)=0$。

将 $I=\underline{1}$，归零后〔末短语近读，见局部图〕。

则 $\forall p$，从法坐标之下，度量的二阶导有几何意义。

> [!info] 补证 · 从径向直线到曲率
> 过 $p$ 的仿射测地线在法坐标里为 $t\mapsto tw$。图中不经过原点的网格线未必映成测地线。在 $t=0$ 代入方程，任意 $w$ 满足 $\sum_{ij}\Gamma^k_{ij}(p)w^iw^j=0$。取 $w=e_1,e_2,e_1+e_2$，结合下标对称，得每个 $\Gamma^k_{ij}(p)=0$。由于微分是恒等映射且基正交单位，$g_{ij}(p)=\delta_{ij}$，又
> $$
> \partial_k g_{ij}=\sum_l(\Gamma^l_{ki}g_{lj}+\Gamma^l_{kj}g_{il}),
> $$
> 所以 $\partial_k g_{ij}(p)=0$。这说明第 43 页末的单位化、归零只在中心点成立。
> 在 $p$，$r_{ij}$ 没有切向分量。把 $g_{ij}=r_i\cdot r_j$ 微分两次，组合
> $$
> \partial_{12}g_{12}-\tfrac12(\partial_{22}g_{11}+\partial_{11}g_{22})
> =r_{11}\cdot r_{22}-r_{12}\cdot r_{12}
> $$
> 时，三阶导项相消。右端在 $p$ 等于第二基本形式行列式。第一基本形式在 $p$ 的行列式为 $1$，故该二阶导组合正是 $K(p)$。

### 7 测地极坐标与测地圆

测地极坐标。仍从 $\exp$ 来。

$$
v^1=s\cos\theta,\qquad v^2=s\sin\theta.
$$

> [!info] 解释 · 从切平面引入极坐标
> 设 $e(\theta)=e_1\cos\theta+e_2\sin\theta$，记 $R(s,\theta)=\exp_p(se(\theta))$，$s>0$ 足够小，角度取局部连续支。固定 $\theta$ 时，$s$ 就是径向测地线的弧长。在中心 $s=0$，所有方向重合，极坐标失效。

球面坐标

1. 标准球坐标（测地极坐标）
2. 测地平行坐标
3. 球极投影的等温坐标
4. 其他

> [!info] 补充 · 在单位球面上比较前三种写法
> 取北极为中心，标准球坐标 $(\sin s\cos\theta,\sin s\sin\theta,\cos s)$，点乘两偏导得 $I=ds^2+\sin^2s\,d\theta^2$。沿赤道以 $v$ 为弧长，$u=\pi/2-s$、$v=\theta$，得 $I=du^2+\cos^2u\,dv^2$。从南极向赤道平面作球极投影，$\rho=\sin s/(1+\cos s)=\tan(s/2)$。用 $ds=2d\rho/(1+\rho^2)$、$\sin s=2\rho/(1+\rho^2)$，得
> $$
> I=\frac4{(1+\rho^2)^2}(d\rho^2+\rho^2d\theta^2)
> =\frac4{(1+x^2+y^2)^2}(dx^2+dy^2).
> $$
> 这里 $(x,y)=(\rho\cos\theta,\rho\sin\theta)$ 是等温坐标。原提纲末项仅记“其他”。

测地圆。$T_p\Sigma\to$ 中圆 $\to$ 由 $\exp$ 过去的测地圆。

〔图〕斜置的不规则闭合轮廓，右下有一处凹入，内有五条细线在近中心处交叉，右上两线之间标 $s$。

测地圆和 $s$ 测地线正交。

> [!info] 补证 · 高斯引理在曲面上的写法
> 小圆 $\{v\in T_p\Sigma:|v|=s\}$ 的像由 $\theta\mapsto R(s,\theta)$ 给出，半径固定。另一族是 $\theta$ 固定、$s$ 变化的测地线。因 $|R_s|=1$ 且 $R_{ss}$ 法向，
> $$
> \partial_s\langle R_s,R_\theta\rangle
> =\langle R_{ss},R_\theta\rangle+\tfrac12\partial_\theta |R_s|^2=0.
> $$
> 而 $R(0,\theta)=p$，所以 $R_\theta(0,\theta)=0$。初值和导数均为零，故 $R_s\perp R_\theta$。这里没有断言每一条穿圆的测地线都正交。
> 写 $H=|R_\theta|$，则 $I=ds^2+H^2d\theta^2$，在小圆环上 $H>0$。任何从中心出发、终点半径为 $s$ 的弧，长度至少为径向变化量 $s$，出邻域的弧先达到更大的某个固定半径。径向弧达到下界，因此小圆也就是等距集。由 $(d\exp_p)_0=\mathrm{Id}$ 得 $H/s\to1$。与第 5 节的平行坐标不同，这里 $H(0,\theta)=0,\ H_s(0,\theta)=1$（右导数）。下一页所用的小圆周长和圆盘面积分别是
> $$
> L(s)=\int_0^{2\pi}H(s,\theta)d\theta,\qquad
> A(s)=\int_0^s L(t)\,dt.
> $$
