# 微分几何手记 · 原序转写（第 1–7 页）

按物理页和栏次排列。〔 〕中为图文位置或辨读提示，红字专指原稿的待填位置。

## 第 1 页

### 复习与等距群

（复习）

**1.** 等距变换群仅有平移、反射。

刚体变换不允许做反射。

？等距群里无行列式。

〔右上〕proof

Lemma 1. 任意等距变换在 $\mathbb R^n$ 写成 $f(x)=Ax+b$，

$A\in O(n)$，即 $A^TA=I$。

Lemma 2. $\forall A\in O(n)$，可以写成若干个超平面反射的复合。

〔蓝笔〕proof 1. $\|g(x)-g(y)\|=\|x-y\|$。

$$\langle u,v\rangle=\tfrac12\bigl(|u|^2+|v|^2-|u-v|^2\bigr).$$

### 旋转和两个标架

**2.** $SO(3)$ 有 3 个独立参数。旋转轴。

2 参数定转轴，1 参数定绕轴转角。

正交标架空间（6 维空间），3 参数定点，3 参数定标架方向。

![同一弧上两组三箭](f1-frame.png)

〔左点箭头向上、左下、右略下，右点箭头向上、右上、右下。两组共用一条先升后降的曲线。〕

6 维中的曲线（$E^3$ 中曲线的点和标架的变换）。

以冗余方式，以高维的观点看，但实际信息冗余。

### 向量函数

**③**〔3 有红圈〕向量函数的求导法则适用于 $\cdot,\ \times,\ (\cdot\,\times)$。

$\|a(t)\|=C\iff a'(t)\cdot a(t)\equiv0$。

$a(t)$ 方向不变 $\iff a'(t)\times a(t)\equiv0$。

〔右栏〕proof　<span style="color:red">原待填 · 向量函数的证明</span>

### 参数曲线与弧长

**4.** 参数化与方程描述曲线。

参数化（大括号上支）选择不唯一 $\Rightarrow$ 有特定几何意义的特定参数。

（下支）本身没有意义 $\Rightarrow$ 用无几何意义参数定义几何量。

再验证不依赖于几何量。

正则（$r'(t)\ne0$）参数曲线。

$r(t)=(t^3,t^2)$。

![半三次曲线，左右支在底部形成尖点](f1-cusp.png)

半三次曲线。〔左右两支向上，底部相接。〕

曲线弧长 $S=\int_a^b |r'(t)|\,dt$。

$S$ 不依赖参数选择，用积分换元公式，$S$ 不变。

说明积分定义的是几何量。

## 第 2 页

### 单位速判别

$S(t)=\int_a^t |r'(u)|\,du$。

$S$ 作为新参数，弧长参数。

$S$ 是内蕴的几何量。

$S$ 为参数时 iff $r=r(s)$ 是正则曲线，有 $|r'(s)|\equiv1$。

〔蓝笔〕判定弧长参数（用处）速度为 1。

切向量模长为 1。

### Frenet 标架及其运动

![弧上 r 点的 Frenet 标架](f2-frame.png)

〔图中从 $r$ 发出的蓝箭〕右上 $\alpha(s)$，左上 $\beta(s)$，左下 $\alpha\times\beta=\gamma(s)$。

$\dfrac{\alpha'(s)}{|\alpha'(s)|}=\beta(s)$。

Frenet 标架 $\{r;\alpha,\beta,\gamma\}$。

活动标架，对 Frenet 标架变化。

$$\frac d{ds}\begin{pmatrix}\alpha\\\beta\\\gamma\end{pmatrix}=$$

<span style="color:red">原待填 · 标架求导式右端</span>

![带标架曲线与刚体运动群中的曲线](f2-pair.png)

〔左〕$E^3$ 的弧上标 $s$，点上发出三箭。

〔双向箭头〕$\longleftrightarrow E^6$ 刚体运动群。右弧标 $s$，邻近两点间有右箭，另有向下和斜下的箭。

曲线 $+$ Frenet 标架 $\Rightarrow$（一个 Frenet），用同一个参数。

![切向量的两部分和正交矩阵群示意](f2-velocity.png)

在 $E^6$ 中的切向量〔向两侧分叉〕。

$\displaystyle\frac{dr}{ds}=\alpha(s)$。

$$\frac d{ds}\begin{pmatrix}\alpha(s)\\\beta(s)\\\gamma(s)\end{pmatrix}=\frac{dA(s)}{ds}.$$

〔外斜框标 $E^6$，内框写“正交矩阵群”，右标 $E^3$。内曲线上一点引斜向右上箭，向下箭穿出内框指向 $A(s)$。〕

$A'(s)=\Lambda A(s)$。

断言 $\Lambda$ 为反对称矩阵。

### 右栏习题草算

〔蓝笔〕(1) $r'(t)=(-3\cos^2t\sin t,\ 3\sin^2t\cos t,\ -2\sin2t)$。

$T(t)=\dfrac{r'(t)}{\|r'(t)\|}$。

3. ![蓝笔坐标与开口向右的曲线](f2-conic.png)

〔横轴与左竖线相交，右开口曲线的顶点在横轴与右竖线交点。左交点引直线和弯弧到右上点，另有斜线向下延伸，水平及竖直箭头汇于该点。〕

$x=a\cosh t,\ y=b\sinh t$。

$\left(a\cosh\frac za,\ b\sinh\frac za,\ z\right)$。

$S=\int_a^z\|r'(t)\|\,dt$。

$\displaystyle\int_a^z\sqrt{\left(\sinh\frac za\right)^2+\left(\cosh\frac za\right)^2+z^2}$。〔末项按形恢复，未写微分。〕

$S=\int_a^{z_0}\sqrt{z^2+1}\,dz$。

〔另有小字 2。〕

(2) $S=\int_a^{z_0}\|r'(t)\|\,dt$。

〔黑笔〕(2) $(3-3t^2,\ t,\ 3+3t^2)$。

$(-6t,\ 6,\ 6t)$。〔两行右括号外各有一道竖笔。〕

(4) $x(s),y(s),z(s)$ 代入求解〔末字按语境恢复〕。

〔大括号上行〕$s=0\Rightarrow(2,2,1)$。

〔下行〕$\|r'(s)\|=1$。
