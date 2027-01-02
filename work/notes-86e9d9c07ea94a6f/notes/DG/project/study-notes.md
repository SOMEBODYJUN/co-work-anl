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

$\displaystyle\int_a^z\sqrt{\left(\sinh\frac za\right)^2+\left(\cosh\frac za\right)^2+1^2}$。〔末项按原图导数第三分量恢复为 $1^2$，未写微分。〕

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


**本页复核订正。** Frenet 矩阵必须与反对称性一致；在
\(\beta'=-k\alpha+\tau\gamma\) 的约定下，第二行首项应为 \(-k(s)\)。保真转写仍保留原板书的 \(+k(s)\)，这里给出可用的订正。

**复核补充（第 3 页）**

**本页复核订正。** Frenet 矩阵必须与反对称性一致；在
\(\beta'=-k\alpha+\tau\gamma\) 的约定下，第二行首项应为 \(-k(s)\)。保真转写仍保留原板书的 \(+k(s)\)，这里给出可用的订正。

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

$k_1(s)=k_2(s)$，$\tau_1(s)=\tau_2(s)$。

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


**本页复核订正。** 范数求导应按 \(\|r'(t)\|'\) 读，乘积求导会产生
\(2\|r'(t)\|\|r'(t)\|'\)；原板书末项和系数均保留在保真转写中。

**复核补充（第 4 页）**

**本页复核订正。** 范数求导应按 \(\|r'(t)\|'\) 读，乘积求导会产生
\(2\|r'(t)\|\|r'(t)\|'\)；原板书末项和系数均保留在保真转写中。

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


**本页复核订正。** 守恒量的可复算写法是 \(F=-V'(x)\)、\(u=\dot x\)，从而
\(\frac d{dt}(\frac12mu^2+V(x(t)))=0\)。原稿把 \(dV/dt\) 与力的记号混在一起，学习时按此标准式使用。

**复核补充（第 5 页）**

**本页复核订正。** 守恒量的可复算写法是 \(F=-V'(x)\)、\(u=\dot x\)，从而
\(\frac d{dt}(\frac12mu^2+V(x(t)))=0\)。原稿把 \(dV/dt\) 与力的记号混在一起，学习时按此标准式使用。

## 第 6 页

### 平面曲线

平面曲线。〔标题末字上一短蓝竖。〕

$k_r(t)=\dfrac{x'y''-x''y'}{(x'^2+y'^2)^{3/2}}$。

$k(\theta)=\dfrac{r^2+2r'^2-rr''}{(r^2+r'^2)^{3/2}}$。

$\alpha'(s)=\theta'(s)\beta_r(s)$

〔括注“由定向 逆时”，中间连笔。〕

$x'(\theta)=\cos\theta(s)$〔括号内首笔成圈〕，

$y'(\theta)=\sin\theta(s)$〔左侧为圈形〕。

积分得曲线即可。

$\dfrac{d\theta}{ds}=k_r(s)$。

### 例题续算与不变量比较

〔右上蓝笔〕$r_1'''(t)=(\sin t,-\cos t,0)$。

$\|r_1'\times r_1''\|^2=4t^2+5$。

$k_1(t)=\dfrac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}}$。

$\tau_1(t)=\dfrac{\langle r_1'\times r_1'',r_1'''\rangle}{\|r_1'\times r_1''\|^2}$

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


**本页复核订正。** 由 \(g'(0)=2\) 和旋转保持范数，初始标架的候选数值必须先归一化再使用；\(r_2'(0)\)、\(T_2(0)\) 的原笔候选并列保留，后续计算采用与 \(T_2(0)\) 一致的单位向量。

**复核补充（第 6 页）**

**本页复核订正。** 由 \(g'(0)=2\) 和旋转保持范数，初始标架的候选数值必须先归一化再使用；\(r_2'(0)\)、\(T_2(0)\) 的原笔候选并列保留，后续计算采用与 \(T_2(0)\) 一致的单位向量。

## 第 7 页

### 标架对齐与平移

〔承接第 6 页页末的两组初始标架〕

$$E_2=A E_1.$$

$$E_2E_1^{-1}=A.$$

求 $b$：

$$b=r_2(
\varphi(0))-A r_1(0)=(2,-1,3).$$

页内其余区域留白；公式为蓝笔续算，未见新的题号或图。

## 第 8 页

### 左栏：曲面论

1. **参数化**：
   \[
   r=(x(u,v),y(u,v),z(u,v)).
   \]
2. **曲纹坐标**：固定 \((u_0,v_0)\)，图中先画平面直线网格，再画曲面上的弯曲坐标网格。
3. **正则性**：图中标出 \(r_u,r_v\)，条件为
   \[
   r_u\times r_v\ne0.
   \]
4. **参数变换**：变换至少三次可微，
   \[
   F:\quad u=u(\tilde u,\tilde v),\qquad v=v(\tilde u,\tilde v),
   \]
   且 \(|dF|\ne0\)，因此
   \[
   r_{\tilde u}\times r_{\tilde v}\ne0.
   \]
5. **定向**：每个参数化给出 \(r_u\times r_v\)。两张图表重叠时，图中写
   \[
   \frac{\partial(u_1,v_1)}{\partial(u_2,v_2)}>0.
   \]
6. **圆周流形例**：图中给两个坐标域 \((0,2\pi)\) 与 \((-\pi,\pi)\)，配以圆的局部坐标图。

### 右栏：微分与切向量

标题为“微分：是向量 \(\overset J\longrightarrow\) 向量”。

给定 \(F:M\to N\)、\(p\in M\)、\(v\in T_pM\)，取
\[
\gamma(0)=p,\qquad \gamma'(0)=v,
\]
并写
\[
 dF_p(v)=\left.\frac d{dt}\right|_{0}F(\gamma(t))=\ [待证，原图红笔停在等号后].
\]
旁图从 \(v\) 指向 \(dF_p(v)\)，并在像空间标出曲线切向量。

对 \(F:\mathbb R^n\to\mathbb R^m\)，原图写
\[
 dF_p(\vec h)=J_F(p)\quad [原图右端未写出 \(\vec h\)，保真保留].
\]
当 \(m=1\) 时，
\[
 df_p(h)=
\nabla f(p)\cdot h.
\]

对参数面 \(r:U\subset\mathbb R^2\to\mathbb R^3\)，令 \(q=(u,v)\)、\(p=r(q)\)，图中列出
\[
 r_u=dr_q(\partial_u),\qquad r_v=dr_q(\partial_v),
\]
\[
 dr_q(a\partial_u+b\partial_v)=a r_u+b r_v,
\]
\[
 T_pS=\operatorname{Im}(dr_q)=\operatorname{span}\{r_u,r_v\}.
\]

参数变换一栏写
\[
 \phi:\bar U\to U,\qquad
 D\phi=\begin{pmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{pmatrix},
\]
并以列向量形式示范
\[
 d\phi_q(\partial_{\bar u})=u_{\bar u}\partial_u+v_{\bar u}\partial_v.
\]

## 第 9 页

### 左栏：参数面上的曲线、切向量与对偶基

上部承接参数化与坐标变换，列出“球极坐标，正螺旋面”等例子。曲线有两种看法：

1. **内蕴坐标曲线**：
   \[
   u=u(t),\qquad v=v(t).
   \]
2. **外在曲线**：
   \[
   r=r(u(t),v(t)).
   \]

导数与微分写成
\[
 \frac{dr}{dt}=\frac{du}{dt}r_u+\frac{dv}{dt}r_v,
 \qquad dr=du\,r_u+dv\,r_v.
\]
图中说明把 \(\,du\,dv\) 只看作坐标分量时，\(dr\) 与 \(\delta r\) 仍是不同的切向量。

“7. \(du\) 的含义”一节给出两种说明。第一种是在基 \((r_u,r_v)\) 下取坐标分量。第二种引入对偶基：
\[
 V=T_pS,\quad \{r_u,r_v\}\subset V,
\qquad V^*=T_pS^*,
\]
\[
 e_i^*(e_j)=\delta_{ij},
\qquad du=r_u^*,\quad dv=r_v^*.
\]
对一般基 \(e_i\)，图中写
\[
 u=\sum_i u_i e_i,
 \qquad e_i^*(u)=u_i,
 \qquad u=\sum_i e_i^*(u)e_i.
\]

### 右栏：换坐标的链式法则与函数微分

首先给出
\[
 d\phi_q(\partial_{\bar v})
 =u_{\bar v}\partial_u+v_{\bar v}\partial_v.
\]
令 \(\bar r=r\circ\phi\)，图中逐项写
\[
 r_{\bar u}=u_{\bar u}r_u+v_{\bar u}r_v,
\]
\[
 r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v
 \quad [原图黑字两项均写成 }r_v\text{，这是板书中的笔误；红色矩阵给出的正确第一项应为 }r_u].
\]
红色矩阵行给出应有的系数排列，并写
\[
 r_{\bar u}\times r_{\bar v}
 =\det\!\begin{pmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{pmatrix}
 (r_u\times r_v).
\]
旁注说明旧坐标/新坐标下的分量随雅可比变换。

对 \(f:S\to\mathbb R\)，写
\[
 df_p:T_pS\to\mathbb R.
\]
沿曲线 \(\gamma\) 的定义为
\[
 df_p(\gamma'(0))=\left.\frac d{dt}\right|_0 f(\gamma(t)).
\]
令 \(p=r(u,v)\)、\(\tilde f=f\circ r\)，若
\[
 X=a\,r_u+b\,r_v,
\]
则图中写
\[
 df_p(X)=d\tilde f_{(u,v)}(a,b)
 =\tilde f_u a+\tilde f_v b.
\]

蓝色例题：抛物面
\[
 S:\ z=x^2+y^2,\qquad f=z-x-y,
\]
要求最小值。先令
\[
 r(u,v)=(u,v,u^2+v^2),\qquad \tilde f=f\circ r,
\]
得
\[
 \tilde f_u=2u-1,\qquad \tilde f_v=2v-1,
\]
所以临界点为 \((u,v)=(\tfrac12,\tfrac12)\)。


**本页复核订正。** 链式法则应写
\(r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v\)。原稿重复写了一个 \(r_v\)，学习稿在这里恢复正确的基向量。

**复核补充（第 9 页）**

**本页复核订正。** 链式法则应写
\(r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v\)。原稿重复写了一个 \(r_v\)，学习稿在这里恢复正确的基向量。

## 第 10 页

### 左栏：导数、微分与坐标矩阵

承接对偶基，原图写
\[
 e_i^*(u)=u_i,\qquad u=\sum_i e_i^*(u)e_i.
\]
对切向量 \(X\)，
\[
 X=du(X)r_u+dv(X)r_v.
\]
板书句子为“导数是 \(J(\vec a)\)，而微分是像”〔语序按图记录，含义需结合右栏理解〕。

坐标微分例子先写
\[
 dy=y' dx,\qquad x=x(t),
\]
再写
\[
 y'\frac{dx}{dt}dt=dy.
\]
随后给出两种看法：一是矩阵乘法中的 \(y'(dx/dt)\)，二是把 \(dx,dy\) 当作坐标的一阶微分。

对 \(f:\mathbb R^n\to\mathbb R^m\)，板书有
\[
 J(f)=df,
 \qquad dy=df\,dx.
\]
图中用列向量说明基向量经矩阵映到像空间，并列出
\[
 x=x(\tilde x),\qquad y=y(\tilde y)
\]
作为坐标变换例子。

### 右栏：临界点、切平面与球面立体投影

抛物面例继续：
\[
 r(u,v)=(u,v,u^2+v^2),
\quad \tilde f=f(r(u,v)),
\quad \tilde f_u=2u-1,\quad \tilde f_v=2v-1,
\]
因此 \(d\tilde f=0\) 当且仅当 \(u=v=\tfrac12\)。旁注再次标明 \(\,du\,dv\) 是对偶基的坐标分量。

切平面有两种写法。参数法为
\[
 (r_u\times r_v)\cdot(\vec x-\vec p)=0.
\]
隐式法若 \(S=\{F=0\}\)，则
\[
 T_pS=\ker dF_p,
 \qquad dF_p(\vec v)=
\nabla F(p)\cdot\vec v=0.
\]

单位球面
\[
 S_1^2=\{x^2+y^2+z^2=1\}
\]
的两张立体投影参数化写为
\[
 r_N(u,v)=\left(\frac{2u}{u^2+v^2+1},\frac{2v}{u^2+v^2+1},
 \frac{u^2+v^2-1}{u^2+v^2+1}\right),
\]
其像漏掉北极 \((0,0,1)\)。另一个为
\[
 r_S(\xi,\eta)=\left(\frac{2\xi}{\xi^2+\eta^2+1},\frac{2\eta}{\xi^2+\eta^2+1},
 \frac{1-\xi^2-\eta^2}{\xi^2+\eta^2+1}\right),
\]
其像漏掉南极 \((0,0,-1)\)。重叠域满足
\[
 r_N(u,v)=r_S(\xi,\eta),\qquad
 \xi=\frac{u}{u^2+v^2},\quad \eta=\frac{v}{u^2+v^2}.
\]
红字为“算 \(\partial(\xi,\eta)/\partial(u,v)\)”并跨页继续。

## 第 11 页

### 左栏：微分坐标行与内蕴切空间

顶部微分换坐标逐行写为
\[
 d\tilde y=(?),d\tilde x,
\]
\[
 dy(\tilde y)d\tilde y=dy,
 \qquad dx(\tilde x)d\tilde x=dx,
 \qquad dy=Df\,dx,
\]
以及
\[
 \bigl(dy(\tilde y)\bigr)^{-1}dx(\tilde x)\,d\tilde x=d\tilde y
 \quad [原图逆号/对象按可见字形转写；首行系数明确留空].
\]

“内蕴定义的切空间”：\(T_pS\) 是由 \(\partial/\partial u,\partial/\partial v\) 张成的线性空间，暂不使用外在描述。\(\partial_u\) 作用在光滑函数上，旁注为 \(\partial f/\partial u\)。内蕴向量
\[
 a\partial_u+b\partial_v
\]
在参数化 \(r(u,v)\) 下对应外在向量
\[
 ar_u+br_v.
\]
图示 \(r_u,r_v,r_u\times r_v\)。

随后谈“黎曼度量”：切空间在每个点有内积，内积随点光滑变化；图画多个小方片，并在基 \((\partial_u,\partial_v)\) 下写矩阵 \((g_{ij})\)。

### 右栏：参数变换不改变正则性与 Monge 形式

设
\[
 \tilde r(\tilde u,\tilde v)=r(u(\tilde u,\tilde v),v(\tilde u,\tilde v))=r\circ\phi,
\]
图中直接套链式法则
\[
 D\tilde r=Dr\circ D\phi,
\]
红字写
\[
 Dr=(r_u,r_v),
 \qquad D\phi=\frac{\partial(u,v)}{\partial(\tilde u,\tilde v)},
 \qquad D\tilde r=(r_{\tilde u},r_{\tilde v}).
\]
旁边问“是否共线”，并写
\[
 \\tilde r_{\\tilde u}\\times\\tilde r_{\\tilde v}\\ne0
\]
作为正则性的结论。

“Monge 形式细节”部分写：若坐标投影的雅可比
\[
 J(x(u,v),y(u,v))\ne0,
\]
则由反函数定理局部得到
\[
 u=u(x,y),\qquad v=v(x,y).
\]
红笔计算叉积随参数雅可比的缩放。先写
\[
 |r_u\times r_v|^2
 =|r_u|^2|r_v|^2-(r_u\cdot r_v)^2
 =EG-F^2,
\]
后面又写成
\[
 r_u\times r_v=\sqrt{EG-F^2}
 \quad [原图缺少范数且向量/标量不一致，保真保留].
\]


**本页复核订正。** 叉积左侧是向量，面积因子是它的范数：
\(\|r_u\times r_v\|=\sqrt{EG-F^2}\)。原笔把向量直接等同于标量，保真稿照录，学习时使用范数式。

**复核补充（第 11 页）**

**本页复核订正。** 叉积左侧是向量，面积因子是它的范数：
\(\|r_u\times r_v\|=\sqrt{EG-F^2}\)。原笔把向量直接等同于标量，保真稿照录，学习时使用范数式。

## 第 12 页

### 左上：度量系数与二次微分式

板书从 \(g_{\alpha\beta}(u,v)\) 开始，文字为“度量 \(g_{\alpha\beta}\) 为 \(u,v\) 的 \(C^\infty\) 函数”。取方向量 \(\chi\)，图中可见
\[
 \chi=\begin{pmatrix}du_1\\du_2\end{pmatrix},
 \qquad
 (\chi,\chi)=\sum_{\alpha,\beta=1}^2g_{\alpha\beta}(u,v)\,du_\alpha du_\beta.
\]
旁注将其称为二次微分式。曲面小方片图旁写“内积依赖 \((u,v)\) 参数”。右下还有一行关于坐标变换的短注，字形不稳定，保留为 `[原短注，字形不稳，见 p12-q1]`。

### 右上：正定度量与变坐标矩阵

标题为“正度量”。参数变换
\[
 (u,v)\longmapsto (u(\tilde u,\tilde v),v(\tilde u,\tilde v))
\]
旁边画 \(d\vec r\) 与坐标雅可比的矩阵乘法。红色两条注释可辨为

- “① \(du\,dv\) 指量”；
- “② \(du\,dv\) 是对偶向量？” `[疑]`。

图中同时出现 \(J\binom{du}{dv}\)、\((\,du\,dv)J^T\) 和度量矩阵的 \(J^T(\tilde G)J\) 型乘积。由于箭头方向与行列向量排版交叠，本页保留原乘积，不替其选择唯一的 \(J\) 定义。

### 左下：3.1 第一基本形式

标题“3.1 第一基本形式”，说明将外在内积重写到切空间上：
\[
 I=g_{\alpha\beta}du^\alpha du^\beta.
\]
矩阵与系数为
\[
 (g_{ij})=\begin{pmatrix}E&F\\F&G\end{pmatrix},
 \qquad E=r_u\cdot r_u,\quad F=r_u\cdot r_v,\quad G=r_v\cdot r_v.
\]
对两微分向量，图中把 \(dr,\delta r\) 分别对应到 \((\,du\,dv)\)、\((\delta u,\delta v)\)，并写矩阵内积
\[
 dr\cdot\delta r
 =(\,du\,dv)\begin{pmatrix}E&F\\F&G\end{pmatrix}
 \binom{\delta u}{\delta v}.
\]
长度为
\[
 \|dr\|=\sqrt{I(dr,dr)}.
\]
坐标方向正交当且仅当 \(F=0\)。

### 右下：曲面间的度量传递

交换图从 \(S_1,g_1\) 到 \(S_2,g_2\)，坐标图之间写
\[
 r_2\circ\phi\circ r_1^{-1}.
\]
图旁两步说明：

1. 把 \(S_1\) 上的线/微分送到 \(S_2\)，要求 \(D\phi\) 非退化。
2. 把 \((u_1,v_1)\) 作为 \((\tilde u,\tilde v)\)，让两曲面在同一组参数下比较。

## 第 13 页

### 左上：长度、面积与换元

曲线 \(r(t)\) 的切向量写为
\[
 r'(t)=r_u u'(t)+r_v v'(t).
\]
蓝字给出曲线长度的度量表达。区域面积写为
\[
 A(D)=\iint_D\sqrt{EG-F^2}\,du\,dv.
\]
红字追问参数变换下的面积密度，蓝字用换元定理画出参数域与曲面片，得到
\[
 \sqrt{\tilde E\tilde G-\tilde F^2}
 =\bigl(\sqrt{EG-F^2}\circ\phi\bigr)|J(\phi)|,
\]
所以曲面片面积不因正则换参而改变。

标题写作“3.2 正多参数曲面”或近似字形 `[疑]`，红色 Rem 为“局部坐标、等距结构”。

### 右上：度量矩阵与拉回

两张曲面的系数矩阵记作
\[
 I_i=\begin{pmatrix}E_i&F_i\\F_i&G_i\end{pmatrix}.
\]
坐标映射
\[
 J=\frac{\partial(u_2,v_2)}{\partial(u_1,v_1)}
 =\begin{pmatrix}f_u&f_v\\g_u&g_v\end{pmatrix}
\]
把 \((u_1,v_1)\) 送到 \((u_2,v_2)\)。蓝字写拉回的矩阵型
\[
 J^*I_2\ \leadsto\ J^T I_2 J
\]
并用面积换元说明行列式的平方根与 \(|J|\) 相消。

### 中下：等距、保角、等长

交换图为
\[
 S_1\xrightarrow{\ r_2\circ\delta\circ r_1^{-1}\ }S_2,
 \qquad g_1=\delta^*g_2.
\]
第二曲面的度量写成
\[
 g_2=E(u_2,v_2)du_2^2+2Fdu_2dv_2+Gdv_2^2.
\]
拉回后出现 \(\tilde E,\tilde F,\tilde G\)。板书结论为：若 \(g_1=\delta^*g_2\)，两曲面局部等距。

原文还写“度量的内蕴几何”：在等距映射下保持不变的性质，以及橡胶面在外在弯折/变形下仍保留的内蕴量。

### 三个例子

1. 圆柱、圆锥和平面极坐标：
   \[
   I_{\rm cyl}=a^2d\theta^2+dz^2,
   \]
   \[
   I_{\rm cone}=(1+k^2)du^2+u^2dv^2,
   \]
   \[
   I_{\rm polar}=d\rho^2+\rho^2d\phi^2.
   \]
   取
   \[
   \rho=\sqrt{1+k^2}\,u,
   \qquad \phi=\frac{v}{\sqrt{1+k^2}}.
   \]
2. 对 \(E(u)du^2+2F(u)\,du\,dv+G(u)dv^2\)，取
   \[
   \tilde v=v+\phi(u),\qquad d\tilde v=dv+\phi'(u)du.
   \]
   原图在具体式子中展开为
   \[
   I=(1+u^2)du^2+2u\,du(d\tilde v-\phi' du)+(d\tilde v-\phi' du)^2,
   \]
   \[
   I=\bigl(1+u^2-2u\phi'+(\phi')^2\bigr)du^2
   +2(u-\phi')du\,d\tilde v+d\tilde v^2,
   \]
   并取 \(\phi'(u)=u\)。
3. 两个无交叉项度量：
   \[
   I_1=du^2+(u+1)^2dv^2,
   \qquad I_2=4d\xi^2+\xi^2d\eta^2.
   \]
   取
   \[
   \xi=\frac{u+1}{2},\qquad \eta=2v,
   \]
   得 \(4d\xi^2=du^2\)、\(\xi^2d\eta^2=(u+1)^2dv^2\)。


**本页复核订正。** 第一基本形式的交叉项是
\(E(u)du^2+2F(u)\,du\,dv+G(u)dv^2\)，逗号只是原笔字距，不能当成两个独立变量。

**复核补充（第 13 页）**

**本页复核订正。** 第一基本形式的交叉项是
\(E(u)du^2+2F(u)\,du\,dv+G(u)dv^2\)，逗号只是原笔字距，不能当成两个独立变量。

## 第 14 页

### 左上：保角与等温坐标

标题“保角对应”。原图定义为存在 \(\delta\) 使
\[
 \delta^*I_2=\lambda^2I_1,
\]
并说明切映射
\[
 d\delta:T_pS_1\to T_{\delta(p)}S_2
\]
保持角度。随后写“曲面基本定理：等温坐标存在性”。量词行大意为对每个曲面点局部存在坐标，但原行中部分量词与坐标符号重叠，保留为 `[原行：∀S_1,S_2,∀p,∃u,v…，字形/上下文待核]`。

左侧蓝笔草算有 `W`、`\bar W`、`d\tilde z=\lambda W` 一类记号，并把度量写成复坐标形式。可辨的结论方向是
\[
 I=\frac{dx^2+dy^2}{|\lambda|^2}
\]
或其等价移项，但蓝字的 \(W\) 定义、共轭位置和比例方向受重笔遮挡，完整逐式不臆补，参见 `crops/p14-q1.png`。

### 左下：Mercator 投影剖面法

图示圆柱包住球面，标题“Mercator 投影剖面法”。平面极坐标反演写为
\[
 (\rho,\theta)\longmapsto \left(\frac{r^2}{\rho},\theta\right).
\]
并列出
\[
 dx^2+dy^2=d\rho^2+\rho^2d\theta^2,
\]
反演后的度量为
\[
 \frac{r^4}{\rho^4}\bigl(d\rho^2+\rho^2d\theta^2\bigr).
\]

### 右栏：参数变换下的面积微元与保角投影

红题为“参数变换下面积微元”。设
\[
 r_2(u_2,v_2),\qquad r_1(u_1,v_1),
\]
并令
\[
 r_2\bigl(u_2(u_1,v_1),v_2(u_1,v_1)\bigr)=r_2\circ\phi(u_1,v_1).
\]
拉回度量写作
\[
 \tilde G_2=
 \begin{pmatrix}\tilde E_2&\tilde F_2\\\tilde F_2&\tilde G_2\end{pmatrix}(u_1,v_1).
\]
其中一项展开为
\[
 \tilde E_2
 =\left\langle
 r_{2u_2}u_{2u_1}+r_{2v_2}v_{2u_1},
 r_{2u_2}u_{2u_1}+r_{2v_2}v_{2u_1}
 \right\rangle.
\]
板书结论是
\[
 \sqrt{\det\tilde G_2}
 =\sqrt{\det(G_2\circ\phi)}\,|J(\phi)|.
\]

下方红题“面积投影也是保角的”，蓝笔写矩阵关系的某一方向为
\[
 \lambda^2\widehat G=J\tilde GJ^T,
\]
并写面积平方根满足
\[
 \sqrt{\det G}=\lambda\sqrt{\det\tilde G}\,|J|,
\]
末端板书标成 `\lambda^2=1`。按二维保角缩放复核，面积比例应为 \(\lambda^2\)，因此红蓝行是原稿推导/记号待核处，保留原式并在复习稿中纠正。

### 右下：旋转曲面与球面度量

旋转曲面参数化为
\[
 r(u,v)=\bigl(f(v)\cos u,f(v)\sin u,g(v)\bigr),
\]
其第一基本形式系数
\[
 E=f(v)^2,\qquad F=0,\qquad G=f'(v)^2+g'(v)^2.
\]
球面半径 \(R\) 的度量写为
\[
 I_{\rm sphere}=R^2(d\theta)^2+R^2\sin^2\theta\,(d\phi)^2.
\]
最后写
\[
 \delta^*I_{\rm sphere}=\lambda^2I_{\rm plane},
\]
并以 `proof:` 收尾，证明跨到物理页 15。

---

- RUN：`notes-86e9d9c07ea94a6f`
- 原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`
- 本稿由新 REBUILD 线程从原图独立复核后写成。原稿笔色用 `[黑]`、`[蓝]`、`[红]` 标注。`〔Q〕` 只保留确实影响原意且图像无法唯一判定的字形。
- 每页先看整图，再看六个重叠区 `r1c1,r1c2,r2c1,r2c2,r3c1,r3c2`。第 14、23 页只作边界参考，未把边界页内容冒充本段正文。


**本页复核订正。** 二维保角变换若长度缩放为 \(\lambda>0\)，面积缩放为
\(dA_2=\lambda^2dA_1\)。原笔出现单个 \(\lambda\) 的行保留作来源证据。

**复核补充（第 14 页）**

**本页复核订正。** 二维保角变换若长度缩放为 \(\lambda>0\)，面积缩放为
\(dA_2=\lambda^2dA_1\)。原笔出现单个 \(\lambda\) 的行保留作来源证据。

## 第 15 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 分式线性变换
\[
f(z)=\frac{az+b}{cz+d},\qquad a,b,c,d\in\mathbb C,
\]
并列出平移 `z↦z+b`、反演 `z↦1/z`（旁注“共形反射”）等基本变换。写“分式线性变换群”
\[
PGL(2,\mathbb C)=GL(2,\mathbb C)/\mathbb C^*.
\]
树状图下列出平移变换、旋转变换、复共轭（图下字形略草）。

[黑] 取
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad \det A=1,\qquad t=\operatorname{tr}(A).
\]
当 `t∈R, |t|<2`，旁注“共轭”并写成 `z↦e^{iθ}z`。`t=±2` 旁注“抛物”。下一行写 `t∈R, |t|>2`，末字形似“伸缩”〔DG15-Q1：此处是分类旁注，原图分类行按 REVIEW-2/3 核正为 `t∈R` 与 `|t|>2`；前一稿的 `t∉R` 为视觉误读，末一词不影响公式〕。例
\[
f(z)=i\frac{1-z}{1+z},
\]
旁注“莫比乌斯变换”。

[黑] 下方写“球面上的莫比乌斯变换”，并提到在 `S^2` 上保角，旁注 `O(3)` 的反演/反射。末行写“n 维球面保角群维数 ≤ n(n+1)/2”（不等号和末项在照片中清楚）。

### 右栏（r1c2、r2c2、r3c2）

[黑] 标题“① 圆盘自同构”。对 `a∈D` 写
\[
\phi_a(z)=\frac{z-a}{1-\bar a z},\qquad \phi_a(a)=0,
\]
并写 `\phi_a^{-1}=\phi_{-a}`。旁注说明在单位圆盘 `D` 上为自同构。

[黑] “② 改基变换为逆，`C(w)=…`”的一行只作课堂提示，分母/字母不稳定，保留为〔DG15-Q2〕。接着“③ 三点正规化”：取三个互异点，写
\[
z_1\mapsto0,\qquad z_2\mapsto1,\qquad z_3\mapsto\infty,
\]
并注明这是 Möbius 变换。

[黑] “④ 共轭类找标准型”下，对 `p
e q` 写
\[
\psi(z)=\frac{z-p}{z-q},\qquad \psi(p)=0,\quad \psi(q)=\infty.
\]

[黑] 单位圆盘 `f:D\to D`，任意 `a,z∈D`，写 Schwarz 两点式
\[
\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|
\leq
\left|\frac{z-a}{1-\bar a z}\right|.
\]

[蓝] 令
\[
g=\phi_{f(a)}\circ f\circ\phi_a^{-1},\qquad g(0)=0.
\]
由 Schwarz 引理，`|g(w)|≤|w|`；若在非零点取等号，则 `g(w)=e^{i\theta}w`。下方例式
\[
M(z)=\frac{3z+1}{z+3},
\]
右侧有 `z
e-3` 的提示〔例式的限制条件不完整，按可见内容保留〕。

## 第 16 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 接上页共轭例。取不动点 `1,-1`，令
\[
\psi(z)=\frac{z-1}{z+1},\qquad S=\psi\circ T\circ\psi^{-1}=\lambda w.
\]
下方写 `S^n=(1/2)^n w`（`1/2` 是图上可见的特例；未补推 `\lambda` 的一般值）。

[黑] 画两个相交圆，交点标为 `p,q`，一条箭头指向 `0`，另一条指向 `\infty`。文字“把 Ω 送到 …”的末字被图和边界遮住。下方写“用 M 把这两点送到…”，并再次写
\[
M(z)=\frac{z-p}{z-q}.
\]

[红] 页中下部有 `Talk 1`，第二条以 `2.` 开头的红色提示，具体字形无法可靠辨认，保留原位置和未决标号 `DG16-Q1`。左下及右栏大面积留白，未补入第 17 页内容。

## 第 17 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首接“与平面等距的曲面”描述，标题

**3.6 可展曲面**

圆柱
\[
x^2+y^2=R^2,\qquad r(\theta,z)=(R\cos\theta,R\sin\theta,z),
\]
第一基本形式
\[
I_1=R^2d\theta^2+dz^2.
\]
平面写 `I_2=dx^2+dy^2`，令 `x=R\theta,y=z`，说明这是局部等距展开（图示圆柱展开到平面）。

[黑] 图示一般曲面、锥面和直母线。直纹曲面
\[
r=a(u)+v\,l(u),
\]
并画母线 `l(u)` 与准线 `a(u)`。特例写“柱面 `r=a(u)+v l`”、“锥面 `r=a+v l(u)`”，以及切线曲面
\[
r=a(u)+v a'(u).
\]
旁注“沿母线切平面不变，故 `K=0`”的结论限于正则部分。

### 右栏（r1c2、r2c2、r3c2）

[黑] 写
\[
r_v=l(u),\qquad r_u=a'(u)+v l'(u),
\]
并取法向量
\[
N(u,v)=r_u\times r_v=a'(u)\times l(u)+v\,l'(u)\times l(u).
\]
旁注说明若沿母线 `v` 变化，切平面保持不变，则 `N(u,v)` 与 `N(u,v_0)` 共线。展开叉积后写
\[
(a'(u)\times l'(u))\times l(u)=0.
\]
下方用混合积恒等式
\[
a\times(b\times c)=b(a\cdot c)-c(a\cdot b)
\]
化简，最终得到
\[
(a'(u),l(u),l'(u))=0.
\]
这是直纹曲面沿母线切平面不变的混合积条件。图中红蓝线分别标两个参数位置的切平面，属于原图示信息。

## 第 18 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 用 Frenet 标架讨论切线曲面，写
\[
r(s,t)=\gamma(s)+t\gamma'(s),
\]
并给第一基本形式
\[
I=(1+t^2\kappa^2)\,ds^2+2\,ds\,dt+dt^2.
\]
页中有“平面曲面”的曲线草图和关于曲线限定语〔DG18-Q1：限定语字形不稳〕。

[黑] 标题

**3.7 第二基本形式**

写
\[
dr=r_u\,du+r_v\,dv,
\]
以及单位法向
\[
n(u,v)=\frac{r_u\times r_v}{|r_u\times r_v|}.
\]

[黑] 定义
\[
II=-dr\cdot dn=L(du)^2+2M\,du\,dv+N(dv)^2,
\]
并写
\[
L=-r_u\cdot n_u,\qquad M=-r_u\cdot n_v,\qquad N=-r_v\cdot n_v.
\]
旁列 `r_u·n=r_v·n=0`，并由混合偏导得 `r_u·n_v=r_v·n_u`。图中法向变化、平面曲线和法线示意均保留。

[黑] 图下写平面和球面例
\[
II_{\rm 平}=0,\qquad II_{\rm 球}=-(1/R)I_{\rm 球}
\]
（法向取向按原稿约定）。

### 右栏（r1c2、r2c2、r3c2）

[黑] 接续切线曲面，写 `\gamma(s,t)=\gamma(s)+tT(s)`，并以“proof”开头，但页内没有完整证明。

[黑] Taylor 二阶式
\[
f(a+h)=f(a)+Df_a(h)+\frac12h^TH_f(a)h+o(|h|^2),
\qquad h=(\delta x_1,\delta x_2,\ldots,\delta x_n).
\]
随后写法向二阶系数
\[
L=r_{uu}\cdot n,\qquad M=r_{uv}\cdot n,\qquad N=r_{vv}\cdot n,
\]
并问 `dr·dn` 与 `II` 的对应。页末余白未补写。

## 第 19 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首写“寻找 `ds` 与 `dn`”，并有
\[
dr\cdot dn=(ds)^2,\qquad -dr\cdot dn=\cdots.
\]
接着
\[
dn=d\beta=\beta' ds=-\kappa\alpha\,ds,
\]
旁注“曲率之外在弯曲”，语义不完整但位置保留。

[黑] 标题 **4.1 法曲率**。写
\[
 k_n=\frac{II}{I},
\]
并在旁边标“方向 `(\,du\,dv)`”以及“法截曲线”。图中画曲面上的法截曲线、切线和法向。

[黑] 对曲面上曲线写曲率向量与法向夹角 `\theta`，得到
\[
k_n=(\cos\theta)k,
\]
然后标题 **4.3 高斯映射**。单位法向 `n(u,v)` 给映射 `r\to S^2`，图示圆柱和单位球的法向像。

### 右栏（r1c2、r2c2、r3c2）

[黑] Frenet 公式清楚可辨为
\[
\frac{d\alpha}{ds}=\kappa\beta,\qquad
\frac{d\beta}{ds}=-\kappa\alpha+\tau\gamma,\qquad
\frac{d\gamma}{ds}=-\tau\beta.
\]
原旧稿把第三式一度看成 `dr/ds`，本次回看确定是 `d\gamma/ds`。另写
\[
\kappa(s)=-\alpha\cdot\frac{d\beta}{ds}.
\]

[黑] 曲面上曲线的法曲率
\[
k_n=\frac{d\alpha}{ds}\cdot n=-\alpha\cdot\frac{dn}{ds}.
\]
任意参数 `t` 下
\[
ds=|r'(t)|dt,\qquad T=\frac{dr}{ds}=\frac{r'(t)}{|r'(t)|}.
\]
红圈公式
\[
k_n(t)=\frac{r''(t(s))\cdot n(s)}{|r'(t(s))|^2}.
\]
普通空间曲率同理写成 `k=r''(t)·\beta/|r'(t)|^2`，并再次写 `k_n=(\cos\theta)k`、`\cos\theta=\beta\cdot n`。末句说明“投影到法向得到法曲率”。


**本页复核订正。** 这里的内积对象按原图应为
\(dr\cdot dn=(ds)^2\)，下一行的 \(-dr\cdot dn\) 是未完推导；不要把它改成 \(dr\cdot dr\)。

**复核补充（第 19 页）**

**本页复核订正。** 这里的内积对象按原图应为
\(dr\cdot dn=(ds)^2\)，下一行的 \(-dr\cdot dn\) 是未完推导；不要把它改成 \(dr\cdot dr\)。

## 第 20 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 标题“对高斯映射的讨论”。记 `g:S\to\Sigma`（右上画单位球图），在 `T_pS` 中取 `r_u,r_v`，在球面切空间取 `n_u,n_v`。沿曲线写
\[
g(r(u(t),v(t)))=n(u(t),v(t)),
\]
\[
\frac{dn}{dt}=n_u\frac{du}{dt}+n_v\frac{dv}{dt},\qquad
\frac{dr}{dt}=r_u\frac{du}{dt}+r_v\frac{dv}{dt},
\]
以及
\[
Dg(r_u)=n_u,\qquad Dg(r_v)=n_v.
\]
蓝笔补 `Dg\circ Dr\circ D\phi=Dn\circ D\phi`。

[黑] 说明两个切平面可自然等同，`Dg` 是 `T_pS` 的线性变换。定义
\[
W=-Dg:T_pS\to T_pS
\]
并写 `II=W(dr)dr` 一类的简写，以及 `W(dr)(\delta r)=dr\,W(\delta r)`。旁列 `W` 为自伴算子，若 `a,\beta` 为向量则 `(a,W\beta)=(Wa,\beta)`，因而存在特征向量和特征值、对称矩阵可正交对角化。

### 右栏（r1c2、r2c2、r3c2）

[黑] 法截曲线图标 `\beta,a,n`，红字写
\[
k_n/k=\cos\theta,\qquad \theta=\angle(\beta,n).
\]
任意方向的法曲率二次式
\[
k_n=L\left(\frac{du}{ds}\right)^2+2M\frac{du}{ds}\frac{dv}{ds}+N\left(\frac{dv}{ds}\right)^2.
\]
旁注强调与参数函数 `u(t),v(t)` 无关，只依赖方向导数（原稿写法为 `du/dt,dv/dt`）。法截曲线的 `\beta=\pm n`，故 `|k_n|=k`。蓝字说明“因为法截线是平面曲线”。

[蓝/红] 曲面法向、切向、曲线交叉图；红 Rem 讨论 `n` 与 `V(\,du\,dv)` 的正交，完整字形不稳定，记为〔DG20-Q1〕。

[黑] 曲率向量分解
\[
\frac{d\alpha}{ds}=k_n n+k_g e,
\]
其中 `k_g` 为测地曲率；`k_g=0` 时曲线为测地线。页底文字提到大圆是球面的测地曲线，并留下“但 …”的未完句。

## 第 21 页

### 左栏（r1c1、r2c1、r3c1）

[黑] “谱定理：自伴可以被正交（酉）对角化”，说明曲率来自二次型。红色横条遮住中间一整行，禁止臆补，记〔DG21-Q1〕。

[黑] 取单位方向
\[
e=\cos\theta\,e_1+\sin\theta\,e_2,
\]
并写
\[
W(e)=\lambda_1\cos\theta\,e_1+\lambda_2\sin\theta\,e_2,
\]
\[
k(\theta)=\frac{W(e)\cdot e}{e\cdot e}
=\lambda_2+(\lambda_1-\lambda_2)\cos^2\theta
=k_1\cos^2\theta+k_2\sin^2\theta.
\]
箭头标 `\lambda_i` 与 `k_i` 的对应。

[黑] 旁注“临界点是 `1/k` 的点”字形略草，紧接“法曲率在不同方向取极值”。继续写曲率线、主方向和 Rodrigues 定理，条件图示为
\[
\frac{dn(t)}{dt}\parallel\frac{dr(t)}{dt}.
\]
举例旋转面的经线、纬线是曲率线。另有 `T_pS(r_u,r_v)` 到自身的矩阵例，括号形似 `(-1,0;0,-1)`，具体指代不确定〔DG21-Q2〕。

### 右栏（r1c2、r2c2、r3c2）

[黑] 写法曲率
\[
k_n=-\alpha\cdot\frac{dn}{ds}.
\]
强调对任意 `\vec v\in T_pS`，`dn/d\vec v\in T_pS`。蓝笔证明先写
\[
\langle n,n\rangle=1,
\]
对坐标求导得到 `n_u\cdot n=0`；原蓝笔中另出现 `n\cdot n=0` 的笔误，本稿照原图保留并在学习稿订正为 `n_u\cdot n=0`。

[黑/红] 红笔写“任意 `\vec V\in T_pS` 不必……可求解”，未完成〔DG21-Q3〕。下方定义
\[
F:U\subset\mathbb R^2\to\mathbb R^m,\qquad p=(u_0,v_0),\qquad \chi=(a,b),
\]
\[
d_\chi F(p)=\left.\frac d{dt}F(p+t\chi)\right|_{t=0},\qquad \gamma(t)=p+t\chi.
\]


**本页复核订正。** 单位方向的展开是
\(e=\cos\theta\,e_1+\sin\theta\,e_2\)，薄空格表示乘法。

**复核补充（第 21 页）**

**本页复核订正。** 单位方向的展开是
\(e=\cos\theta\,e_1+\sin\theta\,e_2\)，薄空格表示乘法。

## 第 22 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 以 `det` 与 trace 讨论不变量，写
\[
H=\frac{k_1+k_2}{2},\qquad K=k_1k_2=\det W,
\]
并在旁注“平均曲率”“高斯曲率”。写特征方程
\[
\lambda^2-2H\lambda+K=0.
\]
继续说明高斯曲率为内蕴量、平均曲率为外在量。

[黑] 球面例
\[
K_{\rm 球}=\frac1{R^2},\qquad H_{\rm 球}=-\frac1R.
\]
圆柱例
\[
II=-\frac1a(du)^2,
\]
主方向 `\,du\,dv`，主曲率 `k_1=-1/a,k_2=0`，故 `K=0,H=-1/(2a)`。标题 **4.5 高斯曲率**，左下图示 `K<0` 马鞍面、`K>0` 凸面、`K=0` 柱面，并有曲率符号图。

[黑] 页下起标题 **5 活动标架……记号**，写
\[
(r(u,v),r_u,r_v,n),\qquad r(u',v'),
\]
并定义 `r_\alpha=\partial r/\partial u_\alpha`，写 Einstein 求和约定
\[
\sum a_i b_i=a_i b_i.
\]
本栏末行未完，交第 23 页。

### 右栏（r1c2、r2c2、r3c2）

[黑] 链式法则
\[
\frac d{dt}F(u(t),v(t))=F_u(u(t),v(t))u'(t)+F_v(u(t),v(t))v'(t).
\]
在 `\chi=(a,b)` 下写方向导数为坐标系数的线性组合，原稿简写不完整，记〔DG22-Q1〕。

[黑] 对 `r(u,v),n(u,v)` 记
\[
r_\alpha=\partial_\alpha r,\qquad n_\alpha=\partial_\alpha n,\qquad r_\alpha\cdot n=0.
\]
对 `r_\alpha\cdot n=0` 求导，写
\[
r_{\alpha\beta}\cdot n+r_\alpha\cdot n_\beta=0,
\qquad r_{\alpha\beta}=r_{\beta\alpha}.
\]
红色 Rem 提醒：`\chi_\alpha` 若被当作某坐标下基向量，变基前应说明对应系数，不能把坐标向量与分量混用〔DG22-Q2〕。

[黑] 结论写为

1. `II=0`，曲面是平面。
2. `II=cI`，曲面是球面。

[蓝] (1) 证明起于 `L=M=N=0`，由 `r_i\cdot n_j=0` 得 `n_u,n_v` 都为零，故法向常量，局部曲面为平面。

[蓝] (2) 证明在页末断开。可见的起始式为
\[
 n_u=-c r_u,\qquad n_v=-c r_v,
\]
即 `dn+c\,dr=0` 的坐标分量形式。第 23 页左上继续把 `n+c r` 视为常向量并完成球面结论；不把该页后续写回第 22 页正文。

### 14→23 页接缝与内容边界

- 第 14 页右下已出现 `I=Edu^2+Gdv^2`、`II=n\cdot d^2r` 以及曲面等距/展开的推导，故第 15 页分式线性内容是新单元，未把第 14 页内容重复并入本段。
- 第 23 页左上承接第 22 页 `II=cI` 证明，出现“常高斯曲率的高斯曲面”以及 `n_u,n_v`、`r_u,r_v` 的继续推导。第 22 页本段的跨页交接点是 `n_u=-c r_u,n_v=-c r_v`，不是完整的球面证明。


**本页复核订正。** 跨页证明的接缝应读为
\(dn+c\,dr=0\)，第 23 页继续把 \(n+cr\) 视为常向量。右栏的方向导数公式也保留原页未完标记，不把后页证明提前搬回。

**复核补充（第 22 页）**

**本页复核订正。** 跨页证明的接缝应读为
\(dn+c\,dr=0\)，第 23 页继续把 \(n+cr\) 视为常向量。右栏的方向导数公式也保留原页未完标记，不把后页证明提前搬回。

## 第 23 页

#### 左栏　常高斯曲率、极小曲面和亏格

找有常数的高斯曲率。

为正，封闭凸曲面间差一个刚体运动。

为负。图上口是小椭圆，左右两条内凹的边线下展到宽口，口沿由上下两弧围成。

![负曲率例图](agents/rebuild-023-030/crops/p023-horn-260.jpg)

$H=0$，极小曲面。几何意义。

图中四条弯边围出一片曲面，右侧写「固定边界，找面积极小」。

![固定边界与极小曲面](agents/rebuild-023-030/crops/p023-boundary-fig-260.jpg)

亏格 $g$，描述洞。

左图球面，中间有前实后淡的一圈，下面标 $0$。

右图环面，内外两圈之间右下画一条绕管的小环，下面标 $1$。

![亏格为零和一的两张图](agents/rebuild-023-030/crops/p023-genus-two-260.jpg)

度量 1．正常值，球面度量。

2．$K=0$，欧氏度量。

3．$K<0$，双曲度量。

#### 左栏下　活动标架

5　活动标架建立曲面论

记号 $(r(u,v),r_u,r_v,n)$。

向下的箭头指到 $r(u^1,u^2)$。

$r_a=\dfrac{\partial r}{\partial u_a}$。

Einstein 求和约定，$\sum a_i b_i=a_i b^i$。

#### 右栏　接第 22 页练习

由 $n_u$ 与 $r_u,r_v$ 也为 $0$，则 $n_u=n_v=0$。

Rem　证明，$v$ 或 $u$ 固定时化为一元。$(u_1,v_1)$，$(u_2,v_2)$。

$f(u_1,v_1)=f(u_2,v_1)=f(u_2,v_2)$ 即可。

$d(r\cdot n)=dr\cdot n+r\cdot dn=dr\cdot n=0$。

$(r\cdot n)$ 是常值，$(r-r_0)\cdot\vec n_0=0$。

（2）proof　任意固定 $u,v$，$\mathrm{II}=c\mathrm I$。

$\Rightarrow dr\cdot(dn+c\,dr)=0$。

$=dr\cdot\bigl((n_u+c\,r_u)\,du+(n_v+c\,r_v)\,dv\bigr)$。

$=dr\cdot\bigl(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+c\,r_v)}_{b}\,dv\bigr)$。两组下画红线，标 $a,b$。

展开得
$$
(r_u\cdot a)\,du^2+(r_u\cdot b+r_v\cdot a)\,du\,dv+(r_v\cdot b)\,dv^2=0.
$$

得 $r_u\cdot a=0,\ r_v\cdot b=0$。

另 $r_u\cdot b=r_u\cdot n_v+c\,r_u\cdot r_v$。

依 $r_u\cdot n_v=r_v\cdot n_u$，

得 $r_u\cdot b=r_v\cdot a$。

得 $r_u\cdot b=0=r_v\cdot a$。

而由 $n\cdot a,\ n\cdot b$ 由计算 $=0$，

得 $a=b=0$。

得 $n_u=-c\,r_u,\quad n_v=-c\,r_v$。

**复核补充（第 23 页）**

**本页复核订正。** 由 \(\mathrm{II}=c\mathrm I\) 得
\[
dr\cdot\bigl((n_u+c r_u)du+(n_v+c r_v)dv\bigr)=0,
\]
两组系数分别为 \(a,b\)；这里第二项含 \(c r_v\)，且外积对象是 \(dr\)，不是 \(dn\)。

## 第 24 页

#### 左栏　矩阵与标架

$C=AB$。

$C^i_j=\displaystyle\sum_{k=1}^n A_{ik}B_{kj}$。

$C^i_j=A^i_kB^k_j$。

哑指标。

$\mathrm I=g_{\alpha\beta}\,du^\alpha du^\beta$。

$\mathrm{II}=b_{\alpha\beta}\,du^\alpha du^\beta$。

$g_{\alpha\beta}$ 有逆矩阵，记为 $g^{\alpha\beta}$。

以 $r_1,r_2,n$ 为基，则可以表示

$$
\frac{\partial r_\alpha}{\partial u^\beta}=\Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n.
$$

$\Gamma^\gamma_{\alpha\beta}r_\gamma$ 下方画线，注「求和」。

$$
\frac{\partial n}{\partial u^\beta}=D^\gamma_\beta r_\gamma+D_\beta\cdot n.
$$

$C_{\alpha\beta}$ 是 $\mathrm{II}$。

$D^\gamma_\beta=-b^\gamma_\beta$；若写成矩阵，则 $D=-G^{-1}B$。

指标，下、上。

#### 左栏下　升降指标

内积 $g_{\alpha\beta}$。

$X=\begin{pmatrix}x_1\\ \vdots\\ x^n\end{pmatrix}=(X^\alpha)$，向量。

指标下降，用度量进行指标下降。

$X_\alpha=g_{\alpha\beta}X^\beta$，下接 $=(X_1\ X_2)$。

用 $g^{\alpha\beta}$ 提升指标。

同时提升 $b_{\alpha\beta\gamma}g^{\beta\xi}g^{\gamma\eta}=b_\alpha{}^{\xi\eta}$。

#### 右栏　接上页练习（2）

再得 $n_{uv}=-(c_vr_u+c\,r_{uv})$，

$n_{vu}=-(c_ur_v+c\,r_{vu})$。

得 $c_vr_u-c_ur_v=0$，

则 $c_u=c_v=0$。

则得 $dn=-c\,dr$，

$d(n+cr)=0$。

$\exists\vec r_0$ s.t. $n+cr=cr_0$。

得 $(r-r_0)=-\dfrac1c n$，

$|r-r_0|=\dfrac1{|c|}$。

#### 右栏下　主曲率与自伴随

主曲率，$k_n$ 的极大、极小值。

补充，自伴随线性变换。

定义，$f,g$ 都是二次型，$f$ 正定。

记 $f$ 为 $\langle\, ,\,\rangle$，$\exists$ 一个 $A$ s.t.

$A$ 是自伴变换，即 $\forall v,w\in V$，$\langle Av,w\rangle=\langle v,Aw\rangle$，

s.t. $g(v,w)=f(Av,w)$。旁列 $v,A,w$。

取一组基 $[e_1,\ldots,e_n]$。

任取 $X=(x_1,\ldots,x_n)$，$Y=(y_1,\ldots,y_n)$。

设 $g=XCY^T$，$f=XBY^T$。

$B$ 正定对称。

$g(v,w)=XCB^{-1}BY=(XCB^{-1})BY$。

$A=CB^{-1}$。

下证 $A$ 是 $f(Av,w)=f(v,Aw)$。

**复核补充（第 24 页）**

**本页复核订正。** 法向导数系数满足 \(D^\gamma_\beta=-b^\gamma_\beta\)，矩阵记号下为 \(D=-G^{-1}B\)；不能把它直接写成 \(\mathrm{II}^{-1}\)。

## 第 25 页

#### 左栏　坐标与指标

坐标上下本质。

Def　内积诱导出 $V$ 到 $V^*$ 的正则同构。

$v\in V$，$g_v(w)=(v,w)$，

$g_v\in V^*$。

$g_{\alpha\beta}$ 指的是

$X^\beta\longrightarrow X_\alpha$，

$\vec v\longrightarrow g_v$，

导出 $V$ 与 $V^*$ 之间对应的坐标表示。

对前文。

回看，指标。

$\Gamma^\gamma_{\alpha\beta}$ 为 $g_{\alpha\beta}$ 的 Christoffel 记号。

#### 左栏下　曲面的唯一性与基本方程

5.2　曲面唯一性定理

下由 $\mathrm I,\mathrm{II}$ 去找唯一曲面。

5.3　曲面论基本方程

$P(x,y),Q(x,y)$，找 $f(x,y)$，

$\dfrac{\partial f}{\partial x}=P,\quad\dfrac{\partial f}{\partial y}=Q$。

需排除有奇点。

复习，Green 公式。

#### 右栏　两型的商

由此对 $\mathrm I(X,Y),\mathrm{II}(X,Y)$，

$\mathrm{II}(v,w)=\mathrm I(Sv,w)$，

$S$ 是自伴的。

$k_n=\dfrac{\mathrm{II}(v,v)}{\mathrm I(v,v)}$。

$S=\mathrm I^{-1}\mathrm{II}$，代表矩阵。

由 $S$ 自伴，$f$ 下 $\exists(v_1,\ldots,v_n)$ 正交归一。

基下写 $\lambda_1,\ldots,\lambda_n$。

s.t. $v=\sum_{i=1}^n x_i v_i$。

有 $f$ 正交归一，即 $f(v_i,v_j)=\delta_{ij}$，

$f(v,v)=\sum_{i=1}^n x_i^2$。

$$
f\left(\sum_{i=1}^n x_iv_i,\sum_{i=1}^n x_iv_i\right)=\sum_{j=1}^n\sum_{i=1}^n x_ix_j f(v_i,v_j)=\sum_{i=1}^n x_i^2.
$$

则 $\dfrac{g(v,v)}{f(v,v)}=\dfrac{f(Av,v)}{f(v,v)}$

$=\dfrac{f(\sum_{i=1}^n\lambda_i x_i v_i,\sum_{i=1}^n x_i v_i)}{\sum x_i^2}$

$=\dfrac{\sum_{i,j}\lambda_i x_i x_j f(v_i,v_j)}{\sum x_i^2}$

$=\dfrac{\sum_{i=1}^n\lambda_i x_i^2}{\sum x_i^2}$。

则 $\max=\lambda_1$。

对应方向是 Pencil $(A,B)$ 的特征值。

$\min=\lambda_n$。

可见 $f$ 在 $v_1,\ldots,v_n$ 下的 $B=I$，为标准正交基。

#### 右栏末　Weingarten 映射

Weigarten 映射

$\mathrm{II}(X,Y)=\mathrm I(W(X),Y)$。

$-\langle r_X,n_Y\rangle=\langle W(r_X),r_Y\rangle=-\langle r_Y,n_X\rangle$。

$\mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle={}$ <span style="color:#c62828">〔原式止于等号〕</span>

**复核补充（第 25 页）**

**本页复核订正。** Rayleigh 商的二次项必须对两个指标求和：\(\sum_{i,j}\lambda_i x_i x_j f(v_i,v_j)\)，在正交特征基下才化为 \(\sum_i\lambda_i x_i^2\)。

## 第 26 页

#### 方程与换基

$$
\frac{\partial y^i}{\partial x^a}=f_a^i(x^1,\ldots,x^m,y^1,\ldots,y^n).
$$

对于基变换，对引入的 $b_\alpha^\beta,\ \Gamma^\sigma_{\alpha\beta},\ C_\alpha^\delta$，如何变？

左边有一个红色空圈。

<span style="color:#c62828">推导</span> $\widetilde\Gamma^\gamma_{\alpha\beta}$。

#### 存在性条件

存在性条件

已知 $r_1,r_2,n_1,n_2$，得 $r$ 与 $n$。

由求导顺序无关。

Riemann 记号，$R^\delta_{\alpha\beta\gamma}$。

则由两个混合偏导相等，

左大括号上列 Gauss 方程，

下列 Codazzi 方程。

条件，要求混合偏导相等，

方程有对称性。

详细推导（一个方向如何化简指标）。

## 第 27 页

#### 左栏　Gauss 定理

$b_{11}b_{22}-(b_{12})^2=R_{1212}=$ 黎曼曲率。

① $R_{\alpha\beta\gamma\delta}$ 的几何意义。

② Gauss 方程几何，内在与外在的关系。

③ $\Gamma^\alpha_{\beta\gamma}$ 的几何。

Gauss 定理

$\det W=(\mathrm I^{-1}\mathrm{II})=k_{\rm gauss}=\dfrac{\det\mathrm{II}}{\det\mathrm I}$。

$k_g=\dfrac{R_{1212}}{\det\mathrm I}$，只依赖第 I 基本形式。

高斯绝妙定理

$k_g$ 是保长变换下的不变量。

正交坐标表示的 $(u,v)$，$R_{1212}={}$。

<span style="color:#c62828">proof〔原等号与证明待续〕</span>

取等温坐标时，$\mathrm I=\lambda^2(du^2+dv^2)$，

$K=-\dfrac{1}{\lambda^2}\left(\dfrac{\partial^2}{\partial u^2}+\dfrac{\partial^2}{\partial v^2}\right)\ln\lambda$。（式末又有一右括号。）

无脐点，曲面是可展的充要条件是 $K\equiv0$。

<span style="color:#c62828">proof　选设</span> $(u,v)$ ……

Cor　（无脐点）$K\equiv0\Longleftrightarrow$ 与平面等距。

但是不等于 $0$ 时，$k_g$ 一样不能有等距。

但若 $k_g$ 一样且是常值下，就可以建立。

#### 右栏　推导活动标架细节

推导活动标架细节

左大括号合并以下两式。

$$
\frac{\partial r_\alpha}{\partial u^\beta}=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}\vec r_\gamma+C_{\alpha\beta}\vec n,
$$

$$
\frac{\partial n}{\partial u^\beta}=\sum_{\gamma=1}^2 D^\gamma_\beta r_\gamma+D_\beta\vec n.
$$

下求 $\Gamma^\gamma_{\alpha\beta}, C_{\alpha\beta},D^\gamma_\beta,D_\beta$。

① 同乘 $\vec n$，则 $C_{\alpha\beta}=\dfrac{\partial r_\alpha}{\partial u^\beta}\cdot\vec n=b_{\alpha\beta}$。

$b_{11}=L=r_{11}\cdot n$。

类似 $M=b_{21}=b_{12}$，$b_{22}=N$；横线是等号而非减号。（两项间是一横。）

得 $\mathrm{II}$。

② $D_\beta=\dfrac{\partial n}{\partial u^\beta}\cdot\vec n=\dfrac{\partial(n\cdot n)}{2\partial u^\beta}=0$。

两中间式下有红线，旁注「配凑技巧」。

$\xi$ 是 $1,2$。

$$
\frac{\partial n}{\partial u^\beta}\cdot\vec r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma\cdot r_\xi.
$$

记 $r_\gamma\cdot r_\xi=g_{\gamma\xi}$ 为第一基本量。

由于 $n\cdot r_\xi=0$，求导，得 $b_{\beta\xi}=-\dfrac{\partial n}{\partial u^\beta}\cdot r_\xi$。

$\sum_{\gamma=1}^2 D^\gamma_\beta g_{\gamma\xi}=-b_{\beta\xi}$。

已知 $\mathrm I,\mathrm{II}$ 时

**复核补充（第 27 页）**

**本页复核订正。** 混合偏导相等给出 \(M=b_{21}=b_{12}\)；原黑线容易被读成减号，但不能由此推出一般曲面的 \(M=0\)。

## 第 28 页

#### 左栏　内在与外在

可以严格证明平面与球面不等距。

用高斯曲率。

外在弯曲，$\mathrm{II}\ne0$。

内在弯曲，与平面不等距。

柱，外在弯曲，内在与平面一样。

用测地线理解

平行移动，

Gauss–Bonnet 公式，

来理解 $k_g$。

$K\equiv0$，分叉上支「内在（平面等距）」，

下支「外在（可展）」。

$K>0$，$K$ 为常值（球面）。

$K<0$，$K$ 为常值（双曲几何）。

右分叉上支「外在，伪球面」，

下支「内在，洛〔DG-028-L〕」。

#### 左栏下　测地线

6.1　测地线

① 测地曲率为 $0$。

② 最短曲线。

③ 切向量沿曲线平行移动。

记曲率。

图中曲面片上有弯曲线经过 $P$，$P$ 向右画短箭头，右下标「切向」。

从 $P$ 竖直向上画 $\vec n$，向右上斜画 $\beta$，两方向之间标角 $\theta$。

![沿曲线的切向、主法向与曲面法向](agents/rebuild-023-030/crops/p028-N-angle-260.jpg)

$k_n=k\cos\theta$。

#### 右栏　续求标架系数

逆矩阵。$g_{\xi a}$，逆是 $g^{\gamma\xi}$。

$$
\sum_{\xi=1}^2g^{\gamma\xi}g_{\xi a}=\sum_{\xi=1}^2g_{\xi a}g^{\gamma\xi}.
$$

将 $D^\gamma_\beta$ 看成矩阵，$b_{\beta\xi}$。

$$
\sum_{\xi=1}^2\left(\sum_{\gamma=1}^2D^\gamma_\beta g_{\gamma\xi}\right)g^{\xi a}=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi a}.
$$

$$
\sum_{\gamma=1}^2D^\gamma_\beta\left(\sum_{\xi=1}^2g_{\gamma\xi}g^{\xi a}\right)=\sum_{\gamma=1}^2D^\gamma_\beta\delta_\gamma^a=D^a_\beta.
$$

$D^a_\beta=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi a}$。

向下箭头旁写「等价于」。

$D^\gamma_\beta=-\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$。

将 $\sum_{\xi=1}^2 b_{\beta\xi}g^{\xi\gamma}$ 记作 $b^\gamma_\beta$。

#### 右栏下　指标

Rem　升降指标。

$G=(g_{ij})$。

$v^1,v^2$。

定义 $w_1,w_2$，$w_i=\sum_{j=1}^2 g_{ij}v^j$。

$v^i$ 由 $(g_{ij})$ 降指标得到 $v_i$。

同样有 $v_1,v_2$，定义 $u^i=\sum_{i=1}^2 g^{ij}v_i$。

依赖于 $g$ 的，记 $v_i^{(g)}$。

则 $\sum_{\xi=1}^2 g^{\xi\gamma}b_{\beta\xi}={}$

「上升的是 $b$ 的求和位置」，

$b^\gamma_\beta$。

**复核补充（第 28 页）**

**本页复核订正。** 降指标时 \(w_i=\sum_jg_{ij}v^j\)，固定的是自由指标 \(i\)，求和指标应为 \(j\)。

## 第 29 页

#### 左栏　测地曲率

取 $k\sin\theta$，测地曲率，内在，定义是外在。

曲面参数 $(u^1,u^2)$。

在正交参数网上。

图中两条近横、两条近竖的弯曲参数线交织，右侧标 $u,v$；粗曲线 $C$ 由左下往右上穿网，在与 $u$ 线交会处画小角。

![坐标网格、曲线及其夹角](agents/rebuild-023-030/crops/p029-grid-and-u-260.jpg)

$\theta(s)$ 是 $C$ 与 $u$ 的夹角。

刘维尔公式

同时有 $u$ 曲线是测地线有

$$
k_{g1}=-\frac{1}{2\sqrt G}\frac{\partial\log E}{\partial v}.
$$

定义 1　$k_g=0\Rightarrow$ 测地线。

等距映射不改变 $\mathrm I$，则直接 $f$ 将测地线 $\Rightarrow$ 测地线。

2　测地线 $\iff$ 主法向量与法向量处处

或是直线（$\vec n=\pm\vec\beta$）。

球上画经纬圈，背后的弧用虚线，球心向右连至球面点并延长。

该点右向有两个同线箭头，标 $\vec n,\beta$，另有向右上的斜箭头。

![球面方向示意](agents/rebuild-023-030/crops/p029-s-curves-full-260.jpg)

经线是测地线，纬线不是。

#### 右栏　由内积反推系数

在一个非正交、会变化的基底里，如何从内积反推系数？

eg. 在 $e_1,e_2$ 不正交，

$v=x^1e_1+x^2e_2$。

若 $e_1,e_2$ 正交，得 $v\cdot e_1=x^1$。

但不正交，得出

$$
\binom{v\cdot e_1}{v\cdot e_2}=\begin{pmatrix}e_1\cdot e_1&e_2\cdot e_1\\ e_1\cdot e_2&e_2\cdot e_2\end{pmatrix}\binom{x^1}{x^2}.
$$

$G=$ Gram 矩阵。

则真实坐标 $=G^{-1}\cdot$ 内积，读取了。

进一步若标架是移动的 $e_1(t),e_2(t)$，

得 $e'_1(t)=A^1_1e_1(t)+A^2_1e_2$。

同样 $e'_1\cdot e_1=A^1_1(e_1\cdot e_1)+A^2_1(e_2\cdot e_1)$，

左括号并列第二式，$e'_1\cdot e_2=A^1_1(e_1\cdot e_2)+A^2_1(e_2\cdot e_2)$。

$$
\binom{e'_1\cdot e_1}{e'_1\cdot e_2}=G\binom{A^1_1}{A^2_1},
$$

$$
\binom{A^1_1}{A^2_1}=G^{-1}\binom{e'_1\cdot e_1}{e'_1\cdot e_2}.
$$

综上就是在已知 $\mathrm I,\mathrm{II}$ 下求 3 个等式未知量的看法，

已知在 $\mathbb R^3$ 下 $(e_1,e_2,e_3)$，$r_\alpha,r_\beta,r_{\alpha\beta},n$ 的坐标。

如求 $D^\gamma_\beta$，用向量 $r_\xi$ 做内积，

由已知 $n_\alpha\cdot r_\xi=-b_{\alpha\xi}$。

**复核补充（第 29 页）**

**本页复核订正。** 测地线判别中的文字应为“主法向量与曲面法向量处处平行，或为直线”；穿孔平面例为 \(\mathbb R^2\setminus\{0\}\)。

## 第 30 页

#### 左栏　测地线方程

由活动标架法，

$u^1,u^2$ 得出 $k\equiv0$。

测地线方程

$$
\frac{d^2u^\gamma}{ds^2}+\Gamma^\gamma_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}=0.
$$

可以！拿平面的直线。

引入参数化为一阶常微分。

微分方程定理。

$$
\frac{dx_i}{dt}=\sum_{j=1}^n a_{ij}(t)x_j.
$$

系数 $\Longleftrightarrow$ 解存在。

而一阶非线性，只有局部存在唯一。

有局部的满足该方程，

得出一条充分短的测地线。

eg 1　$S=\mathbb R^2\setminus\{0\}$。

图中略向右上倾的黑直线穿过左右两个蓝圈，中间空出一个黑圈，圈上方蓝字「不存在」。

![穿孔平面上分置原点两侧的两点](agents/rebuild-023-030/crops/p030-puncture-fig-260.jpg)

#### 右栏　法向导数的分量

得到了
$$
\binom{n_\beta\cdot r_1}{n_\beta\cdot r_2}=\mathrm I\binom{D^1_\beta}{D^2_\beta}=-\binom{b_{\beta1}}{b_{\beta2}}.
$$

$$
\binom{D^1_\beta}{D^2_\beta}=-\mathrm I^{-1}\binom{b_{\beta1}}{b_{\beta2}}.
$$

用直观的理解，上升下降，$\mathrm I^{-1}\binom{b_{11}}{b_{12}}$。

写成指标形式为

$n_\beta\cdot r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta(r_\gamma\cdot r_\xi)$，$\beta$ 固定，

$\xi$ 取 $1,2$。

$$
\binom{n_\beta r_1}{n_\beta r_2}=\begin{pmatrix}r_1\cdot r_1&r_1\cdot r_2\\r_1\cdot r_2&r_2\cdot r_2\end{pmatrix}\binom{D_\beta^1}{D_\beta^2}=-\binom{b_{\beta1}}{b_{\beta2}}.
$$

$$
\binom{D_\beta^1}{D_\beta^2}=-\mathrm I^{-1}\binom{b_{\beta1}}{b_{\beta2}}.
$$

$D_\beta^a=-\sum_{\eta=1}^2 g^{a\eta}b_{\beta\eta}$。

由升降指标，$b_\beta{}^a=D_\beta{}^a$。

$n_\beta=\sum_{a=1}^2 b_\beta{}^a r_a$。

下面推论 $\Gamma_{\alpha\beta}$，

也只用 $g_{\alpha\beta},b_{\xi\eta}$ 表示，

即若并不知道 $r_{\alpha\beta}$ 具体的，

**复核补充（第 30 页）**

**本页复核订正。** 对固定 \(\beta\)，矩阵式统一写成
\(\binom{n_\beta\cdot r_1}{n_\beta\cdot r_2}=I\binom{D^1_\beta}{D^2_\beta}=-\binom{b_{\beta1}}{b_{\beta2}}\)，再由 \(D^\gamma_\beta(r_\gamma\cdot r_\xi)\) 求分量。

## 第 31 页

#### 左栏

**例 2**　无限条测地线。〔球面外轮廓中横画一圈，数条纵弧交于上下两极，下极加粗。〕

**例 3**　〔大圆顶上有两钩，顶点沿圆内短弧向左下画箭头，弧再向下延伸。〕多绕几圈，不一样。

**变分法**　无穷维空间的极值问题。泛函的极值问题。

方向导数、微分。

$$
\left\{\begin{aligned}&\frac{df(x+tv)}{dt}\\&\sum_{i=1}^n\frac{\partial f}{\partial x_i}\cdot v_i.\end{aligned}\right.
$$

方向导数本身不依赖于基。

在 $(f,C^\infty)$ 空间中，对一般泛函 $F(f(x))$，

$$
\left.\frac{dF(f(x)+tu(x))}{dt}\right|_{t=0}.
$$

#### 右栏

**Lemma**　由 Gram 矩阵的导数反推出基底变化系数。

$V$ 是带内积的线性空间，设 $e_1(u),\ldots,e_n(u)$ 线性无关，$u=(u^1,\ldots,u^n)$。

$G_{ij}=e_i\cdot e_j$。已知 $\partial_kG_{ij}=\partial_k(e_i\cdot e_j)$，

且已知 $\partial_j e_i=\partial_i e_j$（对应 $r_{\alpha\beta}=r_{\beta\alpha}$）。

将 $\partial_j e_i\cdot e_k$ 记为 $A(k\ i\ j)$。〔$k,i,j$ 下三箭依次指向 $e_k$、原项、导数，右缘有红色方块。〕

则由对称性，$A_{kij}=A_{kji}$。

$$
A_{kij}=\tfrac12(\partial_jG_{ik}+\partial_iG_{jk}-\partial_kG_{ij}).
$$

$$
\partial_j e_i\cdot e_k=\tfrac12\big[\partial_j(e_i\cdot e_k)+\partial_i(e_j\cdot e_k)-\partial_k(e_i\cdot e_j)\big].
$$

**Proof**　$G_{ik}=e_i\cdot e_k$，

$$
\partial_jG_{ik}=(\partial_j e_i)\cdot e_k+e_i\cdot(\partial_j e_k).
$$

$$
\partial_jG_{ik}=A_{kij}+A_{ikj}\qquad(P=X+Y),
$$

$$
\partial_iG_{jk}=A_{kji}+A_{jki}\qquad(Q=X+Z),
$$

$$
\partial_kG_{ij}=A_{jik}+A_{ijk}\qquad(R=Z+Y).
$$

〔三式字母以红笔叠写。〕由对称性，代入 $X=\tfrac12(P+Q-R)$，得结论。

最后，升降指标。$\displaystyle \partial_j e_i=\sum_{m=1}^n C^m_{ij}e_m$，

$$
A_{kij}=\left(\sum_{m=1}^n C^m_{ij}(e_m\cdot e_k)\right).
$$

## 第 32 页

#### 左栏

$$
F(f,f')\ \Rightarrow\ \left.\frac{dF(f+tu,(f+tu)')}{dt}\right|_{t=0}.
$$

**欧拉–拉格朗日方程**

$$
J[y]=\int_{x_1}^{x_2}L(x,y(x),y'(x))\,dx.
$$

$\eta(x)$ 为扰动，$\varepsilon$。

$y(x_1)=y(x_2)=0$，端点固定，

$\eta(x_1)=\eta(x_2)=0$。

$Y(x)=y(x)+\varepsilon\eta(x)$。

$\left.\dfrac{dJ}{d\varepsilon}\right|_{\varepsilon=0}=0$，临界点，〔沿扰动变量求导〕。

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}\eta+\frac{\partial L}{\partial y'}\eta'\right)dx=0.
$$

〔积分号下双短线接〕$\delta J$，记为一阶变分。

分部积分，得

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)\right)\eta(x)\,dx=0.
$$

对任意满足端点为零的扰动 $\eta$ 使用基本引理（不把 $\eta$ 取成 Euler 算子本身），

得 $\displaystyle\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)=0$。

