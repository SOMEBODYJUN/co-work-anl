# 微分几何 · 物理页 45–67 原序转写（首读提议稿）

协调 RUN `notes-86e9d9c07ea94a6f`。下文依 45–52、53–60、61–67 三个实际首读小段拼接；各小段的逐单元映射和证据保持在 `agents/rebuild-*/` 原目录。此阅读稿尚未通过全稿独立二读或终审。


## 物理页 45–52

### 微分几何 · 原序转写（物理页 45–52）

#### 物理页 45

**高斯曲率几何意义**

测地平行坐标的二阶展开。

![原图，单独一个近圆形闭圈，无标字及半径](agents/rebuild-045-052/details/45_251_414_557_672_220.png)

测地极坐标下（原红笔“12am 〔DG45a〕题”，[原字](agents/rebuild-045-052/details/45_445_667_764_800_660.png)）

测地圆周长与测地圆面积。

**双曲度量**

$K\equiv-1$。

伪球面（向右分两支）

上支　不完备（不能无限伸长）。

下支　不内蕴。

**双曲几何模型**

内蕴，上半面，单位圆盘。

外在，洛伦兹模型。

一

1. $H^2=\{z=x+yi\mid y>0\}$。

$$
ds^2=\frac{dx^2+dy^2}{y^2}=\frac{|dz|^2}{(\operatorname{Im}z)^2}.
$$

是等温坐标系。

2. 测地线

#### 物理页 46

![原图，上半面中的三条竖线、横轴和半圆](agents/rebuild-045-052/details/46_49_96_607_557_220.png)

横轴上方有一段半圆弧，两端都标了直角。三条近竖直线穿过横轴。

双曲〔DG46a 左〕＝双曲度量〔DG46a 右〕。[图下原字](agents/rebuild-045-052/details/46_52_550_627_809_660.png)

套 $\Gamma$，凑微分，用 ODE。

$$
L=\int_0^1\frac{\sqrt{\left(\frac{dt}{dt}\right)^2}\,dt}{t^2}=\infty.
$$

接近实轴，$L$ 越大。

**单位圆盘**

$D=\{w\in\mathbb C\mid |w|<1\}$。

$$
ds=\frac{4(dx^2+dy^2)}{(1-(x^2+y^2))^2}=\frac{4|dw|^2}{(1-|w|^2)^2}.
$$

仍是等温坐标。

由 $w=\dfrac{z-i}{z+i}$ 是等距 $H^2\to D$ 的变换。

原红笔近读“（单点等距），扩充至面”。

![原图，上半面到圆盘的多色对应及右侧红注](agents/rebuild-045-052/details/46_41_1996_1101_2521_220.png)

左为黑横轴、竖轴，交点上方有点 $i$，更高处红字 $i\infty$。横轴右侧另有黑点。

右为黑色圆周，深蓝横径，右端有数种颜色的点和短笔。

红色横线从原点指到左端，红弧由 $i$ 指到圆心附近，红斜线从 $i\infty$ 旁指到右端。深蓝竖线及长弧连到靠右的径上。

左有过原点的红色大弯线、黄与浅蓝拱弧、橙色竖线。圆内有黄斜线及下方浅蓝、橙两弧。

#### 物理页 47

两模型测地线可双方向无限延长。

① 上半面

![横竖两轴，红笔在轴上及右下写两端的反常积分](agents/rebuild-045-052/details/47_59_444_605_815_220.png)

横轴上方靠左红字 $L=\infty$，旁有弯笔。

竖轴右上红笔 $\displaystyle\int_0^1\sqrt{\mathrm I}=\int_0^1\frac1y$，右下 $\displaystyle\int_1^\infty\frac1y$。

**希尔伯特定理**

$E^3$ 中不存在完备的第一基本形式为双曲度量的曲面。（“为”处有重笔。）

从公理意义下，双曲几何

直线——测地线。

第 5 公设失效。

**洛伦兹模型（外在）**

$M^3$ 中存在完备，$\mathrm I$ 为双曲度量的曲面。

单叶双曲面（类比于 $\mathbb R^3$ 中球面）。

$\mathbb R^3+\begin{pmatrix}-1&&\\&1&\\&&1\end{pmatrix}$ 外在度量下

![三根坐标轴，竖轴记 t，右箭头与左下斜轴所在平面记作 R²](agents/rebuild-045-052/details/47_68_2222_838_2529_220.png)

