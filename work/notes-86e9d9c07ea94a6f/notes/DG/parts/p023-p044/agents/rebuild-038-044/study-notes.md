# 微分几何 · 第 38–44 页复习

黑色保留课堂内容，蓝框标明补充、订正和证明。原红笔提示以文字标注。页码为 PDF 物理页。

## 目录

1. [[#1 光速与相容系统]]
2. [[#2 正交参数和活动标架]]
3. [[#3 测地线方程与可展曲面]]
4. [[#4 坐标单位化与局部最短性]]
5. [[#5 常曲率的三种度量]]
6. [[#6 从初速度到法坐标]]
7. [[#7 测地极坐标与测地圆]]

## 1 光速与相容系统

### 单位与图示（38）

以 $C_{\text{光}}=1$。是推基，光速不变原理。洛仑兹度量，内蕴的度量。

〔图〕两条长曲线相交，由交点向上标 $X_u$，向右下标 $X_v$ 并划线，另有右上箭头。下部同一长线旁套画多圈，旁写 $(f\cos\theta,f\sin\theta,u)$〔据文〕，右上另有极淡的两行数字样笔迹。下图两条弯线旁有向右延展的轮廓，由交点向右上作一条黑直线。〔边〕左下短横，纸边“步初值”〔首字有缺，承上页右下“用处是下”〕。

> [!info] 解释 · 两种度量语境
> 取光速为一，平直时空的一种符号约定为 $-dt^2+dx^2+dy^2+dz^2$。光线满足该式为零。后文讨论的曲面第一基本形式为正定。图旁的三分量若按回转面 $X=(f(u)\cos\theta,f(u)\sin\theta,u)$ 读，直接点乘得 $X_u\cdot X_\theta=0$、$I=(1+f'^2)du^2+f^2d\theta^2$，须避开 $f=0$ 的坐标退化点。

### 固定一条线，再向外延拓（37–38）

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

## 2 正交参数和活动标架

### 从度量算联络与曲率（39）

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

### 曲线上的三种量（39–40）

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

## 3 测地线方程与可展曲面

### 求和怎样展开（40、43）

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

### 例 1 的第一条路线（40–42）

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

### 例 1 的第二条路线（42）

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

### 等温坐标（42）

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

## 4 坐标单位化与局部最短性

### 两族正交曲线（39）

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

### 构造测地平行坐标（41）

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

### 哪些弧最短（40）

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

## 5 常曲率的三种度量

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

## 6 从初速度到法坐标

### 指数映射（42–43）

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

### 中心点能消掉哪些项（43–44）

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

## 7 测地极坐标与测地圆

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
