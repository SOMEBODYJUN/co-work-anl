# 微分几何 · 物理页 45–67 复习稿（首读提议稿）

协调 RUN `notes-86e9d9c07ea94a6f`。下文依 45–52、53–60、61–67 三个实际首读小段拼接；各小段的逐单元映射和证据保持在 `agents/rebuild-*/` 原目录。此阅读稿尚未通过全稿独立二读或终审。


## 物理页 45–52

### 微分几何 · 复习笔记（物理页 45–52）

黑字依课堂原稿，图像保留笔色。蓝色说明框内是整理时补入的解释、验算与订正。方括号内的 DG 编号指向未定的原字。

#### 本段目录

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

#### 测地坐标与小圆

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

![原图，单独一个近圆形闭圈，无标字及半径](agents/rebuild-045-052/details/45_251_414_557_672_220.png)

测地极坐标下（原红笔“12am 〔DG45a〕题”，[原字](agents/rebuild-045-052/details/45_445_667_764_800_660.png)）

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

#### 双曲度量与上半面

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

#### 上半面的测地线与长度

![原图，上半面中的三条竖线、横轴和半圆](agents/rebuild-045-052/details/46_49_96_607_557_220.png)

横轴上方有一段半圆弧，两端都标了直角。三条近竖直线穿过横轴。

双曲〔DG46a 左〕＝双曲度量〔DG46a 右〕。[图下原字](agents/rebuild-045-052/details/46_52_550_627_809_660.png)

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

#### 单位圆盘与等距变换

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

![原图，上半面到圆盘的多色对应及右侧红注](agents/rebuild-045-052/details/46_41_1996_1101_2521_220.png)

左为黑横轴、竖轴，交点上方有点 $i$，更高处红字 $i\infty$。横轴右侧另有黑点。

右为黑色圆周，深蓝横径，右端有数种颜色的点和短笔。

红色横线从原点指到左端，红弧由 $i$ 指到圆心附近，红斜线从 $i\infty$ 旁指到右端。深蓝竖线及长弧连到靠右的径上。

左有过原点的红色大弯线、黄与浅蓝拱弧、橙色竖线。圆内有黄斜线及下方浅蓝、橙两弧。

#### 双向延长与希尔伯特定理

两模型测地线可双方向无限延长。

① 上半面

![横竖两轴，红笔在轴上及右下写两端的反常积分](agents/rebuild-045-052/details/47_59_444_605_815_220.png)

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

#### 平行公设与洛伦兹模型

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

![三根坐标轴，竖轴记 t，右箭头与左下斜轴所在平面记作 R²](agents/rebuild-045-052/details/47_68_2222_838_2529_220.png)

> [!info] 记号 · 时间轴的位置
> 上面矩阵按 $(t,x,y)$ 排列。下页三元组改为 $(x,y,t)$ 时，负号跟随时间变量，矩阵即 $\operatorname{diag}(1,1,-1)$。

#### 双曲面上的诱导度量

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

> [!info] 补证 · 补上双曲正弦的自变量
> 取 $\rho\ge0$，$\theta$ 按 $2\pi$ 取模。由 $\cosh^2\rho-\sinh^2\rho=1$，参数落在上叶。反过来由 $t$ 确定 $\rho$，离开顶点后由 $(x,y)$ 的方向确定 $\theta$。对参数映射 $X$ 求导得
> $$
> \begin{aligned}X_\rho&=(\cosh\rho\cos\theta,\cosh\rho\sin\theta,\sinh\rho),\\ X_\theta&=(-\sinh\rho\sin\theta,\sinh\rho\cos\theta,0).\end{aligned}
> $$
> 三个内积依次为 $1,0,\sinh^2\rho$。因此 $ds^2=d\rho^2+\sinh^2\rho\,d\theta^2$，径向线以弧长参数化，$K=-(\sinh\rho)''/\sinh\rho=-1$，在顶点由连续性延拓。极坐标在 $\rho=0$ 处失效，曲面本身在那里正则。

#### 从上叶投影到单位圆盘

构造映射到单位圆盘。

![黑色上叶和中心轴，蓝色投影线、圆盘及右侧坐标变换](agents/rebuild-045-052/details/48_94_1865_810_2470_220.png)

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

#### 平行移动与协变微分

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

> [!info] 辨读与推导 · 取切向部分
> 前一行的第二个下标形似 $1$。依首句、淡蓝旁算与红字，把两个独立坐标统一写成 $u^1,u^2$。中间的[两字](agents/rebuild-045-052/details/49_119_1275_495_1378_660.png)近“指标”，实际用的是高斯公式。令 $r_\alpha=\partial_\alpha r$，$g_{\alpha\beta}=r_\alpha\cdot r_\beta$，$\vec n$ 为单位法向，$b_{\beta\gamma}=r_{\beta\gamma}\cdot\vec n$。本节重复的希腊指标从 $1$ 到 $2$ 求和。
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

$=\left(\displaystyle\sum_{\alpha=1}^2 X^\alpha(u_1,u_2)r_\alpha\right)+$（[原笔到此](agents/rebuild-045-052/details/49_933_1197_1513_1649_660.png)）。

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

#### 沿曲线的平行场与初值

取一条曲线。

![从左下向右上的一条黑色弯曲线，中段较平，两端较陡](agents/rebuild-045-052/details/50_97_348_490_633_220.png)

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

![一条先上升后下凹再上升的曲线，十二根大致向上的箭杆沿线分布](agents/rebuild-045-052/details/50_140_2210_784_2495_220.png)

左侧第一根箭上方写 $X_0$，线下写 $X_a$ 和 $a$。

末箭下方写 $b$，右侧写 $X_b$。

> [!info] 图解 · 由初值到终值
> 取 $t_0=a$，$P=C(a)$，给定 $X_a=X_0\in T_PS$，曲线上的各箭头是同一平行场在不同参数值的取值。令 $P^C_{a,b}X_a=X_b$。线性方程的解对初值线性，沿逆向曲线求解又恢复 $X_a$，故这是两个切平面之间的线性同构。

#### 平行移动保内积与测地线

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

#### 从两条方向到曲率

可以定义曲率：

![左图圆中一条下凹弧，右图两个垂直方向](agents/rebuild-045-052/details/51_315_2153_838_2502_220.png)

圆内下部一点起，向上弧线标 $v$，斜向右的箭头标 $u$，底部弧上还有向右的小箭。

右图共起点，向上标 $u$，向右标 $v$，横线上有两处箭形。

上方写 $T_p S$，后有[一短竖弧](agents/rebuild-045-052/details/51_689_2150_839_2226_880.png)。

> [!info] 读图
> $u,v$ 可取为同一点切平面中的两个方向。左右画法中竖直与横侧的字母次序对换，不能据纸面上下左右认定曲面上的有向次序。比较移动时须先指定起点、路径和绕行方向。

#### 绕行、路径无关与零曲率

![由三段弧围成的回路，各边上散列不同方向的箭头](agents/rebuild-045-052/details/52_65_147_524_598_220.png)

右下交点一箭向右上，一箭近竖直。沿右边至顶点有成对的箭，顶端向左上及右上，左弧上亦有方向标记。

左下交会处两粗箭向右和右下，细箭向左下，另有角弧、[短竖和点](agents/rebuild-045-052/details/52_65_444_232_585_880.png)。

移动一周，方向不[〔DG52a〕](agents/rebuild-045-052/details/52_371_623_497_722_1320.png)。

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

#### 度量与 Levi-Civita 联络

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


## 物理页 53–60

### 微分几何 · 复习笔记（第 53–60 页）

#### 目录