#### 右栏

$$
A_{kij}=\sum_{m=1}^n C^m_{ij}(e_m\cdot e_k).
$$

$$
\begin{pmatrix}A_{ij1}\\A_{ij2}\\\vdots\\A_{ijn}\end{pmatrix}=G\begin{pmatrix}C^1_{ij}\\C^2_{ij}\\\vdots\\C^n_{ij}\end{pmatrix}.
$$

$$
\begin{pmatrix}C^1_{ij}\\\vdots\\C^n_{ij}\end{pmatrix}=G^{-1}\begin{pmatrix}A_{ij1}\\\vdots\\A_{ijn}\end{pmatrix}.
$$

$$
C^m_{ij}=\sum_{\eta=1}^n g^{m\eta}A_{ij\eta}.
$$

**Gauss-C 方程的完整推导**

以纯矩阵推导。

再讲指标下降。

$1^\circ$ 向量的升标，$V^\alpha$（$\alpha=1,2$）。

$$
\binom{V_1}{V_2}=G\binom{V^1}{V^2}.
$$

$\displaystyle V_1=\sum_{\alpha=1}^2 g_{1\eta}V^\eta$，

即 $\displaystyle V_\alpha=\sum_{\eta=1}^2g_{\alpha\eta}V^\eta$。

对 $V_\alpha$，$\displaystyle\binom{V^1}{V^2}=G^{-1}\binom{V_1}{V_2}$。

