# DG-A 正式合稿：物理页 1–22 保真转写

> 合稿依据：三位新 `gpt-6.3-astra` / `ultra` / `fork_turns=none` REBUILD 线程从原图独立核读后交付。旧 Boss 稿仅作为逐项对照提议稿。


---

## 分段 1：continuation-dg_a_finish_001_007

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

$$b=r_2(
arphi(0))-A r_1(0)=(2,-1,3).$$

页内其余区域留白；公式为蓝笔续算，未见新的题号或图。

---

## 分段 2：continuation-dg_a_finish_008_014

- 运行：`notes-86e9d9c07ea94a6f`
- 读图方式：原 PDF `input/pdf/微分几何.pdf`，物理页 7–15 作为边界参照；页 8–10 逐页四分区复核，页 11–14 使用 600 dpi 原页与四分区裁图复核。
- 原则：黑/蓝/红字按原图保留。原板书中的代数或记号错误不在本稿暗改。`[疑]` 是字形或遮挡导致的未决读法，`[待证]` 是原图红字等待或跨页未完。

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
 df_p(h)=\nabla f(p)\cdot h.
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
图中说明把 \(du,dv\) 只看作坐标分量时，\(dr\) 与 \(\delta r\) 仍是不同的切向量。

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
因此 \(d\tilde f=0\) 当且仅当 \(u=v=\tfrac12\)。旁注再次标明 \(du,dv\) 是对偶基的坐标分量。

切平面有两种写法。参数法为
\[
 (r_u\times r_v)\cdot(\vec x-\vec p)=0.
\]
隐式法若 \(S=\{F=0\}\)，则
\[
 T_pS=\ker dF_p,
 \qquad dF_p(\vec v)=\nabla F(p)\cdot\vec v=0.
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
 \tilde r_{\tilde u}\times\tilde r_{\tilde v}\ne0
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

图中同时出现 \(J\binom{du}{dv}\)、\((du,dv)J^T\) 和度量矩阵的 \(J^T(\tilde G)J\) 型乘积。由于箭头方向与行列向量排版交叠，本页保留原乘积，不替其选择唯一的 \(J\) 定义。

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
对两微分向量，图中把 \(dr,\delta r\) 分别对应到 \((du,dv)\)、\((\delta u,\delta v)\)，并写矩阵内积
\[
 dr\cdot\delta r
 =(du,dv)\begin{pmatrix}E&F\\F&G\end{pmatrix}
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
2. 对 \(E(u)du^2+2F(u)du,dv+G(u)dv^2\)，取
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

## 分段 3：continuation-dg_a_finish_015_022

- RUN：`notes-86e9d9c07ea94a6f`
- 原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`
- 本稿由新 REBUILD 线程从原图独立复核后写成。原稿笔色用 `[黑]`、`[蓝]`、`[红]` 标注。`〔Q〕` 只保留确实影响原意且图像无法唯一判定的字形。
- 每页先看整图，再看六个重叠区 `r1c1,r1c2,r2c1,r2c2,r3c1,r3c2`。第 14、23 页只作边界参考，未把边界页内容冒充本段正文。

## 物理第 15 页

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
当 `t∈R, |t|<2`，旁注“共轭”并写成 `z↦e^{iθ}z`。`t=±2` 旁注“抛物”。下一行写 `t∉R, |t|>2`，末字形似“伸缩”〔DG15-Q1：此处是分类旁注，原图能确定 `t∉R` 与 `|t|>2`，末一词不影响公式〕。例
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

[黑] “④ 共轭类找标准型”下，对 `p\ne q` 写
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
右侧有 `z\ne-3` 的提示〔例式的限制条件不完整，按可见内容保留〕。

## 物理第 16 页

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

## 物理第 17 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首接“与平面等距的曲面”描述，标题

**3.6 可展曲面**

圆柱
\[
x^2+y^2=R^2,qquad r(\theta,z)=(R\cos\theta,R\sin\theta,z),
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

## 物理第 18 页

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

## 物理第 19 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首写“寻找 `ds` 与 `dn`”，并有
\[
dr\cdot dr=(ds)^2,qquad -dr\cdot dn=\cdots.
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
并在旁边标“方向 `(du,dv)`”以及“法截曲线”。图中画曲面上的法截曲线、切线和法向。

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

## 物理第 20 页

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

[蓝/红] 曲面法向、切向、曲线交叉图；红 Rem 讨论 `n` 与 `V(du,dv)` 的正交，完整字形不稳定，记为〔DG20-Q1〕。

[黑] 曲率向量分解
\[
\frac{d\alpha}{ds}=k_n n+k_g e,
\]
其中 `k_g` 为测地曲率；`k_g=0` 时曲线为测地线。页底文字提到大圆是球面的测地曲线，并留下“但 …”的未完句。

## 物理第 21 页

### 左栏（r1c1、r2c1、r3c1）

[黑] “谱定理：自伴可以被正交（酉）对角化”，说明曲率来自二次型。红色横条遮住中间一整行，禁止臆补，记〔DG21-Q1〕。

[黑] 取单位方向
\[
e=\cos\theta,e_1+\sin\theta,e_2,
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

## 物理第 22 页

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
主方向 `du,dv`，主曲率 `k_1=-1/a,k_2=0`，故 `K=0,H=-1/(2a)`。标题 **4.5 高斯曲率**，左下图示 `K<0` 马鞍面、`K>0` 凸面、`K=0` 柱面，并有曲率符号图。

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
r_\alpha=\partial_\alpha r,\qquad n_\alpha=\partial_\alpha n,qquad r_\alpha\cdot n=0.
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
即 `dn+c,dr=0` 的坐标分量形式。第 23 页左上继续把 `n+c r` 视为常向量并完成球面结论；不把该页后续写回第 22 页正文。

## 物理第 14、23 页边界观察

- 第 14 页右下已出现 `I=Edu^2+Gdv^2`、`II=n\cdot d^2r` 以及曲面等距/展开的推导，故第 15 页分式线性内容是新单元，未把第 14 页内容重复并入本段。
- 第 23 页左上承接第 22 页 `II=cI` 证明，出现“常高斯曲率的高斯曲面”以及 `n_u,n_v`、`r_u,r_v` 的继续推导。第 22 页本段的跨页交接点是 `n_u=-c r_u,n_v=-c r_v`，不是完整的球面证明。

