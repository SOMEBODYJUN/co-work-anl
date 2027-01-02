<a id="dg-c01"></a>

## C1　用长度与面积看曲率

### 测地小圆怎样偏离欧氏圆

*原稿 45 左上，承 44 页测地极坐标。*

**高斯曲率的几何意义。** 一条思路看测地平行坐标的二阶展开，另一条在测地极坐标下比较测地圆周长与测地圆面积。[原图是单独的闭圈，无标字和半径](details/45_251_414_557_672_220.png)。极坐标旁原红笔「12am 〔DG45a〕题」见[原字](details/45_445_667_764_800_660.png)。

<span style="color:#1565C0">【补算】沿基准测地线取弧长 $v$，以法向测地距离 $u$ 作另一坐标。若 $ds^2=du^2+h^2dv^2$，则 $h(0,v)=1,\ h_u(0,v)=0$。由 $h_{uu}=-Kh$ 得 $h=1-K(0,v)u^2/2+O(u^3)$。改以点 $p$ 为极点，写 $ds^2=d\rho^2+J^2d\theta^2$，此时 $J(0)=0,\ J_\rho(0)=1$。同一方程给出 $J=\rho-K(p)\rho^3/6+O(\rho^4)$。</span>

<span style="color:#1565C0">【解释】沿圆周积分 $J\,d\theta$，再对半径积分，分别得到 $L(\rho)=2\pi\rho-\pi K(p)\rho^3/3+O(\rho^4)$ 与 $A(\rho)=\pi\rho^2-\pi K(p)\rho^4/12+O(\rho^5)$。负曲率时两者都偏大。下文用 $K=-1$ 的模型核对。</span>

<a id="dg-c02"></a>

### 上半平面 · 从度量读出测地线

*原稿 45 左中至左下、46 左上、47 左中。*

**双曲度量**满足 $K\equiv-1$。伪球面旁分两支，写「不完备（不能无限伸长）」和「不内蕴」。原稿列出两种内蕴模型（上半面、单位圆盘）和一种外在模型（洛伦兹模型）。

<span style="color:#1565C0">【辨义】伪球面的构造借助外在旋转曲面，其高斯曲率仍是内蕴量。它只给出双曲几何的局部实现。</span>

**一、上半面。** 1. 取等温坐标 $z=x+yi$。

$$
H^2=\{z=x+yi\mid y>0\},\qquad
ds^2=\frac{dx^2+dy^2}{y^2}=\frac{|dz|^2}{(\operatorname{Im}z)^2}.
$$

**2. 测地线。** [原图](details/46_49_96_607_557_220.png)画三条穿过实轴的近竖线和一条上半圆，两端均标直角。图下「双曲〔DG46a 左〕＝双曲度量〔DG46a 右〕」见[原字](details/46_52_550_627_809_660.png)。求法写「套 $\Gamma$，凑微分，用 ODE」。从公理意义下看，直线对应测地线，第 5 公设失效。

<span style="color:#1565C0">【补推】以上点表示对弧长求导。代入 Christoffel 符号得 $\ddot x-2\dot x\dot y/y=0$，$\ddot y+(\dot x^2-\dot y^2)/y=0$。第一式给出 $\dot x/y^2=c$。若 $c=0$，则 $x$ 恒定。若 $c\ne0$，由单位速条件 $\dot x^2+\dot y^2=y^2$ 得 $dx/dy=\pm cy/\sqrt{1-c^2y^2}$，积分并接合两支得 $(x-a)^2+y^2=c^{-2}$。实轴不在模型内，图中只取 $y>0$ 的部分。</span>

![上半平面中三条竖线和一条正交半圆，右图在高度一处分成两个积分](figures/dg-c46-length.svg)

<span style="color:#1565C0">【重画说明】左图据 46 页顶图。右图据 47 页坐标轴和红笔分段积分，以 $i$ 为分界，箭头标出两端。</span>

<a id="dg-c03"></a>

### 同一条竖线的两端有多远

*原稿 46 左中黑笔式与 47 左上红笔式合读。*

接近实轴，$L$ 越大。第 46 页写

$$
L=\int_0^1\frac{\sqrt{(dt/dt)^2}\,dt}{t^2}=\infty.
$$

第 47 页「① 上半面」在[两轴旁以红笔](evidence/p0047-red-integral-660.png)写 $L=\infty$，上方 $\int_0^1\sqrt{\mathrm I}=\int_0^1\frac1y$，下方 $\int_1^\infty\frac1y$。

<span style="color:#1565C0">【订正】取 $\gamma(t)=x_0+it,\ t>0$，则 $dx=0,\,dy=dt$。第 46 页分母的平方属于第一基本形式。先开方再积分，$ds^2=dt^2/t^2$，故 $ds=|dt|/t$。第 47 页两式补上微分后正是这两个积分。</span>