$\displaystyle V^1=\sum_{\eta=1}^2 g^{1\eta}V_\eta$，

即 $\displaystyle V^\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta$。

**复核补充（第 32 页）**

**本页复核订正。** 端点条件是 \(y(x_1)=y(x_2)=0\)，分部积分后的 Euler 项含 \(\partial L/\partial y'\)；应对任意端点为零的扰动使用基本引理。

## 第 33 页

#### 左栏

**应用到测地线**

曲面上 $r(u^1,u^2)$，$u^i(s)$ 为一个曲线。

对一族曲线，$[a,b]\times(-\varepsilon,\varepsilon)$〔右端上标注 $t$〕，

$u^\alpha(s,t)$，同样有

$$
L(c)=\int_a^b\sqrt{\sum g_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}}\,ds.
$$

$u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$。

$V^\alpha$ 是 $s$ 的向量场。

直接套方程。

得第一变分为〔末尾交叉覆笔，按驻定条件读为零〕，

$$
\frac{d^2u^\beta}{ds^2}+\Gamma^\beta_{\gamma\delta}\frac{du^\gamma}{ds}\frac{du^\delta}{ds}=0.
$$

得出，测地线是最短线的必要不充分条件。

Frechet 导数〔下记“强导”〕。

Gateaux 导数〔下记“弱导数”〕。

