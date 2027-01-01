# 微分几何复习 · 物理页 15–22

[[#17A 圆柱与平面]] · [[#17B 柱面、锥面与切线面]] · [[#17C 直纹面可展的充要条件]] · [[#18A 切线面的第一基本形式]] · [[#18B 第二基本形式与法向]] · [[#18C 高度与弯曲]] · [[#18D 曲线上的运动]] · [[#18E 切线面计算旁证]] · [[#18F 泰勒展开与第二型的两种写法]]

### 17A 圆柱与平面

分类描述，与平面欧氏度量等距的曲面。

**3.6 可展曲面**　圆柱面 $x^2+y^2=R^2$，$(x,y,z)\Rightarrow(R\cos\theta,R\sin\theta,z)$。

$$
I_1=R^2(d\theta)^2+dz^2,\qquad I_{\text{平}}=dx^2+dy^2.
$$

$\phi:\begin{cases}y=z,\\x=R\theta.\end{cases}$ 等距映射。

> [!info] 说明
> 平面坐标另记 $(X,Y)$，则 $dX^2+dY^2=R^2d\theta^2+dz^2$。要取单值展开须局部选角或沿一条母线剪开，因为 $\theta$ 增加 $2\pi$ 时 $X$ 增加 $2\pi R$。

### 17B 柱面、锥面与切线面

一般柱面。图画不规则闭曲线，内点作向上直箭头穿过上边。一般锥面。上口是不规则闭曲线，两侧粗直线及内部细母线向下汇聚于同一顶点。

直纹面 $r=a(u)+v\ell(u)$，$(u,v)$。图中波形曲线标 $u$，右端标 $a(u)$；左端交一条自左上至右下的直线，标 $\vec\ell(u)$，线上有黑点及两处指向左上的箭头，交点另有向右上的箭头。

- 柱　$r=a(u)+v\ell$。
- 锥　$r=a+v\ell(u)$。
- 切线面　$r=a(u)+va'(u)$。

可展，沿母线，切平面不变。直纹 $>$ 可展。

> [!info] 说明
> 三类的方向导数 $\ell'$、准线导数 $a'$、向量 $a'\times\ell$ 分别为零，故各自满足下述判据。讨论切平面限于正则部分，须避开锥顶和切线面的奇异棱。包含关系严格，例如 $r(u,v)=(u,v,uv)$ 可取 $a=(u,0,0),\ \ell=(0,1,u)$，混合积恒为 1。

### 17C 直纹面可展的充要条件

直纹面可展 iff $(a',\ell,\ell')=0$。即 $a',\ell(u),\ell'(u)$ 线性相关。

$r_u,r_v$，固定 $u$ 时，对 $\forall v$，有
$$
r_v=\ell(u),\qquad r_u=a'+v\ell',
$$
取
$$
N(u,v)=r_u\times r_v=a'(u)\times\ell(u)+v\big(\ell'(u)\times\ell(u)\big).
$$
$\forall u_0$，$N(u_0,v)$ 对 $\forall v$ 均平行，因为可展，切面必须在 $r_v=\ell(u)$ 上了。图中斜线箭头朝左上，线上取两点各引射线，有折角标记，蓝色和红色阴影片分处左上、右下并局部重叠。

$$
(\vec A+\vec Bv_1)\times(\vec A+\vec Bv_2).
$$
由分配律拆开后，$(v_2-v_1)A\times B=0$ iff $A\times B=0$。则 $a'(u)\times\ell(u)$ 与 $\ell'(u)\times\ell(u)$ 保持平行，
$$
(a'\times\ell)\times(\ell'\times\ell)=0.
$$

〔小记〕bac、cab〔按下式恢复〕。由拉格朗日恒等
$$
a\times(b\times c)=b\cdot(a\times c)-c(a\times b).
$$
$$
\ell'\underbrace{((a'\times\ell)\cdot\ell)}_{0}
-((a'\times\ell)\cdot\ell')\ell
=-\ell((a'\times\ell)\cdot\ell')=0.
$$
则 $(a',\ell,\ell')=0$。

> [!info] 订正及逆向证明
> 原恒等式括号里两处叉号按实际代入应为点积。正确的三重向量积公式为 $x\times(y\times z)=y(x\cdot z)-z(x\cdot y)$，逐分量展开即可验证。记 $A=a'\times\ell,\ B=\ell'\times\ell$。正则处 $A+vB\ne0$，因而 $\ell\ne0$。取不同的 $v_1,v_2$，法向平行等价于 $A\times B=0$，而上式给 $A\times B=-\ell(a',\ell,\ell')$。反过来混合积为零便使任意两非零法向平行。相应切面都含同一条母线，故重合；这也包括 $A$ 或 $B$ 之一为零的情形。

### 18A 切线面的第一基本形式

切平面，用 Frenet 标架。
$$
I=(1+t^2k^2)(ds)^2+2\,ds\,dt+dt^2.
$$
不存在 $\tau$，则取平面曲线，则切线面是个平面。可展曲面 $\overset{\phi}{=}$ 平面。

### 18B 第二基本形式与法向

**3.7 第二基本形式**

$dr=r_u\,du+r_v\,dv$。$dn$ 为 $dr$ 法向量。
$$
\mathrm{II}=-dr\cdot dn\Rightarrow
L=-r_u\cdot n_u,\quad M=-r_u n_v,\quad N=-r_v n_v.
$$
$$
\mathrm{II}=L(du)^2+2M\,du\,dv+N(dv)^2.
$$
$r_u,r_v$，
$$
n(u,v)=\frac{r_u\times r_v}{|r_u\times r_v|}.
$$
计算时 $r_u\cdot n=0=r_v\cdot n=0$（相垂直），分别求 $\partial_u,\partial_v$。也得 $r_u\cdot n_v=r_v\cdot n_u$（$r_{uv}=r_{vu}$）。

> [!info] 订正与计算
> 垂直于 $dr$ 的是 $n$。对 $n\cdot n=1$ 求导得 $n\cdot dn=0$，故 $dn$ 在切平面内，一般不垂直于 $dr$。对 $r_i\cdot n=0$ 作 $j$ 偏导得 $-r_i\cdot n_j=r_{ij}\cdot n$，混合偏导对称给出中项系数 $2M$。前节的 $N(u,v)$ 是未归一化法向，此处 $N$ 是标量系数。

### 18C 高度与弯曲

图画一条开口向上的弧，底点作向右水平线及向上竖箭头，底点与右上点 $(\delta u,\delta v)$ 以斜弦相连，虚线横投至竖轴，花括号标 $\delta$。图中写 $\delta=\mathrm{II}+o(\|\delta d\|^2)$〔按图意恢复增量〕。〔原蓝笔〕看弯曲程度。泰勒展开后，是在上面的投影。

$$
\mathrm{II}_{\text{平}}=0,\qquad
\mathrm{II}_{\text{球}}=-\frac1R I_{\text{球}}.
$$

> [!info] 核验
> 平面上 $n$ 为常向量。半径 $R$ 的球以球心为原点取外法向 $n=r/R$，故 $dn=dr/R$，代入定义得到负号。反向选法向，第二型变号。图的高度式须有 $1/2$，见泰勒展开。

### 18D 曲线上的运动

在曲线论中，$\ell$ 曲线 $\subset E^3$。点运动〔花括号两支，数词按上下文恢复〕，沿曲线一个，外在二个。<span style="color:red">〔原圈问号〕？</span>

> [!info] 释疑
> 曲线只有一个切向自由度。把弧长 $s$ 作坐标，内在度量为 $ds^2$。嵌入三维空间后，切线的正交补为二维，Frenet 标架中的主法向与副法向给出两个法向方向。若问空间曲线的外在形状，曲率非零时还需曲率与挠率两个函数；不能把曲线的内在长度与外在弯曲等同。下一页分别看 $dr$ 和 $dn$。

### 18E 切线面计算旁证

$\Rightarrow$ proof　切线，$r(s)$ 弧长参数。$\chi(s,t)=r(s)+tr'(s)$。算出 $I$。

> [!info] 补证
> 设 $T=r',\ T'=k\beta$。则 $\chi_s=T+tk\beta,\ \chi_t=T$，故 $E=1+t^2k^2,\ F=G=1$，$EG-F^2=t^2k^2$。这正是左上角的度量。“不存在 $\tau$”指公式里没有挠率项。取 $\theta(s)=\int_{s_0}^sk(\sigma)\,d\sigma$，积分单位向量 $(\cos\theta,\sin\theta)$ 作平面准线，所得切线面具有相同的第一型。两组参数化在 $tk\ne0$ 处局部可逆，由相同参数配对即得局部等距。

### 18F 泰勒展开与第二型的两种写法

泰勒展开，$\mathbb R^n\to\mathbb R$。
$$
f(a+h)=f(a)+Df_a(h)+\frac12h^TH_f(a)h+o(|h|^2).
$$
在 $H_f$ 处双箭头向上指一张二阶偏导矩阵〔原简写，左上 $\partial^2/\partial u^2$，两侧混偏记号，下右形如 $\partial/\partial u$〕。

$h=(\delta x_1,\delta x_2,\ldots,\delta x_n)$。乘上 $\vec n$ 后，剩下 $\dfrac{h^TH_f(a)h}{2}$。所以
$$
L=r_{uu}\cdot n,\quad M=r_{uv}\cdot n,\quad N=r_{vv}\cdot n.
$$
对于两个不同的 $d^2r\,n$ 与 $(-dr\,dn)$。

> [!info] 补全与订正
> 对曲面的三个分量分别展开，取 $h=(\delta u,\delta v)^T$。也可直接取 $f(u,v)=r(u,v)\cdot n(a)$，把法向固定在基点。此时 $H_f(a)=\begin{pmatrix}L&M\\M&N\end{pmatrix}$，右下是 $f_{vv}$。用增量消去常数项，一次项由正交性消失，得有向高度
> $$
> (r(a+h)-r(a))\cdot n(a)=\frac12\mathrm{II}_a(h,h)+o(\|h\|^2).
> $$
> 两种写法为同一个二次型。对 $dr\cdot n=0$ 再微分即得 $d^2r\cdot n=-dr\cdot dn$。