#### 物理页 48

$ds^2=dx^2+dy^2-dt^2$。

长度定义 $\langle X,X\rangle=x^2+y^2-t^2$。

同样，从嵌入〔一处交叉重笔〕推广过来。

$H^2=\{(x,y,t)\in\mathbb R^{2,1}\mid x^2+y^2-t^2=-1, t>0\}$。

从解析几何的角度看。

![三轴中的双曲面上叶，椭圆截面、最低处的短线和 1、右旁的曲率标注](agents/rebuild-045-052/details/48_40_854_764_1160_220.png)

上叶底部靠近竖轴，旁有短划和 $1$，上方画出一圈截线。

$H^2_{\mathrm{gauss}}=-1$。

参数化。

$$
(x,y,t)=(\sinh\rho\cos\theta,\sinh\rho\sin\theta,\cosh\rho).
$$

$$
ds^2=d\rho^2+\sinh^2\,d\theta^2.
$$

双曲度量测地极坐标。

构造映射到单位圆盘。

![黑色上叶和中心轴，蓝色投影线、圆盘及右侧坐标变换](agents/rebuild-045-052/details/48_94_1865_810_2470_220.png)

黑色上叶有椭圆状截线，黑竖轴贯穿其下。

两条蓝色外斜线会于轴上 $-1$ 处，蓝色圆周的后半以断续笔画表示。另有一线由该点穿过蓝圆内通向上叶。

图右蓝笔 $(x,y,t)\longrightarrow\left(\dfrac{x}{1+t},\dfrac{y}{1+t}\right)$。

#### 物理页 49

所以模型完备。

**平行移动**

切向量是可平行移动的。

“内蕴定义的平行移动”

外在定义：$X(u_1,u_2)$ 是一个 $S$ 上切向量场。

$X(u_1,u_1)=\displaystyle\sum_{\alpha=1}^2 X^\alpha r_\alpha$。

$$
dX(u^1,u^2)=\sum(dX^\alpha r_\alpha+X^\alpha dr_\alpha).
$$

代入[〔DG49a〕](agents/rebuild-045-052/details/49_119_1275_495_1378_660.png)公式

$$
\sum\left(dX^\alpha+\sum\sum X^\beta\Gamma^\alpha_{\beta\gamma}\,du^\gamma\right)r_\alpha+\sum\sum X^\alpha du^\beta b_{\alpha\beta}\vec n.
$$

红波线划在左边的括号项下。

红字 $DX(u^1,u^2)$

$=dX(u^1,u^2)$。

右侧淡蓝笔另起 $d(XY)$

$=(dX\,Y)+(dY\cdot X)$

$=\left(\displaystyle\sum_{\alpha=1}^2 X^\alpha(u_1,u_2)r_\alpha\right)+$（[原笔到此](agents/rebuild-045-052/details/49_933_1197_1513_1649_660.png)）。

**性质**

$D(X+Y)=DX+DY$。

$D(f\cdot X)=df\cdot X+f\cdot DX$。

$d(X\cdot Y)=DX\cdot Y+X\cdot DY$。

$dX\cdot Y=DX\cdot Y$

向上箭头指向上一式右端的 $DX\cdot Y$。

#### 物理页 50

取一条曲线。

![从左下向右上的一条黑色弯曲线，中段较平，两端较陡](agents/rebuild-045-052/details/50_97_348_490_633_220.png)

沿曲线定义一个切向

只是曲面切量，

$X(t)$。

$$
\frac{DX(t)}{dt}=\left(\frac{dX(t)}{dt}\right)^T
$$

沿曲线定义的协变导数

$$
=\sum_{\alpha=1}^{2}\frac{d(X^\alpha(t))}{dt}r_\alpha\big).
$$

![右侧淡蓝图，可见几条近竖的长弧、横弧及向右上的斜弧](agents/rebuild-045-052/details/50_1000_830_1620_1666_220.png)

斜弧上两处有向上及右下的箭形，右下箭头与一段[波状连笔](agents/rebuild-045-052/details/50_1200_1060_1500_1310_660.png)交叠。

**定义**　切向量场 $X(t)$ 沿曲线平行：

$\displaystyle\frac{D(X(t))}{dt}=0$。

$$
\left(\frac{d(X^\alpha(t)r_\alpha)}{dt}\right)^T=0.
$$

