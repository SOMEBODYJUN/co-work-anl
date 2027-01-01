# 微分几何 · 原序转写（第 53–60 页）

## 第 53 页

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

![曲线及横穿曲线的蓝色线束](figures/DG-053-10.png)

其下另有数个竖弧及回钩，斜长线穿过中间数笔，在右端折向右上。

![N53 下方蓝笔试画](figures/DG-053-11.png)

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

## 第 54 页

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

![向量场的流线和异点向量](figures/DG-054-13.png)

左侧蓝笔从 $t$ 折向曲线，第二支箭头位于第一支右方。

李导数，$[X,Y]\longrightarrow$ 向量场。

$L_XY$（$Y$ 沿 $X$）$=$ <span style="color:red">〔原等号右侧未填〕</span>

取一条线。

$(\Phi_t)_*$，切映射。

一族参数化微分同胚。

方框内有分散的纵向、斜向短线及钩形箭头。

![方框小图](figures/DG-054-20.png)

定住 $t$，

## 第 55 页

$\Phi_t$ 确定。

$T_pP\longrightarrow T_qP$。

曲线上左侧 $p$ 处画 $Y_p$ 向上，右侧同一点引两条射线，较陡的一支标 $Y_t$，斜向右上的一支标 $(\Phi_t)_*(Y_0)$。

![一点的向量与另一点的两条射线](figures/DG-055-03.png)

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

![黑蓝网格](figures/DG-055-13.png)

再画四段带箭头曲线，左下黑点出发，向上、向右、向下、折回到另一黑点。下边虚线连两点，旁记“有缺口”。

![回路缺口与橙色箭头](figures/DG-055-14.png)

橙箭头由缺口斜指右上方的“李括号流〔重描〕，第 3 向量场”。

$D_XY$ 的 $D$ 是一个新结构。

$L_XY$ 无任何新结构。

## 第 56 页

**协变导数 $\Longleftrightarrow$ 平行移动**。

协变导数下方的箭头指向“向量场”。

平行移动下记“沿线”。

曲线左段有一支斜出向右上的箭头，中央有沿曲线向右的箭头，右端记“切向量场”。

![带切向量的有向曲线](figures/DG-056-04.png)

若 $\exists V(t)$，s.t.

$\nabla_{\dot\gamma(t)} V(t)=0$（要求），

则 $V(t)$ 是沿 $\gamma(t)$ 平行移动。

$V(t)$ 诱导 $\Pi_{p\to q}\colon T_pM\to T_qM$。

反过来，$\Pi\colon T_pM\to T_qM$。

下画一条先上升、后下降、再上升的曲线。

![不带标签的第二条曲线](figures/DG-056-10.png)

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

## 第 57 页

推导 $D_XY$ 的坐标表示。

页右上有一短横、一斜点和一短竖。

![N57 右上浅痕](figures/DG-057-02.png)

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

![R57b 蓝笔三指标](figures/DG-057-11.png)

一旦 $\Gamma$ 定了，一切协变导数定了。

$D_XY$ 的挠率，Torsion（无滑滚动）。

$$
T(X,Y)=D_XY-D_YX-[X,Y]
$$

是一个向量场。

## 第 58 页

此时给定一个内蕴的度量

$$
g_{\alpha\beta}\,du^\alpha du^\beta.
$$

$D=\Gamma^\alpha_{\beta\gamma}$。

两斜线接向右箭头，指向“决定平行移动”，下面写“保持度量给定内积”。

![R58b 平行移动旁注](figures/DG-058-04.png)

$$
\begin{aligned}
(3)\quad X(g(Y,Z))&=g(D_XY,Z)\\
&\quad+g(Y,D_XZ).
\end{aligned}
$$

联络是一种推广。

给定度量 $g$，$\exists!$ 与 $g$ 匹配且无挠的联络，称为 Levi-Civita 联络。

其 $\Gamma$ 符号〔疑为“由原来”〕一样。

![R58d 符号旁记](figures/DG-058-08.png)

无挠 $\Longleftrightarrow \Gamma$ 下标对称。

Levi-Civita（由度量决定）。

制造曲率 $\longrightarrow$ 黎曼曲率。

![R58e 曲率箭头](figures/DG-058-11.png)

## 第 59 页

联络 $\Longleftrightarrow$ 平行移动。

$D_{\dot\gamma(t)}(X)=0$，测地线。

用联络定义弯曲（内蕴）。

用闭曲线，由联络的 $\to$ 平行移动。

（超出，〔疑为“听下”〕）

![R59a 括注](figures/DG-059-05.png)

$R$ 是一个张量。

是一个法则，$\mathfrak X\times\mathfrak X\times\mathfrak X\to\mathfrak X(M)$。

$$
R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z.
$$

两条向右上弯、两条向右下弯的黑线互相交叉。下方交点有黑点，右上箭头旁记 $X$ 及两小笔，右下斜引线注“$Y$ 流”。蓝笔从黑点分两路标方向，沿向右下的线排着三条短划，旁有“〔疑为 $Z$〕沿……移动”几字。下端接一条朝右的蓝弧，弧下记 $(\nabla_Y Z)$。

![R59d 两族流线与蓝色移动示意](figures/DG-059-09.png)

$$
\nabla_X(\nabla_Y Z)-\nabla_Y\nabla_X Z.
$$

## 第 60 页

蓝色两条向右上延伸的曲线，左端分别与同一条下降的曲线相交，右端附近以四段虚线相连。右侧蓝字“$L$ 导中流〔一字重描〕可〔疑为‘填充’〕”。

![R60a 蓝图与右注](figures/DG-060-01.png)

如果用坐标网，

$\displaystyle\frac{\partial}{\partial u_1},\quad\frac{\partial}{\partial u_2}$，

$[X,Y]=0$。

“可化”。

则 $R(X,Y,Z)=\sum\left(R^\alpha_{\delta\beta\gamma}\frac{\partial}{\partial u^\alpha}\right)$。

![R60c 四指标展开](figures/DG-060-06.png)

（则 $R$〔连笔，似“四个”〕）的在坐标下的

![R60d 坐标旁记](figures/DG-060-07.png)

坐标表示。

$R(X,Y,Z)$ 对 $f$ 是 $C^\infty$ 线性的

（3 线性）。