#### 右栏

**2．对矩阵**　实际上是固定一个，升一个。

如 $\displaystyle (b_{\alpha\beta})=\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}$。

若要升第一个，就是 $b^\delta{}_\beta$。

$$
\begin{pmatrix}b^1{}_1&b^1{}_2\\ b^2{}_1&b^2{}_2\end{pmatrix}=G^{-1}\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}.
$$

对列向量改变的，所以 $\binom{b_{11}}{b_{21}}$ 右边是固定。

$G^{-1}\binom{b_{11}}{b_{21}}$，升动的那个。

$\displaystyle b^2{}_1=\sum_{\eta=1}^2g^{2\eta}b_{\eta1}$。

$\displaystyle b^\delta{}_\beta=\sum_{\eta=1}^2g^{\delta\eta}b_{\eta\beta}$，对固定 $\beta$。

对第二个指标 $b_\alpha{}^\delta$，

固定 $\alpha$，$(b_{\alpha1}\ b_{\alpha2})$，

做升指标，行向量。

$$
(V_1\ V_2)G^{-1}=(V^1\ V^2).
$$

$\displaystyle\sum_{\eta=1}^2 V_\eta g^{\eta1}=V^1$。

$\displaystyle\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta1}=b_\alpha{}^1$。

$\displaystyle\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta\beta}=b_\alpha{}^\beta$。