- [[#方向导数与无度量的联络]]
- [[#向量场的三种读法与局部流]]
- [[#用流比较向量与李括号的符号]]
- [[#协变导数与平行移动的双向构造]]
- [[#联络的坐标表示与挠率]]
- [[#度量相容与 Levi-Civita 联络]]
- [[#闭路平移与曲率的定义]]
- [[#曲率的三线性和坐标表示]]

#### 方向导数与无度量的联络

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

> [!info] 模型订正 · 区分分量导数与方向导数
> 纸上先写 $df/dx_i$，再写 $dY_i/dx_i$。若 $f$ 是标量，前一列是坐标偏导列。若 $Y$ 是向量场，后一列只取了雅可比矩阵的对角项。欧氏空间的通常方向导数要对每个分量沿同一个方向求导。令 $X=\sum_j X^j\partial_j$，则
> $$
> dF_p(v)=(df_{i,p}(v))_i,\qquad (D_XY)^i(p)=\sum_j X^j(p)\partial_jY^i(p).
> $$
> 例如 $Y(x_1,x_2)=(x_2,x_1)$，取 $X=(1,0)$，原式的对角列为 $(0,0)$，实际沿 $X$ 的差商恒为 $(0,1)$。

此时推广到流型 $M$。

$\nabla_XY=D_XY$，$f\in C^\infty(M)$。

> [!info] 模型补充 · 从坐标到流形
> 在一般流形上，邻近两点的切向量分属不同的切空间。选定联络后，写 $\nabla_{\partial_j}\partial_k=\sum_i\Gamma^i_{jk}\partial_i$，由下列两条规则及加法性得到 $(\nabla_XY)^i=\sum_j X^j\partial_jY^i+\sum_{j,k}\Gamma^i_{jk}X^jY^k$。只规定联络时无需先给出度量。

（1）$D_{f\cdot X}=fD_XY$。（原式左边未写 $Y$。）

旁注 $f\cdot X=(f\cdot x_1,\ldots,fx_n)^{\mathsf T}$。

> [!info] 模型订正 · 第一个变量
> 原式左边少了作用对象。完整写法为 $D_{fX}Y=fD_XY$，也可把两边都写成算子 $D_{fX}=fD_X$。这里旁注中的 $x_i$ 表示 $X$ 的分量。

（2）$D_X(f\cdot Y)=f\cdot D_XY+\dfrac{df}{dX}Y$。

$\dfrac{df}{dX}$ 下标出 $X(f)$。

> [!info] 模型补证 · 平直情形的两条规则
> 将 $\sum_j fX^j\partial_jY^i$ 提出 $f$ 得第一式。展开 $\sum_j X^j\partial_j(fY^i)$ 得 $f\sum_jX^j\partial_jY^i+(\sum_jX^j\partial_jf)Y^i$，即第二式。联络的 $\Gamma$ 项对 $X,Y$ 都逐点线性，所以两条规则仍成立。

#### 向量场的三种读法与局部流

**联络**，操作 $D$（$\nabla$）。

满足公理（1）（2）。

> [!info] 模型补充 · 联络的线性
> 除上页两式，还默认 $D_XY$ 对 $X,Y$ 分别可加且对实常数线性。对第一变量的函数线性和对第二变量的乘积法则作用不同。

联络，流型上的一个几何结构。

$\longrightarrow$ 用于曲率。

**李导数**

向量场分三支。

其一，切向量（旁画竖列）。

其二，算子 $\left(\sum_{i=1}^n\dfrac{\partial}{\partial x_i}X_i\right)=X$。

旁记 $\mathcal A(M)=C^\infty(M)$。

> [!info] 模型说明 · 算子的作用顺序
> 将纸面右置的 $X_i$ 作为系数，$X(f)=\sum_i X_i\,\partial f/\partial x_i$，即 $X=\sum_iX_i\partial_{x_i}$。如果把 $X_i$ 当作被求导的函数并求和，结果是一个标量，无法对任意 $f$ 作方向导数。

其三，常微分方程组。

> [!info] 模型补充 · 三种读法怎样对应
> 给定 $X_p$，曲线 $c$ 只要满足 $c(0)=p,\ \dot c(0)=X_p$，就有 $X_p(f)=(f\circ c)'(0)$。反过来算子作用在坐标函数上给出分量 $X_i=X(x_i)$。让每一点的速度也服从这个向量场，就得到 $\dot x_i(t)=X_i(x(t))$，$x(0)=p$。

从 $X\to F$。

流形 $\Rightarrow$（箭头后未续字）。

$X$，$\Phi$（括内有重描），有另一个向量场。数条曲线弯绕成束。上部同一条线附近标蓝色 $t$、$p$、$t=0$，两个向上箭头分别配 $Y_0,Y_t$。

![向量场的流线和异点向量](agents/rebuild-053-060/figures/DG-054-13.png)

> [!info] 模型补充 · 流与时间参数
> 写 $F(t,p)=\Phi_t(p)$，其中 $\partial_t\Phi_t(p)=X_{\Phi_t(p)}$，$\Phi_0(p)=p$。下文 $Y_0=Y_p$，$Y_t=Y_{\Phi_t(p)}$，比较它们时必须先把向量移到同一点。

左侧蓝笔从 $t$ 折向曲线，第二支箭头位于第一支右方。

李导数，$[X,Y]\longrightarrow$ 向量场。

$L_XY$（$Y$ 沿 $X$）$=$ <span style="color:red">〔原等号右侧未填〕</span>

> [!info] 模型补全 · 承接第 55 页
> $L_XY=[X,Y]$，作为作用在光滑函数 $f$ 上的算子，它给出 $X(Yf)-Y(Xf)$。下页借助流比较两点的向量，需留意作差顺序。

取一条线。

$(\Phi_t)_*$，切映射。

一族参数化微分同胚。

方框内有分散的纵向、斜向短线及钩形箭头。

![方框小图](agents/rebuild-053-060/figures/DG-054-20.png)

定住 $t$，

> [!info] 模型补证 · 定住时间
> 在流存在的范围内，$\Phi_s(\Phi_t(p))$ 和 $\Phi_{s+t}(p)$ 作为 $s$ 的函数满足同一微分方程，在 $s=0$ 取同一值，故由唯一性相等。取 $s=-t$ 得 $\Phi_t^{-1}=\Phi_{-t}$，结合解对初值的光滑依赖，$\Phi_t$ 是相应开集间的微分同胚。一般只保证局部流。

#### 用流比较向量与李括号的符号

$\Phi_t$ 确定。

$T_pP\longrightarrow T_qP$。

> [!info] 模型说明 · 先确定切空间
> 记 $q=\Phi_t(p)$，$Y_0=Y_p$，$Y_t=Y_q$。切映射 $A_t=d\Phi_t|_p$ 从 $T_pP$ 到 $T_qP$，其逆为 $A_t^{-1}=d\Phi_{-t}|_q$。

曲线上左侧 $p$ 处画 $Y_p$ 向上，右侧同一点引两条射线，较陡的一支标 $Y_t$，斜向右上的一支标 $(\Phi_t)_*(Y_0)$。

![一点的向量与另一点的两条射线](agents/rebuild-053-060/figures/DG-055-03.png)

$$
\lim_{t\to0}\frac{(\Phi_t)_*(Y_0)-Y_t}{t}.
$$

$(\Phi_{-t})_*(Y_t)\in T_pP$。

右边另起 $\Phi_t^*=d\Phi_t($，笔迹至左括号即止。

> [!info] 模型说明 · 上下星号
> 纸上星号写在右上。此处对切向量的推前是 $(\Phi_t)_*=d\Phi_t$。若用上星号表示向量场的拉回，则 $(\Phi_t^*Y)_p=d\Phi_{-t}|_qY_q$。

$$
\lim_{t\to0}\frac{(\Phi_{-t})_*(Y_t)-Y_p}{t}.
$$

旁记“一样”。

> [!info] 模型订正 · 两式的符号
> 把第一式的分子用 $A_t^{-1}$ 送回 $T_pP$，得到 $Y_p-A_t^{-1}Y_t$，恰是第二式分子的负值。若令 $L_XY=[X,Y]$，则第二式给出 $L_XY$。要使向前运送的式子同号，应把分子改为 $Y_t-A_tY_p$，再送回 $p$。
> 对任意光滑函数 $f$，第二式中 $A_t^{-1}Y_t$ 作用于 $f$ 的值为 $Y(f\circ\Phi_{-t})(\Phi_t(p))$。在零点求导，移动的取值点贡献 $X(Yf)(p)$，函数内部的反向流贡献 $-Y(Xf)(p)$，故其差商给出 $[X,Y]_p(f)$。例如 $X=\partial_x,\ Y=x\partial_y$ 时推前是平移的微分，第一式为 $-\partial_y$，第二式为 $\partial_y$。

① 即向量场 $Y$ 被向量场 $X$ 的流以切映射方向输运时的变化率。

② $X,Y$ 两个微分算子非交换。

$[X,Y]=X\circ Y-Y\circ X$。

> [!info] 模型补证 · 为什么又是向量场
> 写 $X=X^i\partial_i$、$Y=Y^j\partial_j$ 并对重指标求和。展开 $X(Yf)-Y(Xf)$，二阶项 $X^iY^j(\partial_i\partial_j f-\partial_j\partial_i f)$ 抵消，余 $(X^i\partial_iY^j-Y^i\partial_iX^j)\partial_j f$。因而交换子是一阶导子，记录的是两者不交换的程度，特例也可能为零。

③ 沿 $X$ 与 $Y$ 流动。

两条黑色 $X$ 流线与两条蓝色 $Y$ 流线相交，交点着黑，四边标 $t,t,-t,-t$。

![黑蓝网格](agents/rebuild-053-060/figures/DG-055-13.png)

再画四段带箭头曲线，左下黑点出发，向上、向右、向下、折回到另一黑点。下边虚线连两点，旁记“有缺口”。

![回路缺口与橙色箭头](agents/rebuild-053-060/figures/DG-055-14.png)

橙箭头由缺口斜指右上方的“李括号流〔重描〕，第 3 向量场”。

> [!info] 模型补证 · 缺口的方向
> 取先 $X$、再 $Y$、再 $-X$、最后 $-Y$ 的四步，时长均为 $t$。设 $Z$ 的流为 $\Phi_t^Z$，沿一条流对 $f$ 作泰勒展开得 $f\circ\Phi_t^Z=f+tZf+\tfrac12t^2 Z^2f+O(t^3)$。从初点算终点函数值，依次展开
> $$
> (I+tX+\tfrac12t^2X^2)(I+tY+\tfrac12t^2Y^2)(I-tX+\tfrac12t^2X^2)(I-tY+\tfrac12t^2Y^2)f.
> $$
> 一次项相消，二次纯平方项相消，混合项剩 $t^2(XY-YX)f$。取 $f$ 为坐标函数，缺口的二阶主项即 $t^2[X,Y]_p$，换起步顺序则反号。图示缺口不必在每一点都非零。

$D_XY$ 的 $D$ 是一个新结构。

$L_XY$ 无任何新结构。

> [!info] 模型说明 · 所需数据
> 光滑结构已足以定义上面的流和交换子。若已选联络，还可定义挠率 $T(X,Y)=D_XY-D_YX-[X,Y]$。无挠时 $[X,Y]=D_XY-D_YX$。

#### 协变导数与平行移动的双向构造

**协变导数 $\Longleftrightarrow$ 平行移动**。

协变导数下方的箭头指向“向量场”。

平行移动下记“沿线”。

曲线左段有一支斜出向右上的箭头，中央有沿曲线向右的箭头，右端记“切向量场”。

![带切向量的有向曲线](agents/rebuild-053-060/figures/DG-056-04.png)

若 $\exists V(t)$，s.t.

$\nabla_{\dot\gamma(t)} V(t)=0$（要求），

则 $V(t)$ 是沿 $\gamma(t)$ 平行移动。

> [!info] 模型补证 · 从联络解出向量场
> 给定 $\gamma(0)=p$、$V(0)=v\in T_pM$。记 $\nabla_{\partial_j}\partial_k=\Gamma^i_{jk}\partial_i$，把 $V=V^k\partial_k$ 代入条件即得
> $$
> \dot V^i+\sum_{j,k}\Gamma^i_{jk}(\gamma(t))\,\dot\gamma^j V^k=0.
> $$
> 这是线性常微分方程组。在每个坐标片内，由初值唯一确定解。换片时用前一段终值作初值，唯一性使重叠处吻合。零初值也允许，给出零场。

$V(t)$ 诱导 $\Pi_{p\to q}\colon T_pM\to T_qM$。

> [!info] 模型说明 · 路径
> 沿给定曲线把初值 $v$ 送到终值 $V(t)$，由方程的线性与唯一性得线性映射。以下 $\Pi$ 的简记省略了具体曲线。

反过来，$\Pi\colon T_pM\to T_qM$。

下画一条先上升、后下降、再上升的曲线。

![不带标签的第二条曲线](agents/rebuild-053-060/figures/DG-056-10.png)

满足 $\Pi_{p\to p}=\mathrm{id}$，

$$
\Pi_{p\to r}=\Pi_{q\to r}\circ\Pi_{p\to q},
$$

光滑移动。

> [!info] 模型补充 · 条件的范围
> 第一式指常路径或同一参数时刻，不能套用于任意闭路。第二式指沿相接的两段依次移动。由唯一性，分段解和整段解一致。反向解回到初值，逆映射就是沿反向曲线的移动。逆向构造还要用线性、光滑依赖和重参数相容，并保证无穷小变化只依赖速度且对速度线性。仅列出恒等和合成不足以在任意路径赋值中保证这一点。

则 $\widetilde X(t)\,\Pi_{p\leftarrow\gamma(t)}(X(\gamma(t)))\in T_pM$（两项之间未见清楚等号）。

“这图”。

$$
\nabla_v X=\lim_{t\to0}\frac{\widetilde X(t)-X(p)}{t}.
$$

> [!info] 模型补证 · 逆向恢复
> 设 $\gamma(0)=p,\ \dot\gamma(0)=v$，令 $\widetilde X(t)=\Pi_{p\leftarrow\gamma(t)}X(\gamma(t))$。在局部标架中记正向移动矩阵为 $A(t)$，$A(0)=I$。由平行方程，$A'(0)^i{}_k=-\sum_j\Gamma^i_{jk}(p)v^j$。微分 $A^{-1}A=I$ 得 $(A^{-1})'(0)=-A'(0)$。因此
> $$
> \widetilde X'(0)^i=\sum_j v^j\partial_jX^i(p)+\sum_{j,k}\Gamma^i_{jk}(p)v^jX^k(p).
> $$
> 这恢复原来的协变导数。若从满足上述条件的移动出发，则取 $-A'(0)$ 的速度线性系数为 $\Gamma^i_{jk}$，同一差商对 $v$ 线性，对 $fX$ 展开后给出 $v(f)X_p+f(p)\nabla_vX$。由合成律，沿原路径运送的向量再移回时为常量，故所得联络的平行移动正是给定的移动。

和 $L$ 不同在于 $\Phi$ 是天然有。

> [!info] 模型说明 · 两种运送
> 给定生成向量场就有其局部流 $\Phi$。沿一般曲线的平行移动另需联络。两种差商都要在同一个切空间内相减。

#### 联络的坐标表示与挠率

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

> [!info] 模型订正 · 分量所属的场
> 第二行系数原写作 $X^\beta$。后面的求导用的是 $Y^\beta$，且 $X,Y$ 可独立选取，应读作 $Y|_U=\sum_\beta Y^\beta\partial_\beta$，其中 $\partial_\beta=\partial/\partial u^\beta$。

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

> [!info] 模型说明 · 下标顺序
> 这里第二个下标 $\alpha$ 给求导方向，第一个下标 $\beta$ 指被求导的基向量。此前补证把求导方向写在前面，换到本页须交换两下标。未假定无挠时不能直接把两种次序当成相等。

一旦 $\Gamma$ 定了，一切协变导数定了。

> [!info] 模型补证 · 收集同一基向量
> 给出一个坐标片内的系数函数后，按重复指标求和，得
> $$
> (D_XY)^\gamma=X^\alpha\partial_\alpha Y^\gamma+X^\alpha Y^\beta\Gamma^\gamma_{\beta\alpha}.
> $$
> 第一项由 $Y$ 的分量变化产生，第二项由基向量变化产生。局部定义在不同坐标片上还须相容才能得到全局联络。

$D_XY$ 的挠率，Torsion（无滑滚动）。

$$
T(X,Y)=D_XY-D_YX-[X,Y]
$$

是一个向量场。

> [!info] 模型补证 · 为什么是张量
> “无滑滚动”是页边提示，挠率由上式定义。三项都是向量场，且 $T(Y,X)=-T(X,Y)$。由 $[fX,Y]=f[X,Y]-Y(f)X$，
> $$
> T(fX,Y)=fD_XY-fD_YX-Y(f)X-f[X,Y]+Y(f)X=fT(X,Y).
> $$
> 反对称性给出第二个位置的函数线性。因此 $T$ 是 $(1,2)$ 型张量。在坐标基里 $[\partial_\alpha,\partial_\beta]=0$，遂有
> $$
> T(\partial_\alpha,\partial_\beta)=(\Gamma^\gamma_{\beta\alpha}-\Gamma^\gamma_{\alpha\beta})\partial_\gamma.
> $$

#### 度量相容与 Levi-Civita 联络

此时给定一个内蕴的度量

$$
g_{\alpha\beta}\,du^\alpha du^\beta.
$$

$D=\Gamma^\alpha_{\beta\gamma}$。

两斜线接向右箭头，指向“决定平行移动”，下面写“保持度量给定内积”。

![R58b 平行移动旁注](agents/rebuild-053-060/figures/DG-058-04.png)

> [!info] 模型说明 · 读图
> $D=\Gamma^\alpha_{\beta\gamma}$ 简记联络在所取坐标中的系数。给定联络即可决定平行移动。若要它保持 $g$ 给出的内积，还须有下式（3）。

$$
\begin{aligned}
(3)\quad X(g(Y,Z))&=g(D_XY,Z)\\
&\quad+g(Y,D_XZ).
\end{aligned}
$$

> [!info] 模型补证 · 沿曲线的含义
> 将（3）用于坐标基并对沿线向量场 $V,W$ 展开乘积，可得
> $$
> \frac{d}{dt}g(V,W)=g(D_{\dot\gamma}V,W)+g(V,D_{\dot\gamma}W).
> $$
> 当两场平行时右边为零，故其内积恒定。反过来，在沿线平行标架 $E_i$ 下，若每对 $g(E_i,E_j)$ 都恒定，则只需求导 $V,W$ 的分量即得上述等式。取任意初速度的曲线，将 $Y,Z$ 限制到曲线上并在初点求值，便得（3）。

联络是一种推广。

给定度量 $g$，$\exists!$ 与 $g$ 匹配且无挠的联络，称为 Levi-Civita 联络。

其 $\Gamma$ 符号〔疑为“由原来”〕一样。

![R58d 符号旁记](agents/rebuild-053-060/figures/DG-058-08.png)

无挠 $\Longleftrightarrow \Gamma$ 下标对称。

> [!info] 模型补证 · 判据的适用范围
> 前一节已算出 $T(\partial_i,\partial_j)=(\Gamma^k_{ji}-\Gamma^k_{ij})\partial_k$。坐标基张成切空间，张量对两项均为函数线性，故此判据必要且充分。若换成一般标架 $[e_i,e_j]=c^k_{ij}e_k$，右端还须减去 $c^k_{ij}e_k$。

Levi-Civita（由度量决定）。

> [!info] 模型补证 · 从度量求唯一的联络
> 设 $g_{jk}=g(\partial_j,\partial_k)$，记 $A_{ijk}=g(D_{\partial_i}\partial_j,\partial_k)=g_{k\ell}\Gamma^\ell_{ji}$。无挠给出 $A_{ijk}=A_{jik}$。依次取三组坐标向量代入（3），
> $$
> \begin{aligned}
> \partial_i g_{jk}&=A_{ijk}+A_{ikj},\\
> \partial_j g_{ik}&=A_{jik}+A_{jki},\\
> \partial_k g_{ij}&=A_{kij}+A_{kji}.
> \end{aligned}
> $$
> 前两式相加减去第三式，右侧只剩 $2A_{ijk}$。乘逆矩阵 $g^{\ell k}$，得到唯一可能的系数
> $$
> \Gamma^\ell_{ji}=\tfrac12 g^{\ell k}(\partial_i g_{jk}+\partial_j g_{ik}-\partial_k g_{ij}).
> $$
> 反过来按此式在每个坐标片定系数，用上节的分量式定义 $D$。对 $X$ 的函数线性和对 $Y$ 的乘积法则直接由分量式成立。系数对 $i,j$ 对称，故无挠。把所得 $A_{ijk}$ 和 $A_{ikj}$ 相加，恰得 $\partial_i g_{jk}$，故对基向量满足（3）。将一般 $X,Y,Z$ 展开，由乘积法则得到完整的（3）。两个坐标片在交集上的联络均满足这两个内蕴条件，由已证唯一性相等，故可拼成全局联络。

制造曲率 $\longrightarrow$ 黎曼曲率。

![R58e 曲率箭头](agents/rebuild-053-060/figures/DG-058-11.png)

#### 闭路平移与曲率的定义

联络 $\Longleftrightarrow$ 平行移动。

$D_{\dot\gamma(t)}(X)=0$，测地线。

> [!info] 模型订正 · 测地线的条件
> 若 $X$ 是任意沿线向量场，原式只说 $X$ 平行。取 $X=\dot\gamma$ 才是仿射参数下的测地线方程 $D_{\dot\gamma}\dot\gamma=0$。代入平行方程可写成 $\ddot u^k+\Gamma^k_{ji}\dot u^i\dot u^j=0$。例如任意曲线上零场都平行，不能据此称任意曲线为测地线。

用联络定义弯曲（内蕴）。

用闭曲线，由联络的 $\to$ 平行移动。

（超出，〔疑为“听下”〕）

![R59a 括注](agents/rebuild-053-060/figures/DG-059-05.png)

> [!info] 模型说明 · 沿闭路比较
> 固定起点 $p$，绕一圈得到 $T_pM$ 到自身的线性同构。首尾切空间相同，可以直接比较出发和回来的向量。即使首尾相同，移动也可能依赖路径，不能只据“闭”把移动约成恒等。

$R$ 是一个张量。

是一个法则，$\mathfrak X\times\mathfrak X\times\mathfrak X\to\mathfrak X(M)$。

$$
R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z.
$$

> [!info] 模型说明 · 符号约定
> 这里 $\nabla$ 仍表示联络。先做 $Y$ 方向导数再做 $X$ 方向导数为正项。最后减去沿李括号方向的导数，消除由两向量场本身不交换产生的项。

两条向右上弯、两条向右下弯的黑线互相交叉。下方交点有黑点，右上箭头旁记 $X$ 及两小笔，右下斜引线注“$Y$ 流”。蓝笔从黑点分两路标方向，沿向右下的线排着三条短划，旁有“〔疑为 $Z$〕沿……移动”几字。下端接一条朝右的蓝弧，弧下记 $(\nabla_Y Z)$。

![R59d 两族流线与蓝色移动示意](agents/rebuild-053-060/figures/DG-059-09.png)

$$
\nabla_X(\nabla_Y Z)-\nabla_Y\nabla_X Z.
$$

> [!info] 模型说明 · 两项之差
> 图下只重写了前两项，等于 $R(X,Y)Z+\nabla_{[X,Y]}Z$。在坐标向量场中括号为零，才可以直接用这个差表示曲率。一般情形缺项的影响可在平面直角坐标中看到。取通常平坦联络，$X=\partial_x,\ Y=x\partial_y,\ Z=y\partial_x$。第一项为 $\partial_x$，第二项为 $0$，而 $[X,Y]=\partial_y$，故第三项正好抵消第一项，$R(X,Y)Z=0$。

#### 曲率的三线性和坐标表示

蓝色两条向右上延伸的曲线，左端分别与同一条下降的曲线相交，右端附近以四段虚线相连。右侧蓝字“$L$ 导中流〔一字重描〕可〔疑为‘填充’〕”。

![R60a 蓝图与右注](agents/rebuild-053-060/figures/DG-060-01.png)

> [!info] 模型说明 · 读图的限制
> 图中虚线与上页的两族流线相接着看。要把两种流动次序的结果放到同一终点直接比较，须检查它们是否交换。对坐标流，在各自参数方向平移即可核实这一点。任意流的交换不能由这张图推出。

如果用坐标网，

$\displaystyle\frac{\partial}{\partial u_1},\quad\frac{\partial}{\partial u_2}$，

$[X,Y]=0$。

“可化”。

> [!info] 模型补证 · 化简条件
> 这里取 $X=\partial_1,\ Y=\partial_2$，对任意光滑函数 $h$，有 $[X,Y]h=\partial_1\partial_2 h-\partial_2\partial_1 h=0$。故 $\nabla_{[X,Y]}Z=0$。仅仅把一般场写成坐标分量不会使它们的李括号消失。

$R(X,Y,Z)$ 对 $f$ 是 $C^\infty$ 线性的

（3 线性）。

> [!info] 模型补证 · 三个位置逐项检验
> 对 $f\in C^\infty(M)$，用 $[fX,Y]=f[X,Y]-Y(f)X$ 对第一个位置展开，
> $$
> \begin{aligned}
> R(fX,Y)Z&=f\nabla_X\nabla_Y Z-f\nabla_Y\nabla_X Z-Y(f)\nabla_XZ\\
> &\quad-f\nabla_{[X,Y]}Z+Y(f)\nabla_XZ\\
> &=fR(X,Y)Z.
> \end{aligned}
> $$
> 交换 $X,Y$，前两项互换且李括号反号，故 $R(X,fY)Z=-R(fY,X)Z=fR(X,Y)Z$。最后展开第三个位置，
> $$
> \begin{aligned}
> \nabla_X\nabla_Y(fZ)&=X(Yf)Z+(Yf)\nabla_XZ+(Xf)\nabla_YZ+f\nabla_X\nabla_Y Z,\\
> \nabla_Y\nabla_X(fZ)&=Y(Xf)Z+(Xf)\nabla_YZ+(Yf)\nabla_XZ+f\nabla_Y\nabla_X Z,\\
> \nabla_{[X,Y]}(fZ)&=([X,Y]f)Z+f\nabla_{[X,Y]}Z.
> \end{aligned}
> $$
> 第一式减后两式，两个一阶交叉项分别抵消，$X(Yf)-Y(Xf)-[X,Y]f=0$，故 $R(X,Y)(fZ)=fR(X,Y)Z$。各位置的加法性由联络与括号的加法性给出。这样每个点只用三场在该点的值，得到 $(1,3)$ 型曲率张量。

则 $R(X,Y,Z)=\sum\left(R^\alpha_{\delta\beta\gamma}\frac{\partial}{\partial u^\alpha}\right)$。

![R60c 四指标展开](agents/rebuild-053-060/figures/DG-060-06.png)

> [!info] 模型订正 · 补齐展开的输入
> 原式左端是三个场，右端只见系数和基向量。以 $R(X,Y,Z)=R(X,Y)Z$，约定 $R(\partial_\beta,\partial_\gamma)\partial_\delta=R^\alpha_{\delta\beta\gamma}\partial_\alpha$。由三线性，一般形式是
> $$
> R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha_{\delta\beta\gamma}X^\beta Y^\gamma Z^\delta\partial_\alpha.
> $$
> 只给定三个基向量时固定 $\beta,\gamma,\delta$，只对 $\alpha$ 求和。原手稿没有明确指定三个下标的槽位，上述次序仅用于本处补证。

（则 $R$〔连笔，似“四个”〕）的在坐标下的

![R60d 坐标旁记](agents/rebuild-053-060/figures/DG-060-07.png)

坐标表示。

> [!info] 模型补证 · 用联络系数计算
> 沿用 $\nabla_{\partial_i}\partial_j=\Gamma^k_{ji}\partial_k$，记 $\nabla_i=\nabla_{\partial_i}$。先用乘积法则算
> $$
> \nabla_\beta\nabla_\gamma\partial_\delta
> =(\partial_\beta\Gamma^\alpha_{\delta\gamma}+\Gamma^\mu_{\delta\gamma}\Gamma^\alpha_{\mu\beta})\partial_\alpha.
> $$
> 交换 $\beta,\gamma$ 后得到另一项 $(\partial_\gamma\Gamma^\alpha_{\delta\beta}+\Gamma^\mu_{\delta\beta}\Gamma^\alpha_{\mu\gamma})\partial_\alpha$。两项相减，坐标基的括号项为零，故
> $$
> \begin{aligned}
> R^\alpha_{\delta\beta\gamma}
> &=\partial_\beta\Gamma^\alpha_{\delta\gamma}-\partial_\gamma\Gamma^\alpha_{\delta\beta}\\
> &\quad+\Gamma^\mu_{\delta\gamma}\Gamma^\alpha_{\mu\beta}-\Gamma^\mu_{\delta\beta}\Gamma^\alpha_{\mu\gamma}.
> \end{aligned}
> $$
> 交换最后两指标上式变号，与定义吻合。这里不必假设无挠。


## 物理页 61–67

<!-- DG-C E -->
### 微分几何复习 · 第 61 至 67 页

#### 目录

- [边界的转角与曲率](#边界的转角与曲率)
- [测地多边形与内角和](#测地多边形与内角和)
- [双曲三角形的面积](#双曲三角形的面积)
- [平行移动、角盈与曲率](#平行移动角盈与曲率)
- [亏格与欧拉示性数](#亏格与欧拉示性数)
- [闭曲面的 Gauss–Bonnet 公式](#闭曲面的-gaussbonnet-公式)
- [从亏格判断曲率](#从亏格判断曲率)

#### 边界的转角与曲率

<!-- DG-C 6101 6102 6103 6104 6105 6106 -->
**Gauss–Bonnet**（第 61 页）。在曲面 $S$ 中取单连通区域，边界规定逆时针方向。图中分段曲线在下、右、右上、左上、左边依次标作 $C_1,C_2,C_3,C_4,C_5$〔下标按位置恢复〕。$C_4$ 左下向的箭头给出走向，左上短斜线接回曲边，尖点处有回笔。

![曲面中的分段闭曲线和定向箭头](agents/rebuild-061-067/evidence/p0061-boundary.png)

<!-- DG-C 6107 6108 6109 6110 -->
把曲线积分分段。曲面积分用第一基本形式 $I$ 确定的面积元。

$$
\oint_C k_g(s)\,ds=\sum_i\int_{C_i}k_g\,ds,\qquad
d\sigma=\sqrt{\det I}\,du\,dv.
$$

<!-- DG-C 6111 6112 6113 -->
**角点**。图中的角弧标作 $\alpha_i$。$S$ 旁沿边界的箭头指向左，斜切线箭头指向右上，旁字「外〔DG61-字1〕角」。

![角点处的两个方向和有向转角](agents/rebuild-061-067/evidence/p0061-area.png)

<!-- DG-C +6105 6106 6110 6111 6114 -->
> [!info] 条件与符号补充
> 取一个有定向的坐标片内的闭圆盘型区域 $D$，使 $C=\partial D$ 是分段 $C^2$ 的简单正则闭曲线，角点处两侧切向不相反。沿 $C$ 走时区域居左。$I$ 在坐标下的矩阵为 $\begin{pmatrix}E&F\\ F&G\end{pmatrix}$，故面积元中的根式为 $\sqrt{EG-F^2}$。$k_g$ 取有向测地曲率，$K$ 为高斯曲率。$\alpha_i$ 是从入射切向转到出射切向的有向外角，左转为正，右转为负，光滑接点的贡献为零。

<!-- DG-C 6114 6115 -->
$$
\oint_C k_g\,ds+\iint K\,d\sigma
=2\pi-\sum_{i=1}^n\alpha_i.
$$

<!-- DG-C 6116 6117 6201 6202 -->
**证明提纲**（第 61 至 62 页）。刘维尔〔据上下文恢复〕，Green 公式 $\Rightarrow\iint K\,d\sigma$。

$$
\oint k_g+\iint_D K\,d\sigma=\oint_C d\theta.
$$

光滑是 $2\pi$。

<!-- DG-C 6203 6204 -->
![光滑闭曲线与有角点时的转角示意](agents/rebuild-061-067/evidence/p0062-turn.png)

第一幅轮廓左下回钩。第二幅用长直线相交、左上角弧、两段短线及右下弯弧示意转向。

<!-- DG-C +6116 6117 6201 6202 6203 6204 -->
> [!info] 补证 · 外角为什么要扣掉
> 先用平面简单闭曲线的转角定理。正向绕行一次，把每个角点的跳转也算入，总转角为 $2\pi$。在整块坐标圆盘上对坐标基作正向正交归一化，得标架 $e_1,e_2$。坐标速度换成此标架中的分量，所乘的是对角元为正的上三角矩阵。它与单位矩阵作线性插值始终可逆，故切向绕数不变，角点的短转向也连续变化。各段相对于标架的切向角 $\theta$ 满足
> $$
> \sum_i\int_{C_i}d\theta+\sum_i\alpha_i=2\pi.
> $$
> 令 $Je_1=e_2,\ Je_2=-e_1$，记 $\omega(X)=\langle\nabla_Xe_1,e_2\rangle$。由正交性，$\nabla_X e_1=\omega(X)e_2,\ \nabla_Xe_2=-\omega(X)e_1$。写 $T=\cos\theta\,e_1+\sin\theta\,e_2$，沿弧长求导即得刘维尔公式的标架形式
> $$
> k_g=\langle\nabla_TT,JT\rangle=\frac{d\theta}{ds}+\omega(T).
> $$
> 取曲率约定 $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$。将上式中的标架导数代入，沿 $e_2$ 的分量为 $X\omega(Y)-Y\omega(X)-\omega([X,Y])=d\omega(X,Y)$。因此
> $$
> d\omega(e_1,e_2)=\langle R(e_1,e_2)e_1,e_2\rangle=-K.
> $$
> 由 Green 公式，$\oint_C\omega=\iint_D d\omega=-\iint_D K\,d\sigma$。各段 $k_g\,ds=d\theta+\omega$ 相加后移项，得到原式。原稿第 62 页首项省写了 $ds$，右端 $\oint_C d\theta$ 在有角点时只计各光滑段的变化量。

<!-- DG-C E -->
#### 测地多边形与内角和

<!-- DG-C 6205 6206 6207 -->
**测地多边形**。各边 $k_g=0$，所以
$$
\iint K\,d\sigma=2\pi-\sum_i\alpha_i.
$$

<!-- DG-C 6208 6209 -->
**三角形**。三条弧边的情形给出
$$
\iint K\,d\sigma=2\pi-(\alpha_1+\alpha_2+\alpha_3).
$$

![测地三角形与三个外角之和](agents/rebuild-061-067/evidence/p0062-triangle.png)

<!-- DG-C 6210 6211 6212 -->
**换成内角**。原稿蓝笔先写 $2\pi-\alpha_1+\alpha_2+\alpha_3$，下一行写 $=(\theta_1+\theta_2+\theta_3-\pi)$。

<!-- DG-C +6210 6211 6212 -->
> [!info] 订正 · 减号作用于三个外角的和
> 由 $\alpha_i=\pi-\theta_i$ 可得
> $$
> \iint_D K\,d\sigma
> =2\pi-\sum_{i=1}^3(\pi-\theta_i)
> =\theta_1+\theta_2+\theta_3-\pi.
> $$
> 蓝笔首行的减号后面应补一对括号，与上面的黑笔式一致。这里的 $\theta_i$ 是内角，前面证明中的 $\theta$ 是沿边变化的切向角。

<!-- DG-C 6213 6214 6215 6216 6217 6218 -->
第 62 页末分列 $K=0$、$K>0$、$K<0$，左边写「度量下」，末字竖笔下伸。三条拱弧两两相交，右注〔DG62-字1〕中部近「欧氏角」，短横上有一点，末作「双曲角」，接下页双曲三角形。右侧页边还见一孤立浅弧。

![三条弧围出的曲边三角形及原注](agents/rebuild-061-067/evidence/p0062-model.png)

<!-- DG-C +6213 6214 6215 -->
> [!info] 推论 · 比较内角和
> 对面积为正的测地三角形，在整个内部 $K=0$、$K>0$、$K<0$ 时，积分分别为零、正、负，故内角和分别等于、大于、小于 $\pi$。

<!-- DG-C E -->
#### 双曲三角形的面积

<!-- DG-C 6301 6302 6303 6304 6305 -->
第 63 页接上面的内角公式。由
$$
\sum\theta>0,\qquad \sum\theta-\pi>-\pi
$$
看曲率积分 $\iint K\,d\sigma$，有
$$
S=-\iint_D K\,d\sigma<\pi.
$$
双曲的面积有上界。

<!-- DG-C +6301 6302 6303 6304 6305 -->
> [!info] 条件补充 · 普通三角形
> 这里 $S$ 指三角形的面积。先取 $K=-1$，且三顶点都在双曲平面内。各内角为正，故
> $$
> -S=\iint_D K\,d\sigma=\theta_1+\theta_2+\theta_3-\pi>-\pi.
> $$
> 对常曲率 $K=-\kappa^2<0$，同样算得 $S=(\pi-\sum_i\theta_i)/\kappa^2$。面积上界的数值依赖于曲率的归一化。

<!-- DG-C 6306 6307 6308 6309 -->
**理想三角形**。图中两条竖边向上延伸，另一边为拱弧，接合处有小折笔。内角和 $0^\circ$。左侧页边有一条淡弧。

![理想三角形](agents/rebuild-061-067/evidence/p0063-ideal.png)

<!-- DG-C +6306 6307 6308 -->
> [!info] 补算 · 界值能否达到
> 在度量 $ds^2=(dx^2+dy^2)/y^2$ 的上半平面，取理想顶点 $-1,1,\infty$。两条竖线 $x=\pm1$ 与半圆 $x^2+y^2=1$ 围出半圆上方的区域。度量保角，半圆在两个实轴端点的切线都是竖直的。两条竖线的共同理想端点经等距变换 $z\mapsto-1/z$ 移到零，两像也相切。该变换保度量，因为 $|d(-1/z)|=|dz|/|z|^2$，虚部变为 $y/|z|^2$。三个极限角均为零。直接积分可避开对非紧区域套用紧区域公式的困难。
> $$
> \int_{-1}^1\int_{\sqrt{1-x^2}}^\infty\frac{dy\,dx}{y^2}
> =\int_{-1}^1\frac{dx}{\sqrt{1-x^2}}=\pi.
> $$

<!-- DG-C E -->
#### 平行移动、角盈与曲率

<!-- DG-C 6310 6311 6312 6313 6314 6315 -->
**平行移动下**（第 63 页）。向量场、正交〔DG63-字1〕线、角度变化。粗轮廓绕过左侧后弯回下方，穿过两族细线。箭头从右下弯处指向右上。

![坐标网与向量方向](agents/rebuild-061-067/evidence/p0063-parallel.png)

$$
\varphi(1)-\varphi(0)=\iint_R K\,d\sigma.
$$

角盈。

![原笔所记角度变化与角盈](agents/rebuild-061-067/evidence/p0063-change.png)

<!-- DG-C +6310 6313 6314 -->
> [!info] 补证 · 平行移动一周的角差
> 在前面的正向标架中写非零平行向量场 $V=\lVert V\rVert(\cos\varphi\,e_1+\sin\varphi\,e_2)$。平行移动保持长度，$\nabla_TV=0$ 给出 $d\varphi=-\omega$。沿 $R$ 的正向边界从参数 $0$ 走到 $1$，在各角点连续接续向量，故
> $$
> \varphi(1)-\varphi(0)=-\oint_{\partial R}\omega=-\iint_R d\omega=\iint_R K\,d\sigma.
> $$
> 等式使用连续选取的实值角。若只比较终、初方向，角差按 $2\pi$ 取模。这里跟踪的是平行向量，和计算边界总转角时跟踪的切向量有区别。

<!-- DG-C 6401 6402 6403 -->
③ 第 64 页取缩向 $p$ 的测地三角形。原注「用中值定理」〔据上下文恢复〕。

$$
K(p)=\lim_{\text{缩}\to p}\frac{\text{测地三角角盈}}{\text{面积}}.
$$

![点附近的测地三角形](agents/rebuild-061-067/evidence/p0064-excess.png)

<!-- DG-C +6401 6402 6403 -->
> [!info] 补证 · 用积分中值定理取极限
> 令 $T$ 为正面积的闭测地三角形，角盈为 $\epsilon(T)=\sum_i\theta_i-\pi$。由三角形公式及连续函数的积分中值定理，
> $$
> \frac{\epsilon(T)}{A(T)}
> =\frac{\iint_T K\,d\sigma}{A(T)}=K(q_T),\qquad q_T\in T.
> $$
> 这里平均值在最小值与最大值之间，$T$ 连通，故能取到。只要 $\sup_{q\in T}d(q,p)\to0$，就有 $q_T\to p$，连续性给出所求极限。只要求面积趋零不足以保证三角形缩向指定的点。

<!-- DG-C 6404 6405 6406 -->
④ $K$ 表示发散程度。上图两弧在圆的上、下端相聚，下图两条拱弧只交于一点。

![两端重聚的弧和相交后分开的弧](agents/rebuild-061-067/evidence/p0064-spread.png)

<!-- DG-C +6404 6405 6406 -->
> [!info] 解释 · 两幅图比较什么
> 看从同一点出发、初始方向稍有差别的测地线。在测地极坐标 $ds^2=dr^2+j(r,\theta)^2d\theta^2$ 中，$j$ 是单位角差对应的横向分离率。在坐标有效处，取 $e_1=\partial_r,\ e_2=j^{-1}\partial_\theta$。由度量的联络公式有 $\nabla_{\partial_r}e_1=0$，$\nabla_{\partial_\theta}e_1=(j_r/j)\partial_\theta$，故 $\omega=j_r\,d\theta$。代入 $d\omega=-K\,d\sigma$ 得 $j_{rr}+Kj=0$。由极点处的初始长度和单位角速度，$j(0)=0,\ j_r(0)=1$。常曲率 $1,0,-1$ 时依次得 $\sin r,r,\sinh r$，分别说明重聚、线性分离及更快分离的情形。

<!-- DG-C E -->
#### 亏格与欧拉示性数

<!-- DG-C 6407 6408 6409 6410 6411 -->
**拓扑**（第 64 页）。$S_1,S_2$，亏格。无边紧，$\subset E^3$。
$$
S_1\xrightarrow{f} S_2\quad\text{同胚}.
$$
$g$ 为洞的个数。同胚分类，确定 $g$。

<!-- DG-C 6412 6413 6414 -->
欧拉示性数 $\chi=2-2g$。页底菱形多面体图的内部交点与上、左、右顶点相连，左右间另有细横线，右下棱加重。旁式
$$
\chi=v-e+f=2.
$$

![亏格、欧拉示性数及多面体原图](agents/rebuild-061-067/evidence/p0064-genus.png)

<!-- DG-C +6407 6408 6409 6410 6411 6412 6413 6414 -->
> [!info] 范围补充 · 哪些曲面取值为二
> 用紧致连通可定向无边界曲面的分类定理，每个这样的曲面同胚于在球面上接 $g$ 个把手所得的曲面。球面可按四面体边界剖分，$v-e+f=4-6+4=2$。每接一个把手，先去掉两个开圆盘，欧拉示性数减二，再沿两边界圆粘上圆柱。圆和圆柱的欧拉示性数均为零，所以粘接不再改变结果。这里使用相容剖分下的计数恒等式 $\chi(A\cup B)=\chi(A)+\chi(B)-\chi(A\cap B)$。因此 $\chi=2-2g$，最后的 $2$ 指球面型的例子。$v,e,f$ 依次为顶点、边、面的个数，$f$ 在同胚箭头上另指映射。

<!-- DG-C 6501 6502 6503 6504 -->
**三角剖分**（第 65 页）。菱形内两条连线交叉，旁式 $\chi=(v-e+f)$，下方再注「三角剖分」。

![菱形上边和交叉连线加重](agents/rebuild-061-067/evidence/p0065-tri.png)

<!-- DG-C 6505 6506 6507 6508 -->
第二幅图的上、下边标近 $\ell_1,\ell_2$，左、右标近 $s_1,s_2$，左下角与右上角之间连一条线。右侧计数为
$$
f=2,\quad e=3,\quad v=1.
$$

![对边标号和两面三边一点的计数](agents/rebuild-061-067/evidence/p0065-square.png)

<!-- DG-C +6505 6506 6507 6508 -->
> [!info] 解释 · 方形为什么只剩一个顶点
> 按环面模型将上下边和左右边各用平移粘合。四个角归成一点，四条外边归成两条，加上斜边共三条。两个开三角形保持分离。因此 $\chi=1-3+2=0$，与 $g=1$ 相合。这里按粘合后的胞腔计数。若要求每个三角形有三个不同顶点，需要再细分。

<!-- DG-C E -->
#### 闭曲面的 Gauss–Bonnet 公式

<!-- DG-C 6509 6510 6511 6512 6513 -->
曲面 $S$ 上的度量 $g$ 确定面积元 $dS$ 和曲率 $K$。闭曲面的 **Gauss–Bonnet 公式**写作

$$
\iint_S K\,d\sigma=2\pi\chi=4\pi(1-0).
$$

![度量和原式最右边的零](agents/rebuild-061-067/evidence/p0065-metric.png)

<!-- DG-C +6509 6510 6511 6512 6513 -->
> [!info] 范围补充 · 最后一个等号已经代入球面的亏格
> 积分中的 $d\sigma$ 即上文 $dS$。对紧致连通可定向无边界曲面，把度量记为 $h$，把亏格记为 $g$，避免两个 $g$ 混淆。一般式是
> $$
> \iint_S K_h\,d\sigma_h=2\pi\chi(S)=4\pi(1-g).
> $$
> 取 $g=0$ 得 $4\pi$。取 $g=1$ 则得零，所以原稿的 $1-0$ 只适用于球面型。

<!-- DG-C 6514 6515 6516 6517 6518 6519 6520 6521 -->
**证明图**。上、下两片各有箭头指向接合处，共边上两箭头的走向相反。把两行相加，原稿把结果竖写在下方。
$$
\begin{aligned}
\iint K\,d\sigma&=2\pi-\oint_C k_g\,ds,\\
\iint K\,d\sigma&=2\pi-\int_{-C} k_g\,ds,\\
\text{和}&=4\pi.
\end{aligned}
$$

![两片和接缝定向](agents/rebuild-061-067/evidence/p0065-pair.png)

<!-- DG-C +6514 6515 6516 6517 6518 6519 6520 6521 -->
> [!info] 补证 · 共边积分为什么抵消
> 用光滑简单闭曲线把球面分为两个拓扑圆盘，定向取自同一曲面。上片沿 $C$、下片沿 $-C$ 走，使各自内部位于左侧。反向后单位切向量 $T$ 变号，$\nabla_{-T}(-T)=\nabla_T T$，而有向切平面内的左法向 $JT$ 变为 $-JT$。所以 $k_g=\langle\nabla_T T,JT\rangle$ 变号，弧长不变，两积分之和为零。各片都是圆盘，各得一个 $2\pi$。

<!-- DG-C 6522 6523 6524 -->
下图的蓝色大环在右下方有一个小环，两条黑线斜穿大环，在小环附近相交，旁注「4 刀」〔据图恢复〕。

![环面、两条斜线和黑笔题注](agents/rebuild-061-067/evidence/p0065-cuts.png)

<!-- DG-C +6522 6523 6524 6505 6512 -->
> [!info] 解释 · 从环面回到四边形
> 沿环面上恰交于一点的两条基本闭曲线剪开，得到四条边的圆盘。两两粘合的边定向相反，边界曲率积分抵消。四个角原来围住同一点，内角和为 $2\pi$，外角和为 $4\pi-2\pi=2\pi$。圆盘公式给出总曲率 $2\pi-2\pi=0$。可用剖开后的四条边理解图上的数字，图中未给出逐刀次序。

<!-- DG-C +6501 6503 6512 -->
> [!info] 补证 · 从局部公式推出一般情形
> 对闭曲面取足够细的分片光滑三角剖分，使每个面落在可用局部公式的坐标邻域中。每面是圆盘，记该面三个内角为 $\theta_i$。对每面写
> $$
> \iint_{\triangle}K\,d\sigma
> =\sum_{i=1}^3\theta_i-\pi-\int_{\partial\triangle} k_g\,ds .
> $$
> 各面求和时，每边出现两次且方向相反，边界积分抵消。每个顶点周围的内角之和是 $2\pi$，故总曲率为 $2\pi v-\pi f$。按边和面的关联计数得 $3f=2e$，于是
> $$
> 2\pi v-\pi f=2\pi(v-e+f)=2\pi\chi(S).
> $$
> 这里无需假设每条边都是测地线。

<!-- DG-C E -->
#### 从亏格判断曲率

<!-- DG-C 6601 6602 6603 6604 -->
**球面上的限制**（第 66 页）。「球面上无处处为负的度量。」若不然
$$
\iint -k(s)\,d\sigma=4\pi.
$$
矛盾。

<!-- DG-C 6605 6606 -->
图中曲面有两个洞，旁注「无 $K\ge0$」。

![球面上的反证式和双洞曲面](agents/rebuild-061-067/evidence/p0066-signs.png)

<!-- DG-C +6601 6602 6603 6604 6605 6606 -->
> [!info] 解释 · 负的是度量的高斯曲率
> 黎曼度量本身正定。若假设球面存在处处负曲率的度量，可令 $K(s)=-k(s)$，其中 $k(s)>0$。那么面积元为正，$\iint_S -k(s)\,d\sigma<0$，而 $g=0$ 要求积分为 $4\pi>0$。同样能排除球面上处处 $K\le0$。两洞曲面的 $g=2$，总曲率应为 $-4\pi$，处处 $K\ge0$ 会使积分非负，也矛盾。每处同号是关键，单个点的曲率符号无法决定积分的符号。

<!-- DG-C 6607 6608 6609 6610 6611 -->
**按亏格列举**。$g=0$ 时列 $K=1$，$g=1$ 时列 $K\equiv0$。方形上下两条横线穿过右竖线，右竖线向上下伸出，框内 $(ds^2+dv^2)$〔首坐标似 $s$〕。下方注「商流形的切空间」〔据上下文恢复〕。

![两种亏格和方框内的平坦度量](agents/rebuild-061-067/evidence/p0066-flat.png)

<!-- DG-C +6607 6608 6609 6610 6611 -->
> [!info] 补充 · 如何得到这两个例子
> 单位球面的两个主曲率同为 $1$ 或同为 $-1$，故 $K=1$。环面取 $\mathbb R^2/\mathbb Z^2$，用 $(s,v)$ 作平面坐标。两个代表元相差整数平移，微分为恒等映射。于是可借商投影的微分把平面上的向量视为商流形上的切向量，内积不随代表元的选择而变。平面度量 $ds^2+dv^2$ 降到环面，局部仍平坦，故 $K=0$。这两个例子分别说明存在这样的度量。Gauss–Bonnet 限制的是总曲率，不能单独推出任一给定度量都具有常曲率。

<!-- DG-C 6612 6613 6614 -->
**单值化定理**。$g\ge2$，存在完备双曲度量。

<!-- DG-C +6612 6613 6614 -->
> [!info] 应用 · 双曲度量的面积
> 对亏格至少为二的闭连通可定向曲面，引用这里的单值化定理取得 $K\equiv-1$ 的度量。代入闭曲面公式，
> $$
> -\operatorname{Area}(S)=4\pi(1-g),\qquad
> \operatorname{Area}(S)=4\pi(g-1).
> $$
> 例如 $g=2$ 时面积为 $4\pi$，总曲率为 $-4\pi$，与上面的两洞图相符。度量的存在依赖单值化定理，面积计算才用到 Gauss–Bonnet。

<!-- DG-C 6615 6616 6617 6618 6619 -->
**Gauss–Bonnet 公式**

① 内蕴的整体几何定理。

② 几何与拓扑　（〔DG66-字1〕

③ $\theta$，$S$．$K$

![三点总结和第②条右侧旁注](agents/rebuild-061-067/evidence/p0066-conclusion.png)

<!-- DG-C +6615 6616 6617 6618 6619 -->
> [!info] 复习提示 · 将最后三个符号放回公式
> 高斯曲率和面积元由度量决定，闭曲面上的积分却只由拓扑量 $\chi$ 决定。若把第③条的 $\theta,S,K$ 分别理解为角度、面积和曲率，常曲率测地三角形正好满足 $\theta_1+\theta_2+\theta_3-\pi=SK$。曲率不恒定时，右端应为 $\iint_D K\,d\sigma$。原稿末行只列符号，这里给出一种与第 62、63 页相接的读法。

<!-- DG-C E -->
〔第 67 页为空白页。〕
