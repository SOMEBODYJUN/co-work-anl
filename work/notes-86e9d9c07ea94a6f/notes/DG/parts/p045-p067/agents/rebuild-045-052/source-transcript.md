# 微分几何 · 原序转写（物理页 45–52）

## 物理页 45

**高斯曲率几何意义**

测地平行坐标的二阶展开。

![原图，单独一个近圆形闭圈，无标字及半径](details/45_251_414_557_672_220.png)

测地极坐标下（原红笔“12am 〔DG45a〕题”，[原字](details/45_445_667_764_800_660.png)）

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

## 物理页 46

![原图，上半面中的三条竖线、横轴和半圆](details/46_49_96_607_557_220.png)

横轴上方有一段半圆弧，两端都标了直角。三条近竖直线穿过横轴。

双曲〔DG46a 左〕＝双曲度量〔DG46a 右〕。[图下原字](details/46_52_550_627_809_660.png)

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

![原图，上半面到圆盘的多色对应及右侧红注](details/46_41_1996_1101_2521_220.png)

左为黑横轴、竖轴，交点上方有点 $i$，更高处红字 $i\infty$。横轴右侧另有黑点。

右为黑色圆周，深蓝横径，右端有数种颜色的点和短笔。

红色横线从原点指到左端，红弧由 $i$ 指到圆心附近，红斜线从 $i\infty$ 旁指到右端。深蓝竖线及长弧连到靠右的径上。

左有过原点的红色大弯线、黄与浅蓝拱弧、橙色竖线。圆内有黄斜线及下方浅蓝、橙两弧。

## 物理页 47

两模型测地线可双方向无限延长。

① 上半面

![横竖两轴，红笔在轴上及右下写两端的反常积分](details/47_59_444_605_815_220.png)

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

![三根坐标轴，竖轴记 t，右箭头与左下斜轴所在平面记作 R²](details/47_68_2222_838_2529_220.png)

## 物理页 48

$ds^2=dx^2+dy^2-dt^2$。

长度定义 $\langle X,X\rangle=x^2+y^2-t^2$。

同样，从嵌入〔一处交叉重笔〕推广过来。

$H^2=\{(x,y,t)\in\mathbb R^{2,1}\mid x^2+y^2-t^2=-1, t>0\}$。

从解析几何的角度看。

![三轴中的双曲面上叶，椭圆截面、最低处的短线和 1、右旁的曲率标注](details/48_40_854_764_1160_220.png)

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

![黑色上叶和中心轴，蓝色投影线、圆盘及右侧坐标变换](details/48_94_1865_810_2470_220.png)

黑色上叶有椭圆状截线，黑竖轴贯穿其下。

两条蓝色外斜线会于轴上 $-1$ 处，蓝色圆周的后半以断续笔画表示。另有一线由该点穿过蓝圆内通向上叶。

图右蓝笔 $(x,y,t)\longrightarrow\left(\dfrac{x}{1+t},\dfrac{y}{1+t}\right)$。

## 物理页 49

所以模型完备。

**平行移动**

切向量是可平行移动的。

“内蕴定义的平行移动”

外在定义：$X(u_1,u_2)$ 是一个 $S$ 上切向量场。

$X(u_1,u_1)=\displaystyle\sum_{\alpha=1}^2 X^\alpha r_\alpha$。

$$
dX(u^1,u^2)=\sum(dX^\alpha r_\alpha+X^\alpha dr_\alpha).
$$

代入[〔DG49a〕](details/49_119_1275_495_1378_660.png)公式

$$
\sum\left(dX^\alpha+\sum\sum X^\beta\Gamma^\alpha_{\beta\gamma}\,du^\gamma\right)r_\alpha+\sum\sum X^\alpha du^\beta b_{\alpha\beta}\vec n.
$$

红波线划在左边的括号项下。

红字 $DX(u^1,u^2)$

$=dX(u^1,u^2)$。

右侧淡蓝笔另起 $d(XY)$

$=(dX\,Y)+(dY\cdot X)$

$=\left(\displaystyle\sum_{\alpha=1}^2 X^\alpha(u_1,u_2)r_\alpha\right)+$（[原笔到此](details/49_933_1197_1513_1649_660.png)）。

**性质**

$D(X+Y)=DX+DY$。

$D(f\cdot X)=df\cdot X+f\cdot DX$。

$d(X\cdot Y)=DX\cdot Y+X\cdot DY$。

$dX\cdot Y=DX\cdot Y$

向上箭头指向上一式右端的 $DX\cdot Y$。

## 物理页 50

取一条曲线。

![从左下向右上的一条黑色弯曲线，中段较平，两端较陡](details/50_97_348_490_633_220.png)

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

![右侧淡蓝图，可见几条近竖的长弧、横弧及向右上的斜弧](details/50_1000_830_1620_1666_220.png)

斜弧上两处有向上及右下的箭形，右下箭头与一段[波状连笔](details/50_1200_1060_1500_1310_660.png)交叠。

**定义**　切向量场 $X(t)$ 沿曲线平行：

$\displaystyle\frac{D(X(t))}{dt}=0$。

$$
\left(\frac{d(X^\alpha(t)r_\alpha)}{dt}\right)^T=0.
$$

$u^\gamma$ 是曲线 $C$ 的 $u^\gamma(t)$。

[故](details/50_70_1789_203_1895_1100.png)　$\displaystyle \sum\frac{dX^\alpha(t)}{dt}+\Gamma^\alpha_{\beta\gamma}X^\beta(t)\frac{du^\gamma(t)}{dt}$

一阶线性微分方程组

给初得解。$X_0$，$t_0$。

给定曲线 $C$，$C$ 上一点 $P$，给定曲面向量。

![一条先上升后下凹再上升的曲线，十二根大致向上的箭杆沿线分布](details/50_140_2210_784_2495_220.png)

左侧第一根箭上方写 $X_0$，线下写 $X_a$ 和 $a$。

末箭下方写 $b$，右侧写 $X_b$。

## 物理页 51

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

![左图圆中一条下凹弧，右图两个垂直方向](details/51_315_2153_838_2502_220.png)

圆内下部一点起，向上弧线标 $v$，斜向右的箭头标 $u$，底部弧上还有向右的小箭。

右图共起点，向上标 $u$，向右标 $v$，横线上有两处箭形。

上方写 $T_p S$，后有[一短竖弧](details/51_689_2150_839_2226_880.png)。

## 物理页 52

![由三段弧围成的回路，各边上散列不同方向的箭头](details/52_65_147_524_598_220.png)

右下交点一箭向右上，一箭近竖直。沿右边至顶点有成对的箭，顶端向左上及右上，左弧上亦有方向标记。

左下交会处两粗箭向右和右下，细箭向左下，另有角弧、[短竖和点](details/52_65_444_232_585_880.png)。

移动一周，方向不[〔DG52a〕](details/52_371_623_497_722_1320.png)。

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