$u^\gamma$ 是曲线 $C$ 的 $u^\gamma(t)$。

[故](agents/rebuild-045-052/details/50_70_1789_203_1895_1100.png)　$\displaystyle \sum\frac{dX^\alpha(t)}{dt}+\Gamma^\alpha_{\beta\gamma}X^\beta(t)\frac{du^\gamma(t)}{dt}$

一阶线性微分方程组

给初得解。$X_0$，$t_0$。

给定曲线 $C$，$C$ 上一点 $P$，给定曲面向量。

![一条先上升后下凹再上升的曲线，十二根大致向上的箭杆沿线分布](agents/rebuild-045-052/details/50_140_2210_784_2495_220.png)

左侧第一根箭上方写 $X_0$，线下写 $X_a$ 和 $a$。

末箭下方写 $b$，右侧写 $X_b$。

#### 物理页 51

$X_a\to X_b$。

$P_a^b\quad T_aS\to T_bS$

$\vec X_a\to\vec X_b$

是线性同构。

是保内积的：

$$
\frac{d(X(t)\cdot Y(t))}{dt}=\frac{DX(t)}{dt}Y(t)+X(t)\frac{DY(t)}{dt}=0.
$$

内积不依赖于 $t$，即 $X(t)Y(t)\equiv C$。

右侧有极细短斜笔。

当 $\displaystyle\frac D{ds}\left(\frac{dr(s)}{ds}\right)=0$

$\displaystyle\frac D{ds}\left(\frac{du^\alpha(s)}{ds}\right)=0$

$$
\frac{du^\alpha}{ds}+\left(\sum\Gamma^\alpha_{\beta\gamma} X^\beta\frac{du^\gamma}{ds}\right)
$$

$\Gamma^\gamma_{\alpha\beta}\ne0$ 的几何解释是曲面的平行移动与欧氏平行移动差多少。

可以定义曲率：

![左图圆中一条下凹弧，右图两个垂直方向](agents/rebuild-045-052/details/51_315_2153_838_2502_220.png)

圆内下部一点起，向上弧线标 $v$，斜向右的箭头标 $u$，底部弧上还有向右的小箭。

右图共起点，向上标 $u$，向右标 $v$，横线上有两处箭形。

上方写 $T_p S$，后有[一短竖弧](agents/rebuild-045-052/details/51_689_2150_839_2226_880.png)。

#### 物理页 52

![由三段弧围成的回路，各边上散列不同方向的箭头](agents/rebuild-045-052/details/52_65_147_524_598_220.png)

右下交点一箭向右上，一箭近竖直。沿右边至顶点有成对的箭，顶端向左上及右上，左弧上亦有方向标记。

左下交会处两粗箭向右和右下，细箭向左下，另有角弧、[短竖和点](agents/rebuild-045-052/details/52_65_444_232_585_880.png)。

移动一周，方向不[〔DG52a〕](agents/rebuild-045-052/details/52_371_623_497_722_1320.png)。

① 高斯曲率（局部）

② 平行移动，非局部

**定义**　与路径无关的平行向量场

$\exists X(t)$，则 $k_{\mathrm{gauss}}\equiv0$。

proof：

从平行移动出发定义曲率。

内蕴度量

协变导数

右侧大括号把两行合到

Levi-Civita 联络。

$\Gamma$ 是 Levi Civita 的坐标表示。


## 物理页 53–60

### 微分几何 · 原序转写（第 53–60 页）

#### 第 53 页

**无度量的联络**

源于推广方向导数 $\longrightarrow$ 联络。

$\swarrow$ 李导数。

推广。向量场沿某向量的方向导数。

$$
\left.\frac{dF}{dv}\right|_p=\begin{pmatrix}f_1\\ \vdots\\f_n\end{pmatrix}\quad\text{沿分量}.
$$

向量场 $Y$ 沿 $X$ 的方向导数。

$Y=(\vec v_1,\vec v_2,\ldots,\vec v_n)^{\mathsf T}$。

$$
\left.\frac{dF}{dY}\right|_p=\begin{pmatrix}\left.\dfrac{df}{dx_1}\right|_p\\ \vdots\\ \left.\dfrac{df}{dx_n}\right|_p\end{pmatrix}.
$$

求导后，$\dfrac{dF}{dY}=\vec v(x)$，仍是向量场（$x$ 后有一处重描）。

