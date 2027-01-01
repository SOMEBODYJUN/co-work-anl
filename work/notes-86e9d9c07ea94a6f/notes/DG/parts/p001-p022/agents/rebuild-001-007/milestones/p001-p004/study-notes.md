# 微分几何 · 从等距变换到空间曲线

原文及原图用正文排印，蓝框标补充或订正，红字标原稿待填处。

## 目录

1. [[#等距变换、标架与参数化]]
2. [[#弧长参数与活动标架]]
3. [[#标架方程、曲率和挠率]]
4. [[#一般参数的公式与曲线论基本定理]]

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