**复核补充（第 33 页）**

**本页复核订正。** 变分族为 \(u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)\)，而升指标的矩阵关系应保持 \((V^1,V^2)^T=G^{-1}(V_1,V_2)^T\)。

## 第 34 页

#### 左栏

**极小曲面方程**

〔图为四条弧围出的曲面片，左上、左下、下方和右上各有一尖角，下边向上凹，右边向左凹。〕

$z=u(x,y)$ 是一个曲面。

$$
A(u)=\iint_\Omega\sqrt{1+u_x^2+u_y^2}\,dx\,dy.
$$

若 $u$ 是一个极小曲面，且 $\partial\Omega=L$ 是不变，

$u_\varepsilon(x,y)=u(x,y)+\varepsilon\eta(x,y)$，

$\eta(\partial\Omega)=0$。

高维的分部积分 <span style="color:#c62828">（补）</span>

得

$$
(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0.
$$

与平均曲率的关系，$\Longleftrightarrow H=0$。

★ 变分法，研究高斯曲率。

取 $g_0$ 是度量。

$g=e^{2u}g_0$，〔由 $e^{2u}$ 斜箭指“共形因子”〕。

要求 $k$ 是常数，$\Rightarrow\ \Delta_0u-k_0+\lambda e^{2u}=0$。

得出方程，为临界的，可以得出利维尔泛函。

#### 右栏

**对矩阵的指标，升 1、2**

$b_{\alpha\beta}\nearrow\ \displaystyle b^\delta{}_\beta=\sum_{\eta=1}^2 g^{\delta\eta}b_{\eta\beta}$。

$\phantom{b_{\alpha\beta}}\searrow\ \displaystyle b_\alpha{}^\delta=\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta\delta}$。

〔蓝笔〕写对顺序再使升降。

升两个指标，$b^{uv}$，可以分别升。

$$
(b^{uv})=G^{-1}\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}G^{-1}.
$$

如 $\displaystyle b^{21}=G^{-1} b_2{}^1=\sum_{\eta=1}^2g^{2\eta}b_\eta{}^1$，

$\displaystyle=\sum_{\eta=1}^2g^{2\eta}b_\eta{}^1$。

$\displaystyle b_\eta{}^1=b_{\eta1}\cdot G^{-1}=\sum_{\xi=1}^2 b_{\eta\xi}g^{\xi1}$。

$$
b^{21}=\sum_{\eta=1}^2g^{2\eta}\sum_{\xi=1}^2b_{\eta\xi}g^{\xi1}
$$

$$
=\sum_{\eta=1}^2\sum_{\xi=1}^2 g^{2\eta}b_{\eta\xi}g^{\xi1}.
$$

则 $\displaystyle b^{uv}=\sum_{\eta,\xi=1}^2(g^{u\eta}b_{\eta\xi}g^{\xi v})$。

同样两个下降，$\displaystyle b_{uv}=\sum g_{u\eta}b^{\eta\xi}g_{\xi v}$。

## 第 35 页

#### 左栏

**描述力学**