右侧蓝笔画出弯折的面状轮廓，其内一条左右起伏的曲线，左端附近圈点，中段有十字，沿线多条短线与回钩横穿曲线。

![曲线及横穿曲线的蓝色线束](agents/rebuild-053-060/figures/DG-053-10.png)

其下另有数个竖弧及回钩，斜长线穿过中间数笔，在右端折向右上。

![N53 下方蓝笔试画](agents/rebuild-053-060/figures/DG-053-11.png)

记号 $\nabla_XY$，读为 $Y$ 沿 $X$ 的方向导数。

输入 $Y$ 与 $X$。

输出一个向量场，值为

$$
\left.\frac{dY}{dX}\right|_p=\begin{pmatrix}\left.\dfrac{dY_1}{dx_1}\right|_p\\ \vdots\\ \left.\dfrac{dY_n}{dx_n}\right|_p\end{pmatrix}.
$$

此时推广到流型 $M$。

$\nabla_XY=D_XY$，$f\in C^\infty(M)$。

（1）$D_{f\cdot X}=fD_XY$。（原式左边未写 $Y$。）

旁注 $f\cdot X=(f\cdot x_1,\ldots,fx_n)^{\mathsf T}$。

（2）$D_X(f\cdot Y)=f\cdot D_XY+\dfrac{df}{dX}Y$。

$\dfrac{df}{dX}$ 下标出 $X(f)$。

#### 第 54 页

**联络**，操作 $D$（$\nabla$）。

满足公理（1）（2）。

联络，流型上的一个几何结构。

$\longrightarrow$ 用于曲率。

**李导数**

向量场分三支。

其一，切向量（旁画竖列）。

其二，算子 $\left(\sum_{i=1}^n\dfrac{\partial}{\partial x_i}X_i\right)=X$。

旁记 $\mathcal A(M)=C^\infty(M)$。

其三，常微分方程组。

从 $X\to F$。

流形 $\Rightarrow$（箭头后未续字）。

$X$，$\Phi$（括内有重描），有另一个向量场。数条曲线弯绕成束。上部同一条线附近标蓝色 $t$、$p$、$t=0$，两个向上箭头分别配 $Y_0,Y_t$。

![向量场的流线和异点向量](agents/rebuild-053-060/figures/DG-054-13.png)

左侧蓝笔从 $t$ 折向曲线，第二支箭头位于第一支右方。

李导数，$[X,Y]\longrightarrow$ 向量场。

$L_XY$（$Y$ 沿 $X$）$=$ <span style="color:red">〔原等号右侧未填〕</span>

取一条线。

$(\Phi_t)_*$，切映射。

一族参数化微分同胚。

方框内有分散的纵向、斜向短线及钩形箭头。

![方框小图](agents/rebuild-053-060/figures/DG-054-20.png)

定住 $t$，

#### 第 55 页

$\Phi_t$ 确定。

$T_pP\longrightarrow T_qP$。

曲线上左侧 $p$ 处画 $Y_p$ 向上，右侧同一点引两条射线，较陡的一支标 $Y_t$，斜向右上的一支标 $(\Phi_t)_*(Y_0)$。

![一点的向量与另一点的两条射线](agents/rebuild-053-060/figures/DG-055-03.png)

$$
\lim_{t\to0}\frac{(\Phi_t)_*(Y_0)-Y_t}{t}.
$$

$(\Phi_{-t})_*(Y_t)\in T_pP$。

