# 微分几何 · 原序转写（第 53–54 页）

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

$X$，$\Phi$（括内有重描），有另一个向量场。数条曲线弯绕成束；上部同一条线附近标蓝色 $t$、$p$、$t=0$，两个向上箭头分别配 $Y_0,Y_t$。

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
