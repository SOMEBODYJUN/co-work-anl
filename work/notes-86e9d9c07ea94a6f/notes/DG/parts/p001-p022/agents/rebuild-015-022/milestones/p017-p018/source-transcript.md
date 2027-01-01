# 微分几何原序转写 · 物理页 15–22

## 第 17 页

### 17A 圆柱与平面

分类描述，与平面欧氏度量等距的曲面。

**3.6 可展曲面**　圆柱面 $x^2+y^2=R^2$，$(x,y,z)\Rightarrow(R\cos\theta,R\sin\theta,z)$。

$$
I_1=R^2(d\theta)^2+dz^2,\qquad I_{\text{平}}=dx^2+dy^2.
$$

$\phi:\begin{cases}y=z,\\x=R\theta.\end{cases}$ 等距映射。

### 17B 柱面、锥面与切线面

一般柱面。图画不规则闭曲线，内点作向上直箭头穿过上边。一般锥面。上口是不规则闭曲线，两侧粗直线及内部细母线向下汇聚于同一顶点。

直纹面 $r=a(u)+v\ell(u)$，$(u,v)$。图中波形曲线标 $u$，右端标 $a(u)$；左端交一条自左上至右下的直线，标 $\vec\ell(u)$，线上有黑点及两处指向左上的箭头，交点另有向右上的箭头。

- 柱　$r=a(u)+v\ell$。
- 锥　$r=a+v\ell(u)$。
- 切线面　$r=a(u)+va'(u)$。

可展，沿母线，切平面不变。直纹 $>$ 可展。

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

## 第 18 页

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

### 18C 高度与弯曲

图画一条开口向上的弧，底点作向右水平线及向上竖箭头，底点与右上点 $(\delta u,\delta v)$ 以斜弦相连，虚线横投至竖轴，花括号标 $\delta$。图中写 $\delta=\mathrm{II}+o(\|\delta d\|^2)$〔按图意恢复增量〕。〔原蓝笔〕看弯曲程度。泰勒展开后，是在上面的投影。

$$
\mathrm{II}_{\text{平}}=0,\qquad
\mathrm{II}_{\text{球}}=-\frac1R I_{\text{球}}.
$$

### 18D 曲线上的运动

在曲线论中，$\ell$ 曲线 $\subset E^3$。点运动〔花括号两支，数词按上下文恢复〕，沿曲线一个，外在二个。<span style="color:red">〔原圈问号〕？</span>

### 18E 切线面计算旁证

$\Rightarrow$ proof　切线，$r(s)$ 弧长参数。$\chi(s,t)=r(s)+tr'(s)$。算出 $I$。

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
