# 微分几何 · 曲面与测地线

黑字保留原文、原注和图示关系。红字标记原稿明确留待完成的位置。中性编号指向辨读记录。蓝色信息框给出补证、订正或新增解释。

## 目录

- [[#一　从两基本形式判定平面与球面]]
- [[#二　活动标架、度量与指标]]
- [[#三　自伴随变换、主方向与主曲率]]
- [[#四　如何由内积求标架的导数]]
- [[#五　换坐标、相容条件与曲面基本定理]]
- [[#六　高斯曲率与内在几何]]
- [[#七　常曲率、极小曲面与亏格]]
- [[#八　测地曲率、测地线与初值问题]]
- [[#九　用测地极坐标比较两个常曲率曲面]]

## 一　从两基本形式判定平面与球面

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

## 二　活动标架、度量与指标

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

## 三　自伴随变换、主方向与主曲率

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

## 四　如何由内积求标架的导数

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

## 五　换坐标、相容条件与曲面基本定理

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

## 六　高斯曲率与内在几何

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
> ![常负曲率的两条分支](crops/p028-negative-800.jpg)

## 七　常曲率、极小曲面与亏格

找有常数的高斯曲率。 为正，封闭凸曲面间差一个刚体运动。 为负。图上口是小椭圆，左右两条内凹的边线下展到宽口，口沿由上下两弧围成。

![负曲率例图](crops/p023-horn-260.jpg)

> [!info] 补证　常正曲率的闭凸情形
> 原句须比较同一常数 $K=c^2>0$ 下的光滑闭凸曲面，$c>0$。以内部一点为原点，取外法向量，支撑函数 $p=r\cdot n>0$。本框为便于取正主曲率，临时用 $A=dn=-W$，$h=\operatorname{tr}A/2$。凸性及 $K>0$ 使 $A$ 两特征值皆正，故 $h\ge c$。置切向量场 $X=r-pn$，其协变导数为 $\mathrm{Id}-pA$。Codazzi 缩并得 $\operatorname{div}A=\nabla(2h)$，故 $P=2h\,\mathrm{Id}-A$ 的散度为零。取迹得
> $$
> \operatorname{div}X=2(1-ph),\qquad\operatorname{div}(PX)=2(h-pK).
> $$
> 后一式用 $PA=K\,\mathrm{Id}$，可在主基中直接验算。闭面上两散度积分均为零，故 $\int h\,dA=c^2\int p\,dA\le c\int ph\,dA=c\int dA$。由 $h\ge c$ 知处处取等，故 $A=c\,\mathrm{Id}$，第一节即给半径 $1/c$ 的球面。曲面紧致且在球面中局部开，像是整个球面，因此两者只差刚体运动。

$H=0$，极小曲面。几何意义。 图中四条弯边围出一片曲面，右侧写「固定边界，找面积极小」。

![固定边界与极小曲面](crops/p023-boundary-fig-260.jpg)

> [!info] 解释　固定边界时面积的一阶变化
> 用原约定 $W=-dn$，$H=\tfrac12\operatorname{tr}W$。对法向变分 $r_t=r+t\varphi n$，令 $\varphi$ 在边界为零，得 $\dot g_{ij}=-2\varphi b_{ij}$，故 $\dot{dA}=\frac12 g^{ij}\dot g_{ij}dA=-2\varphi H\,dA$。对所有内部支撑的 $\varphi$ 面积一阶变化均为零，等价于 $H=0$。这给出面积极小的必要条件，不能仅靠它判断全局最小。

亏格 $g$，描述洞。 左图球面，中间有前实后淡的一圈，下面标 $0$。 右图环面，内外两圈之间右下画一条绕管的小环，下面标 $1$。

![亏格为零和一的两张图](crops/p023-genus-two-260.jpg)

度量 1．正常值，球面度量。 2．$K=0$，欧氏度量。 3．$K<0$，双曲度量。

> [!info] 解释　图里的两个整数
> 对闭、连通、可定向曲面，亏格计把手数，球面的 $g=0$，环面的 $g=1$。图后的三种度量按常曲率符号排列。这里的度量指内在长度规则，常零曲率的环面例子可以由平面矩形粘合对边得到，不能由图上环面的外观直接推出它在三维欧氏空间中的诱导度量平坦。

## 八　测地曲率、测地线与初值问题

6.1　测地线 ① 测地曲率为 $0$。 ② 最短曲线。 ③ 切向量沿曲线平行移动。

记曲率。 图中曲面片上有弯曲线经过 $P$，$P$ 向右画短箭头，右下标「切向」。 从 $P$ 竖直向上画 $\vec n$，向右上斜画 $\beta$，两方向之间标角 $\theta$。

![沿曲线的切向、主法向与曲面法向](crops/p028-N-angle-260.jpg)

$k_n=k\cos\theta$。

取 $k\sin\theta$，测地曲率，内在，定义是外在。

> [!info] 解释　法曲率与测地曲率的分解
> 设曲线以弧长 $s$ 参数化，$T=dr/ds$，$J T=n\times T$。由 $T\cdot T=1$，可写 $dT/ds=k_n n+k_g JT$。若 $k=\|dT/ds\|\ne0$，令主法向量为 $\beta=(dT/ds)/k$。取从 $n$ 朝 $JT$ 量到 $\beta$ 的有向角 $\theta$，便有 $k_n=k\cos\theta$ 与 $k_g=k\sin\theta$。若只量无向夹角，则后一式左边应为 $|k_g|$。$k=0$ 时两分量均为零，无须定义 $\beta$。

曲面参数 $(u^1,u^2)$。 在正交参数网上。 图中两条近横、两条近竖的弯曲参数线交织，右侧标 $u,v$；粗曲线 $C$ 由左下往右上穿网，在与 $u$ 线交会处画小角。

![坐标网格、曲线及其夹角](crops/p029-grid-and-u-260.jpg)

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

![球面方向示意](crops/p029-s-curves-full-260.jpg)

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

![穿孔平面上分置原点两侧的两点](crops/p030-puncture-fig-260.jpg)

> [!info] 例一　穿孔平面的两个点
> 斜线记号按 $\mathbb R^2\setminus\{0\}$ 理解。图示两点若在同一直线上、原点分隔两点，连接它们的平面直线段一定通过缺点。平直度量的测地线只能是直线，故没有连接两点的测地线。绕半径 $\varepsilon$ 的小半圆，长度比直线距离多 $(\pi-2)\varepsilon$，距离下确界仍为欧氏距离，却不能取到。

## 九　用测地极坐标比较两个常曲率曲面

> [!info] 订正　相同曲率能推出什么
> 两曲面的 $K$ 相同本身通常不足以判断等距，原句「不能有」也排除了曲面与自身的恒等映射。例如在 $0<u<1$，取 $A(u)=e^{u^2}$，$B(u)=A(u)(1+\int_0^u e^{-2t^2}\,dt)$。直接微分得 $B^{\prime\prime}/B=A^{\prime\prime}/A=2+4u^2$，故 $du^2+A^2dv^2$ 和 $du^2+B^2dv^2$ 的曲率同为 $-2-4u^2$。若有局部等距，曲率对 $u$ 的单调性迫使它形如 $(u,v)\mapsto(u,V(u,v))$。交叉项给 $V_u V_v=0$，可逆性给 $V_v\ne0$，故 $V$ 只依赖 $v$，但 $|V_v|=A/B$ 严格依赖 $u$，矛盾。若要实际曲面片，可同时把 $A,B$ 缩小同一常数倍使导数绝对值小于一。缩小后的函数 $f$ 可作回转半径，取高度导数 $\sqrt{1-(f^\prime)^2}$ 即得这些局部度量。
>
> 若两者有同一常曲率 $K_0$，可在对应点取以弧长 $\rho$ 和初方向角 $\phi$ 为坐标的局部测地极坐标。初值与极坐标的存在性已在第八节证明。设 $T=\partial_\rho,J=\partial_\phi$，则 $\nabla_TT=0$，$\nabla_TJ=\nabla_JT$，故 $\partial_\rho\langle T,J\rangle=\frac12\partial_\phi\langle T,T\rangle=0$。起点 $J=0$，故始终正交。由曲率定义 $\nabla_T^2J=R(T,J)T=-K_0J$，把 $J$ 写作垂直平行单位向量的 $f(\rho)$ 倍，得 $f''+K_0 f=0,\ f(0)=0,\ f'(0)=1$，末个初值来自单位初方向对角度的导数。两边同一初值给同一 $f$，所以两度量均为 $d\rho^2+f(\rho)^2d\phi^2$。在中心用两切平面间的线性等距及指数映射接合，得到局部等距。
