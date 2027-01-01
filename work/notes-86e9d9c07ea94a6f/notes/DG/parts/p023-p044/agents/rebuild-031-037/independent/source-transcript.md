# 微分几何原序转写 · 第 31–37 页

原稿文字与公式用正文色。〔〕标示图形、可见改写和接缝。红色标出原稿明确要求补写的位置。 原有误写与重复照录，疑项及恢复依据见对照表。

## 第 31 页

### 左栏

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

### 右栏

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

## 第 32 页

### 左栏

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

$\left.\dfrac{dJ}{d\varepsilon}\right|_{\varepsilon=0}=0$，临界点，〔沿变变量求导〕。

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

### 右栏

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

## 第 33 页

### 左栏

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

Fréchet 导数〔下记“强导”〕。

Gâteaux 导数〔下记“弱导数”〕。

### 右栏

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

## 第 34 页

### 左栏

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
(1+u_y)^2u_x-2u_xu_yu_{xy}+(1+u_x^2)u_{xy}=0.
$$

与平均曲率的关系，$\Longleftrightarrow H=0$。

★ 变分法，研究高斯曲率。

取 $g_0$ 是度量。

$g=e^{2u}g_0$，〔由 $e^{2u}$ 斜箭指“共形因子”〕。

要求 $k$ 是常数，$\Rightarrow\ \Delta_0u-k_0+\lambda e^{2u}=0$。

得出方程，为临界〔条件〕，可以得出利维尔泛函。

### 右栏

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

## 第 35 页

### 左栏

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

### 右栏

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

## 第 36 页

### 左栏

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

### 右栏

$$
\begin{pmatrix}\Gamma^1_{1\beta}&\Gamma^1_{2\beta}\\\Gamma^2_{1\beta}&\Gamma^2_{2\beta}\end{pmatrix}.
$$

看 $(11)$ 元素。

$$
\frac{\partial\Gamma^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\sum_{\eta=1}^2\Gamma^1_{\eta\gamma}\Gamma^\eta_{1\beta}
$$

$$
-\sum_{\eta=1}^2\Gamma^1_{\eta\beta}\Gamma^\eta_{1\gamma}.
$$

$$
\frac{\partial\Gamma^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\Gamma^1_{1\gamma}\Gamma^1_{1\beta}+\Gamma^1_{2\gamma}\Gamma^2_{1\beta}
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

是矩阵 $K=GR^\cdot{}_{\cdot\beta\gamma}$ 中的 $(\delta,\alpha)$ 元，是反一下的。

## 第 37 页

### 左栏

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

### 右栏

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
