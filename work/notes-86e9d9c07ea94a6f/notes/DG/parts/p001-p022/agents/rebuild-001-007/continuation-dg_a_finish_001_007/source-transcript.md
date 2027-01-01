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

## 第 3 页

### 正交矩阵的线性化

不妨设 $s=0$ 时。

$\left.\dfrac{dA}{ds}\right|_{s=0}$。

$A^TA=I$。

$A'(s)A^T(s)+(A^T)'(s)A(s)=0$。

$s=0$。

$A'(0)I+A'(0)^T=0$。

得 $\left.\dfrac{dA}{ds}\right|_{s=0}$ 为反对称矩阵。

此时得 $A'(s)=\Lambda A(s)$。

（正交矩阵的线性化是反对称矩阵。）

〔蓝笔〕
$$\begin{pmatrix}0&a&b\\-a&0&c\\-b&-c&0\end{pmatrix}.$$

$\alpha'=a\beta+b\gamma$。

由〔$s$ 下双横〕$\alpha'=|\alpha'|\beta$，则 $b=0$。

$$\Rightarrow\begin{pmatrix}0&k(s)&0\\ k(s)&0&\tau(s)\\0&-\tau(s)&0\end{pmatrix}.$$

$k(s)$ 定义旋转参数。

### 几何量与密切平面

$k,\tau$ 实为几何量，因为 $s$ 也是几何量。

对标架求导可得几何量。

$k=|\alpha'(s)|$。

$|\alpha'(s)|$ 是旋转的速率，曲率。

$\tau(s)$，偏离平面曲线·长度，挠率。

$\gamma'=-\tau(\beta)$。

$|\gamma'|=|\tau|$。

由 $(\alpha(s),\beta(s))$ 张成为密切平面。

![密切平面及三箭](f3-plane.png)

〔倾斜的 $E^2$ 框内为弯曲线，一点引右、右上两支黑箭及向上的蓝箭。〕

### 叉乘旁记

〔右上〕叉乘运算〔旁有红色空圈〕。

$\gamma=\alpha\times\beta$，满足

$\beta\times\gamma=\alpha$，

$\gamma\times\alpha=\beta$。

## 第 4 页

### 活动标架法

活动标架法。

① 运动发生在标架空间。

② 〔首字形近“政”〕群作用，作用在切空间，线性化后的变化。

③ 活动标架求导定义几何量，曲率、挠率。

〔蓝笔〕是外在的几何量。

计算，推导一般参数下的 $k(t)$ 与 $\tau(t)$ 的公式。

