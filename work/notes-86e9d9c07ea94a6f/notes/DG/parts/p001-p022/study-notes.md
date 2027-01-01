# DG-A 正式合稿：物理页 1–22 复习稿

> 合稿依据：三位新 `gpt-6.3-astra` / `ultra` / `fork_turns=none` REBUILD 线程从原图独立核读后交付。旧 Boss 稿仅作为逐项对照提议稿。


---

## 分段 1：continuation-dg_a_finish_001_007

原文及原图用正文排印，蓝框标补充或订正，红字标原稿待填处。

## 目录

1. [[#等距变换、标架与参数化]]
2. [[#弧长参数与活动标架]]
3. [[#标架方程、曲率和挠率]]
4. [[#一般参数的公式与曲线论基本定理]]
5. [[#守恒量、标准展式与曲线的匹配]]
6. [[#平面曲率与空间曲线例题续算]]

## 等距变换、标架与参数化

### 复习与等距群

（复习）

**1.** 等距变换群仅有平移、反射。

刚体变换不允许做反射。

？等距群里无行列式。

> [!info] 辨析
> “仅有”要按生成元理解。平移与超平面反射的复合还可以是旋转。全体等距变换中的映射未必线性，不能直接把它当作原点不动的矩阵取行列式。由下列引理，线性部的行列式总有定义，取 $\pm1$。这里称保向的等距变换为刚体变换，允许偶数次反射的复合。

〔右上〕proof

Lemma 1. 任意等距变换在 $\mathbb R^n$ 写成 $f(x)=Ax+b$，

$A\in O(n)$，即 $A^TA=I$。

Lemma 2. $\forall A\in O(n)$，可以写成若干个超平面反射的复合。

〔蓝笔〕proof 1. $\|g(x)-g(y)\|=\|x-y\|$。

$$\langle u,v\rangle=\tfrac12\bigl(|u|^2+|v|^2-|u-v|^2\bigr).$$

> [!info] 补证·引理1
> 取 $b=f(0)$，$g(x)=f(x)-b$，则 $g(0)=0$。对 $y=0$ 用保距式，得 $|g(x)|=|x|$。上式由展开平方得到，代入即得 $\langle g(x),g(y)\rangle=\langle x,y\rangle$。标准基的像 $g(e_i)$ 是 $n$ 个正交单位向量，构成基。因此 $g(x)=\sum_i\langle g(x),g(e_i)\rangle g(e_i)=\sum_i x_i g(e_i)=Ax$，以这些像为列即有 $A^TA=I$。反之正交矩阵保持长度，平移在差中抵消。

> [!info] 补证·引理2
> 非零向量 $v$ 所给反射为 $H_v(x)=x-2\langle x,v\rangle v/|v|^2$，保持 $v^\perp$ 中每一点并把 $v$ 变为 $-v$，故 $H_v^2=I$。若 $Ae_1\ne e_1$，取 $v=Ae_1-e_1$，由 $2\langle Ae_1,v\rangle=|v|^2$ 知 $H_vAe_1=e_1$。若本已固定，跳过这步。所得正交变换保持 $e_1^\perp$，在其中继续处理下一基向量，反射延拓时固定前面各向量。至多 $n$ 步便化为恒等，逆序消去这些自逆的反射即得分解。

### 旋转和两个标架

**2.** $SO(3)$ 有 3 个独立参数。旋转轴。

2 参数定转轴，1 参数定绕轴转角。

正交标架空间（6 维空间），3 参数定点，3 参数定标架方向。

![同一弧上两组三箭](f1-frame.png)

〔左点箭头向上、左下、右略下，右点箭头向上、右上、右下。两组共用一条先升后降的曲线。〕

6 维中的曲线（$E^3$ 中曲线的点和标架的变换）。

以冗余方式，以高维的观点看，但实际信息冗余。

> [!info] 补充·参数计数
> 三维实正交矩阵的特征值模为 1，非实根成共轭对。行列式为 1 时必有特征值 1。取其单位特征向量，垂直平面上的限制是二维保向正交矩阵，即平面旋转。单位轴方向要两个局部参数，再加一个角。恒等旋转选轴不唯一，反向轴也可配反向角。带基点的标架另需三个位置参数，若标架由曲线确定，额外坐标受曲线约束。

### 向量函数

**③**〔3 有红圈〕向量函数的求导法则适用于 $\cdot,\ \times,\ (\cdot\,\times)$。

$\|a(t)\|=C\iff a'(t)\cdot a(t)\equiv0$。

$a(t)$ 方向不变 $\iff a'(t)\times a(t)\equiv0$。

〔右栏〕proof　<span style="color:red">原待填 · 向量函数的证明</span>

> [!info] 补证·乘积法则与两种不变量
> 点乘、叉乘均双线性。将 $B(u(t+h),v(t+h))-B(u(t),v(t))$ 拆为 $B(\Delta u,v(t+h))+B(u(t),\Delta v)$，除以 $h$ 取极限，得 $B(u,v)'=B(u',v)+B(u,v')$。对 $a\cdot(b\times c)$ 连用两次，每次只求导一个因子，顺序不变。
> 在同一区间上，$(a\cdot a)'=2a'\cdot a$，故模长恒定等价于右端恒为零。若处处 $a\ne0$，设 $a=\rho u$，$\rho=|a|$，$|u|=1$。则 $a'\times a=\rho^2u'\times u$。它为零当且仅当 $u'$ 与 $u$ 平行，又 $u'\perp u$，故 $u'=0$。反向由常向量直接代回。若允许过零，$a(t)=te_1$ 在零点两侧方向相反，叉积却恒为零。

### 参数曲线与弧长

**4.** 参数化与方程描述曲线。

参数化（大括号上支）选择不唯一 $\Rightarrow$ 有特定几何意义的特定参数。

（下支）本身没有意义 $\Rightarrow$ 用无几何意义参数定义几何量。

再验证不依赖于几何量。

> [!info] 订正
> 这里应检验几何量不依赖参数的选择。下方弧长正是这个检验的例子。

正则（$r'(t)\ne0$）参数曲线。

$r(t)=(t^3,t^2)$。

![半三次曲线，左右支在底部形成尖点](f1-cusp.png)

半三次曲线。〔左右两支向上，底部相接。〕

> [!info] 补充·例题
> $x^2=y^3$，$y\ge0$，$r'(t)=(3t^2,2t)$ 在 $0$ 处消失。$t<0$ 走左支下行，$t>0$ 走右支上行。不能把这条参数曲线当成处处正则的例子。

曲线弧长 $S=\int_a^b |r'(t)|\,dt$。

$S$ 不依赖参数选择，用积分换元公式，$S$ 不变。

说明积分定义的是几何量。

> [!info] 补证·换元
> 设 $\phi:[c,d]\to[a,b]$ 为单调可微的正则换参，$\tilde r=r\circ\phi$。则 $|\tilde r'(u)|=|r'(\phi(u))|\,|\phi'(u)|$。递增时直接换元，递减时负号与积分上下限互换抵消，两种情况均得 $\int_c^d|\tilde r'(u)|\,du=S$。重复走一段会增加计重的长度，不属于这种换参。

## 弧长参数与活动标架

### 单位速判别

$S(t)=\int_a^t |r'(u)|\,du$。

$S$ 作为新参数，弧长参数。

$S$ 是内蕴的几何量。

$S$ 为参数时 iff $r=r(s)$ 是正则曲线，有 $|r'(s)|\equiv1$。

〔蓝笔〕判定弧长参数（用处）速度为 1。

切向量模长为 1。

> [!info] 补证
> 正则时 $dS/dt=|r'(t)|>0$，逆换参给 $dr/dS=r'(t)/|r'(t)|$。反之单位速时任意 $s_1<s_2$ 间的弧长为 $\int_{s_1}^{s_2}1\,ds=s_2-s_1$，选定起点后即为弧长参数。

### Frenet 标架及其运动

![弧上 r 点的 Frenet 标架](f2-frame.png)

〔图中从 $r$ 发出的蓝箭〕右上 $\alpha(s)$，左上 $\beta(s)$，左下 $\alpha\times\beta=\gamma(s)$。

$\dfrac{\alpha'(s)}{|\alpha'(s)|}=\beta(s)$。

Frenet 标架 $\{r;\alpha,\beta,\gamma\}$。

活动标架，对 Frenet 标架变化。

$$\frac d{ds}\begin{pmatrix}\alpha\\\beta\\\gamma\end{pmatrix}=$$

<span style="color:red">原待填 · 标架求导式右端</span>

> [!info] 补全·采用后页记号
> 在 $C^3$ 单位速、$\alpha=r'$、$k=|\alpha'|>0$ 的区间，令 $\tau=\beta'\cdot\gamma$。有 $\alpha'=k\beta$。由正交性求导得 $\beta'\cdot\alpha=-k$，$\gamma'\cdot\alpha=0$，$\gamma'\cdot\beta=-\tau$，每个向量的导数都与其自身垂直。所以右端为
> $$\begin{pmatrix}0&k&0\\-k&0&\tau\\0&-\tau&0\end{pmatrix}\begin{pmatrix}\alpha\\\beta\\\gamma\end{pmatrix}.$$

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

> [!info] 辨析
> $E^6$ 在这里图示六个自由度。实际的保向刚体运动由 $(r,A)\in\mathbb R^3\times SO(3)$ 指定。正交矩阵群有三个局部参数，不能据内框将它认作线性空间。按图将三个向量作行，有 $AA^T=I$。微分得 $\Lambda=A'A^T=-(A'A^T)^T$。下页再看原稿在 $s=0$ 所作的推导。

### 右栏习题草算

〔蓝笔〕(1) $r'(t)=(-3\cos^2t\sin t,\ 3\sin^2t\cos t,\ -2\sin2t)$。

$T(t)=\dfrac{r'(t)}{\|r'(t)\|}$。

> [!info] 补算
> 前两项的平方和为 $9\sin^2t\cos^2t$，第三项的平方为 $16\sin^2t\cos^2t$。故 $|r'|=5|\sin t\cos t|$，代回得 $T=\operatorname{sgn}(\sin t\cos t)(-3\cos t,3\sin t,-4)/5$。$t\in\frac\pi2\mathbb Z$ 时原商无定义。

3. ![蓝笔坐标与开口向右的曲线](f2-conic.png)

〔横轴与左竖线相交，右开口曲线的顶点在横轴与右竖线交点。左交点引直线和弯弧到右上点，另有斜线向下延伸，水平及竖直箭头汇于该点。〕

$x=a\cosh t,\ y=b\sinh t$。

$\left(a\cosh\frac za,\ b\sinh\frac za,\ z\right)$。

$S=\int_a^z\|r'(t)\|\,dt$。

$\displaystyle\int_a^z\sqrt{\left(\sinh\frac za\right)^2+\left(\cosh\frac za\right)^2+z^2}$。〔末项按形恢复，未写微分。〕

$S=\int_a^{z_0}\sqrt{z^2+1}\,dz$。

> [!info] 订正·按空间式计算
> 取 $a\ne0$。以 $u$ 代第三坐标，$r'(u)=(\sinh(u/a),(b/a)\cosh(u/a),1)$。用 $\cosh^2v-\sinh^2v=1$ 得速率 $\sqrt{1+b^2/a^2}\cosh(u/a)$。自 $a$ 至 $z_0$ 的长度为 $\sqrt{1+b^2/a^2}\,|a(\sinh(z_0/a)-\sinh 1)|$。原稿两行一般都不等于这条曲线的弧长。若末行单作积分，原函数为 $\tfrac12(z\sqrt{z^2+1}+\operatorname{arsinh}z)$，求导可验。

〔另有小字 2。〕

(2) $S=\int_a^{z_0}\|r'(t)\|\,dt$。

〔黑笔〕(2) $(3-3t^2,\ t,\ 3+3t^2)$。

$(-6t,\ 6,\ 6t)$。〔两行右括号外各有一道竖笔。〕

> [!info] 订正·两读分开核算
> 若把第一行当位置，逐项求导得到 $(-6t,1,6t)$，速率 $\sqrt{1+72t^2}$。若沿用第二行作速度，积分回去中项是 $6t+C$，速率为 $\sqrt{36+72t^2}$。两者不能同时照录为同一条曲线的位置和速度。若第一行本身是速度，则取模得 $\sqrt{18+t^2+18t^4}$。对前两种速率 $\sqrt{c^2+72t^2}$（$c=1,6$），原函数为 $\tfrac12(t\sqrt{c^2+72t^2}+\tfrac{c^2}{\sqrt{72}}\operatorname{arsinh}(\sqrt{72}t/c))$，端点相减即得定向积分。

(4) $x(s),y(s),z(s)$ 代入求解〔末字按语境恢复〕。

〔大括号上行〕$s=0\Rightarrow(2,2,1)$。

〔下行〕$\|r'(s)\|=1$。

> [!info] 条件说明
> 仅凭两条件无法唯一还原曲线。任一连续单位向量场 $u(s)$ 都给出 $r(s)=(2,2,1)+\int_0^s u(v)\,dv$，反过来取 $u=r'$ 即得全部解。要定出一条曲线还需题目的其他约束。

## 标架方程、曲率和挠率

### 正交矩阵的线性化

不妨设 $s=0$ 时。

$\left.\dfrac{dA}{ds}\right|_{s=0}$。

$A^TA=I$。

$A'(s)A^T(s)+(A^T)'(s)A(s)=0$。

$s=0$。

$A'(0)I+A'(0)^T=0$。

得 $\left.\dfrac{dA}{ds}\right|_{s=0}$ 为反对称矩阵。

> [!info] 订正·零点的含义
> 单移参数只使考察点为 $0$，还须正交换基使 $A(0)=I$。在任一点 $s_0$ 可取 $B(h)=A(s_0+h)A(s_0)^T$，则 $B(0)=I$。由 $B^TB=I$ 得 $(B')^TB+B^TB'=0$，故 $B'(0)=A'(s_0)A(s_0)^T$ 反对称。原微分式的两项取自不同乘积，不能在一般 $s$ 处混用。直接微分 $AA^T$ 才给 $A'A^T+A(A')^T=0$。

此时得 $A'(s)=\Lambda A(s)$。

（正交矩阵的线性化是反对称矩阵。）

> [!info] 补充·逆向
> 对任意反对称 $L$，$B(h)=\exp(hL)$ 满足 $B^TB=\exp(-hL)\exp(hL)=I$ 且 $B'(0)=L$，故所有反对称矩阵都可作单位元处切向量。

〔蓝笔〕
$$\begin{pmatrix}0&a&b\\-a&0&c\\-b&-c&0\end{pmatrix}.$$

$\alpha'=a\beta+b\gamma$。

由〔$s$ 下双横〕$\alpha'=|\alpha'|\beta$，则 $b=0$。

$$\Rightarrow\begin{pmatrix}0&k(s)&0\\ k(s)&0&\tau(s)\\0&-\tau(s)&0\end{pmatrix}.$$

$k(s)$ 定义旋转参数。

> [!info] 订正·负号
> 上式按纸面录。比较第一行有 $a=k=|\alpha'|$，$b=0$。由 $(\alpha\cdot\beta)'=0$ 得 $\alpha\cdot\beta'=-k$，所以第二行首项应为 $-k$，$c=\tau$。正确的三式为 $\alpha'=k\beta$，$\beta'=-k\alpha+\tau\gamma$，$\gamma'=-\tau\beta$。若两处都取正号，则 $(\alpha\cdot\beta)'=2k$，违背正交性。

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

> [!info] 补充
> 平面通过 $r(s)$，法向为 $\gamma$。沿单位弧长，$|\tau|$ 量出单位法向转动的速率，$\tau$ 还带符号。若一整段 $k>0$ 且 $\tau=0$，则 $\gamma$ 恒定而 $(r\cdot\gamma)'=\alpha\cdot\gamma=0$，故曲线在固定平面上。反过来平面曲线的 $\gamma$ 连续且只能取固定法向的两个方向之一，故 $\gamma'=0$。在保向刚体变换下三向量同转，点积不变。反射使叉积多出一个负号，故 $k$ 不变而有符号 $\tau$ 变号。

### 叉乘旁记

〔右上〕叉乘运算〔旁有红色空圈〕。

$\gamma=\alpha\times\beta$，满足

$\beta\times\gamma=\alpha$，

$\gamma\times\alpha=\beta$。

> [!info] 补证
> 用 $u\times(v\times w)=(u\cdot w)v-(u\cdot v)w$，先令 $u=w=\beta,v=\alpha$，再用反交换律展开 $-(\alpha\times(\alpha\times\beta))$。两次都用正交和单位长度即得后两式。

## 一般参数的公式与曲线论基本定理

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

> [!info] 订正·模长
> 求导中 $v=\|r'(t)\|>0$，$v^2=r'\cdot r'$，故 $2r'\cdot r''=2vv'$，即 $v'=r'\cdot r''/v$。这也补出红笔首行所留速率 $v=\sqrt{r'\cdot r'}$。

### 曲线论基本定理

曲线论基本定理。

指定 $s\in(a,b)$，

$k(s)>0$，

$\tau(s)$。

一定存在唯一确定 $r(s)$，在刚体运动下。

> [!info] 补充·证明工具
> 取 $k$ 一阶连续可微、$\tau$ 连续，可保证所得曲线有三阶连续导数。下文用连续线性系统的初值唯一性。在含 $s_0$ 的任一紧区间内，对 $Y'=B(s)Y$ 取 $Y_0$ 为常值初值，迭代 $Y_{n+1}=Y_0+\int_{s_0}^s B(u)Y_n(u)\,du$。令 $\|B\|\le M$，逐次积分得 $\|Y_{n+1}-Y_n\|\le\|Y_0\|(M|s-s_0|)^{n+1}/(n+1)!$。故一致收敛，极限满足积分方程，从而是解。两个解的差有界为 $D$，同样迭代得差至多 $D(M|s-s_0|)^n/n!$，令 $n\to\infty$ 知相同。紧区间解互相吻合，覆盖整个开区间。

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

> [!info] 补证·存在
> 取上节订正后的反对称矩阵 $L=(a_{ij})$。先解标架线性系统，再令 $r=r^0+\int_{s_0}^s e_1(u)\,du$。内积求导给 $g_{ij}'=\sum_l(a_{il}g_{lj}+a_{jl}g_{il})+a_{ij}+a_{ji}$。最后两项抵消，初值皆为零，故由线性系统唯一性得 $g_{ij}=0$。正交标架行列式连续，仅取 $\pm1$，因初值为 1 而始终为 1。于是 $r'=e_1$ 为单位向量，$r''=ke_2$，$k>0$ 保证 $e_2$ 是主法向，$e_3=e_1\times e_2$。由 $e_3'=-\tau e_2$ 确认挠率。换初始正向标架和起点只差一个保向刚体运动，详见右栏。

### 右上证明与剥离坐标

〔右上〕proof

$ds=\|r'(t)\|\,dt$

$\Rightarrow k=\dfrac{\|\alpha'\|}{\|r'(t)\|}$，

$\alpha'=\dfrac{r'}{\|r'\|}=$ 〔撇与末等号为红笔补入〕。

$\|\alpha'\|=\dfrac{\|r''_\perp\|}{\|r'\|}$，

$\|r'\times r''\|=\|r'\|\|r''_\perp\|$。

$=\dfrac{\|r'\times r''\|}{\|r'\|^3}$。

> [!info] 订正与补证·一般参数
> 右上用撇表示 $t$ 导数。应为 $\alpha=r'/v$，原红撇若保留，右端须整体求导。于是 $\alpha'=(r''-r'v'/v)/v=r''_\perp/v$，这里 $r''_\perp$ 是去掉沿 $r'$ 投影后的向量。叉乘只取垂直分量，故最后一行应接 $k=\|\alpha'\|/v$。
> 设 $W=r'\times r''\ne0$。由 $r'=v\alpha$、$r''=v'\alpha+v^2k\beta$ 得 $W=v^3k\gamma$。再求导时仅 $\beta'_t=v(-k\alpha+\tau\gamma)$ 贡献副法向分量，故 $r'''\cdot\gamma=v^3k\tau$。相乘相除得到
> $$k=\frac{\|r'\times r''\|}{\|r'\|^3},\qquad \tau=\frac{(r'\times r'')\cdot r'''}{\|r'\times r''\|^2}.$$
> 零曲率处第一式仍成立，第二式无定义。

剥离坐标。

### 同弧长下的唯一性

Thm 1. 以弧长为参数，$r_1(s),r_2(s)$，有

$k_1(s)=k_1(s)$，$\tau_1(s)=\tau_2(s)$。

$\exists G$，s.t. $r_1(s)=G\circ r_2(s)$。

> [!info] 订正
> 曲率右边的下标应为 2。若只要求挠率相同，两个不同半径的圆均有零挠率，却无法靠刚体运动重合。

〔蓝笔〕proof. $G$ 用以放正标架，$s=0$ 处 $C_2$ 标架，s.t.

$G\circ C_2|_{s=0}\ -\ C_1|_{s=0}$〔中间一横〕。

$G(r_2(s))=\tilde r_1(s)$，……对齐。

$f(s)=(C_1-C_2)^2$。

求导后 $f'(s)\equiv0$。

$g(s)=(r_1-r_2)^2$。

求导 $g'(s)\equiv0$。

> [!info] 补证·先标架后位置
> 若区间不含 0，改选 $s_0$。取唯一 $Q\in SO(3)$ 将第二个初始标架的三个单位向量依次送到第一个，令 $G(x)=Q(x-r_2(s_0))+r_1(s_0)$。对齐处的单横按“相等”理解。以下以 $C_2,r_2$ 记变换后的量，$C$ 只计三个方向。令 $d_i=e_i^{(1)}-e_i^{(2)}$，则 $d_i'=\sum_j a_{ij}d_j$。所以 $f=\sum_i|d_i|^2$ 的导数为 $2\sum_{i,j}a_{ij}d_i\cdot d_j=0$，因交换 $i,j$ 后系数反号。由 $f(s_0)=0$ 得三向量一致。此时才有 $g'=2(r_1-r_2)\cdot d_1=0$。再用 $g(s_0)=0$ 得曲线处处重合。也可直接对对齐后的同一初值系统用上面的唯一性。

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

> [!info] 补证·衔接
> 右挠率按 $\tau_2$ 理解。正则保证弧长函数导数为正，在各自值域上可逆。共同弧长区间上 $u_2(s)=\lambda(t_1(s))$，故两条弧长参数曲线的曲率、挠率对应相同。由 Thm 1 得 $\tilde r_1=G\circ\tilde r_2$，代 $s=s_1(t)$ 并取 $M=G^{-1}$ 即得本段方向的等式。

## 守恒量、标准展式与曲线的匹配

### 微分方程的守恒量

微分方程　守恒量。

$f(u,u',\ldots,u'')$ s.t. $\dfrac{df}{dx}$ 满足某个〔交叠笔〕$f\equiv C$。

$u(x)$，得出 $f$ 不依赖于 $x$。

比如能量，动量，找一个 $f$（守恒量）。

> [!info] 释义·沿解求导
> 令 $u=u(x)$ 为方程的解。在每条解上有 $\frac{d}{dx}f(u(x),u'(x),\ldots)=0$，则 $f$ 在该解的区间上取常数。这个常数可以随初值而变。若只说导数恒为 $C$，则积分所得是 $Cx+C_0$，须 $C=0$ 才能推出不变。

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

> [!info] 订正与补证·能量守恒
> 质量 $m$ 恒定，$u=dx/dt$。前两行应从 $m\,d^2x/dt^2=F=-dV/dx$ 出发，势能只依赖位置。移项后两边同乘 $u$，左边正是 $d(\frac12mu^2+V(x(t)))/dt$，因 $u\,dV/dx=dV/dt$。因此 $E$ 沿运动不变。乘法在 $u=0$ 也有效，反推时却不能直接约掉 $u$。

### 有限弧长和局部展开

存在弧长有限，曲率无上界的（反例）。

$k=\dfrac1s,\quad(0,1)$。

![由外圈向内收紧的螺线，未标方向](f5-spiral.png)

> [!info] 补证·直接构造
> 令切线角 $\theta=\log s$。积分 $r'=(\cos\theta,\sin\theta)$ 可取
> $$r(s)=\frac{s}{2}\big(\cos\theta+\sin\theta,\ \sin\theta-\cos\theta\big).$$
> 由 $\theta'=1/s$ 回代求导即得上述单位切向量。因此全长 $\int_0^1 ds=1$，而 $|r''|=1/s$ 在左端无界。又 $|r|=s/\sqrt2$，极角为 $\log s-\pi/4$，故图中螺线趋向原点。端点 $s=0$ 不在定义域。

标准展式。

Frenet $+$ 泰勒展开）

![曲线上一点引出左上、右上和向右微升三箭，右有小字](f5-taylor.png)

〔图旁“以点为…”末笔连写。〕

> [!info] 补算·以该点标架为轴
> 对 $C^3$ 单位速曲线，设 $s_0$ 附近 $k>0$。以 $r(s_0)$ 为原点，以 $\alpha,\beta,\gamma$ 在该点的取值为坐标轴。由 $r''=k\beta$，$r'''=-k^2\alpha+k'\beta+k\tau\gamma$，代入三阶泰勒式即得
> $$r(s_0+h)-r(s_0)=\left(h-\frac{k^2h^3}{6}\right)\alpha+\left(\frac{kh^2}{2}+\frac{k'h^3}{6}\right)\beta+\frac{k\tau h^3}{6}\gamma+o(h^3).$$
> 系数均在 $s_0$ 取值。二次项显示弯曲，偏离密切平面的首个可能非零项为三次项。

### 一般参数下的对齐续证

〔右上蓝笔〕$\tilde s=s_2\circ\lambda(t)$，

$\tilde s=s$，

$\tilde k_1(s)=k_1\circ t(s)$，

$\tilde\tau_1(s)=\tau_1(t_1(s))$，

$\ldots\quad\tilde k_1(s)=\tilde k_2(s)$。

> [!info] 补证·省略部分
> 这里 $t=t_1$。对 $q=k,\tau$ 各有 $\tilde q_1(s)=q_1(t_1(s))=q_2(\lambda(t_1(s)))=q_2(u_2(s))=\tilde q_2(s)$，正好满足同弧长唯一性定理的两条条件。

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

> [!info] 订正与补证·两个符号
> 记 $v_i=V_i$，横线和波浪线都表示弧长参数化后的量。对正则换参，$\varepsilon=\operatorname{sgn}\varphi'$ 在区间上恒定。求导取模得 $v_2(\varphi(t))|\varphi'|=v_1(t)$，故 $s_1(t)=\varepsilon s_2(\varphi(t))+c$。取 $s=s_2$ 就是纸上的公式。
> 以下限于 $\mathbb R^3$ 中 $k>0$ 的曲线。设 $\delta=\det A$。对 $\chi_2$ 求前三阶导数，依次出现 $\varepsilon A,A,\varepsilon A$。叉积的模不变，混合积只多出 $\delta$。因此挠率行左端应为 $\tilde\tau_2(s)$，换向本身不翻转挠率符号。
> 反过来，选定对应点求 $c=s_1^*-\varepsilon s_2^*$ 后，要验证区间对应和两式在整个区间成立。若 $\delta=-1$，先对第一条曲线作一次固定镜像，否则保持原样。再按 $\varepsilon s+c$ 换参。由同弧长唯一性得余下的保向运动。合成即得所求 $A,b$，且 $\varphi(t)=t_2(\varepsilon(s_1(t)-c))$。一般维数下不能直接套用这组三维不变量。

### 例题的两条参数曲线

eg. $r_1(t)=(\cos t,\sin t,t^2)$，

$g(u)=u+\sin u$，

$r_2(u)$ 〔大圆括号第一行〕$\dfrac{\sqrt3}{2}\cos g(u)-\dfrac{\sqrt2}{4}\sin g(u)+\dfrac{\sqrt2}{4}g(u)^2+2$，

〔第二行〕$\dfrac12\cos g(u)+\dfrac{\sqrt6}{4}\sin g(u)-\dfrac{\sqrt6}{4}g(u)^2-1$，

〔第三行〕$\dfrac{\sqrt2}{2}\sin g(u)+\dfrac{\sqrt2}{2}g(u)^2+3$。

〔蓝笔〕$V_1(t)=\|r_1'(t)\|=\sqrt{1+4t^2}$，

$r_1'(t)=(-\sin t,\cos t,2t)$，

$r_1''(t)=(-\cos t,-\sin t,2)$。

> [!info] 补解·先按系数识别
> 把三行中 $\cos g,\sin g,g^2$ 的系数依次作列，常数项作平移，得
> $$A=\begin{pmatrix}\sqrt3/2&-\sqrt2/4&\sqrt2/4\\1/2&\sqrt6/4&-\sqrt6/4\\0&\sqrt2/2&\sqrt2/2\end{pmatrix},\qquad b=(2,-1,3)^T.$$
> 前两列为正交单位向量，叉积正好是第三列，故 $A\in SO(3)$。按列向量计算，代回逐行得到 $r_2(u)=Ar_1(g(u))+b$。于是可以取 $t=g(u)$。$g'(u)=1+\cos u\ge0$，仅在奇数倍 $\pi$ 处为零，故 $g$ 严格递增。$g(u)-u$ 有界，故值域为实轴。反函数 $\varphi=g^{-1}$ 处处存在，但在这些零速点对应的参数处没有有限导数。作为正则换参，要分段避开零速点。

## 平面曲率与空间曲线例题续算

### 平面曲线

平面曲线。〔标题末字上一短蓝竖。〕

$k_r(t)=\dfrac{x'y''-x''y'}{(x'+y')^{3/2}}$。

$k(\theta)=\dfrac{r^2+2r'^2-rr''}{(r^2+r'^2)^{3/2}}$。

> [!info] 订正与证明·有向曲率
> 设 $p(t)=(x(t),y(t))$ 正则，$v=|p'|$。令 $\alpha=p'/v$，$\beta_r$ 是 $\alpha$ 逆时针旋转 $\pi/2$ 得到的单位法向。以 $s$ 计弧长，有 $p''=v'\alpha+v^2k_r\beta_r$，故 $\det(p',p'')=v^3k_r$。第一式分母应为 $(x'^2+y'^2)^{3/2}$。普通非负曲率为 $|k_r|$。
> 用极角作参数，令 $e=(\cos\theta,\sin\theta)$，$e_\perp=e'$。则 $(re)'=r'e+re_\perp$，$(re)''=(r''-r)e+2r'e_\perp$。行列式为 $2r'^2-r(r''-r)$，速率平方为 $r^2+r'^2$，代入得到第二式，需 $r^2+r'^2>0$。

$\alpha'(s)=\theta'(s)\beta_r(s)$

〔括注“由定向 逆时”，中间连笔。〕

$x'(\theta)=\cos(os)$〔括号内首笔成圈〕，

$y'(0)=\sin\theta(s)$〔左侧为圈形〕。

积分得曲线即可。

$\dfrac{d\theta}{ds}=k_r(s)$。

> [!info] 释义与补算·由曲率还原
> 这里 $\theta$ 改指切向角。写 $\alpha=(\cos\theta,\sin\theta)$，则 $\alpha'=\theta'(-\sin\theta,\cos\theta)=\theta'\beta_r$。所以两分量按 $x'(s)=\cos\theta(s),\ y'(s)=\sin\theta(s)$ 理解，右下角速度正是切向角对弧长的导数。给定连续 $k_r$ 后取
> $$\theta(s)=\theta_0+\int_{s_0}^s k_r(u)\,du,\quad p(s)=p_0+\int_{s_0}^s(\cos\theta(u),\sin\theta(u))\,du.$$
> 求导检验 $|p'|=1$ 且有向曲率正是 $k_r$。改变 $p_0,\theta_0$ 只造成平移和旋转。

### 例题续算与不变量比较

〔右上蓝笔〕$r_1'''(t)=(\sin t,-\cos t,0)$。

$\|r_1'\times r_1''\|^2=4t^2+5$。

$k_1(t)=\dfrac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}}$。

$\tau_1(t)=\dfrac{\langle r_1'\times r_2'',r_1'''\rangle}{\|r_1'\times r_1''\|^2}$

$=\dfrac{2t}{4t^2+5}$。

> [!info] 订正与补算
> 混合积中 $r_2''$ 应为 $r_1''$，叉积为 $(2\cos t+2t\sin t,\ 2\sin t-2t\cos t,\ 1)$。平方和中两项 $8t\sin t\cos t$ 相消，得 $5+4t^2$，与三阶导作点积得 $2t$。再除以相应分母，得纸上两数值式。

对 $r_2(u)$

同　$g'(u)=1+\cos(u)$，

$V_2=g'(u)\sqrt{1+4g(u)^2}$，

$k_2(u)=\dfrac{\sqrt{4g(u)^2+5}}{(1+4g(u)^2)^{3/2}}$，

$\tau_2(u)=\dfrac{2g(u)}{4g(u)^2+5}$。

> [!info] 补证·链式法则
> 令 $w=g(u)$，以下 $r_1$ 的各阶导均在 $w$ 处取值。$r_2'=Ar_1'g'$，$r_2''=A(r_1''g'^2+r_1'g'')$，$r_2'''=A(r_1'''g'^3+3r_1''g'g''+r_1'g''')$。于是 $r_2'\times r_2''=g'^3A(r_1'\times r_1'')$，混合积为 $g'^6$ 乘原混合积，速率为 $g'V_1(w)$。约去正的 $g'$ 各次幂，得到右栏结果。$u=(2m+1)\pi$ 时 $V_2=0$，此处曲率与挠率的分式只表示由正则段给出的延拓值。

### 由挠率推换参时的分支

$\exists\varphi$

$r_2(\varphi(t))=Ar_1(t)+b$，

$\tau_2(\varphi(t))=\det(A)\tau_1(t)$，

代入 $\varphi(t)=u$，则

由 $\tau_2(\varphi(t))=\tau_1(t)$

$g(\varphi(t))=t$。〔右侧红色五角星。〕

$\varphi'(t)=\dfrac{1}{1+\cos(\varphi(t))}$。

$g(\varphi(0))=0\Rightarrow\varphi(0)=0$。

> [!info] 订正与补证·红星的条件
> 前页按系数找出的 $A$ 满足 $\det A=1$。只由两挠率相等，设 $w=g(\varphi(t))$，交叉相乘得到 $(w-t)(5-4wt)=0$。例如 $t=1$ 时 $w=5/4$ 也给同样挠率。要推出红星式，可再用曲率。令 $q=4t^2\ge0$，则 $k_1^2=(q+5)/(q+1)^3$，对 $q$ 求导为 $-(2q+14)/(q+1)^4<0$。曲率相同迫使 $w^2=t^2$，挠率相同迫使 $w=t$。若容许 $\det A=-1$，同样得到 $w=-t$，可取 $A$ 右乘 $\operatorname{diag}(1,-1,1)$ 后配合 $\varphi(t)=g^{-1}(-t)$。
> 沿正号分支，隐式求导得 $g'(\varphi(t))\varphi'(t)=1$，在正则段上即为纸上导数。由 $g(0)=0$ 和严格递增知 $\varphi(0)=0$，故 $\varphi'(0)=1/2$。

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

> [!info] 订正与补算·回代校验
> $g'(0)=2,\ g''(0)=0$，故 $r_2'(0)=2Ar_1'(0)=(-\sqrt2/2,\sqrt6/2,\sqrt2)$，模长为 2。原式第一坐标若用 $-\sqrt6/2$，模长为 $\sqrt5$，不能导出下行 $T_2$。又 $r_2''(0)=4Ar_1''(0)$，两速度、加速度的叉积满足 $r_2'\times r_2''=8A(2,0,1)^T$。因此 $B_2=AB_1$，分子第二项为 $8-2\sqrt6$，而
> $$N_2=AN_1=\frac{1}{2\sqrt5}(-\sqrt3+\sqrt2,\,-1-\sqrt6,\,2\sqrt2)^T.$$
> 这里 $E_i$ 取列标架，$E_i^TE_i=I$，$E_2=AE_1$。因 $r_1(0)=(1,0,0)$，得到 $A=E_2E_1^T$ 和 $b=r_2(0)-Ar_1(0)=(2,-1,3)^T$。这与按三行系数直接识别的结果相同。


## 7. 第 7 页：由初始标架恢复刚体运动

页 6 末定义 $E_i=(T_i,N_i,B_i)$ 后，页 7 继续写

$$E_2=A E_1,qquad E_2E_1^{-1}=A.$$

因此旋转（或正交线性部分）可由初始标架求得。平移项按原稿写作

$$b=r_2(
arphi(0))-A r_1(0)=(2,-1,3).$$

这一步与第 5–6 页的曲率、挠率匹配相接。第 7 页没有新的正文段落或图，余下纸面为空白。

<span style="color:#2458b5">【核验】页 7 首行下标为 $E_2$，第二式为 $E_2E_1^{-1}=A$；由 $E_2=A E_1$ 直接得到。不要把首行误读成 $E_1=A E_1$。</span>

---

## 分段 2：continuation-dg_a_finish_008_014

本稿在保真转写之后整理论证。与原板书不同之处用“订正”标明。页 8–11 虽已有旧提议稿，本稿仍从原图复核后重排。

## 8–10：微分、切空间和对偶基

正则参数化 `r:U⊂R²→R³` 在 `p=r(u,v)` 处给出
\[
dr_q(a\partial_u+b\partial_v)=a r_u+b r_v,
\qquad T_pS=\operatorname{span}\{r_u,r_v\}.
\]
沿曲线 `γ(t)=r(u(t),v(t))`，
\[
\gamma'(t)=r_u u'(t)+r_v v'(t),
\qquad dr=r_u,du+r_v,dv.
\]
`du,dv` 应理解为切空间的对偶基 `r_u^*,r_v^*`，不是另一个外在向量。若 `X=a r_u+b r_v`，则
\[
df_p(X)=\tilde f_u a+\tilde f_v b,
\quad\tilde f=f\circ r.
\]

换坐标 `\tilde r=r\circ\phi` 时，
\[
D\tilde r=Dr\,D\phi,
\qquad
\tilde r_{\tilde u}\times\tilde r_{\tilde v}
=\det(D\phi)(r_u\times r_v)\circ\phi.
\]
因此只要 `det(Dφ)≠0`，正则性保持。p9 黑字 `r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v` 是可见的板书重复错误，红色矩阵和链式法则表明第一项应是 `u_{\bar v}r_u`。保真稿保留黑字，复习稿用正确式。

抛物面例 `r(u,v)=(u,v,u²+v²)`、`f=z-x-y` 给出
\[
\tilde f=u^2+v^2-u-v,
\quad \tilde f_u=2u-1,\quad \tilde f_v=2v-1,
\]
临界点 `(1/2,1/2)`。切平面既可用 `(r_u×r_v)·(x-p)=0`，也可用隐式函数 `F=0` 的 `ker dF_p`。

## 11：内蕴切空间和正则参数变换

内蕴切向量是作用于光滑函数的导子 `a∂u+b∂v`，参数化只在需要外在识别时把它送到 `a r_u+b r_v`。度量是每个切空间中的光滑变化内积，坐标基下写 `g=(g_ij)`。

**订正 p11 红末式**
\[
|r_u\times r_v|^2=EG-F^2
\]
所以
\[
\|r_u\times r_v\|=\sqrt{EG-F^2}.
\]
原图将叉积向量直接写成 `√(EG−F²)`，向量/标量不匹配，保真稿不改。

Monge 图只在投影 `(x(u,v),y(u,v))` 的雅可比不为零时可局部写 `u=u(x,y),v=v(x,y)`，这是反函数定理的使用条件。

## 12：第一基本形式和坐标变换

令
\[
G=\begin{pmatrix}E&F\\F&G\end{pmatrix}
=\begin{pmatrix}r_u\cdot r_u&r_u\cdot r_v\\r_u\cdot r_v&r_v\cdot r_v\end{pmatrix}.
\]
对 `X=(du,dv)^T`、`Y=(δu,δv)^T`，
\[
I(X,Y)=X^TGY,
\quad I(X,X)=Edu^2+2Fdu,dv+Gdv^2.
\]
正定性来自正则参数化的线性无关性。坐标线正交当且仅当 `F=0`。

若旧坐标由新坐标给出 `(u,v)=φ(\tilde u,\tilde v)`，取 `J=Dφ`，则
\[
\tilde G=J^T(G\circ φ)J.
\]
若板书的 `J` 定义反向，矩阵乘积次序需同时反向。p12 红笔有“`du dv` 是对偶向量？”的问句，应理解为对偶坐标一形式，而非普通切向量。

## 13：面积、等距和例子

面积元
\[
dA=\sqrt{\det G}\,du,dv=\sqrt{EG-F^2}\,du,dv.
\]
换参后
\[
\sqrt{\det\tilde G}=\sqrt{\det(G\circ φ)}|\det Dφ|,
\]
而积分变量换元的 `|det Dφ|` 正好抵消，因此面积是参数化独立的。

局部等距的坐标条件是
\[
g_1=δ^*g_2,
\quad G_1=J^T(G_2\circ δ)J.
\]
它保留长度、角度、面积等内蕴量，嵌入空间中的弯曲形态可变。

例 1 的圆锥与平面极坐标通过 `ρ=√(1+k²)u`、`φ=v/√(1+k²)` 局部等距。全局上圆锥绕尖点的角域仍需单独检查。

例 2 对 `I=(1+u²)du²+2u,du,dv+dv²`，令 `\tilde v=v+φ(u)`，原图展开为
\[
I=(1+u^2-2uφ'+(φ')^2)du^2+2(u-φ')du,d\tilde v+d\tilde v^2.
\]
取 `φ'=u` 消去交叉项，并得 `I=du²+d\tilde v²`。一般 `E,F,G` 情形消交叉项需满足 `φ'=F/G`，原板书单写 `φ'=u` 是该具体系数下的结果。

例 3 的变换 `ξ=(u+1)/2, η=2v` 把 `du²+(u+1)²dv²` 变成 `4dξ²+ξ²dη²`。

## 14：保角、等温坐标和投影

保角映射满足
\[
δ^*g_2=λ^2g_1,
\quad λ>0.
\]
长度缩放为 `λ`，二维面积缩放为 `λ²`。所以 p14 蓝笔面积行若只出现一个 `λ`，应视为板书记号/推导疑点，不能当作二维面积定理。

平面反演 `ρ↦r²/ρ` 给出
\[
(dρ')²+ρ'^2dθ²=\frac{r^4}{ρ^4}(dρ²+ρ²dθ²),
\]
它是保角的。旋转曲面
\[
r=(f(v)\cos u,f(v)\sin u,g(v))
\]
有 `E=f²,F=0,G=f'²+g'²`。球面度量
\[
R²dθ²+R²\sin²θ,dφ²
\]
是第 15 页继续求平面保角坐标的起点。

## 原稿疑字与处理

- p11 首行 `d\tilde y=(?)d\tilde x` 的系数在原图未写，逆号行按可见笔画转写，不以链式法则补出一个未写的函数。
- p12 左上关于 `g_{αβ}(x)(du^αdu^β)` 的短注字形不稳，保留图像指针。
- p14 左上蓝笔 `W,\bar W,λ` 草算被重笔覆盖，只总结可辨的保角结论，不猜每个中间符号。
- p14 右中矩阵行的 `J/J^T` 方向依赖板书对 `J` 的定义，保真稿保持原乘积，复习稿采用明确约定。

---

## 分段 3：continuation-dg_a_finish_015_022

## 1. Möbius 变换与圆盘自同构（15–16 页）

分式线性变换写成
\[
f(z)=\frac{az+b}{cz+d},\qquad ad-bc\ne0.
\]
矩阵乘非零标量给同一个 Riemann 球面变换，因此
\[
PGL(2,\mathbb C)=GL(2,\mathbb C)/\mathbb C^*.
\]
三个互异点可被归一化到 `0,1,∞`。若只要求 `p\mapsto0,q\mapsto∞`，可用 `\psi(z)=(z-p)/(z-q)`，还留有尺度自由度。

单位圆盘的标准自同构由
\[
\phi_a(z)=\frac{z-a}{1-\bar a z},\qquad a\in D,
\]
给出，并满足 `\phi_a(a)=0`、`\phi_a^{-1}=\phi_{-a}`。若 `f:D\to D`，则对任意 `a,z∈D`
\[
\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|
\leq
\left|\frac{z-a}{1-\bar a z}\right|.
\]
令 `g=\phi_{f(a)}\circ f\circ\phi_a^{-1}` 后有 `g(0)=0`，Schwarz 引理给 `|g(w)|≤|w|`。非零点取等号时，`g(w)=e^{i\theta}w`。

页 16 的不动点例把 `1,-1` 送到 `0,∞`：
\[
\psi(z)=\frac{z-1}{z+1},\qquad \psi T\psi^{-1}(w)=\lambda w.
\]
原稿给出的特例迭代是 `S^n(w)=(1/2)^n w`。不要从残行外推一般 `\lambda`。

**分类提示。** 原稿以 `t=\operatorname{tr}A` 的实性和大小作课堂分类，页面同时写了椭圆、抛物、伸缩等旁注。严格的 `PSL(2,\mathbb C)` 分类通常需结合特征值或 `\operatorname{tr}^2`，不能只以复迹模值作普遍断言。此处保留原笔记，避免将复习解释冒充原文。

## 2. 可展与直纹曲面（17 页）

圆柱
\[
r(\theta,z)=(R\cos\theta,R\sin\theta,z)
\]
的第一基本形式是
\[
I=R^2d\theta^2+dz^2.
\]
在局部坐标 `x=R\theta,y=z` 下与平面 `dx^2+dy^2` 相同，因此圆柱局部可展开到平面。绕一周的全局接缝不由局部等距式消除。

直纹曲面
\[
r(u,v)=a(u)+v l(u)
\]
满足
\[
r_v=l,\qquad r_u=a'+v l'.
\]
母线方向固定 `u` 时，若切平面沿母线不变，则法向 `r_u\times r_v` 随 `v` 只改变倍数。计算得
\[
(a'(u)\times l'(u))\times l(u)=0
\quad\Longleftrightarrow\quad
(a'(u),l(u),l'(u))=0.
\]
圆柱、锥面与曲线切线曲面是课堂中出现的例子。切线曲面 `r=a(u)+v a'(u)` 在原曲线处可能不正则，`K=0` 应理解为正则部分的结论。

## 3. 第二基本形式（18 页）

单位速度曲线的切线曲面 `r(s,t)=\gamma(s)+tT(s)` 给
\[
I=(1+t^2\kappa^2)ds^2+2,ds,dt+dt^2.
\]
给定单位法向 `n=(r_u\times r_v)/|r_u\times r_v|`，原稿约定第二基本形式为
\[
II=-dr\cdot dn=Ldu^2+2Mdu,dv+Ndv^2,
\]
其中
\[
L=-r_u\cdot n_u,\qquad M=-r_u\cdot n_v,\qquad N=-r_v\cdot n_v.
\]
由 `r_u\cdot n=r_v\cdot n=0` 和混合偏导可得 `r_u\cdot n_v=r_v\cdot n_u`。平面 `II=0`。球面按本页法向约定满足 `II=-(1/R)I`。

Taylor 式
\[
f(a+h)=f(a)+Df_a(h)+\frac12h^TH_f(a)h+o(|h|^2)
\]
提示第二基本形式是曲面法向二阶偏离的系数，具体系数为 `L=r_{uu}\cdot n,M=r_{uv}\cdot n,N=r_{vv}\cdot n`。

## 4. 法曲率与高斯映射（19–20 页）

对单位速度曲线，取 Frenet 标架 `(\alpha,\beta,\gamma)`：
\[
\alpha'=\kappa\beta,\qquad
\beta'=-\kappa\alpha+\tau\gamma,\qquad
\gamma'=-\tau\beta.
\]
曲面法向为 `n` 时，法曲率是
\[
k_n=\alpha'\cdot n=-\alpha\cdot n'.
\]
任意参数 `t` 给
\[
k_n(t)=\frac{r''(t(s))\cdot n(s)}{|r'(t(s))|^2}.
\]
若空间曲率向量主法向为 `\beta`，两者夹角为 `\theta`，则
\[
k_n=\kappa\cos\theta.
\]
高斯映射 `g:S\to S^2` 把 `p` 送到 `n(p)`。自然识别两个切平面后，`Dg` 是 `T_pS` 上的线性变换。形算子
\[
W=-Dg
\]
是自伴的，且
\[
II(X,Y)=\langle W X,Y\rangle.
\]
任意参数曲线方向的法曲率为
\[
k_n=L\left(\frac{du}{ds}\right)^2+2M\frac{du}{ds}\frac{dv}{ds}+N\left(\frac{dv}{ds}\right)^2.
\]
法截曲线是平面曲线，故其主法向 `\beta=\pm n`，有 `|k_n|=\kappa`。曲率向量分解为
\[
\alpha'=k_n n+k_g e,
\]
其中 `k_g` 是测地曲率。`k_g=0` 时为测地线。

## 5. 主曲率、Euler 公式和曲率线（21–22 页）

由于 `W` 自伴，可取正交主方向 `e_1,e_2` 及特征值 `k_1,k_2`。单位方向
\[
e=\cos\theta e_1+\sin\theta e_2
\]
上的法曲率满足 Euler 公式
\[
k_n(\theta)=k_1\cos^2\theta+k_2\sin^2\theta.
\]
主方向是法曲率的极值方向。曲率线的切向为主方向。原稿引用 Rodrigues 条件 `dn(t)/dt\parallel dr(t)/dt`，并举旋转面的经线、纬线。

主曲率给
\[
H=\frac{k_1+k_2}{2},\qquad K=k_1k_2=\det W,
\]
并满足
\[
\lambda^2-2H\lambda+K=0.
\]
球面按原法向约定有 `k_1=k_2=-1/R`，所以 `K=1/R^2,H=-1/R`。半径 `a` 的圆柱有 `k_1=-1/a,k_2=0`，所以 `K=0,H=-1/(2a)`。`K` 不随法向反向改变，`H` 随法向反向变号。

第 22 页同时给出 `K<0` 马鞍、`K>0` 凸面、`K=0` 柱面示意，并引入活动标架 `(r,r_u,r_v,n)`、下标微分和 Einstein 求和。对 `r_\alpha\cdot n=0` 求导得到
\[
r_{\alpha\beta}\cdot n+r_\alpha\cdot n_\beta=0,
\qquad r_{\alpha\beta}=r_{\beta\alpha}.
\]

## 6. 局部分类结论与跨页接缝

原稿列出：

- `II=0` 时，法向 `n` 为常量，曲面局部在平面内。
- `II=cI` 时，若 `c` 是常数，则 `dn+c,dr=0`，所以 `n+c r` 为常向量，曲面局部在球面上。若 `c=0`，退化为平面情形。

第 22 页只看到了
\[
n_u=-c r_u,\qquad n_v=-c r_v.
\]
第 23 页继续 `n+c r` 的常向量计算。故学习时把球面结论标为跨页证明，不能把第 22 页蓝笔未完部分当作页内完成证明。

