# 微分几何 · 物理第 38–44 页保真转写

按各页栏序录入。〔图〕、〔边〕、〔承〕标示图像、边注与接缝，〔据文〕标示以邻行恢复的读法。图中重叠或极淡处保留局部图依据。

## 第 38 页

### 左栏　光速与图

以 $C_{\text{光}}=1$。是推基，光速不变原理。洛仑兹度量，内蕴的度量。

〔图〕两条长曲线相交，由交点向上标 $X_u$，向右下标 $X_v$ 并划线，另有右上箭头。下部同一长线旁套画多圈，旁写 $(f\cos\theta,f\sin\theta,u)$〔据文〕，右上另有极淡的两行数字样笔迹。下图两条弯线旁有向右延展的轮廓，由交点向右上作一条黑直线。〔边〕左下短横，纸边“步初值”〔首字有缺，承上页右下“用处是下”〕。

### 右栏　解的完备性续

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

## 第 39 页

### 左栏　与测地线有关的坐标系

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

### 右栏　正交参数下的活动标架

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

## 第 40 页

### 左栏　最短线与测地线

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

### 右栏　曲率、挠率与测地线方程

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

## 第 41 页

### 左栏　测地平行坐标系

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

### 右栏　例 1 续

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

## 第 42 页

### 左栏　常曲率曲面续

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

### 左栏　法坐标系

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

### 右栏　例 1 续及可展曲面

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

## 第 43 页

### 左栏　指数映射与法坐标

所有方向参数均变为 $1$。

〔图〕上方斜平面 $T_pS$ 内有一实点，点外围一不规则波浪状轮廓。由此斜向左下作箭头，写 $\exp$，再一个向左下的箭头。下方画弯曲面片，里面一圈小轮廓，中央向外作多条辐线。

切空间上 $(v^1,v^2)$。

〔图〕从 $p$ 引出两弧，上弧斜向右上止于一点，旁记 $\exp(v_2)$，下弧向右下至另一点，旁记 $\exp v_1$。

〔图，原红黑两色〕左上有红色平面网格，四纵三横，内加一直角与右箭头。下方黑线勾球和弧线，上部叠画红色弯曲网格，箭头沿横弧向右，另沿中央纵弧向下和右缘斜向下。

法坐标下，经过 $p$ 点的参数线。测地线是 $t$ 线性函数。因为 $\exp$，用定义域里的标记测地线。

还可以 $\Gamma^\alpha_{\beta\gamma}(p)=0$。

将 $I=\underline{1}$，归零后〔末短语近读，见局部图〕。

### 右栏　求和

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

## 第 44 页

### 左栏　法坐标续与测地极坐标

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
