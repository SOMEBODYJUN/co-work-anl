# 微分几何 · 复习笔记（物理页 45–52）

黑字依课堂原稿，图像保留笔色。蓝色说明框内是整理时补入的解释、验算与订正。方括号内的 DG 编号指向未定的原字。

## 本段目录

- [[#测地坐标与小圆]]
- [[#双曲度量与上半面]]
- [[#上半面的测地线与长度]]
- [[#单位圆盘与等距变换]]
- [[#双向延长与希尔伯特定理]]
- [[#平行公设与洛伦兹模型]]
- [[#双曲面上的诱导度量]]
- [[#从上叶投影到单位圆盘]]
- [[#平行移动与协变微分]]
- [[#沿曲线的平行场与初值]]
- [[#平行移动保内积与测地线]]
- [[#从两条方向到曲率]]
- [[#绕行、路径无关与零曲率]]
- [[#度量与 Levi-Civita 联络]]

## 测地坐标与小圆

**高斯曲率几何意义**

测地平行坐标的二阶展开。

> [!info] 补证 · 平行坐标的二阶项
> 取弧长为 $v$ 的基准测地线，从它沿法向在曲面内走有向弧长 $u$，局部度量为 $du^2+h(u,v)^2dv^2$。由 $g_{uu}=1$、$g_{uv}=0$、$g_{vv}=h^2$，非零候选联络系数是 $\Gamma^u_{vv}=-hh_u$、$\Gamma^v_{uv}=\Gamma^v_{vu}=h_u/h$、$\Gamma^v_{vv}=h_v/h$。故
> $$
> K=\frac{\partial_u(-hh_u)-(-hh_u)h_u/h}{h^2}=-\frac{h_{uu}}h.
> $$
> 基准线按弧长参数化且是测地线，所以 $h(0,v)=1$、$\Gamma^u_{vv}(0,v)=0$，即 $h_u(0,v)=0$。沿每条法向测地线在光滑点展开，就有
> $$
> h=1-\tfrac12K(0,v)u^2+O(u^3),\qquad G=h^2=1-K(0,v)u^2+O(u^3).
> $$

![原图，单独一个近圆形闭圈，无标字及半径](details/45_251_414_557_672_220.png)

测地极坐标下（原红笔“12am 〔DG45a〕题”，[原字](details/45_445_667_764_800_660.png)）

测地圆周长与测地圆面积。

> [!info] 补证 · 如何从周长和面积读出曲率
> 沿用上页的 $v^1=s\cos\theta,\ v^2=s\sin\theta$。在 $p$ 的小正规邻域内，径向测地线与测地圆正交，故 $d\ell^2=ds^2+H(s,\theta)^2d\theta^2$。中心角向变化为零，且 $d(\exp_p)_0$ 是恒等，故 $H(0,\theta)=0$，$H_s(0,\theta)=1$。具体地，把 $\partial_\theta\exp_p(s e_\theta)$ 中的 $s$ 提出，剩下向量在 $s=0$ 的长度为 $|e'_\theta|=1$，故 $H$ 可作单侧光滑展开。沿用上面的曲率式，有 $H_{ss}=-KH$，从而 $H_{ss}(0,\theta)=0$、$H_{sss}(0,\theta)=-K(p)$。因此
> $$
> H=s-\frac{K(p)}6s^3+O(s^4),\qquad \frac{H^2}{s^2}=1-\frac{K(p)}3s^2+O(s^3).
> $$
> 方向圆紧，余项可取一致界。取半径 $r$ 小于正规邻域的半径，先对圆周积分，再沿半径累加得到圆内面积
> $$
> \begin{aligned}L(r)&=\int_0^{2\pi}H(r,\theta)\,d\theta=2\pi r-\frac{\pi K(p)}3r^3+O(r^4),\\ A(r)&=\int_0^rL(s)\,ds=\pi r^2-\frac{\pi K(p)}{12}r^4+O(r^5).\end{aligned}
> $$
> 因而 $K(p)=\lim_{r\downarrow0}3(2\pi r-L(r))/(\pi r^3)=\lim_{r\downarrow0}12(\pi r^2-A(r))/(\pi r^4)$。当 $K(p)>0$ 时，小圆的周长和圆内面积都小于平面同半径的值。负曲率时方向相反。

## 双曲度量与上半面

**双曲度量**

$K\equiv-1$。

伪球面（向右分两支）

上支　不完备（不能无限伸长）。

下支　不内蕴。

> [!info] 辨析 · 伪球面的两条说明
> “不内蕴”可理解为在三维空间里借助具体的曲面来实现度量。曲面的高斯曲率本身仍由第一基本形式决定。例如用母线 $(\operatorname{sech}u,u-\tanh u)$ 绕轴旋转，取 $u>0$。径向导数为 $-\operatorname{sech}u\tanh u$，高向导数为 $\tanh^2u$，所以第一基本形式为 $\tanh^2u\,du^2+\operatorname{sech}^2u\,dv^2$。置 $s=\log\cosh u$ 后得到 $ds^2+e^{-2s}dv^2$，故 $K=-1$。经线 $v$ 恒定，只需有限弧长就到 $s=0$ 这一缺失的边缘，在这张正则曲面上无法继续。这说明的是存在不能无限延长的测地线。

**双曲几何模型**

内蕴，上半面，单位圆盘。

外在，洛伦兹模型。

一

1. $H^2=\{z=x+yi\mid y>0\}$。

$$
ds^2=\frac{dx^2+dy^2}{y^2}=\frac{|dz|^2}{(\operatorname{Im}z)^2}.
$$

是等温坐标系。

> [!info] 验算 · 曲率和角度
> 令 $\lambda=-\log y$。对于 $e^{2\lambda}(dx^2+dy^2)$，将 $g_{ij}=e^{2\lambda}\delta_{ij}$ 代入联络公式得 $\Gamma^k_{ij}=\delta^k_j\lambda_i+\delta^k_i\lambda_j-\delta_{ij}\lambda_k$。代入 $R^1{}_{212}$，两组二次项相消，得 $-\lambda_{xx}-\lambda_{yy}$，故 $K=-e^{-2\lambda}\Delta\lambda=-y^2/y^2=-1$。同一点各方向长度都乘 $1/y$，夹角不变。

2. 测地线

## 上半面的测地线与长度

![原图，上半面中的三条竖线、横轴和半圆](details/46_49_96_607_557_220.png)

横轴上方有一段半圆弧，两端都标了直角。三条近竖直线穿过横轴。

双曲〔DG46a 左〕＝双曲度量〔DG46a 右〕。[图下原字](details/46_52_550_627_809_660.png)

套 $\Gamma$，凑微分，用 ODE。

> [!info] 补证 · 用测地线方程找出图中全部曲线
> 按弧长 $s$ 参数化，非常值测地线满足 $\dot x^2+\dot y^2=y^2$。上半面的非零联络系数为 $\Gamma^x_{xy}=\Gamma^x_{yx}=\Gamma^y_{yy}=-1/y$、$\Gamma^y_{xx}=1/y$，所以
> $$
> \ddot x-\frac{2\dot x\dot y}{y}=0,\qquad \ddot y+\frac{\dot x^2-\dot y^2}{y}=0.
> $$
> 第一式给出 $(\dot x/y^2)'=0$，记 $\dot x=cy^2$。若 $c=0$，则 $x$ 不变，$y=y_0e^{\pm s}$。若 $c\ne0$，由第二式有 $(\dot y/y)'=-c^2y^2$，故 $x+\dot y/(cy)=a$ 为常数。把速度恒等式代入，得 $(x-a)^2+y^2=1/c^2$。反过来 $x=a+c^{-1}\tanh(s-s_0)$、$y=|c|^{-1}\operatorname{sech}(s-s_0)$ 满足 $\dot x=cy^2$、$\dot y/y=-\tanh(s-s_0)$，代回两式均为零。图中竖线只取 $y>0$ 的部分，半圆圆心在实轴上。

$$
L=\int_0^1\frac{\sqrt{\left(\frac{dt}{dt}\right)^2}\,dt}{t^2}=\infty.
$$

接近实轴，$L$ 越大。

> [!info] 订正 · 发散的速度
> 原式长分数线下写了 $t^2$。在竖直线上取 $z=x_0+it$，由 $ds^2=dt^2/t^2$ 应得 $ds=|dt|/t$。从高 $1$ 到高 $\varepsilon\in(0,1)$ 的长度为 $\int_\varepsilon^1dt/t=-\log\varepsilon\to\infty$。若照纸面把 $t^2$ 放在根号外，结果为 $1/\varepsilon-1$，虽也发散，却不等于此度量的弧长。任意曲线的长度也满足 $\int\sqrt{\dot x^2+\dot y^2}\,dt/y\ge|\log y_{\text{终}}-\log y_{\text{初}}|$。

## 单位圆盘与等距变换

**单位圆盘**

$D=\{w\in\mathbb C\mid |w|<1\}$。

$$
ds=\frac{4(dx^2+dy^2)}{(1-(x^2+y^2))^2}=\frac{4|dw|^2}{(1-|w|^2)^2}.
$$

仍是等温坐标。

> [!info] 订正 · 线元的次数
> 这里 $w=x+iy$。右边是二次型，左端应写 $ds^2$，正的弧长元为 $2|dw|/(1-|w|^2)$。

由 $w=\dfrac{z-i}{z+i}$ 是等距 $H^2\to D$ 的变换。

> [!info] 补证 · 验证等距并定位图中的箭头
> 设 $F(z)=(z-i)/(z+i)$。因 $1-|F(z)|^2=4\operatorname{Im}z/|z+i|^2>0$，像在 $D$ 内。逆式 $z=i(1+w)/(1-w)$ 的虚部是 $(1-|w|^2)/|1-w|^2>0$，故为双射。又 $F'(z)=2i/(z+i)^2$，于是
> $$
> \frac{4|F'(z)|^2|dz|^2}{(1-|F(z)|^2)^2}=\frac{|dz|^2}{(\operatorname{Im}z)^2}.
> $$
> 这在每一个点、每一个切方向都成立，所以沿任意分段光滑曲线积分保长，再对两端点间的曲线取下确界即保距。只验证某一个点的微分保长，不能推出全局等距。
> 对 $t>0$，$F(it)=(t-1)/(t+1)$，故 $i$ 对应圆心，$0$ 与 $i\infty$ 的极限对应 $-1$ 与 $1$。后一对是边界点。实轴上的 $x$ 满足 $|F(x)|=1$。直线或圆的方程可写成 $A|z|^2+Bz+\bar B\bar z+C=0$，$A,C$ 为实数。代逆式乘 $|1-w|^2$ 仍为同类方程，且变换保角，故测地线变为直径或与边界圆正交的圆弧。

原红笔近读“（单点等距），扩充至面”。

![原图，上半面到圆盘的多色对应及右侧红注](details/46_41_1996_1101_2521_220.png)

左为黑横轴、竖轴，交点上方有点 $i$，更高处红字 $i\infty$。横轴右侧另有黑点。

右为黑色圆周，深蓝横径，右端有数种颜色的点和短笔。

红色横线从原点指到左端，红弧由 $i$ 指到圆心附近，红斜线从 $i\infty$ 旁指到右端。深蓝竖线及长弧连到靠右的径上。

左有过原点的红色大弯线、黄与浅蓝拱弧、橙色竖线。圆内有黄斜线及下方浅蓝、橙两弧。

## 双向延长与希尔伯特定理

两模型测地线可双方向无限延长。

① 上半面

![横竖两轴，红笔在轴上及右下写两端的反常积分](details/47_59_444_605_815_220.png)

横轴上方靠左红字 $L=\infty$，旁有弯笔。

竖轴右上红笔 $\displaystyle\int_0^1\sqrt{\mathrm I}=\int_0^1\frac1y$，右下 $\displaystyle\int_1^\infty\frac1y$。

> [!info] 补证 · 两端都要检查
> 竖线的第一基本形式限制为 $dy^2/y^2$，两式补上微分分别是 $\lim_{\varepsilon\downarrow0}(-\log\varepsilon)$ 和 $\lim_{R\to\infty}\log R$，都发散。半圆的单位速参数 $x=a+c^{-1}\tanh(s-s_0)$、$y=|c|^{-1}\operatorname{sech}(s-s_0)$ 也容许 $s$ 取遍 $\mathbb R$，两端各趋于一个实轴点。由上页的双射等距变换，圆盘中的测地线同样可以沿两个方向延拓到任意弧长。

**希尔伯特定理**

$E^3$ 中不存在完备的第一基本形式为双曲度量的曲面。（“为”处有重笔。）

> [!info] 补证 · 为什么不能在欧氏三维空间里实现
> 精确地说，不存在第一基本形式完备且高斯曲率恒为 $-1$ 的光滑正则浸入曲面。以下用渐近线网证明，参见 [Indiana University 讲义，定理 5.6.2](https://cjudge.pages.iu.edu/teach/m533/notes.pdf#page=129)。
> **先拉回到平面。** 假定有这样的曲面。完备性保证从任一点发出的单位速测地线存在于全部实数上。事实上，若有限时间终止，尾段长度趋零，位置为柯西列，故有极限点。在该点的小坐标邻域中速度有界，测地线方程使加速度有界，速度也有极限，初值定理就能继续解。于是 $\exp_p$ 定义在整个切平面。角向变分系数满足 $H_{ss}=H,\ H(0)=0,\ H_s(0)=1$，故 $H=\sinh s$，在 $s>0$ 没有零点，因而没有首次退化点。拉回的度量为 $ds^2+\sinh^2s\,d\theta^2$，在原点用直角坐标光滑。它完备，因为径向距离不超过曲线长，柯西列必落在某个紧圆盘内。总面积 $2\pi\int_0^\infty\sinh s\,ds$ 无穷。将原浸入与 $\exp_p$ 复合，便得到这个平面的等距浸入。
> **再把两族渐近线参数化。** 曲率为负，第二基本形式不定，在每点有两条不同的零方向。平面单连通，可连续选定两族及其方向，得到光滑单位场 $U,V$，取正向，夹角 $0<\phi<\pi$。局部沿两族取坐标，写 $\mathrm I=E\,da^2+2F\,da\,db+G\,db^2$、$\mathrm{II}=2M\,da\,db$。由高斯方程 $M^2=EG-F^2$。Codazzi 第一式给 $(\log|M|)_a=\Gamma^1_{11}-\Gamma^2_{12}$，行列式求导又给 $(\log|M|)_a=\Gamma^1_{11}+\Gamma^2_{12}$，所以 $\Gamma^2_{12}=0$。交换指标得到 $(\log|M|)_b=\Gamma^2_{22}-\Gamma^1_{12}=\Gamma^2_{22}+\Gamma^1_{12}$，故 $\Gamma^1_{12}=0$。由度量相容性 $E_b=G_a=0$，将两坐标各自改为弧长就有 $\nabla_U V=\nabla_V U=0$，故 $[U,V]=0$。
> **用面积得到矛盾。** 单位场在完备曲面上的流存在于所有时间（有限时长内曲线有极限，从该点继续），两流交换，给出 $\mathbb R^2$ 的作用。各轨道因 $U,V$ 独立而开，由连通性只有一个轨道。固定一点的轨道映射为局部微分同胚，稳定子是离散平移子群，商空间即该平面。平面单连通，故此覆盖只有一层。得到全局弧长坐标 $u,v$，有 $U=\partial_u,V=\partial_v$。取正交标架 $U,W$ 使 $V=\cos\phi\,U+\sin\phi\,W$。写 $\omega=\langle\nabla U,W\rangle$，由两式协变导数为零得 $\omega(U)=-\phi_u,\ \omega(V)=0$。故 $\phi_{uv}=d\omega(U,V)=-K\sin\phi=\sin\phi$。矩形 $[a,b]\times[c,d]$ 的面积就是
> $$
> \int_a^b\int_c^d\sin\phi\,dv\,du=\phi(b,d)-\phi(a,d)-\phi(b,c)+\phi(a,c)<2\pi.
> $$
> 取递增矩形穷尽参数平面，面积竟至多 $2\pi$，与先前的无穷面积矛盾。这里浸入所用的环境度量须是欧氏度量。

## 平行公设与洛伦兹模型

从公理意义下，双曲几何

直线——测地线。

第 5 公设失效。

> [!info] 补例 · 过线外一点的平行线
> 在上半面取测地线 $x=0$ 与线外点 $(1,1)$。竖线 $x=1$ 不与它相交。对任意 $a>1$，半圆 $(x-a)^2+y^2=(1-a)^2+1$ 也过该点，且半径平方比 $a^2$ 小 $2(a-1)$，故全在 $x>0$。这样过同一点就有无穷多条与原直线不交的直线。

**洛伦兹模型（外在）**

$M^3$ 中存在完备，$\mathrm I$ 为双曲度量的曲面。

单叶双曲面（类比于 $\mathbb R^3$ 中球面）。

> [!info] 辨析 · “单叶”的含义
> 下页的 $x^2+y^2-t^2=-1,\ t>0$ 取双叶双曲面的上面一叶。若按通常术语把“单叶双曲面”理解为右端 $+1$，在点 $(1,0,0)$ 有切向量 $(0,0,1)$，其洛伦兹平方为负，不能作为这里的黎曼度量。按下页的方程取上叶则消除了这一问题。

$\mathbb R^3+\begin{pmatrix}-1&&\\&1&\\&&1\end{pmatrix}$ 外在度量下

![三根坐标轴，竖轴记 t，右箭头与左下斜轴所在平面记作 R²](details/47_68_2222_838_2529_220.png)

> [!info] 记号 · 时间轴的位置
> 上面矩阵按 $(t,x,y)$ 排列。下页三元组改为 $(x,y,t)$ 时，负号跟随时间变量，矩阵即 $\operatorname{diag}(1,1,-1)$。

## 双曲面上的诱导度量

$ds^2=dx^2+dy^2-dt^2$。

长度定义 $\langle X,X\rangle=x^2+y^2-t^2$。

同样，从嵌入〔一处交叉重笔〕推广过来。

> [!info] 辨析 · 外在二次型
> 此处“长度”写的是洛伦兹内积的自乘值，可能为负，甚至非零向量 $(1,0,1)$ 也有自乘值零。只有限制到类空切平面以后，才用正平方根定义通常长度。

$H^2=\{(x,y,t)\in\mathbb R^{2,1}\mid x^2+y^2-t^2=-1, t>0\}$。

从解析几何的角度看。

> [!info] 补证 · 切平面为何正定
> 把曲面写成图 $t=\sqrt{1+x^2+y^2}$。切向量 $(a,b,c)$ 满足 $tc=xa+yb$。由柯西不等式
> $$
> a^2+b^2-c^2\ge\left(1-\frac{x^2+y^2}{t^2}\right)(a^2+b^2)=\frac{a^2+b^2}{t^2}.
> $$
> 非零切向量不可能有 $a=b=0$，故右端严格为正。换言之，环境度量虽不定，拉回后的曲面度量处处正定。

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

> [!info] 补证 · 补上双曲正弦的自变量
> 取 $\rho\ge0$，$\theta$ 按 $2\pi$ 取模。由 $\cosh^2\rho-\sinh^2\rho=1$，参数落在上叶。反过来由 $t$ 确定 $\rho$，离开顶点后由 $(x,y)$ 的方向确定 $\theta$。对参数映射 $X$ 求导得
> $$
> \begin{aligned}X_\rho&=(\cosh\rho\cos\theta,\cosh\rho\sin\theta,\sinh\rho),\\ X_\theta&=(-\sinh\rho\sin\theta,\sinh\rho\cos\theta,0).\end{aligned}
> $$
> 三个内积依次为 $1,0,\sinh^2\rho$。因此 $ds^2=d\rho^2+\sinh^2\rho\,d\theta^2$，径向线以弧长参数化，$K=-(\sinh\rho)''/\sinh\rho=-1$，在顶点由连续性延拓。极坐标在 $\rho=0$ 处失效，曲面本身在那里正则。

## 从上叶投影到单位圆盘

构造映射到单位圆盘。

![黑色上叶和中心轴，蓝色投影线、圆盘及右侧坐标变换](details/48_94_1865_810_2470_220.png)

黑色上叶有椭圆状截线，黑竖轴贯穿其下。

两条蓝色外斜线会于轴上 $-1$ 处，蓝色圆周的后半以断续笔画表示。另有一线由该点穿过蓝圆内通向上叶。

图右蓝笔 $(x,y,t)\longrightarrow\left(\dfrac{x}{1+t},\dfrac{y}{1+t}\right)$。

> [!info] 解答 · 投影、逆映射与等距
> 从 $S=(0,0,-1)$ 到 $P=(x,y,t)$ 的连线是 $S+\lambda(P-S)$，令第三坐标为零即得 $\lambda=1/(1+t)$。像 $(u,v)$ 的模平方 $r^2=(x^2+y^2)/(1+t)^2=(t-1)/(t+1)<1$。反解并代回，得
> $$
> (x,y,t)=\frac{1}{1-r^2}(2u,2v,1+r^2),\qquad r^2=u^2+v^2.
> $$
> 右边第三分量为正，前两项平方和减第三项平方等于 $-1$。用上面的极坐标，角度保持，$r=\sinh\rho/(1+\cosh\rho)=\tanh(\rho/2)$。所以 $d\rho=2\,dr/(1-r^2)$，$\sinh\rho=2r/(1-r^2)$。代入得到 $4(dr^2+r^2d\theta^2)/(1-r^2)^2=4(du^2+dv^2)/(1-r^2)^2$，与圆盘度量完全相同。由光滑逆式，中心处也成立。

所以模型完备。

> [!info] 补证 · 等距映射怎样传递完备性
> 已经得到上叶、圆盘、上半面之间的全局等距。设 $(x_n,y_n)$ 是上半面内的双曲距离柯西列。任一路径的长度至少是两端 $\log y$ 之差的绝对值，故 $\log y_n$ 收敛，特别地，存在 $0<m<M$ 使尾项满足 $m\le y_n\le M$。尾项之间取长小于 $1$ 且逼近距离的路径，途中 $y\le eM$，所以 $|\Delta x|\le eM L$。令 $L$ 逼近两端距离，得 $x_n$ 也是柯西列。极限点高度大于零，通过线段估计 $d_{\mathrm{hyp}}\le d_{\mathrm{Euc}}/m$ 即得双曲距离也收敛。等距双射将这一证明连同极限传给另两个模型。

## 平行移动与协变微分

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

> [!info] 辨读与推导 · 取切向部分
> 前一行的第二个下标形似 $1$。依首句、淡蓝旁算与红字，把两个独立坐标统一写成 $u^1,u^2$。中间的[两字](details/49_119_1275_495_1378_660.png)近“指标”，实际用的是高斯公式。令 $r_\alpha=\partial_\alpha r$，$g_{\alpha\beta}=r_\alpha\cdot r_\beta$，$\vec n$ 为单位法向，$b_{\beta\gamma}=r_{\beta\gamma}\cdot\vec n$。本节重复的希腊指标从 $1$ 到 $2$ 求和。
> $$
> \begin{aligned}
> dr_\beta&=r_{\beta\gamma}\,du^\gamma
> =(\Gamma^\alpha_{\beta\gamma}r_\alpha+b_{\beta\gamma}\vec n)\,du^\gamma,\\
> dX&=\underbrace{(dX^\alpha+X^\beta\Gamma^\alpha_{\beta\gamma}du^\gamma)r_\alpha}_{DX}
> +X^\beta b_{\beta\gamma}du^\gamma\vec n.
> \end{aligned}
> $$
> 故红字第二行若理解为普通空间微分就漏了投影，准确写法是 $DX=(dX)^T=dX-(dX\cdot\vec n)\vec n$。例如单位球面一条单位速大圆的速度场满足 $dX/ds=-r$，它的切向导数却是零。

> [!info] 补证 · 为什么定义是内蕴的
> 对 $g_{\beta\delta}$ 用乘积法则，取 $\partial_\gamma g_{\beta\delta}+\partial_\beta g_{\gamma\delta}-\partial_\delta g_{\beta\gamma}$，混合偏导相等使其余项抵消，仅余 $2r_{\beta\gamma}\cdot r_\delta$。乘逆矩阵得到
> $$
> \Gamma^\alpha_{\beta\gamma}=\tfrac12g^{\alpha\delta}(\partial_\gamma g_{\beta\delta}+\partial_\beta g_{\gamma\delta}-\partial_\delta g_{\beta\gamma}).
> $$
> 因此 $DX$ 的分量仅用第一基本形式及其导数。由外在投影求出的同一切向量在不同参数系下相容，内蕴写法也适用于只给出度量的曲面。

右侧淡蓝笔另起 $d(XY)$

$=(dX\,Y)+(dY\cdot X)$

$=\left(\displaystyle\sum_{\alpha=1}^2 X^\alpha(u_1,u_2)r_\alpha\right)+$（[原笔到此](details/49_933_1197_1513_1649_660.png)）。

**性质**

$D(X+Y)=DX+DY$。

$D(f\cdot X)=df\cdot X+f\cdot DX$。

$d(X\cdot Y)=DX\cdot Y+X\cdot DY$。

$dX\cdot Y=DX\cdot Y$

向上箭头指向上一式右端的 $DX\cdot Y$。

> [!info] 补证 · 三条性质和右侧旁算
> 切向投影逐点线性，立得第一条。$d(fX)=df\,X+f\,dX$，第一项本已相切，投影即第二条。标量积的普通微分为 $dX\cdot Y+X\cdot dY$，其中 $X,Y$ 同在切平面，法向分量的点积为零。箭头正指出第一项可替换，另一项同理，得第三条。
> 若继续淡蓝旁算，$X^\alpha r_\alpha$ 单独是向量，需保留微分与配对。写 $Y=Y^\beta r_\beta$，则
> $$
> d(X\cdot Y)=g_{\alpha\beta}(Y^\beta dX^\alpha+X^\alpha dY^\beta)+X^\alpha Y^\beta dg_{\alpha\beta}.
> $$
> 用 $dg_{\alpha\beta}=dr_\alpha\cdot r_\beta+r_\alpha\cdot dr_\beta$ 展开，后两项恰是两个协变微分中的联络项。

## 沿曲线的平行场与初值

取一条曲线。

![从左下向右上的一条黑色弯曲线，中段较平，两端较陡](details/50_97_348_490_633_220.png)

沿曲线定义一个切向

只是曲面切量，

$X(t)$。

> [!info] 辨析 · 在哪里相切
> 给定曲面内的曲线 $C(t)=r(u^1(t),u^2(t))$，只要求 $X(t)\in T_{C(t)}S$。它不必是 $\dot C(t)$ 的倍数，也不必预先延拓成整块曲面上的场。

$$
\frac{DX(t)}{dt}=\left(\frac{dX(t)}{dt}\right)^T
$$

沿曲线定义的协变导数

$$
=\sum_{\alpha=1}^{2}\frac{d(X^\alpha(t))}{dt}r_\alpha\big).
$$

> [!info] 订正 · 基向量也随曲线变化
> 原行末有孤立右括号，分数线只覆盖分量。将上一节 $DX$ 作用在 $\dot C$ 上，得
> $$
> \frac{DX}{dt}=\sum_{\alpha=1}^2\left(\dot X^\alpha+\sum_{\beta,\gamma=1}^2\Gamma^\alpha_{\beta\gamma}(u(t))X^\beta\dot u^\gamma\right)r_\alpha.
> $$
> 原行少写了来自 $\dot r_\beta$ 的切向项。例如平面极坐标 $C(t)=(\cos t,\sin t)$，$X=r_\rho=(\cos t,\sin t)$ 分量恒为 $(1,0)$，但 $DX/dt=(-\sin t,\cos t)\ne0$。只有在所选标架沿曲线平行等条件下才可只求分量导数。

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

> [!info] 补证 · 展成两条初值方程
> 对曲线上每一点，$r_1,r_2$ 线性无关。所以零向量条件要求每个系数为零。把原行的求和号明确放到 $\beta,\gamma$ 上，不对自由指标 $\alpha$ 求和。
> $$
> \begin{cases}
> \dot X^\alpha+\sum_{\beta,\gamma=1}^2\Gamma^\alpha_{\beta\gamma}(u(t))\dot u^\gamma X^\beta=0,\quad \alpha=1,2,\\
> X^\alpha(t_0)=X_0^\alpha,\qquad X_0=X_0^\alpha r_\alpha(C(t_0)).
> \end{cases}
> $$
> 令 $A^\alpha{}_\beta(t)=\sum_\gamma\Gamma^\alpha_{\beta\gamma}\dot u^\gamma$，分量列向量记作 $v$。方程就是 $\dot v=-Av$。在给定的光滑曲线段上 $A$ 连续，对任意初值有唯一解。跨坐标图时在交叠点按同一切向量换基，以它在新图的分量继续求解。由投影定义和唯一性，两种表达在重叠区相合。把 $v$ 代回上一式，两个系数同时消失。

给定曲线 $C$，$C$ 上一点 $P$，给定曲面向量。

![一条先上升后下凹再上升的曲线，十二根大致向上的箭杆沿线分布](details/50_140_2210_784_2495_220.png)

左侧第一根箭上方写 $X_0$，线下写 $X_a$ 和 $a$。

末箭下方写 $b$，右侧写 $X_b$。

> [!info] 图解 · 由初值到终值
> 取 $t_0=a$，$P=C(a)$，给定 $X_a=X_0\in T_PS$，曲线上的各箭头是同一平行场在不同参数值的取值。令 $P^C_{a,b}X_a=X_b$。线性方程的解对初值线性，沿逆向曲线求解又恢复 $X_a$，故这是两个切平面之间的线性同构。

## 平行移动保内积与测地线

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

> [!info] 补证 · 同一路径上的两个平行场
> $T_aS,T_bS$ 是参数所对应两点 $T_{C(a)}S,T_{C(b)}S$ 的简记。$P_a^b$ 即上一节沿指定曲线的映射。两项都是内积，最后一个等号用到 $DX/dt=DY/dt=0$。由此
> $$
> \langle P_a^b X_a,P_a^b Y_a\rangle_{C(b)}=\langle X_a,Y_a\rangle_{C(a)}.
> $$
> 取 $Y=X$ 得保长，非零向量再除以两个长度得保夹角。零向量平移后仍为零。此处内积的常数 $C$ 与前文曲线同字母。

当 $\displaystyle\frac D{ds}\left(\frac{dr(s)}{ds}\right)=0$

$\displaystyle\frac D{ds}\left(\frac{du^\alpha(s)}{ds}\right)=0$

$$
\frac{du^\alpha}{ds}+\left(\sum\Gamma^\alpha_{\beta\gamma} X^\beta\frac{du^\gamma}{ds}\right)
$$

> [!info] 订正 · 令平行场等于速度
> 第二式的 $D$ 作用于速度场的整组分量。末行首项为一阶导数，仍混有一般场的 $X^\beta$，行末没有等号。一般场应从 $dX^\alpha/ds$ 起。取弧长参数 $s$，代入 $X=dr/ds$、$X^\alpha=du^\alpha/ds$ 才得到
> $$
> \frac{d^2u^\alpha}{ds^2}+\sum_{\beta,\gamma=1}^2\Gamma^\alpha_{\beta\gamma}\frac{du^\beta}{ds}\frac{du^\gamma}{ds}=0,\qquad \alpha=1,2.
> $$
> 把左端分别乘 $r_\alpha$ 后求和，得 $(d^2r/ds^2)^T=0$。所以速度沿自身平行等价于单位速曲线的加速度无切向分量，即为测地线。若直接保留首项一阶导数，在笛卡尔平面 $\Gamma=0$ 会强迫速度为零。

$\Gamma^\gamma_{\alpha\beta}\ne0$ 的几何解释是曲面的平行移动与欧氏平行移动差多少。

> [!info] 辨析 · 联络系数与曲率
> 读作在当前坐标基中相对于分量不变所需的修正。若平行移动很短一段，$\Delta X^\alpha=-\Gamma^\alpha_{\beta\gamma}X^\beta\Delta u^\gamma+o(\Delta s)$。换坐标会改变 $\Gamma$。例如平面极坐标 $g_{\theta\theta}=\rho^2$ 给出 $\Gamma^\rho_{\theta\theta}=-\rho$，$\Gamma^\theta_{\rho\theta}=1/\rho$，但平面曲率仍为零。要测曲率，可比较沿不同路径移动的结果。

## 从两条方向到曲率

可以定义曲率：

![左图圆中一条下凹弧，右图两个垂直方向](details/51_315_2153_838_2502_220.png)

圆内下部一点起，向上弧线标 $v$，斜向右的箭头标 $u$，底部弧上还有向右的小箭。

右图共起点，向上标 $u$，向右标 $v$，横线上有两处箭形。

上方写 $T_p S$，后有[一短竖弧](details/51_689_2150_839_2226_880.png)。

> [!info] 读图
> $u,v$ 可取为同一点切平面中的两个方向。左右画法中竖直与横侧的字母次序对换，不能据纸面上下左右认定曲面上的有向次序。比较移动时须先指定起点、路径和绕行方向。

## 绕行、路径无关与零曲率

![由三段弧围成的回路，各边上散列不同方向的箭头](details/52_65_147_524_598_220.png)

右下交点一箭向右上，一箭近竖直。沿右边至顶点有成对的箭，顶端向左上及右上，左弧上亦有方向标记。

左下交会处两粗箭向右和右下，细箭向左下，另有角弧、[短竖和点](details/52_65_444_232_585_880.png)。

移动一周，方向不[〔DG52a〕](details/52_371_623_497_722_1320.png)。

① 高斯曲率（局部）

② 平行移动，非局部

> [!info] 辨读与例子 · 绕一周后的方向
> 图注末字近“定”，也似“变”。在固定初值和固定路径下，终值是唯一的。改变路径，即使终点都回到起点，方向也未必相同。取单位球正八分体的三条大圆弧，依次从 $e_1$ 到 $e_2$、$e_3$ 再到 $e_1$。初向量取 $e_2$。第一段沿单位切向平移，到达 $e_2$ 时为 $-e_1$。第二段在 $yz$ 平面，常向量 $-e_1$ 始终切于球面。第三段的起始单位切向为 $e_1$，故搬运其反向，到终点得到 $e_3$。它与初向量正交，长度相同。若反向原路折返，则平移互逆，方向恢复。

> [!info] 补证 · 如何由绕行角读出局部曲率
> 在定向小圆盘上取正交单位标架 $e_1,e_2$，记 $\nabla e_1=\omega e_2,\ \nabla e_2=-\omega e_1$。对单位平行场 $X=\cos\theta\,e_1+\sin\theta\,e_2$ 求协变导数，得到 $d\theta=-\omega$ 沿路径成立。约定 $R(U,V)W=\nabla_U\nabla_VW-\nabla_V\nabla_UW-\nabla_{[U,V]}W$，$K=\langle R(e_1,e_2)e_2,e_1\rangle$。展开可得 $R(U,V)e_1=d\omega(U,V)e_2$，从而 $d\omega=-K\,dA$。由斯托克斯公式，正向边界上的转角满足
> $$
> \Delta\theta=-\oint_{\partial\Omega}\omega=\int_\Omega K\,dA\pmod{2\pi}.
> $$
> 令区域缩向一点并取趋于零的角度分支，转角除以面积趋于该点的 $K$。这也解释了为什么两种对象分别标“局部”和“非局部”。

**定义**　与路径无关的平行向量场

$\exists X(t)$，则 $k_{\mathrm{gauss}}\equiv0$。

proof：

> [!info] 补证 · 初向量必须非零
> 在连通曲面区域内固定 $p$ 和 $X_p\ne0$。若沿任意两条从 $p$ 到 $q$ 的曲线平行移动 $X_p$ 都给出同一向量，便能定义单值场 $X(q)$。局部沿光滑依赖于 $q$ 的坐标线段求解线性方程，得光滑场。由路径拼接，该场限制到任意曲线都是平行场，故 $\nabla_U X=0$ 对所有 $U$ 成立。保长保证 $X$ 处处非零。于是
> $$
> R(U,V)X=\nabla_U\nabla_VX-\nabla_V\nabla_UX-\nabla_{[U,V]}X=0.
> $$
> 取 $e_1=X/\|X\|$，补单位正交向量 $e_2$。由于 $R(e_1,e_2)$ 关于内积反对称，$K=-\langle R(e_1,e_2)e_1,e_2\rangle=0$。这只需二维切平面中的一个非零平行场。若允许零向量，单位球上也有零场，结论失效。若仅在一条给定曲线上取平行场，同样不能推出区域内的曲率。

> [!info] 逆向核对 · 从平坦到路径无关的范围
> 在单连通的坐标圆盘内，$K=0$ 给出 $d\omega=0$。令 $\theta(q)=\theta(p)-\int_p^q\omega$，积分与路径无关，由 $d\theta=-\omega$ 得到所需平行场。推广到有孔的区域时，还要检查绕孔闭路的平行移动。只看局部曲率无法排除全局绕行效应。

从平行移动出发定义曲率。

## 度量与 Levi-Civita 联络

内蕴度量

协变导数

右侧大括号把两行合到

Levi-Civita 联络。

$\Gamma$ 是 Levi Civita 的坐标表示。

> [!info] 补证 · 度量还要配合无挠条件
> 对黎曼度量 $g$，Levi-Civita 联络满足度量相容 $U\langle X,Y\rangle=\langle\nabla_U X,Y\rangle+\langle X,\nabla_UY\rangle$ 和无挠性 $\nabla_UV-\nabla_VU=[U,V]$。在坐标基中，第一式给出
> $$
> \partial_i g_{jk}=g_{\ell k}\Gamma^\ell_{ij}+g_{j\ell}\Gamma^\ell_{ik},\qquad \Gamma^\ell_{ij}=\Gamma^\ell_{ji}.
> $$
> 将此式和交换 $i,j$ 后的式子相加，再减去 $\partial_k g_{ij}$ 对应的式子，得 $2g_{\ell k}\Gamma^\ell_{ij}=\partial_i g_{jk}+\partial_j g_{ik}-\partial_k g_{ij}$。度量可逆，因而系数唯一。反向按此式定义系数，代回即满足上述两条性质，正是前文切向投影的坐标公式。在同一基底上，$\nabla_{\partial_i}\partial_j=\Gamma^\ell_{ij}\partial_\ell$，这就是末句的含义。