$$
F(t,x,x')=m\frac{d^2x}{dt^2}.
$$

初值 $\begin{cases}\dot x(0)=x_0,\\x(0)=y_0.\end{cases}$

**拉格朗日表述**

〔左点 $p$、右点 $q$ 之间有上下两条弧线，下弧旁标 $x_i(t)$。〕

$$
J(x)=\int L(t,x,x')\,dt.
$$

〔积分式下方左箭向下，右箭从“牛二”上方向上指回积分式。〕

$$
mx''=-\nabla V=F\quad\text{（保守力）}.
$$

**例 2　麦克斯韦方程**

$E$ 电场，$B$ 磁场。

$E_i=E_i(t,x,y,z)$，

$B_j=B_j(t,x,y,z)$。

$$

\nabla\cdot E=\frac{\rho}{\varepsilon_0},
$$

$$

\nabla\times B=\mu_0j+\frac1{c^2}\frac{\partial E}{\partial t},
$$

$$

\nabla\cdot B=0\quad\text{（原稿此处停笔，按 Maxwell 标准式补全）}
$$

$$

\nabla\times E+\frac{\partial B}{\partial t}=0.
$$

#### 右栏

固定 $F=(r_1,r_2,n)$。

$$
\partial_\beta r_\alpha=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
$$

$$
\partial_\beta n=-\sum_{\gamma=1}^2 b^\gamma{}_\beta r_\gamma.
$$

$\partial_\beta F=FA_\beta$，

$$
A_\beta=\begin{pmatrix}C_\beta&-P_\beta\\q_\beta^T&0\end{pmatrix}.
$$

$\partial_\beta F=FA_\beta$。

对可微矩阵有 $\partial_\gamma\partial_\beta=\partial_\beta\partial_\gamma$（对矩阵）。

$$
\partial_\gamma A_\beta+A_\gamma A_\beta=\partial_\beta A_\gamma+A_\beta A_\gamma.
$$

$$
A_\gamma=\begin{pmatrix}C_\gamma&-P_\gamma\\q_\gamma^T&0\end{pmatrix},
$$

$$
A_\beta=\begin{pmatrix}C_\beta&-P_\beta\\q_\beta^T&0\end{pmatrix}.
$$

$C_\beta=(\Gamma^\gamma_{\alpha\beta})$，

$q_\beta=\binom{b_{1\beta}}{b_{2\beta}}$，

$P_\beta=\binom{b^1{}_\beta}{b^2{}_\beta}$，由 $b_{1\beta}$ 与 $b_{2\beta}$ 下降指标求得。

代入就有 Gauss 方程矩阵版。

$$
\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma=P_\gamma q_\beta^T-P_\beta q_\gamma^T.
$$

是个 $2\times 2$ 的矩阵。

**复核补充（第 35 页）**

**本页复核订正。** 牛顿项是 \(F=m\,d^2x/dt^2\)。Maxwell 的第三式原板书停在 \(\nabla\cdot B\)，学习稿注明按标准式补为 \(\nabla\cdot B=0\)。

## 第 36 页

#### 左栏

**$\Gamma^\gamma_{\alpha\beta}$ 的物理意义**

〔圆内画一条下凹弧线，一条双向斜箭穿过圆的右上边界，向右上和左下分别伸出。〕$F$，受力沿法线方向。

或是内蕴二维不受力。

$$
F=m\vec a=m\frac{d^2r}{dt^2}.
$$

$F\perp\vec v$，$F\cdot\vec v=0$。

$(v^2)'=0$。

得 $|\vec v|=a$，此时 $t$ 与 $s$ 成比例。

$s=at$，由 Frenet，〔有下箭〕

则 $r''(t)$ 是主法向量，且 $F$ 是法向量。

Rem（是运动，有初速度）。

$m\vec a=F$。

$$
\frac Fm=-\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'.
$$

〔旁记〕背后是所受外力。

$\Gamma^\gamma_{\alpha\beta}\ne0$ 只表示坐标表达中的等效惯性项可能出现；它不等价于存在真实外力（例如平面极坐标中 $\Gamma\ne0$ 仍可无外力）。

#### 右栏

$$
\begin{pmatrix}\Gamma^1_{1\beta}&\Gamma^1_{2\beta}\\\Gamma^2_{1\beta}&\Gamma^2_{2\beta}\end{pmatrix}.
$$

看 $(11)$ 元素。

$$
\frac{\partial\Gamma^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\sum_{\eta=1}^2\Gamma^1_{\eta\gamma}\Gamma^\eta_{1\beta}
$$

$$
-\sum_{\eta=1}^2\Gamma^1_{\eta\beta}\Gamma^\eta_{1\gamma}.
$$

$$
\frac{\partial\Gamma^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\Gamma^1_{1\gamma}\Gamma^1_{1\beta}+\Gamma^1_{2\gamma}\Gamma^2_{1\beta}
$$

$$
-\Gamma^1_{1\beta}\Gamma^1_{1\gamma}-\Gamma^1_{2\beta}\Gamma^2_{1\gamma}
$$

$$
=R^1{}_{1\beta\gamma}.
$$

右边 $\displaystyle(P_\gamma q_\beta^T)_{11}-(P_\beta q_\gamma^T)_{11}$

$$
=b^1{}_\gamma b_{1\beta}-b_{1\gamma}b^1{}_\beta.
$$

下降 $\displaystyle\sum g^{1\eta}(b^\eta{}_\gamma b_{1\beta}-b^\eta{}_\beta b_{1\gamma})=b_{1\gamma}b_{1\beta}-b\ldots$〔纸边截断〕。

直接对 $R^1{}_{1\beta\gamma}$ 下降。

$R^1{}_{1\beta\gamma}$ 是 $r_1$ 方向分量，约定下降指标。

$$
\sum_{\eta=1}^2g_{1\eta}R^\eta{}_{1\beta\gamma}=R_{11\beta\gamma}.
$$

是矩阵 $K=GR^1{}_{1\beta\gamma}$ 中的 $(\delta,\alpha)$ 元，是反一下的。

**复核补充（第 36 页）**

**本页复核订正。** 曲率矩阵偏导中的字形是 Christoffel 符号：\(\partial\Gamma^1_{1\beta}/\partial u^\gamma\) 与 \(\partial\Gamma^1_{2\gamma}/\partial u^\beta\)，不是 \(F^1_{1\beta}\) 或 \(F^1_{2\gamma}\)。

## 第 37 页

#### 左栏

以 ① 二维空间看（内蕴弯曲），不受外力，反之是测地线，非直线。

② 二维当为欧氏平面，走一条非直线，

受外力 $F=\left(-m\sum\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'\right)$。

〔“外力”下有一箭头向左下指向“误以为。”〕

该力与 $m$ 无关，$\dfrac F{m_1}$ 与 $\dfrac F{m_2}$ 一样。

$g$ 引力质量 $m$，$a$ 是惯性质量。

$n$ 维测地线，即将 $\alpha,\beta,\gamma$ 换成 $1$ 至 $n$。

**$n$ 维闵可夫斯基空间**　$\mathbb R^n+$ 原点可移 $+$ 度量，

$$
\begin{pmatrix}-1&&&\\&1&&\\&&\ddots&\\&&&1\end{pmatrix}.
$$

〔左缘残式，续 p036 右栏〕$\,{}_{\beta}b_{1\gamma}$。

两向量，$(v-w)^T A(v-w)$，时空距离

$$
=-t^2+\sum_{i=1}^3 x_i^2.
$$

世界线 $(t,x(t),y(t),z(t))$。

位矢 $(t,a_1t,a_2t,a_3t)$。

若 $-t^2+\sum_{i=1}^3 x_i^2=0$，

若时空距离平方 $0=$〔疑 DG37a，斜长笔后接 $t$〕$\ \Rightarrow v=1$。

#### 右栏

$(\beta,\gamma)$ 是指〔句到此〕。

$(\delta,\alpha)$ 是曲率矩阵的坐标。

**解的充分性**

**1．特殊的 PDE 解法**

$$
\begin{cases}\dfrac{\partial Y}{\partial t}=A(t,s)Y,\\[4pt]\dfrac{\partial Y}{\partial s}=B(t,s)Y.\end{cases}
$$

$Y(t,s)\in\mathbb R^m$。

〔曲面片内两族弯曲网线，上行箭旁有 $s$，右行箭所在网线附近有 $t$。〕

固定 $s_0\ \Rightarrow\ \dfrac{dY}{dt}=A(t,s_0)Y$，

给定 $Y(t_0,s_0)=P_0$，

由 ODE 法解出 $Y(t,s_0)$，用处是下〔接 p038 左缘“步初值”〕。

对每一个固定的 $t$ 以 $Y(t,s_0)$ 为初值，

由 $B(t,s)$ 解出 $Y(t,s)$。

按各页栏序录入。〔图〕、〔边〕、〔承〕标示图像、边注与接缝，〔据文〕标示以邻行恢复的读法。图中重叠或极淡处保留局部图依据。

**复核补充（第 37 页）**

**本页复核订正。** \(\Gamma\ne0\) 是坐标表达中的等效惯性项提示，不是“存在真实外力”的充要条件；真实受力还要结合运动方程和坐标选择判断。

## 第 38 页

#### 左栏　光速与图

以 $C_{\text{光}}=1$。是推基，光速不变原理。洛仑兹度量，内蕴的度量。

〔图〕两条长曲线相交，由交点向上标 $X_u$，向右下标 $X_v$ 并划线，另有右上箭头。下部同一长线旁套画多圈，旁写 $(f\cos\theta,f\sin\theta,u)$〔据文〕，右上另有极淡的两行数字样笔迹。下图两条弯线旁有向右延展的轮廓，由交点向右上作一条黑直线。〔边〕左下短横，纸边“步初值”〔首字有缺，承上页右下“用处是下”〕。

#### 右栏　解的完备性续

〔承第 37 页右下〕

$$
F(t,s)=Y_t-A(t,s)Y.
$$

〔下箭头〕由第二步，$\forall$ 固定 $t$ 解的。

$$
F(t,s_0)=Y_t(t,s_0)-A(t,s_0)Y(t,s_0)=0.
$$

而这是系统相容性条件，由定义得出，是

$$
A_s-B_t+AB-BA=0.
$$

代入得 $F_s=BF\Rightarrow$ 有一个 $F=0$ 解。$F(t,s_0)=0$。

路线

1. 固定 $s=s_0$ 得 $Y(t,s_0)$，对这一个 $s$ 成立。
2. $\forall t\in\Omega$，以初值 $Y(t,s_0)$ 得 $Y(t,s)$，在 $t,s\in\widetilde\Omega$ 成立。〔图〕一条横基线右标 $s_0$，从六处各作向上箭头。
3. 验证满足方程 $Y_t$ 与 $Y_s$。对 $Y_s$，由 $Y_s=BY$ 得出，在 $\forall t\in S$〔原笔似 $S$〕。则两步。
4. 对 $Y_t=AY$，只有当 $s=s_0$ 成立。下将 $s_0$ 拓展到 $s$ 上。
5. 由相容性，$E_s=QS$，$E_s(t,s_0)=0$〔原记号形如是〕。
6. 由唯一性可以拓展。

因为只给了一个初值，只能从 $s_0$ 开始！

## 第 39 页

#### 左栏　与测地线有关的坐标系

〔图〕两族弯曲的坐标线，交会处成排标直角。箭头指向 $\Sigma$，测地线。$\Sigma_1$（不一定）。

$$
C:\begin{cases}u(s)\\v(s)\end{cases}
\qquad I=E\,du^2+G\,dv^2.
$$

（与 $u$ 的夹角 $\theta$，可算 $k_{C,\text{测地}}$ 的表达。）得

$$
k_{ug}=0=-\frac{1}{2\sqrt G}\frac{\partial\ln E}{\partial v}.
$$

$\Downarrow$ $E$ 与 $u$ 有关，故 $E(u)$。

将 $E$ 单位化，$d\widetilde u=\sqrt{E(u)}\,du$。

$$
\widetilde u=\int_{u_0}^u\sqrt{E(u)}\,du,\qquad \widetilde v=v,
$$
$$
I=d\widetilde u^2+\widetilde G(\widetilde u,\widetilde v)\,d\widetilde v^2.
$$

可得 Cor.　$\Sigma_1$ 中任两条截出弧长〔据图补读〕。

〔图〕两条近竖线属 $\Sigma_1$，左侧 $u=u_2$、右侧 $u_1=u$ 各用箭头标出。两条横线属 $\Sigma$，上、下向下标 $v_1,v_1'$。两段弧分别由花括号标 $L_1,L_2$。

$$
L_1=L_2,\qquad
\left.\int_{u_2}^{u_1}\sqrt I\right|_{\widetilde v=v_0}=u_2-u_1.
$$

#### 右栏　正交参数下的活动标架

$(\Gamma_{\xi\alpha\beta})\Rightarrow$ 固定 $\alpha\beta$。

$$
\begin{pmatrix}\Gamma^1_{\alpha\beta}\\ \Gamma^2_{\alpha\beta}\end{pmatrix}
=\begin{pmatrix}\Gamma_{1\alpha\beta}\\ \Gamma_{2\alpha\beta}\end{pmatrix}G^{-1},
\qquad
\Gamma^\xi_{\alpha\beta}=\sum_{\eta=1}^2\Gamma_{\eta\alpha\beta}g^{\eta\xi}.
$$

如有 $\Gamma^1_{11}=\dfrac1E\cdot\dfrac12E_u=\dfrac12\dfrac{\partial\log E}{\partial u}$。

$$
K=-\frac1{\sqrt{EG}}\left[
\left(\frac{(\sqrt E)_v}{\sqrt G}\right)_v+
\left(\frac{(\sqrt G)_u}{\sqrt E}\right)_u
\right].
$$

在曲线上取〔据文〕

$$
X\begin{cases}
\vec e_1=\dfrac{dr}{ds},\\
\vec e_2=e_3\times e_1,\\
e_3=\vec n(s).
\end{cases}
\qquad \vec X'(s)=A X(s),
$$
$$
A=\begin{pmatrix}0&k_g&k_n\\-k_g&0&\tau_0\\-k_n&-\tau_n&0\end{pmatrix}.
$$

〔原矩阵第二、三行的挠率下标分别形似 $0,n$。〕

## 第 40 页

#### 左栏　最短线与测地线

最短线不一定存在。

〔图〕一条黑直线上挖去一小圆点。其左右各有红点，上、下两条红弧分别绕过空点，连接这两个端点。

变分法，最短线 $\Rightarrow$ 测地线〔箭下补“存在”〕。

测地线（短）$\Rightarrow$ 最短线。

〔图〕$\Sigma$ 中由 $p$ 向右上到 $q$，下方粗弧 $C$ 旁记 $k_g=0$、$\widetilde v=0$，其上画稍弯曲的 $\widetilde C$，上下另有数条同向细线。

嵌入一个覆盖区域 $D$ 的 $\Sigma$ 测地线族，则 $pq$ 是最短线。

$$
\widetilde C:\begin{cases}\widetilde u(t)\\\widetilde v(t)\end{cases},
\qquad L(\widetilde C)=\int_p^q\left.\sqrt I\right|_{\widetilde C}\,dt.
$$

$\widetilde G_t>0$，分析。

$$
L(\widetilde C)\geq\int_0^\ell\left|\frac{du}{dt}\right|dt\geq L=C_{\text{测地}}.
$$

这是证明平面上直线最短。

#### 右栏　曲率、挠率与测地线方程

对 $k_n=\dfrac{de_1(s)}{ds}\cdot e_3=\dfrac{d^2r(s)}{ds^2}\cdot\vec n(s)=d^2r\cdot n$，是法曲率。

$k_g$ 为测地曲率，$\tau_g$ 为测地挠率。

$$
k_g=(r'(s),r''(s),\vec n(s)),\qquad
\tau_g=(r'(s),\vec n(s),\vec n'(s)).
$$

〔原红星及红字〕Rem. 正交等温参数下的测地线方程计算。

$$
r=(x^1,x^2),\quad (x^1(s),x^2(s))=\widetilde r(s),
$$
$$
(x^\gamma)''+\Gamma^\gamma_{ij}(x^i)'(x^j)'=0.
$$

$s$ 是弧长参量。

例 1　$I=v^2du^2+c^2dv^2$。

算 $g_{11}=v^2,\ g_{22}=c^2,\ g_{12}=0$，

$$
\Gamma^1_{12}=\sum_{\eta=1}^2g^{1\eta}\Gamma_{\eta12},
\qquad
\Gamma_{\eta12}=\frac12\left(
\frac{\partial g_{\eta1}}{\partial u^2}+
\frac{\partial g_{\eta2}}{\partial u^1}-
\frac{\partial g_{12}}{\partial u^\eta}
\right).
$$

## 第 41 页

#### 左栏　测地平行坐标系

一般区域 $D$ 不一定存在。足够小，可以。

测地平行坐标系。充分小邻域内，$k_g=0$。

〔图〕沿长曲线画一列向右的短弧，跨过旁边两根弧。根部有点，纵向标 $\Sigma_1$，横箭头旁标 $\Sigma$。局部存在，$\Sigma$ 作到真正的测地线族。两两正交就得到坐标系了。

$\Sigma$ 是测地线族。$\widetilde u=0$ 处，换元 $G(0,\widetilde v)=1$。

$$
G_u(0,v)=0.
$$

是有，一个点 $p$ 充分小邻域内，$p$ 对应 $u=0,\ v=0$，

$$
I=du^2+G(u,v)dv^2,\qquad
G(0,v)=1,\quad G_u(0,v)=0.
$$

〔第二次下标据文。由导数条件向上画箭头〕$u=0$ 轴是测地。

常曲率曲面。$K_{\rm Gauss}=0$ 加上测地平行坐标系下，$\swarrow$

$$
K=-\frac1{\sqrt G}(\sqrt G)_{uu}.
$$

#### 右栏　例 1 续

此处 $\dfrac{\partial g_{11}}{\partial u}=0$，$\dfrac{\partial g_{11}}{\partial v}=2v$，其余为 $0$。

$$
\Gamma^1_{12}=g^{1\eta}\Gamma_{\eta12},\qquad
\Gamma_{\eta12}=\frac12\left(
\frac{\partial g_{1\eta}}{\partial u^2}+
\frac{\partial g_{2\eta}}{\partial u^1}-
\frac{\partial g_{12}}{\partial u^\eta}
\right),
$$
$$
\Gamma_{112}=\frac12(2v)=v,\qquad
g^{11}=\frac1{v^2},\qquad \Gamma^1_{12}=\frac1v.
$$

由低指标对称，$\Gamma^1_{21}=\dfrac1v$。

$$
\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11},\qquad
\Gamma_{\eta11}=\frac12\left(
\frac{\partial g_{1\eta}}{\partial u^1}+
\frac{\partial g_{1\eta}}{\partial u^1}-
\frac{\partial g_{11}}{\partial u^\eta}
\right).
$$

$\eta=2$，

$$
\Gamma_{211}=\frac12\times(-2v)=-v,\qquad
\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}=\frac1{c^2}(-v)=-\frac v{c^2}.
$$

〔原红字〕Rem. 记忆 $ds^2=E\,du^2+G\,dv^2$，

$$
\Gamma^1_{12}=\frac{E_v}{2E},\qquad
\Gamma^2_{11}=-\frac{E_v}{2G}.
$$

〔红字指标据上方同两项恢复。〕

**复核补充（第 41 页）**

**本页复核订正。** 计算应保留被求和的分量：\(\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}=-v/c^2\)。

## 第 42 页

#### 左栏　常曲率曲面续

得 $(\sqrt G)_{uu}+K\sqrt G=0$。

解 $u$ 的线性微分方程，用特征方程代算，得 $\sqrt G$ 的表达式，代入初始条件，确认参数。

有 $I$ 三种〔负曲率的根号据文〕

$$
I=\begin{cases}
du^2+\cos^2(\sqrt K\,u)\,dv^2,&K>0,\\
du^2+dv^2,&K=0,\\
du^2+\cosh^2(\sqrt{-K}\,u)\,dv^2,&K<0.
\end{cases}
$$

有常高斯曲率的任意曲面在局部上能保长映射。

#### 左栏　法坐标系

normal coordinate

指数映射 $\exp_p:T_pS\to S$。

$\forall p$，〔图〕一段弯曲弧下记 $p$，上记 $\gamma(s)$，唯一测地线。

$$
\gamma(s)=\gamma(s,v),\qquad v=\gamma'(0).
$$

固定 $v$，

$$
\gamma(\lambda t;v)=\gamma(t;\lambda v).
$$

可以定义 $\exp_p(v)=\gamma(1;v)$。

〔图〕曲面片内从 $p$ 分两路，一支箭头斜向右上标 $v$，一支沿曲面向右标 $\gamma(1)$。

#### 右栏　例 1 续及可展曲面

代入

$$
\begin{cases}
u''+\dfrac{2v'}v u'=0\ \Rightarrow\ (u'v^2)'=0,\\
v''-\dfrac{v}{c^2}(u')^2=0.
\end{cases}
$$

2. 可展曲面，将直线还原。

如 $I=v^2du^2+c^2dv^2$。$\rho=cv,\ \theta=\dfrac uc$，变换

$$
d\rho^2+\rho^2d\theta^2,\qquad \theta\in[0,2\pi/c).
$$

$u$ 对应的角度 $[0,2\pi)$。

对一般的 $Ax+By+C=0$，

$$
A\rho\cos\theta+B\rho\sin\theta+C=0,\qquad
\rho\sin(\theta-\theta_0)=p.
$$

表示极坐标的。〔下箭头〕回去后参数限制，$v\sin(\dfrac uc+C_1)-C_2$。

$$
L=v\sin\left(\frac uc+C_1\right)=C_2.
$$

$r\circ L=\widetilde r$ 是测地线。

3. 等温坐标

$$
ds^2=\lambda(u,v)(du^2+dv^2).
$$

## 第 43 页

#### 左栏　指数映射与法坐标

所有方向参数均变为 $1$。

〔图〕上方斜平面 $T_pS$ 内有一实点，点外围一不规则波浪状轮廓。由此斜向左下作箭头，写 $\exp$，再一个向左下的箭头。下方画弯曲面片，里面一圈小轮廓，中央向外作多条辐线。

切空间上 $(v^1,v^2)$。

〔图〕从 $p$ 引出两弧，上弧斜向右上止于一点，旁记 $\exp(v_2)$，下弧向右下至另一点，旁记 $\exp v_1$。

〔图，原红黑两色〕左上有红色平面网格，四纵三横，内加一直角与右箭头。下方黑线勾球和弧线，上部叠画红色弯曲网格，箭头沿横弧向右，另沿中央纵弧向下和右缘斜向下。

法坐标下，经过 $p$ 点的参数线。测地线是 $t$ 线性函数。因为 $\exp$，用定义域里的标记测地线。

还可以 $\Gamma^\alpha_{\beta\gamma}(p)=0$。

将 $I=\underline{1}$，归零后〔末短语近读，见局部图〕。

#### 右栏　求和

注意，测地线

$$
(x^\alpha)''+\Gamma^\alpha_{ij}(x^i)'(x^j)'=0.
$$

是求和。

$$
(u^1)''+\Gamma^1_{11}((u^1)')^2+2\Gamma^1_{12}(u^1)'(u^2)'+\Gamma^1_{22}((u^2)')^2
$$
$$
(u^2)''+\Gamma^2_{11}((u^1)')^2+2\Gamma^2_{12}(u^1)'(u^2)'+\Gamma^2_{22}((u^2)')^2
$$

〔展开行指标沿首式排齐。第二行混合项上标形似 $1$。两行末未见等号。〕

**复核补充（第 43 页）**

**本页复核订正。** 第二条测地线分量方程的混合项是 \(2\Gamma^2_{12}(u^1)'(u^2)'\)，上标必须与该方程的左端一致。

## 第 44 页

#### 左栏　法坐标续与测地极坐标

则 $\forall p$，从法坐标之下，度量的二阶导有几何意义。

测地极坐标。仍从 $\exp$ 来。

$$
v^1=s\cos\theta,\qquad v^2=s\sin\theta.
$$

球面坐标

1. 标准球坐标（测地极坐标）
2. 测地平行坐标
3. 球极投影的等温坐标
4. 其他

测地圆。$T_p\Sigma\to$ 中圆 $\to$ 由 $\exp$ 过去的测地圆。

〔图〕斜置的不规则闭合轮廓，右下有一处凹入，内有五条细线在近中心处交叉，右上两线之间标 $s$。

测地圆和 $s$ 测地线正交。

## 第 45 页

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

## 第 46 页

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

---


**本页复核订正。** 在竖直线 \(z=x_0+it\) 上，\(ds=|dt|/t\)，所以从高度 \(1\) 到 \(\varepsilon\) 的长度为
\(\int_\varepsilon^1dt/t=-\log\varepsilon\to\infty\)。单位圆盘模型的度量应写
\(ds^2=4(dx^2+dy^2)/(1-|w|^2)^2=4|dw|^2/(1-|w|^2)^2\)，从而 \(ds=2|dw|/(1-|w|^2)\)。

**复核补充（第 46 页）**

**本页复核订正。** 在竖直线 \(z=x_0+it\) 上，\(ds=|dt|/t\)，所以从高度 \(1\) 到 \(\varepsilon\) 的长度为
\(\int_\varepsilon^1dt/t=-\log\varepsilon\to\infty\)。单位圆盘模型的度量应写
\(ds^2=4(dx^2+dy^2)/(1-|w|^2)^2=4|dw|^2/(1-|w|^2)^2\)，从而 \(ds=2|dw|/(1-|w|^2)\)。

## 第 47 页

**两个模型的测地线可以双向无限延长。**

### ① 上半面

![上半面坐标图及红色发散积分](evidence/p0047-red-integral-660.png)

图中红字写有 \(L=\infty\)，并在竖轴右上写
\(\displaystyle \int_0^1\sqrt{\mathrm I}=\int_0^1\frac1y\)，右下另写
\(\displaystyle\int_1^\infty\frac1y\)。

### 希尔伯特定理

\(E^3\) 中不存在完备的第一基本形式为双曲度量的曲面。

从公理意义下，双曲几何：

- 直线——测地线；
- 第 5 公设失效。

### 洛伦兹模型（外在）

\(M^3\) 中存在完备、\(\mathrm I\) 为双曲度量的曲面。

单叶双曲面（类似于 \(\mathbb R^3\) 中球面）。

在 \(\mathbb R^3\) 上加矩阵
\(\displaystyle\begin{pmatrix}-1&&\\&1&\\&&1\end{pmatrix}\) 所给的外在度量下，页底画出 \(t\) 轴和 \(R^2\) 平面示意图。

## 第 48 页

\[
 ds^2=dx^2+dy^2-dt^2.
\]

长度定义为
\[
 \langle X,X\rangle=x^2+y^2-t^2.
\]

同样从嵌入推广过来。

\[
 H^2=\{(x,y,t)\in\mathbb R^{2,1}\mid x^2+y^2-t^2=-1,\ t>0\}.
\]

从解析几何的角度看，图旁标出 \(H^2_{\mathrm{gauss}}=-1\)。

![洛伦兹模型的上叶与曲率标注](evidence/p0048-metric-660.png)

**参数化：**
\[
(x,y,t)=(\sinh\rho\cos\theta,\sinh\rho\sin\theta,\cosh\rho).
\]

\[
 ds^2=d\rho^2+\sinh^2\rho\,d\theta^2.
\]

这是双曲度量的测地极坐标。

**构造映射到单位圆盘。**

![上叶投影到单位圆盘的示意图](evidence/p0048-map-660.png)

图旁写出
\[
(x,y,t)\longmapsto\left(\frac{x}{1+t},\frac{y}{1+t}\right).
\]

## 第 49 页

所以模型完备。

**平行移动**

切向量是可平行移动的。

“内蕴定义的平行移动”。

外在定义：\(X(u^1,u^2)\) 是 \(S\) 上的切向量场。

\[
 X(u^1,u^2)=\sum_{\alpha=1}^2X^\alpha r_\alpha.
\]

\[
 dX(u^1,u^2)=\sum_{\alpha=1}^2\bigl(dX^\alpha\,r_\alpha+X^\alpha\,dr_\alpha\bigr).
\]

代入前式，得到切向和法向两部分
\[
\sum_{\alpha=1}^2\left(dX^\alpha+\sum_{\beta,\gamma=1}^2X^\beta\Gamma^\alpha_{\beta\gamma}\,du^\gamma\right)r_\alpha
+\sum_{\alpha,\beta=1}^2X^\alpha\,du^\beta\,b_{\alpha\beta}\,\vec n.
\]

左边括号项下有红色波线。红字写
\[
 DX(u^1,u^2)=dX(u^1,u^2).
\]

右侧淡蓝笔迹从 \(d(X\cdot Y)\) 开始，写出
\[
 d(X\cdot Y)=(dX\cdot Y)+(dY\cdot X),
\]
并继续写到
\(\displaystyle\sum_{\alpha=1}^2X^\alpha(u^1,u^2)r_\alpha\) 处即停笔。

**性质**

\[
 D(X+Y)=DX+DY,
\]
\[
 D(f\cdot X)=df\cdot X+f\cdot DX,
\]
\[
 d(X\cdot Y)=DX\cdot Y+X\cdot DY,
\]
\[
 dX\cdot Y=DX\cdot Y.
\]

末式右端的 \(DX\cdot Y\) 处有向上的箭头。

![联络系数与切向/法向分解的局部放大](evidence/p0049-connection-660.png)

## 第 50 页

取一条曲线。

![曲线图](evidence/p0050-curve-660.png)

沿曲线定义一个切向量，只是曲面切量，记为 \(X(t)\)。

\[
 \frac{DX(t)}{dt}=\left(\frac{dX(t)}{dt}\right)^T.
\]

沿曲线定义的协变导数为
\[
 \left(\frac{dX(t)}{dt}\right)^T
 =\sum_{\alpha=1}^{2}\frac{dX^\alpha(t)}{dt}\,r_\alpha.
\]

右侧另有淡蓝色曲线示意和箭头。

**定义**　切向量场 \(X(t)\) 沿曲线平行，当且仅当
\[
 \frac{D(X(t))}{dt}=0.
\]

原稿又写
\[
 \left(\frac{d(X^\alpha(t)r_\alpha)}{dt}\right)^T=0.
\]

\(u^\gamma\) 是曲线 \(C\) 的 \(u^\gamma(t)\)。随后写出含坐标系数的表达，原稿在此处停笔于
\[
 \sum_{\alpha=1}^2\left(\frac{dX^\alpha(t)}{dt}
 +\sum_{\beta,\gamma=1}^2\Gamma^\alpha_{\beta\gamma}X^\beta(t)\frac{du^\gamma(t)}{dt}\right)
 \quad\text{（原稿未写等号及末尾项）}.
\]

一阶线性微分方程组。

给初值解，\(X_0,t_0\)。

给定曲线 \(C\)，\(C\) 上一点 \(P\)，给定曲面向量。

![沿曲线从 \(X_a\) 到 \(X_b\) 的向量场](evidence/p0050-ode-660.png)

图中左端箭头上标 \(X_0\)，曲线上标 \(X_a,a\)，右端标 \(b,X_b\)。

## 第 51 页

\[
 X_a\longrightarrow X_b.
\]

\[
 P_a^b\quad T_aS\longrightarrow T_bS,
\]
\[
 \vec X_a\longrightarrow\vec X_b.
\]

这是线性同构，也是保内积的：
\[
 \frac{d\bigl(X(t)\cdot Y(t)\bigr)}{dt}
 =\frac{DX(t)}{dt}\,Y(t)+X(t)\frac{DY(t)}{dt}=0.
\]

内积不依赖于 \(t\)，即
\[
 X(t)Y(t)\equiv C.
\]

右侧有一笔极细的短斜线。

当
\[
 \frac D{ds}\left(\frac{dr(s)}{ds}\right)=0,
\]
以及
\[
 \frac D{ds}\left(\frac{du^\alpha(s)}{ds}\right)=0,
\]
原稿接着写出未完成的分量式
\[
 \frac{du^\alpha}{ds}+\left(\sum_{\beta,\gamma}\Gamma^\alpha_{\beta\gamma}X^\beta\frac{du^\gamma}{ds}\right)
 \quad\text{（原稿未写完）}.
\]

\(\Gamma^\gamma_{\alpha\beta}\ne0\) 的几何解释是曲面的平行移动与欧氏平行移动差多少。

可以定义曲率。

![曲面内的 \(u,v\) 方向及 \(T_pS\) 示意](evidence/p0051-figures-660.png)

左图在圆内画一条下凹弧，底部点向上方向标 \(v\)，斜向右箭头标 \(u\)。右图从一点向上标 \(u\)、向右标 \(v\)，上方写 \(T_pS\)。


**本页复核订正。** 测地线的完整分量方程是
\[
\frac{d^2u^\alpha}{ds^2}+\sum_{\beta,\gamma}\Gamma^\alpha_{\beta\gamma}
\frac{du^\beta}{ds}\frac{du^\gamma}{ds}=0.
\]
原稿留下的 \(X^\beta\) 项仅是未完草式；只有取 \(X=\dot\gamma\) 才能得到上式。

**复核补充（第 51 页）**

**本页复核订正。** 测地线的完整分量方程是
\[
\frac{d^2u^\alpha}{ds^2}+\sum_{\beta,\gamma}\Gamma^\alpha_{\beta\gamma}
\frac{du^\beta}{ds}\frac{du^\gamma}{ds}=0.
\]
原稿留下的 \(X^\beta\) 项仅是未完草式；只有取 \(X=\dot\gamma\) 才能得到上式。

## 第 52 页

![闭合回路上沿边的向量箭头](evidence/p0052-loop-660.png)

移动一周，方向不变。

① 高斯曲率（局部）。

② 平行移动，非局部。

**定义**　与路径无关的平行向量场。

\[
 \exists X(t)，\quad k_{\mathrm{gauss}}\equiv0.
\]

proof：

从平行移动出发定义曲率。

内蕴度量与协变导数合在一起给出 Levi-Civita 联络。

\[
 \text{内蕴度量}\quad\left\{\begin{array}{l}
 \text{协变导数}
 \end{array}\right.\quad\text{Levi-Civita 联络}.
\]

\(\Gamma\) 是 Levi-Civita 联络的坐标表示。

![第 52 页底部关于 Levi-Civita 联络的文字](evidence/p0052-connection-660.png)

---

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


**本页复核订正。** 联络公理应写
\(D_{fX}Y=fD_XY\)，左边不能省掉作用对象 \(Y\)。

**复核补充（第 53 页）**

**本页复核订正。** 联络公理应写
\(D_{fX}Y=fD_XY\)，左边不能省掉作用对象 \(Y\)。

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


**本页复核订正。** 李导数的缺省等号右端为
\(L_XY=[X,Y]\)，坐标中即为 \(X(Y)-Y(X)\) 的分量表达；原图红色空白仍保留。

**复核补充（第 54 页）**

**本页复核订正。** 李导数的缺省等号右端为
\(L_XY=[X,Y]\)，坐标中即为 \(X(Y)-Y(X)\) 的分量表达；原图红色空白仍保留。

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


**本页复核订正。** 平行移动回到同一切空间后才可取差商：
\(\widetilde X(t)=\Pi_{p\leftarrow\gamma(t)}X(\gamma(t))\in T_pM\)，并以
\(\nabla_vX=\lim_{t\to0}(\widetilde X(t)-X(p))/t\) 定义方向导数。

**复核补充（第 56 页）**

**本页复核订正。** 平行移动回到同一切空间后才可取差商：
\(\widetilde X(t)=\Pi_{p\leftarrow\gamma(t)}X(\gamma(t))\in T_pM\)，并以
\(\nabla_vX=\lim_{t\to0}(\widetilde X(t)-X(p))/t\) 定义方向导数。

## 第 57 页

推导 $D_XY$ 的坐标表示。

页右上有一短横、一斜点和一短竖。

![N57 右上浅痕](figures/DG-057-02.png)

$(U,\varphi)\sim M$。

$$
X|_U=\sum X^\alpha\frac{\partial}{\partial u^\alpha},
$$

$$
Y|_U=\sum Y^\beta\frac{\partial}{\partial u^\beta}.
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


**本页复核订正。** 局部展开应为
\(Y|_U=\sum Y^\beta\partial_{u^\beta}\)，因此
\((D_XY)^\gamma=X^\alpha\partial_\alpha Y^\gamma+\Gamma^\gamma_{\beta\alpha}X^\alpha Y^\beta\)。

**复核补充（第 57 页）**

**本页复核订正。** 局部展开应为
\(Y|_U=\sum Y^\beta\partial_{u^\beta}\)，因此
\((D_XY)^\gamma=X^\alpha\partial_\alpha Y^\gamma+\Gamma^\gamma_{\beta\alpha}X^\alpha Y^\beta\)。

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
R(X,Y)Z=
\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z.
$$

两条向右上弯、两条向右下弯的黑线互相交叉。下方交点有黑点，右上箭头旁记 $X$ 及两小笔，右下斜引线注“$Y$ 流”。蓝笔从黑点分两路标方向，沿向右下的线排着三条短划，旁有“〔疑为 $Z$〕沿……移动”几字。下端接一条朝右的蓝弧，弧下记 $(\nabla_Y Z)$。

![R59d 两族流线与蓝色移动示意](figures/DG-059-09.png)

$$

\nabla_X(\nabla_Y Z)-\nabla_Y\nabla_X Z.
$$


**本页复核订正。** \(D_{\dot\gamma}X=0\) 只表示 \(X\) 沿 \(\gamma\) 平行；测地线条件是
\(D_{\dot\gamma}\dot\gamma=0\)。曲率定义恢复为
\(R(X,Y)Z=\nabla_X(\nabla_YZ)-\nabla_Y(\nabla_XZ)-\nabla_{[X,Y]}Z\)。

**复核补充（第 59 页）**

**本页复核订正。** \(D_{\dot\gamma}X=0\) 只表示 \(X\) 沿 \(\gamma\) 平行；测地线条件是
\(D_{\dot\gamma}\dot\gamma=0\)。曲率定义恢复为
\(R(X,Y)Z=\nabla_X(\nabla_YZ)-\nabla_Y(\nabla_XZ)-\nabla_{[X,Y]}Z\)。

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

---

# 微分几何原序转写 · 第 61 至 67 页


**本页复核订正。** 坐标展开需要输入向量的分量：
\[
R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha{}_{\delta\beta\gamma}
X^\beta Y^\gamma Z^\delta\,\partial_{u^\alpha}.
\]
这与前页的张量定义相容。

**复核补充（第 60 页）**

**本页复核订正。** 坐标展开需要输入向量的分量：
\[
R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha{}_{\delta\beta\gamma}
X^\beta Y^\gamma Z^\delta\,\partial_{u^\alpha}.
\]
这与前页的张量定义相容。

## 第 61 页

### Gauss–Bonnet

![曲面 S 内分段闭曲线，左上弧的蓝箭头朝左下](evidence/p0061-boundary.png)

大椭圆内标 $S$。内圈由若干弧及左上的短斜线相接，尖点处有回笔。下、右、右上、左上、左边蓝标依次按 $C_1,C_2,C_3,C_4,C_5$ 读，$C_4$ 上有箭头。〔分段下标据位置恢复〕

单连通。规定逆时针。

$$
\oint_C k_g(s)\,ds=\sum\int_{C_i} k_g\,ds.
$$

曲线积分。

曲面积分。

$$
d\sigma=\sqrt{\det I}\,du\,dv.
$$

![角点两侧的曲线、斜切线、转角弧和旁字](evidence/p0061-area.png)

角点。弧旁标 $\alpha_i$，另有 $S$。一支箭头沿曲线向左，一支沿斜线向右上。旁字「外〔DG61-字1〕角」。

$$
\oint_C k_g\,ds+\iint K\,d\sigma
=\left(2\pi-\sum_{i=1}^n\alpha_i\right).
$$

**proof**　刘维尔〔据上下文恢复〕。

Green 公式 $\Rightarrow\iint K\,d\sigma$。


## 第 62 页

$$
\oint k_g+\iint_D K\,d\sigma=\oint_C d\theta.
$$

光滑是 $2\pi$。〔据旁图恢复〕

![右侧为回到起笔处的曲线，下方交线和圆弧标记转角](evidence/p0062-turn.png)

右上画近闭合的弯曲轮廓，左下有回钩。下图两长直线相交，两短线在左上相交并标角弧，另以曲线接到右端和下端。

### 测地多边形

$k_g=0$ 时，

$$
\iint K\,d\sigma=2\pi-\sum\alpha_i.
$$

![三角形的三条弧边与右侧公式](evidence/p0062-triangle.png)

三角形。

$$
\iint K\,d\sigma=2\pi-(\alpha_1+\alpha_2+\alpha_3).
$$

换成内角。

$$
\begin{aligned}
&2\pi-\alpha_1+\alpha_2+\alpha_3\\
&=(\theta_1+\theta_2+\theta_3-\pi).
\end{aligned}
$$

〔首行原笔未括起三个外角。〕

$K=0$，$K>0$，$K<0$。〔左侧「度量下」，末字竖笔下伸〕

![三条相交拱弧与页底短注](evidence/p0062-model.png)

三条拱弧两两相交。右侧短注〔DG62-字1〕，中部近「欧氏角」，后有短横，上有一点，末作「双曲角」〔据下页恢复为双曲三角形的讨论〕。

〔右页边另有一孤立浅弧。〕



**本页复核订正。** 有向边界的 Gauss–Bonnet 形式为
\(\oint_C k_g\,ds+\iint_DK\,d\sigma=\oint_Cd\theta\)。三角形换成内角时应保留括号：
\(2\pi-(\alpha_1+\alpha_2+\alpha_3)=\theta_1+\theta_2+\theta_3-\pi\)。

**复核补充（第 62 页）**

**本页复核订正。** 有向边界的 Gauss–Bonnet 形式为
\(\oint_C k_g\,ds+\iint_DK\,d\sigma=\oint_Cd\theta\)。三角形换成内角时应保留括号：
\(2\pi-(\alpha_1+\alpha_2+\alpha_3)=\theta_1+\theta_2+\theta_3-\pi\)。

## 第 63 页

$$
\sum\theta>0,\qquad
\sum\theta-\pi>-\pi.
$$

$$
\iint K\,d\sigma
$$

$$
S=-\iint_D K\,d\sigma<\pi.
$$

双曲的面积有上界。

**理想三角形**。两竖线向上延伸，下端由上拱的弧相接，两端有小折笔。内角和 $0^\circ$。左页边有一条淡弧。

![理想三角形的两直边和一弧边](evidence/p0063-ideal.png)

**平行移动下**。

![弯曲轮廓穿过两组曲线，右下折返处有向右上方的箭头](evidence/p0063-parallel.png)

两族细线相交，粗线从上方绕过左端，向内弯折后沿下方折返。右下箭头从弯处指向右上。

向量场、正交〔DG63-字1〕线、角度变化。

$$
\varphi(1)-\varphi(0)=\iint_R K\,d\sigma.
$$

角盈。

![角度变化原行和公式下方的角盈](evidence/p0063-change.png)


## 第 64 页

③
$$
K(p)=\lim_{\text{缩}\to p}
\frac{\text{测地三角角盈}}{\text{面积}}.
$$

（用中值定理。）〔据上下文恢复〕

![缩至 p 的曲边小三角形，内部有点和短笔](evidence/p0064-excess.png)

④ $K$ 表示发散程度。

上图圆形内两弧共用上下端点，下图两条拱弧交于一点。

![球面样圆轮廓与内弧，下面两弧相交](evidence/p0064-spread.png)

**拓扑**　$S_1,\ S_2$　亏格。

$$
S_1\xrightarrow{f} S_2\quad\text{同胚}.
$$

无边紧，$\subset E^3$。

$g$，洞的个数。同胚分类，确定 $g$。

$\chi$，欧拉示性数 $=2-2g$。

![洞的个数、同胚分类和底部多面体连线](evidence/p0064-genus.png)

下图呈菱形，前侧有从顶点到内部交点的线和接向左右两端的斜线，左右之间另有细横线，右下棱加重。

$$
\chi=v-e+f=2.
$$



**本页复核订正。** 闭合可定向曲面的一般 Euler 示性数为
\(\chi=2-2g\)；\(\chi=v-e+f=2\) 只是在球面型（\(g=0\)）的特例。

**复核补充（第 64 页）**

**本页复核订正。** 闭合可定向曲面的一般 Euler 示性数为
\(\chi=2-2g\)；\(\chi=v-e+f=2\) 只是在球面型（\(g=0\)）的特例。

## 第 65 页

三角剖分。

![上半边和两条交叉连线较粗的菱形](evidence/p0065-tri.png)

$$
\chi=(v-e+f).
$$
三角剖分。

![四边形的边标、左下到右上的斜线以及右侧计数](evidence/p0065-square.png)

上、下标近 $\ell_1,\ell_2$，左、右标近 $s_1,s_2$〔字形见图〕。右侧自上而下

$$
f=2,\qquad e=3,\qquad v=1.
$$

$\forall S$，度量 $g$，以定 $S$ 面积元
$dS$，$K$。〔首符按上下文恢复〕

**闭曲面 Gauss–Bonnet 公式**

$$
\iint_S K\,d\sigma=2\pi\chi=4\pi(1-0).
$$

![度量、闭曲面公式和式末小圈](evidence/p0065-metric.png)

proof　〔原蓝笔〕

两块上下相接，上块箭头朝下，下块箭头朝上。接合处一圈，两段沿边箭头反向。

![上下两片、指向中间的箭头和接缝的方向](evidence/p0065-pair.png)

$$
\begin{aligned}
&=\iint K\,d\sigma=2\pi-\oint_C k_g\,ds\\
&\qquad +\\
&\phantom{=}\iint K\,d\sigma=2\pi-\int_{-C} k_g\,ds
\end{aligned}
$$

向下接等号，$4\pi$。〔上行边界积分处有相邻弯笔，下行 $-C$ 贴在积分号旁。〕

![两行边界项及下方相加结果](evidence/p0065-sum.png)

蓝色环形的内外两圈之间，右下还有小环。两条黑线斜穿大环，在小环附近相交。右旁「4 刀」〔据图恢复〕。

![页底环形及两条切线和旁字](evidence/p0065-cuts.png)



**本页复核订正。** 闭曲面的总曲率是
\(\iint_SK\,d\sigma=2\pi\chi=4\pi(1-g)\)，球面才取 \(g=0\)。两片拼接时分别写
\(\iint_{S_1}K\,d\sigma=2\pi-\oint_Ck_gds\) 与
\(\iint_{S_2}K\,d\sigma=2\pi-\int_{-C}k_gds\)，边界项因方向相反而抵消。

**复核补充（第 65 页）**

**本页复核订正。** 闭曲面的总曲率是
\(\iint_SK\,d\sigma=2\pi\chi=4\pi(1-g)\)，球面才取 \(g=0\)。两片拼接时分别写
\(\iint_{S_1}K\,d\sigma=2\pi-\oint_Ck_gds\) 与
\(\iint_{S_2}K\,d\sigma=2\pi-\int_{-C}k_gds\)，边界项因方向相反而抵消。

## 第 66 页

则可得，球面上无处处为负的度量。若不然

$$
\iint -k(s)\,d\sigma=4\pi.
$$

矛盾。〔积分号右下有短笔，负号在 $k$ 前。〕

〔外轮廓中有两个小圈。〕无 $K\ge0$。

![球面的反证式和两洞曲面旁的非负号](evidence/p0066-signs.png)

$$
\begin{aligned}
g=0&\qquad K=1,\\
g=1&\qquad K\equiv0.
\end{aligned}
$$

右侧方框内 $(ds^2+dv^2)$〔按平坦度量恢复，首坐标似 $s$〕。上下横线穿过右竖线，右竖线亦向上下伸出。

商流形的切空间。〔据上下文恢复〕

![按亏格排列的两行、方形内的平坦度量和下方题注](evidence/p0066-flat.png)

$g\ge2$，单值化定理。

存在完备双曲度量。

**Gauss–Bonnet 公式**

① 内蕴的整体几何定理。

② 几何与拓扑　（〔DG66-字1〕

③ $\theta$，$S$．$K$

![三行总结及第二行右方的原旁注](evidence/p0066-conclusion.png)



**本页复核订正。** 若 \(K=-k<0\)，则 \(\iint_SK\,d\sigma<0\)，而球面型闭曲面的 Gauss–Bonnet 总曲率为 \(4\pi\)，因此产生矛盾。\(g=0\) 与 \(g=1\) 的两行是模型特例；\(g\ge2\) 才进入完备双曲度量的单值化结论。

**复核补充（第 66 页）**

**本页复核订正。** 若 \(K=-k<0\)，则 \(\iint_SK\,d\sigma<0\)，而球面型闭曲面的 Gauss–Bonnet 总曲率为 \(4\pi\)，因此产生矛盾。\(g=0\) 与 \(g=1\) 的两行是模型特例；\(g\ge2\) 才进入完备双曲度量的单值化结论。

## 第 67 页

〔原页空白。〕

## 独立复核修订记录（蓝色说明，非原稿黑字）

以下条目来自独立原图复核。保真转写仍保留作者原笔和原稿笔误；学习稿只在这里给出可复算的订正或解释，并回链到 `reviews/review-1/review-report.md`、`reviews/review-2/review-report.md` 和 `reviews/review-3/review-report.md`。

1. **p5 守恒量**：把力写作 $F=-V'(x)$、速度 $u=\dot x$，从而 $d(\frac12mu^2+V(x(t)))/dt=0$；原稿的 $dV/dt$ 按原样保留并标作量纲/链式法则笔误。
2. **p6 初始标架**：由 $g'(0)=2$ 与旋转保持范数，$r_2'(0)$ 的首分量按 $-\sqrt2/2$ 核验；原稿候选、$T_2(0)$ 与 $B_2(0)$ 的差异保留为复核依据。
3. **p9 链式法则**：$r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v$；保真稿保留原行重复的 $r_v$。
4. **p11 叉积**：严格区分向量与范数，$\lVert r_u\times r_v\rVert=\sqrt{EG-F^2}$。
5. **p14 保角面积**：长度缩放为 $\lambda$ 时，二维面积缩放为 $\lambda^2$（取 $\lambda>0$）。
6. **p32 升降指标**：统一使用 $(V^1,V^2)^T=G^{-1}(V_1,V_2)^T$ 和 $(V_1,V_2)^T=G(V^1,V^2)^T$。
7. **p33 变分族**：$u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$，并固定端点 $V(a)=V(b)=0$。
8. **p35 牛顿/Maxwell**：牛顿项为 $F=m\,d^2x/dt^2$；Maxwell 第三行补为 $\nabla\cdot B=0$，并注明原稿停笔。
9. **p46–47 双曲长度**：$ds=|dt|/t$，所以 $L=\int_0^1dt/t^2=\infty$；避免把 $dt/dt$ 误当参数导数。
10. **p57、p59–60 联络曲率**：局部展开用 $Y^\beta$；测地线是 $D_{\dot\gamma}\dot\gamma=0$；曲率展开补齐 $X^\beta Y^\gamma Z^\delta$。
11. **p2 弧长例**：由 $r(z)=(a\cosh(z/a),b\sinh(z/a),z)$，导数第三分量是 $1$，故根式末项为 $1^2$；当前保真稿和学习稿均按原图核正。
12. **p3 Frenet 矩阵**：保真稿照录原矩阵；按 $A'A^T$ 反对称性和 $\beta'=-k\alpha+\tau\gamma$，学习稿标注第二行首项应为 $-k(s)$，否则矩阵不反对称。
13. **p4 曲率挠率定理**：原图是 $k_1(s)=k_2(s)$、$\tau_1(s)=\tau_2(s)$，前一稿的 $k_1=k_1$ 为视觉转写错误，已修订。
14. **p6 平面曲率与挠率**：原图给 $k_r=(x'y''-x''y')/(x'^2+y'^2)^{3/2}$，挠率内积为 $\langle r_1\times r_1'',r_1'''\rangle$；两处已按原图核正。
15. **p6 切向角**：由 $T=(\cos\theta,\sin\theta)$，规范转写为 $x'(s)=\cos\theta(s)$、$y'(s)=\sin\theta(s)$；前一稿的 `cos(os)` 与 $y'(0)$ 是视觉误读，已修订。
16. **p7 平移向量**：$\varphi(0)$ 按原图蓝字核正，即 $b=r_2(\varphi(0))-Ar_1(0)=(2,-1,3)$。
17. **p15 参数范围**：原图分类条件为 $t\in\mathbb R$、$|t|>2$；前一稿的 $t\notin\mathbb R$ 是视觉误读，已修订。
18. **p21 单位方向**：原图规范化为 $e=\cos\theta\,e_1+\sin\theta\,e_2$；保真稿保留原笔逗号形，学习稿按乘号和加号解释。

> 以上是学习稿的新增说明；原稿内容没有被静默改写。