右边另起 $\Phi_t^*=d\Phi_t($，笔迹至左括号即止。

$$
\lim_{t\to0}\frac{(\Phi_{-t})_*(Y_t)-Y_p}{t}.
$$

旁记“一样”。

① 即向量场 $Y$ 被向量场 $X$ 的流以切映射方向输运时的变化率。

② $X,Y$ 两个微分算子非交换。

$[X,Y]=X\circ Y-Y\circ X$。

③ 沿 $X$ 与 $Y$ 流动。

两条黑色 $X$ 流线与两条蓝色 $Y$ 流线相交，交点着黑，四边标 $t,t,-t,-t$。

![黑蓝网格](agents/rebuild-053-060/figures/DG-055-13.png)

再画四段带箭头曲线，左下黑点出发，向上、向右、向下、折回到另一黑点。下边虚线连两点，旁记“有缺口”。

![回路缺口与橙色箭头](agents/rebuild-053-060/figures/DG-055-14.png)

橙箭头由缺口斜指右上方的“李括号流〔重描〕，第 3 向量场”。

$D_XY$ 的 $D$ 是一个新结构。

$L_XY$ 无任何新结构。

#### 第 56 页

**协变导数 $\Longleftrightarrow$ 平行移动**。

协变导数下方的箭头指向“向量场”。

平行移动下记“沿线”。

曲线左段有一支斜出向右上的箭头，中央有沿曲线向右的箭头，右端记“切向量场”。

![带切向量的有向曲线](agents/rebuild-053-060/figures/DG-056-04.png)

若 $\exists V(t)$，s.t.

$\nabla_{\dot\gamma(t)} V(t)=0$（要求），

则 $V(t)$ 是沿 $\gamma(t)$ 平行移动。

$V(t)$ 诱导 $\Pi_{p\to q}\colon T_pM\to T_qM$。

反过来，$\Pi\colon T_pM\to T_qM$。

下画一条先上升、后下降、再上升的曲线。

![不带标签的第二条曲线](agents/rebuild-053-060/figures/DG-056-10.png)

满足 $\Pi_{p\to p}=\mathrm{id}$，

$$
\Pi_{p\to r}=\Pi_{q\to r}\circ\Pi_{p\to q},
$$

光滑移动。

则 $\widetilde X(t)\,\Pi_{p\leftarrow\gamma(t)}(X(\gamma(t)))\in T_pM$（两项之间未见清楚等号）。

“这图”。

$$
\nabla_v X=\lim_{t\to0}\frac{\widetilde X(t)-X(p)}{t}.
$$

和 $L$ 不同在于 $\Phi$ 是天然有。

#### 第 57 页

推导 $D_XY$ 的坐标表示。

页右上有一短横、一斜点和一短竖。

![N57 右上浅痕](agents/rebuild-053-060/figures/DG-057-02.png)

$(U,\varphi)\sim M$。

$$
X|_U=\sum X^\alpha\frac{\partial}{\partial u^\alpha},
$$

$$
Y|_U=\sum X^\beta\frac{\partial}{\partial u^\beta}.
$$

则 $D_XY$ 在 $U$ 下局部坐标表示为

用公理，

$$
=\sum X^\alpha D_{\frac{\partial}{\partial u^\alpha}}\sum Y^\beta\frac{\partial}{\partial u^\beta}
$$

由（2），

$$
=X^\alpha\left(\frac{\partial Y^\beta}{\partial u^\alpha}\frac{\partial}{\partial u^\beta}+Y^\beta D_{\frac{\partial}{\partial u^\alpha}}\frac{\partial}{\partial u^\beta}\right).
$$

蓝色波浪线下以两斜线将 $D_{\partial_\alpha}\partial_\beta$ 连到 $\left(\Gamma^\gamma_{\beta\alpha}\frac{\partial}{\partial u^\gamma}\right)$，旁注“3 指标”。

![R57b 蓝笔三指标](agents/rebuild-053-060/figures/DG-057-11.png)

一旦 $\Gamma$ 定了，一切协变导数定了。

$D_XY$ 的挠率，Torsion（无滑滚动）。

$$
T(X,Y)=D_XY-D_YX-[X,Y]
$$

是一个向量场。

#### 第 58 页

此时给定一个内蕴的度量

$$
g_{\alpha\beta}\,du^\alpha du^\beta.
$$

$D=\Gamma^\alpha_{\beta\gamma}$。

两斜线接向右箭头，指向“决定平行移动”，下面写“保持度量给定内积”。

![R58b 平行移动旁注](agents/rebuild-053-060/figures/DG-058-04.png)

$$
\begin{aligned}
(3)\quad X(g(Y,Z))&=g(D_XY,Z)\\
&\quad+g(Y,D_XZ).
\end{aligned}
$$

联络是一种推广。

给定度量 $g$，$\exists!$ 与 $g$ 匹配且无挠的联络，称为 Levi-Civita 联络。

其 $\Gamma$ 符号〔疑为“由原来”〕一样。

![R58d 符号旁记](agents/rebuild-053-060/figures/DG-058-08.png)

无挠 $\Longleftrightarrow \Gamma$ 下标对称。

Levi-Civita（由度量决定）。

制造曲率 $\longrightarrow$ 黎曼曲率。

![R58e 曲率箭头](agents/rebuild-053-060/figures/DG-058-11.png)

#### 第 59 页

联络 $\Longleftrightarrow$ 平行移动。

$D_{\dot\gamma(t)}(X)=0$，测地线。

用联络定义弯曲（内蕴）。

用闭曲线，由联络的 $\to$ 平行移动。

（超出，〔疑为“听下”〕）

![R59a 括注](agents/rebuild-053-060/figures/DG-059-05.png)

$R$ 是一个张量。

是一个法则，$\mathfrak X\times\mathfrak X\times\mathfrak X\to\mathfrak X(M)$。

$$
R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z.
$$

两条向右上弯、两条向右下弯的黑线互相交叉。下方交点有黑点，右上箭头旁记 $X$ 及两小笔，右下斜引线注“$Y$ 流”。蓝笔从黑点分两路标方向，沿向右下的线排着三条短划，旁有“〔疑为 $Z$〕沿……移动”几字。下端接一条朝右的蓝弧，弧下记 $(\nabla_Y Z)$。

![R59d 两族流线与蓝色移动示意](agents/rebuild-053-060/figures/DG-059-09.png)

$$
\nabla_X(\nabla_Y Z)-\nabla_Y\nabla_X Z.
$$

#### 第 60 页

蓝色两条向右上延伸的曲线，左端分别与同一条下降的曲线相交，右端附近以四段虚线相连。右侧蓝字“$L$ 导中流〔一字重描〕可〔疑为‘填充’〕”。

![R60a 蓝图与右注](agents/rebuild-053-060/figures/DG-060-01.png)

如果用坐标网，

$\displaystyle\frac{\partial}{\partial u_1},\quad\frac{\partial}{\partial u_2}$，

$[X,Y]=0$。

“可化”。

则 $R(X,Y,Z)=\sum\left(R^\alpha_{\delta\beta\gamma}\frac{\partial}{\partial u^\alpha}\right)$。

![R60c 四指标展开](agents/rebuild-053-060/figures/DG-060-06.png)

（则 $R$〔连笔，似“四个”〕）的在坐标下的

![R60d 坐标旁记](agents/rebuild-053-060/figures/DG-060-07.png)

坐标表示。

$R(X,Y,Z)$ 对 $f$ 是 $C^\infty$ 线性的

（3 线性）。


## 物理页 61–67

<!-- DG-C E -->
### 微分几何原序转写 · 第 61 至 67 页

#### 第 61 页

<!-- DG-C 6101 -->
##### Gauss–Bonnet

<!-- DG-C 6102 6103 6104 -->
![曲面 S 内分段闭曲线，左上弧的蓝箭头朝左下](agents/rebuild-061-067/evidence/p0061-boundary.png)

大椭圆内标 $S$。内圈由若干弧及左上的短斜线相接，尖点处有回笔。下、右、右上、左上、左边蓝标依次按 $C_1,C_2,C_3,C_4,C_5$ 读，$C_4$ 上有箭头。〔分段下标据位置恢复〕

<!-- DG-C 6105 6106 -->
单连通。规定逆时针。

<!-- DG-C 6107 6108 -->
$$
\oint_C k_g(s)\,ds=\sum\int_{C_i} k_g\,ds.
$$

曲线积分。

<!-- DG-C 6109 6110 -->
曲面积分。

$$
d\sigma=\sqrt{\det I}\,du\,dv.
$$

<!-- DG-C 6111 6112 6113 -->
![角点两侧的曲线、斜切线、转角弧和旁字](agents/rebuild-061-067/evidence/p0061-area.png)

角点。弧旁标 $\alpha_i$，另有 $S$。一支箭头沿曲线向左，一支沿斜线向右上。旁字「外〔DG61-字1〕角」。

<!-- DG-C 6114 6115 -->
$$
\oint_C k_g\,ds+\iint K\,d\sigma
=\left(2\pi-\sum_{i=1}^n\alpha_i\right).
$$

<!-- DG-C 6116 6117 -->
**proof**　刘维尔〔据上下文恢复〕。

Green 公式 $\Rightarrow\iint K\,d\sigma$。

<!-- DG-C E -->
#### 第 62 页

<!-- DG-C 6201 6202 -->
$$
\oint k_g+\iint_D K\,d\sigma=\oint_C d\theta.
$$

光滑是 $2\pi$。〔据旁图恢复〕

<!-- DG-C 6203 6204 -->
![右侧为回到起笔处的曲线，下方交线和圆弧标记转角](agents/rebuild-061-067/evidence/p0062-turn.png)

右上画近闭合的弯曲轮廓，左下有回钩。下图两长直线相交，两短线在左上相交并标角弧，另以曲线接到右端和下端。

<!-- DG-C 6205 6206 6207 -->
##### 测地多边形

$k_g=0$ 时，

$$
\iint K\,d\sigma=2\pi-\sum\alpha_i.
$$

<!-- DG-C 6208 6209 -->
![三角形的三条弧边与右侧公式](agents/rebuild-061-067/evidence/p0062-triangle.png)

三角形。

$$
\iint K\,d\sigma=2\pi-(\alpha_1+\alpha_2+\alpha_3).
$$

<!-- DG-C 6210 6211 6212 -->
换成内角。

$$
\begin{aligned}
&2\pi-\alpha_1+\alpha_2+\alpha_3\\
&=(\theta_1+\theta_2+\theta_3-\pi).
\end{aligned}
$$

〔首行原笔未括起三个外角。〕

<!-- DG-C 6213 6214 6215 -->
$K=0$，$K>0$，$K<0$。〔左侧「度量下」，末字竖笔下伸〕

<!-- DG-C 6216 6217 -->
![三条相交拱弧与页底短注](agents/rebuild-061-067/evidence/p0062-model.png)

三条拱弧两两相交。右侧短注〔DG62-字1〕，中部近「欧氏角」，后有短横，上有一点，末作「双曲角」〔据下页恢复为双曲三角形的讨论〕。

<!-- DG-C 6218 -->
〔右页边另有一孤立浅弧。〕

<!-- DG-C E -->
#### 第 63 页

<!-- DG-C 6301 6302 -->
$$
\sum\theta>0,\qquad
\sum\theta-\pi>-\pi.
$$

<!-- DG-C 6303 6304 6305 -->
$$
\iint K\,d\sigma
$$

$$
S=-\iint_D K\,d\sigma<\pi.
$$

双曲的面积有上界。

<!-- DG-C 6306 6307 6308 6309 -->
**理想三角形**。两竖线向上延伸，下端由上拱的弧相接，两端有小折笔。内角和 $0^\circ$。左页边有一条淡弧。

![理想三角形的两直边和一弧边](agents/rebuild-061-067/evidence/p0063-ideal.png)

<!-- DG-C 6310 6311 6312 -->
**平行移动下**。

![弯曲轮廓穿过两组曲线，右下折返处有向右上方的箭头](agents/rebuild-061-067/evidence/p0063-parallel.png)

两族细线相交，粗线从上方绕过左端，向内弯折后沿下方折返。右下箭头从弯处指向右上。

<!-- DG-C 6313 6314 6315 -->
向量场、正交〔DG63-字1〕线、角度变化。

$$
\varphi(1)-\varphi(0)=\iint_R K\,d\sigma.
$$

角盈。

![角度变化原行和公式下方的角盈](agents/rebuild-061-067/evidence/p0063-change.png)

<!-- DG-C E -->
#### 第 64 页

<!-- DG-C 6401 6402 6403 -->
③
$$
K(p)=\lim_{\text{缩}\to p}
\frac{\text{测地三角角盈}}{\text{面积}}.
$$

（用中值定理。）〔据上下文恢复〕

![缩至 p 的曲边小三角形，内部有点和短笔](agents/rebuild-061-067/evidence/p0064-excess.png)

<!-- DG-C 6404 6405 6406 -->
④ $K$ 表示发散程度。

上图圆形内两弧共用上下端点，下图两条拱弧交于一点。

![球面样圆轮廓与内弧，下面两弧相交](agents/rebuild-061-067/evidence/p0064-spread.png)

<!-- DG-C 6407 6408 6409 -->
**拓扑**　$S_1,\ S_2$　亏格。

$$
S_1\xrightarrow{f} S_2\quad\text{同胚}.
$$

无边紧，$\subset E^3$。

<!-- DG-C 6410 6411 6412 -->
$g$，洞的个数。同胚分类，确定 $g$。

$\chi$，欧拉示性数 $=2-2g$。

<!-- DG-C 6413 6414 -->
![洞的个数、同胚分类和底部多面体连线](agents/rebuild-061-067/evidence/p0064-genus.png)

下图呈菱形，前侧有从顶点到内部交点的线和接向左右两端的斜线，左右之间另有细横线，右下棱加重。

$$
\chi=v-e+f=2.
$$

<!-- DG-C E -->
#### 第 65 页

<!-- DG-C 6501 6502 6503 6504 -->
三角剖分。

![上半边和两条交叉连线较粗的菱形](agents/rebuild-061-067/evidence/p0065-tri.png)

$$
\chi=(v-e+f).
$$
三角剖分。

<!-- DG-C 6505 6506 6507 6508 -->
![四边形的边标、左下到右上的斜线以及右侧计数](agents/rebuild-061-067/evidence/p0065-square.png)

上、下标近 $\ell_1,\ell_2$，左、右标近 $s_1,s_2$〔字形见图〕。右侧自上而下

$$
f=2,\qquad e=3,\qquad v=1.
$$

<!-- DG-C 6509 6510 6511 -->
$\forall S$，度量 $g$，以定 $S$ 面积元
$dS$，$K$。〔首符按上下文恢复〕

**闭曲面 Gauss–Bonnet 公式**

<!-- DG-C 6512 6513 -->
$$
\iint_S K\,d\sigma=2\pi\chi=4\pi(1-0).
$$

![度量、闭曲面公式和式末小圈](agents/rebuild-061-067/evidence/p0065-metric.png)

<!-- DG-C 6514 6515 6516 6517 -->
proof　〔原蓝笔〕

两块上下相接，上块箭头朝下，下块箭头朝上。接合处一圈，两段沿边箭头反向。

![上下两片、指向中间的箭头和接缝的方向](agents/rebuild-061-067/evidence/p0065-pair.png)

<!-- DG-C 6518 6519 6520 6521 -->
$$
\begin{aligned}
&=\iint K\,d\sigma=2\pi-\oint_C k_g\,ds\\
&\qquad +\\
&\phantom{=}\iint K\,d\sigma=2\pi-\int_{-C} k_g\,ds
\end{aligned}
$$

向下接等号，$4\pi$。〔上行边界积分处有相邻弯笔，下行 $-C$ 贴在积分号旁。〕

![两行边界项及下方相加结果](agents/rebuild-061-067/evidence/p0065-sum.png)

<!-- DG-C 6522 6523 6524 -->
蓝色环形的内外两圈之间，右下还有小环。两条黑线斜穿大环，在小环附近相交。右旁「4 刀」〔据图恢复〕。

![页底环形及两条切线和旁字](agents/rebuild-061-067/evidence/p0065-cuts.png)

<!-- DG-C E -->
#### 第 66 页

<!-- DG-C 6601 6602 6603 6604 -->
则可得，球面上无处处为负的度量。若不然

$$
\iint -k(s)\,d\sigma=4\pi.
$$

矛盾。〔积分号右下有短笔，负号在 $k$ 前。〕

<!-- DG-C 6605 6606 -->
〔外轮廓中有两个小圈。〕无 $K\ge0$。

![球面的反证式和两洞曲面旁的非负号](agents/rebuild-061-067/evidence/p0066-signs.png)

<!-- DG-C 6607 6608 6609 6610 6611 -->
$$
\begin{aligned}
g=0&\qquad K=1,\\
g=1&\qquad K\equiv0.
\end{aligned}
$$

右侧方框内 $(ds^2+dv^2)$〔按平坦度量恢复，首坐标似 $s$〕。上下横线穿过右竖线，右竖线亦向上下伸出。

商流形的切空间。〔据上下文恢复〕

![按亏格排列的两行、方形内的平坦度量和下方题注](agents/rebuild-061-067/evidence/p0066-flat.png)

<!-- DG-C 6612 6613 6614 -->
$g\ge2$，单值化定理。

存在完备双曲度量。

<!-- DG-C 6615 6616 6617 6618 6619 -->
**Gauss–Bonnet 公式**

① 内蕴的整体几何定理。

② 几何与拓扑　（〔DG66-字1〕

③ $\theta$，$S$．$K$

![三行总结及第二行右方的原旁注](agents/rebuild-061-067/evidence/p0066-conclusion.png)

<!-- DG-C E -->
#### 第 67 页

〔原页空白。〕
