# 微分几何 · 复习笔记（第 53–60 页）

## 目录

- [[#方向导数与无度量的联络]]
- [[#向量场的三种读法与局部流]]
- [[#用流比较向量与李括号的符号]]
- [[#协变导数与平行移动的双向构造]]
- [[#联络的坐标表示与挠率]]
- [[#度量相容与 Levi-Civita 联络]]
- [[#闭路平移与曲率的定义]]
- [[#曲率的三线性和坐标表示]]

## 方向导数与无度量的联络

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

## 向量场的三种读法与局部流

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

![向量场的流线和异点向量](figures/DG-054-13.png)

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

![方框小图](figures/DG-054-20.png)

定住 $t$，

> [!info] 模型补证 · 定住时间
> 在流存在的范围内，$\Phi_s(\Phi_t(p))$ 和 $\Phi_{s+t}(p)$ 作为 $s$ 的函数满足同一微分方程，在 $s=0$ 取同一值，故由唯一性相等。取 $s=-t$ 得 $\Phi_t^{-1}=\Phi_{-t}$，结合解对初值的光滑依赖，$\Phi_t$ 是相应开集间的微分同胚。一般只保证局部流。

## 用流比较向量与李括号的符号

$\Phi_t$ 确定。

$T_pP\longrightarrow T_qP$。

> [!info] 模型说明 · 先确定切空间
> 记 $q=\Phi_t(p)$，$Y_0=Y_p$，$Y_t=Y_q$。切映射 $A_t=d\Phi_t|_p$ 从 $T_pP$ 到 $T_qP$，其逆为 $A_t^{-1}=d\Phi_{-t}|_q$。

曲线上左侧 $p$ 处画 $Y_p$ 向上，右侧同一点引两条射线，较陡的一支标 $Y_t$，斜向右上的一支标 $(\Phi_t)_*(Y_0)$。

![一点的向量与另一点的两条射线](figures/DG-055-03.png)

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

![黑蓝网格](figures/DG-055-13.png)

再画四段带箭头曲线，左下黑点出发，向上、向右、向下、折回到另一黑点。下边虚线连两点，旁记“有缺口”。

![回路缺口与橙色箭头](figures/DG-055-14.png)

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

## 协变导数与平行移动的双向构造

**协变导数 $\Longleftrightarrow$ 平行移动**。

协变导数下方的箭头指向“向量场”。

平行移动下记“沿线”。

曲线左段有一支斜出向右上的箭头，中央有沿曲线向右的箭头，右端记“切向量场”。

![带切向量的有向曲线](figures/DG-056-04.png)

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

![不带标签的第二条曲线](figures/DG-056-10.png)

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

## 联络的坐标表示与挠率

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

![R57b 蓝笔三指标](figures/DG-057-11.png)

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

## 度量相容与 Levi-Civita 联络

此时给定一个内蕴的度量

$$
g_{\alpha\beta}\,du^\alpha du^\beta.
$$

$D=\Gamma^\alpha_{\beta\gamma}$。

两斜线接向右箭头，指向“决定平行移动”，下面写“保持度量给定内积”。

![R58b 平行移动旁注](figures/DG-058-04.png)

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

![R58d 符号旁记](figures/DG-058-08.png)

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

![R58e 曲率箭头](figures/DG-058-11.png)

## 闭路平移与曲率的定义

联络 $\Longleftrightarrow$ 平行移动。

$D_{\dot\gamma(t)}(X)=0$，测地线。

> [!info] 模型订正 · 测地线的条件
> 若 $X$ 是任意沿线向量场，原式只说 $X$ 平行。取 $X=\dot\gamma$ 才是仿射参数下的测地线方程 $D_{\dot\gamma}\dot\gamma=0$。代入平行方程可写成 $\ddot u^k+\Gamma^k_{ji}\dot u^i\dot u^j=0$。例如任意曲线上零场都平行，不能据此称任意曲线为测地线。

用联络定义弯曲（内蕴）。

用闭曲线，由联络的 $\to$ 平行移动。

（超出，〔疑为“听下”〕）

![R59a 括注](figures/DG-059-05.png)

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

![R59d 两族流线与蓝色移动示意](figures/DG-059-09.png)

$$
\nabla_X(\nabla_Y Z)-\nabla_Y\nabla_X Z.
$$

> [!info] 模型说明 · 两项之差
> 图下只重写了前两项，等于 $R(X,Y)Z+\nabla_{[X,Y]}Z$。在坐标向量场中括号为零，才可以直接用这个差表示曲率。一般情形缺项的影响可在平面直角坐标中看到。取通常平坦联络，$X=\partial_x,\ Y=x\partial_y,\ Z=y\partial_x$。第一项为 $\partial_x$，第二项为 $0$，而 $[X,Y]=\partial_y$，故第三项正好抵消第一项，$R(X,Y)Z=0$。

## 曲率的三线性和坐标表示

蓝色两条向右上延伸的曲线，左端分别与同一条下降的曲线相交，右端附近以四段虚线相连。右侧蓝字“$L$ 导中流〔一字重描〕可〔疑为‘填充’〕”。

![R60a 蓝图与右注](figures/DG-060-01.png)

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

![R60c 四指标展开](figures/DG-060-06.png)

> [!info] 模型订正 · 补齐展开的输入
> 原式左端是三个场，右端只见系数和基向量。以 $R(X,Y,Z)=R(X,Y)Z$，约定 $R(\partial_\beta,\partial_\gamma)\partial_\delta=R^\alpha_{\delta\beta\gamma}\partial_\alpha$。由三线性，一般形式是
> $$
> R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha_{\delta\beta\gamma}X^\beta Y^\gamma Z^\delta\partial_\alpha.
> $$
> 只给定三个基向量时固定 $\beta,\gamma,\delta$，只对 $\alpha$ 求和。原手稿没有明确指定三个下标的槽位，上述次序仅用于本处补证。

（则 $R$〔连笔，似“四个”〕）的在坐标下的

![R60d 坐标旁记](figures/DG-060-07.png)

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
