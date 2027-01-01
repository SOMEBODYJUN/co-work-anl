# 微分几何 · 复习笔记（第 53–54 页）

## 目录

- [[#方向导数与无度量的联络]]
- [[#向量场的三种读法与局部流]]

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
> 纸上先写 $df/dx_i$，再写 $dY_i/dx_i$。若 $f$ 是标量，前一列是坐标偏导列；若 $Y$ 是向量场，后一列只取了雅可比矩阵的对角项。欧氏空间的通常方向导数要对每个分量沿同一个方向求导。令 $X=\sum_j X^j\partial_j$，则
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

$X$，$\Phi$（括内有重描），有另一个向量场。数条曲线弯绕成束；上部同一条线附近标蓝色 $t$、$p$、$t=0$，两个向上箭头分别配 $Y_0,Y_t$。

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