$$
\color{#1565C0}
\begin{aligned}
 L(\varepsilon,1)&=\int_{\varepsilon}^{1}\frac{dt}{t}=-\log\varepsilon
 \xrightarrow{\varepsilon\downarrow0}+\infty,\\
 L(1,R)&=\int_1^R\frac{dt}{t}=\log R
 \xrightarrow{R\to\infty}+\infty .
\end{aligned}
$$

<span style="color:#1565C0">【补证】竖线可以写成 $\gamma(s)=x_0+i e^s$。半圆可写成 $x=a+r\tanh s,\ y=r\,\operatorname{sech}s$，直接代入可见 $\dot x^2+\dot y^2=y^2$。两种曲线都有全实轴上的单位速参数。</span>

<a id="dg-c04"></a>

### 单位圆盘 · 在两种坐标下量同一段弧

*原稿 46 左中至下部彩色跨栏图、47 左上结论。*

$D=\{w\in\mathbb C\mid |w|<1\}$，仍是等温坐标。原式为

$$
ds=\frac{4(dx^2+dy^2)}{(1-(x^2+y^2))^2}
=\frac{4|dw|^2}{(1-|w|^2)^2}.
$$

<span style="color:#1565C0">【订正】右边是二次型，左边应为 $ds^2$。在圆盘内 $ds=2|dw|/(1-|w|^2)$。</span>

$w=(z-i)/(z+i)$ 是 $H^2\to D$ 的等距变换。红笔旁注近读「（单点等距），扩充至面」。

<span style="color:#1565C0">【验算】$1-|w|^2=4y/|z+i|^2$ 且 $|dw|=2|dz|/|z+i|^2$，故 $2|dw|/(1-|w|^2)=|dz|/y$。逆变换为 $z=i(1+w)/(1-w)$。把上一节两类测地线送入圆盘，得到直径和与边界正交的圆弧。</span>

![Cayley 变换将虚轴映到直径，同色的两对弧和橙竖线分别对应](figures/dg-c46-cayley.svg)

<span style="color:#1565C0">【重画说明】据 46 页底图分开画出两模型。深蓝直线是虚轴与其像，红点依次对应 $0\mapsto-1,\ i\mapsto0,\ i\infty\mapsto1$。其中两端按极限理解。为具体标出一组同色对应，黄弧取实端点 $-1,0$，浅蓝弧取 $1/2,3/2$，橙线取 $x=2$，其像按上式计算。</span>

[原彩笔图与右侧原注](details/46_41_1996_1101_2521_220.png)中，左边另有实轴黑点、过原点的红色弯线。红横线、弧线、斜线连向圆盘左端、中心和右端。深蓝长弧落在直径靠右处，圆内还有黄色斜线和下方浅蓝、橙色两弧，右端有重叠短笔。

**两个模型的测地线可双向无限延长。**

<a id="dg-c05"></a>

### 洛伦兹模型 · 外在实现与圆盘投影

*原稿 47 左中至左下，48 左栏，49 左上首句。*

**希尔伯特定理。** $E^3$ 中不存在完备的、第一基本形式为双曲度量的曲面。换成 $M^3$ 则存在这样的曲面。原笔写「单叶双曲面（类似于 $\mathbb R^3$ 中球面）」，在 $t$ 轴与 $\mathbb R^2$ 平面的三轴图上方写 $\mathbb R^3$ 加外在度量 $\operatorname{diag}(-1,1,1)$。

$$
ds^2=dx^2+dy^2-dt^2,\qquad
\langle X,X\rangle=x^2+y^2-t^2 .
$$

同样从嵌入推广过来，取

$$
H^2=\{(x,y,t)\in\mathbb R^{2,1}\mid x^2+y^2-t^2=-1,\ t>0\}.
$$

<span style="color:#1565C0">【订正】由 $t=\sqrt{1+x^2+y^2}$ 可知所取的是双叶双曲面的上叶。矩阵按 $(t,x,y)$ 排列，微分式按 $(x,y,t)$ 排列。原稿称「长度」的 $\langle X,X\rangle$ 是不定二次型，在上叶的切空间上限制后才给出正定的长度平方。</span>

从解析几何的角度看，[上叶图](evidence/p0048-metric-660.png)画出顶点高度 $1$ 和水平截圈，旁标 $H^2_{\rm gauss}=-1$。参数化及双曲度量的测地极坐标为

$$
(x,y,t)=(\sinh\rho\cos\theta,\ \sinh\rho\sin\theta,\ \cosh\rho),
\qquad ds^2=d\rho^2+\sinh^2\rho\,d\theta^2 .
$$

<span style="color:#1565C0">【验算】$dx^2+dy^2=\cosh^2\rho\,d\rho^2+\sinh^2\rho\,d\theta^2$，减去 $dt^2=\sinh^2\rho\,d\rho^2$ 即得。于是 $L=2\pi\sinh\rho,\ A=2\pi(\cosh\rho-1)$，首项修正恰好符合 $K=-1$ 的小圆展开。</span>

**构造到单位圆盘的映射。** [原图](evidence/p0048-map-660.png)以黑笔画上叶和截圈，蓝笔从高度 $-1$ 引出两条外侧斜线与一条投影线，较低处画有背面虚线的圆盘，旁记

$$
(x,y,t)\longmapsto\left(\frac{x}{1+t},\frac{y}{1+t}\right).
$$

<span style="color:#1565C0">【补证】连接 $(0,0,-1)$ 和 $(x,y,t)$，取直线参数 $1/(1+t)$ 就落在 $t=0$ 平面。像点的极径 $r=\sinh\rho/(1+\cosh\rho)=\tanh(\rho/2)$ 遍历 $[0,1)$，且 $2\,dr/(1-r^2)=d\rho,\ 2r/(1-r^2)=\sinh\rho$。代回圆盘度量即得上式。</span>

所以模型完备。