〔红笔〕$r'(s)=\dfrac{r'(t)}{\|r'(t)\|}$，

$\dfrac{ds}{dt}=|r'(t)|=$ 〔止于等号〕。

$\big((r'(t))^2\big)'=2r'(t)\cdot r''(t)$

$=(\|r'(t)\|^2)'=\|r'(t)\|\|r(t)\|'$。〔首项长括弧斜穿等号，末因子的内撇不显。〕

### 曲线论基本定理

曲线论基本定理。

指定 $s\in(a,b)$，

$k(s)>0$，

$\tau(s)$。

一定存在唯一确定 $r(s)$，在刚体运动下。

proof

$\dfrac{dr}{ds}=e_1$，

$\dfrac{de_i}{ds}=\sum_{j=1}^3a_{ij}e_j$，

$r(s_0)=r^0,\quad e_i(s_0)=e_i^0$。〔左边长竖线串起方程和初值。〕

〔大括号〕$e_i^0\cdot e_j^0=\delta_{ij}$，

$(e_1^0,e_2^0,e_3^0)=1$。

$g_{ij}(s)=e_i(s)e_j(s)-\delta_{ij}$。

求导后代入条件。

用解存在唯一（微分方程技巧）。

$g_{ij}(s)\equiv0$。

### 右上证明与剥离坐标

〔右上〕proof

$ds=\|r'(t)\|\,dt$

$\Rightarrow k=\dfrac{\|\alpha'\|}{\|r'(t)\|}$，

$\alpha'=\dfrac{r'}{\|r'\|}=$ 〔撇与末等号为红笔补入〕。

$\|\alpha'\|=\dfrac{\|r''_\perp\|}{\|r'\|}$，

$\|r'\times r''\|=\|r'\|\|r''_\perp\|$。

$=\dfrac{\|r'\times r''\|}{\|r'\|^3}$。

剥离坐标。

### 同弧长下的唯一性

Thm 1. 以弧长为参数，$r_1(s),r_2(s)$，有

$k_1(s)=k_1(s)$，$\tau_1(s)=\tau_2(s)$。

$\exists G$，s.t. $r_1(s)=G\circ r_2(s)$。

〔蓝笔〕proof. $G$ 用以放正标架，$s=0$ 处 $C_2$ 标架，s.t.

$G\circ C_2|_{s=0}\ -\ C_1|_{s=0}$〔中间一横〕。

$G(r_2(s))=\tilde r_1(s)$，……对齐。

$f(s)=(C_1-C_2)^2$。

求导后 $f'(s)\equiv0$。

$g(s)=(r_1-r_2)^2$。

求导 $g'(s)\equiv0$。

### 一般参数下的对齐

一般参数化下。

$r_1(t),r_2(u)$，$\exists u=\lambda(t)$，s.t.

$s_1(t)=s_2(\lambda(t))$，

$k_1(t)=k_2(\lambda(t))$，

$\tau_1(t)=\tau(\lambda(t))$。

$\exists\ r_2(\lambda(t))=M(r_1(t))$。

〔蓝笔〕将 $t$ 与 $s_1$ 用反函数定理。

$s_1'(t)=\left(\int_0^t|r_1'(s)|\,ds\right)'=|r_1'(t)|$。

反函数定理，$t=t_1(s)$，s.t. $s_1\circ t_1=I|_s$。

$\exists\ r_1(t_1(s))=\tilde r_1(s)$。

同理 $\tilde s$ 为弧长。

$\tilde r_2(\tilde s)=r_2(u_2(\tilde s))$。

$\tilde r_1=r_1\circ t_1$，

$\tilde r_2=r_2\circ u_2$，

$\tilde s=s_2(u)$。

## 第 5 页

### 微分方程的守恒量

微分方程　守恒量。

$f(u,u',\ldots,u'')$ s.t. $\dfrac{df}{dx}$ 满足某个〔交叠笔〕$f\equiv C$。

$u(x)$，得出 $f$ 不依赖于 $x$。

比如能量，动量，找一个 $f$（守恒量）。

〔蓝笔〕eg

![标有 x(t) 的水平右箭头](f5-arrow.png)

$m\dfrac{dx^2}{dt^2}=F$，

〔双下划线〕保守力，

$F=-\dfrac{dV}{dt}$。

$m\dfrac{d^2x}{dt^2}+\dfrac{dV}{dt}=0$，

$m\dfrac{du}{dt}+\dfrac{dV}{dx}=0$，

$mu\dfrac{du}{dt}+u\dfrac{dV}{dx}$，

$\dfrac{d(\frac12mu^2)}{dt}+\dfrac{dV}{dt}=0$，

$E=\dfrac12mu^2+V$〔旁记形近“所以了”〕。

$V$，势能。

### 有限弧长和局部展开

存在弧长有限，曲率无上界的（反例）。

$k=\dfrac1s,\quad(0,1)$。

![由外圈向内收紧的螺线，未标方向](f5-spiral.png)

标准展式。

Frenet $+$ 泰勒展开）

![曲线上一点引出左上、右上和向右微升三箭，右有小字](f5-taylor.png)

〔图旁“以点为…”末笔连写。〕

### 一般参数下的对齐续证

〔右上蓝笔〕$\tilde s=s_2\circ\lambda(t)$，

$\tilde s=s$，

$\tilde k_1(s)=k_1\circ t(s)$，

$\tilde\tau_1(s)=\tau_1(t_1(s))$，

$\ldots\quad\tilde k_1(s)=\tilde k_2(s)$。

### 允许换向和反射时怎样匹配

$r_1:I\to\mathbb R^n,\quad r_2:J\to\mathbb R^n$。

求 $r_2(\varphi(t))=Ar_1(t)+b,\quad A\in O(n)$。

〔蓝笔〕$V_i(t)=\|r_i'(t)\|$。

$s_i(t)=\int_{t_{i,0}}^t v_i(u)\,du$。

局部 $\exists\ t_i=t_i(s)=s_i^{-1}(s)$。

$\chi_i(s)=r_i(t_i(s))$。

$\chi_2(s)=A\chi_1(\operatorname{sign}(\det(J(\varphi)))s+c)+b$。

求 $k_i(t)$ 与 $\tau_i(t)$，

已知 $t_i=t_i(s)$，

$\tilde k_i(s)$ 与 $\tilde\tau_i(s)$。

$\bar k_2(s)=\bar k_1(\varepsilon s+c)$，

$\tilde\tau_1(s)=\delta\bar\tau_1(\varepsilon s+c)$。

取 $s=s^*$ 求 $c$。

### 例题的两条参数曲线

eg. $r_1(t)=(\cos t,\sin t,t^2)$，

$g(u)=u+\sin u$，

$r_2(u)$ 〔大圆括号第一行〕$\dfrac{\sqrt3}{2}\cos g(u)-\dfrac{\sqrt2}{4}\sin g(u)+\dfrac{\sqrt2}{4}g(u)^2+2$，

〔第二行〕$\dfrac12\cos g(u)+\dfrac{\sqrt6}{4}\sin g(u)-\dfrac{\sqrt6}{4}g(u)^2-1$，

〔第三行〕$\dfrac{\sqrt2}{2}\sin g(u)+\dfrac{\sqrt2}{2}g(u)^2+3$。

〔蓝笔〕$V_1(t)=\|r_1'(t)\|=\sqrt{1+4t^2}$，

$r_1'(t)=(-\sin t,\cos t,2t)$，

$r_1''(t)=(-\cos t,-\sin t,2)$。

## 第 6 页

### 平面曲线

平面曲线。〔标题末字上一短蓝竖。〕

$k_r(t)=\dfrac{x'y''-x''y'}{(x'+y')^{3/2}}$。

$k(\theta)=\dfrac{r^2+2r'^2-rr''}{(r^2+r'^2)^{3/2}}$。

$\alpha'(s)=\theta'(s)\beta_r(s)$

〔括注“由定向 逆时”，中间连笔。〕

$x'(\theta)=\cos(os)$〔括号内首笔成圈〕，

$y'(0)=\sin\theta(s)$〔左侧为圈形〕。

积分得曲线即可。

$\dfrac{d\theta}{ds}=k_r(s)$。

### 例题续算与不变量比较

〔右上蓝笔〕$r_1'''(t)=(\sin t,-\cos t,0)$。

$\|r_1'\times r_1''\|^2=4t^2+5$。

$k_1(t)=\dfrac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}}$。

$\tau_1(t)=\dfrac{\langle r_1'\times r_2'',r_1'''\rangle}{\|r_1'\times r_1''\|^2}$

$=\dfrac{2t}{4t^2+5}$。

对 $r_2(u)$

同　$g'(u)=1+\cos(u)$，

$V_2=g'(u)\sqrt{1+4g(u)^2}$，

$k_2(u)=\dfrac{\sqrt{4g(u)^2+5}}{(1+4g(u)^2)^{3/2}}$，

$\tau_2(u)=\dfrac{2g(u)}{4g(u)^2+5}$。

### 由挠率推换参时的分支

$\exists\varphi$

$r_2(\varphi(t))=Ar_1(t)+b$，

$\tau_2(\varphi(t))=\det(A)\tau_1(t)$，

代入 $\varphi(t)=u$，则

由 $\tau_2(\varphi(t))=\tau_1(t)$

$g(\varphi(t))=t$。〔右侧红色五角星。〕

$\varphi'(t)=\dfrac{1}{1+\cos(\varphi(t))}$。

$g(\varphi(0))=0\Rightarrow\varphi(0)=0$。

### 在零点用标架恢复刚体运动

$r_1'(0)=(0,1,0)$，

$T_1(0)=(0,1,0)$。

$r_1''(0)=(-1,0,2)$，

$B_1(0)=\dfrac1{\sqrt5}(2,0,1)$，

$r_1'(0)\times r_1''(0)=(2,0,1)$，

$N_1=\dfrac1{\sqrt5}(-1,0,2)$。

$r_2'(0)=\left(-\dfrac{\sqrt6}{2},\dfrac{\sqrt6}{2},\sqrt2\right)$。

同样有 $T_2(0)=\left(-\dfrac{\sqrt2}{4},\dfrac{\sqrt6}{4},\dfrac{\sqrt2}{2}\right)$，

$B_2(0)=\dfrac1{8\sqrt5}(2\sqrt2+8\sqrt3,\ 8-2\sqrt6,\ 4\sqrt2)$〔第二项系数按计算恢复〕，

$N_2(0)=B_2(0)\times T_2(0)$。

$E_1=(T_1\,N_1\,B_1)$，

$E_2=(T_2\,N_2\,B_2)$。


## 第 7 页

### 标架对齐与平移

〔承接第 6 页页末的两组初始标架〕

$$E_2=A E_1.$$ 

$$E_2E_1^{-1}=A.$$ 

求 $b$：

$$b=r_2(arphi(0))-A r_1(0)=(2,-1,3).$$

页内其余区域留白；公式为蓝笔续算，未见新的题号或图。
