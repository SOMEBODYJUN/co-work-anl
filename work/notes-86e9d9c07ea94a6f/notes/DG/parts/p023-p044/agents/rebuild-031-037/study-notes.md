# 测地线、变分法与曲率矩阵

原稿文字与公式用正文色。〔〕标示图形、可见改写和接缝。红色标出原稿明确要求补写的位置。 蓝色说明框给出订正、推导或必要条件。每一条原式与补证可由来源表反查。

## 目录

1. [[#测地线可以有多少条|测地线可以有多少条]]
2. [[#方向导数与第一变分的准备|方向导数与第一变分的准备]]
3. [[#固定端点与欧拉–拉格朗日方程|固定端点与欧拉–拉格朗日方程]]
4. [[#如何从内积求基底的变化|如何从内积求基底的变化]]
5. [[#长度驻定与测地线方程|长度驻定与测地线方程]]
6. [[#从面积变分到平均曲率|从面积变分到平均曲率]]
7. [[#共形度量与常高斯曲率|共形度量与常高斯曲率]]
8. [[#牛顿方程与作用量|牛顿方程与作用量]]
9. [[#电磁场的四个方程|电磁场的四个方程]]
10. [[#测地运动与坐标加速度|测地运动与坐标加速度]]
11. [[#闵可夫斯基空间与零间隔|闵可夫斯基空间与零间隔]]
12. [[#向量的升标和降标|向量的升标和降标]]
13. [[#矩阵的行指标和列指标|矩阵的行指标和列指标]]
14. [[#活动标架的相容条件|活动标架的相容条件]]
15. [[#逐项展开曲率矩阵|逐项展开曲率矩阵]]
16. [[#沿两族坐标线求解|沿两族坐标线求解]]

## 测地线可以有多少条

**例 2**　无限条测地线。〔球面外轮廓中横画一圈，数条纵弧交于上下两极，下极加粗。〕

**例 3**　〔大圆顶上有两钩，顶点沿圆内短弧向左下画箭头，弧再向下延伸。〕多绕几圈，不一样。

> [!info] 补充 · 圈数与最短性
> 在半径 $R$ 的球面上，过一对对径点的每个大圆都给出连接它们的半圆。沿大圆作弧长参数化时，加速度 $-r/R^2$ 沿球面法向，故为测地线。沿同一方向多绕一整圈，端点相同，长度却增加 $2\pi R$。这两图分别提醒我们区分路径的选择与参数曲线的绕行次数。


## 方向导数与第一变分的准备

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

> [!info] 补充 · 导数的取值点
> 若 $f$ 在 $x$ 可微，第一式在 $t=0$ 取值就得到第二式 $df_x(v)$。换一组基时，微分的坐标与向量分量按互逆的变换配对，结果不变。函数空间中可把上式记为 $DF[f](u)$，其中 $f$ 是基点，$u$ 是允许的扰动。

$$
F(f,f')\ \Rightarrow\ \left.\frac{dF(f+tu,(f+tu)')}{dt}\right|_{t=0}.
$$

Frechet 导数〔下记“强导”〕。

Gateaux 导数〔下记“弱导数”〕。

> [!info] 术语补充
> 这里对应 Fréchet 导数与 Gâteaux 导数。赋范空间中，Fréchet 可微要求有有界线性算子 $A$ 使 $F(f+h)-F(f)-Ah=o(\|h\|)$。取 $h=tu$ 即得每个固定方向的 Gâteaux 导数 $Au$。只逐方向取极限不保证对全部小增量有同一余项估计。原旁注中“弱导数”意指逐方向求导，需与偏微分方程里用分部积分定义的弱导数区分。


## 固定端点与欧拉–拉格朗日方程

**欧拉–拉格朗日方程**

$$
J[y]=\int_{x_1}^{x_2}L(x,y(x),y'(x))\,dx.
$$

$\eta(x)$ 为扰动，$\varepsilon$。

$y(x_1)=y_2(x_2)=0$，端点固定，

$\eta(x_1)=\eta(x_2)=0$。

$Y(x)=y(x)+\varepsilon\eta(x)$。

> [!info] 说明 · 端点与正则性
> 第二个 $y$ 旁有小尾笔。这里只有同一条曲线，按 $y(x_1)=y(x_2)=0$ 理解。两端固定于任意给定值时，扰动仍取两端为零。以下设 $L$ 在所涉三元组的邻域内为 $C^2$，$y$ 为 $C^2$，$\eta$ 为 $C^1$，参数足够小时沿曲线及其扰动的积分可在紧区间上求导。

$\left.\dfrac{dJ}{d\varepsilon}\right|_{\varepsilon=0}=0$，临界点，〔沿扰动变量求导〕。

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}\eta+\frac{\partial L}{\partial y'}\eta'\right)dx=0.
$$

〔积分号下双短线接〕$\delta J$，记为一阶变分。

分部积分，得

$$
\int_{x_1}^{x_2}\left(\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y}\right)\right)\eta(x)\,dx=0.
$$

不妨取 $\displaystyle\eta(x)=\frac{\partial}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)$，

得 $\displaystyle\frac{\partial L}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y'}\right)=0$。

> [!info] 订正与补证 · 为什么能去掉积分号
> 上两处分别应为 $L_{y'}$ 和 $L_y$。因为 $\int L_{y'}\eta'\,dx=[L_{y'}\eta]_{x_1}^{x_2}-\int(dL_{y'}/dx)\eta\,dx$，边界项为零。设 $H=L_y-dL_{y'}/dx$。直接取 $\eta=H$ 未必满足端点条件和正则性。若 $H$ 在某内点为正，由连续性可取内含于 $(x_1,x_2)$ 的闭区间 $[a,b]$ 上 $H>0$。取区间内 $\eta=(x-a)^2(b-x)^2$，其余处取零，则 $\eta$ 为允许扰动且 $\int H\eta\,dx>0$，矛盾。负值同理，故内点上 $H=0$，由连续性及于端点。反代可得一阶变分皆为零，只能说明驻定。


## 如何从内积求基底的变化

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

> [!info] 补充 · 展开范围
> 此处需有对称性 $\partial_j e_i=\partial_i e_j$。对 $C^2$ 参数曲面的坐标标架，混合偏导可交换，故满足它。换成任意活动标架就需另行验证。线性无关本身保证 Gram 矩阵可逆，因为对 $a\ne0$ 有 $a^TGa=\lVert\sum a^ie_i\rVert^2>0$。若 $e_m$ 不张满环境空间，最后的等式应把 $\partial_j e_i$ 换成其到 $\operatorname{span}(e_1,\ldots,e_n)$ 的正交投影。所余正交项与各 $e_k$ 点乘均为零，因而 $A$ 的公式不变。曲面上所余的正是法向分量。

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

> [!info] 订正 · 固定哪两个指标
> 从第 31 页定义出发，$A$ 的第一位表示作内积的基向量。列式应为 $(A_{1ij},\ldots,A_{nij})^T$，故 $C^m_{ij}=\sum_\eta g^{m\eta}A_{\eta ij}$，其中 $(g^{m\eta})=G^{-1}$。若将配对指标改记在末位，需另定义 $\widetilde A_{ij\eta}=A_{\eta ij}$，原列式才成立。末两位的对称性不允许任意循环换位。


## 长度驻定与测地线方程

**应用到测地线**

曲面上 $r(u^1,u^2)$，$u^i(s)$ 为一个曲线。

对一族曲线，$[a,b]\times(-\varepsilon,\varepsilon)$〔右端上标注 $t$〕，

$u^\alpha(s,t)$，同样有

$$
L(c)=\int_a^b\sqrt{\sum g_{\alpha\beta}\frac{du^\alpha}{ds}\frac{du^\beta}{ds}}\,ds.
$$

$u^\alpha(s,t)=u^\alpha(s)+V^\alpha(s)$。

$V^\alpha$ 是 $s$ 的向量场。

> [!info] 订正 · 先选变分族
> 在坐标片中取 $u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$，$V(a)=V(b)=0$。原式漏写 $t$，故按字面在 $t=0$ 不能回到原曲线。设基准曲线正则、$C^2$，$s$ 是其弧长。扰动后的曲线沿用同一个 $s$，无须也以弧长为参数。

直接套方程。

得第一变分为〔末尾交叉覆笔，按驻定条件读为零〕，

> [!info] 补证 · 长度的一阶变分
> 设 $v^\alpha=du^\alpha/ds$，$F=\sqrt{g_{\alpha\beta}v^\alpha v^\beta}$，重复上下指标求和。在基准曲线上 $F=1$，于是 $F_{u^\mu}=\tfrac12\partial_\mu g_{\alpha\beta}v^\alpha v^\beta$，$F_{v^\mu}=g_{\mu\beta}v^\beta$。按第 32 页逐分量作分部积分，得 $0=d(g_{\mu\beta}v^\beta)/ds-\tfrac12\partial_\mu g_{\alpha\beta}v^\alpha v^\beta$。展开导数并对 $\alpha,\beta$ 对称化，得到 $g_{\mu\beta}\dot v^\beta+\tfrac12(\partial_\gamma g_{\mu\delta}+\partial_\delta g_{\mu\gamma}-\partial_\mu g_{\gamma\delta})v^\gamma v^\delta=0$。乘 $g^{\rho\mu}$，由 Gram 引理第二项的系数就是 $\Gamma^\rho_{\gamma\delta}$。

$$
\frac{d^2u^\beta}{ds^2}+\Gamma^\beta_{\gamma\delta}\frac{du^\gamma}{ds}\frac{du^\delta}{ds}=0.
$$

得出，测地线是最短线的必要不充分条件。

> [!info] 说明 · 反例
> 球面大圆上两点间长于半圆的那段仍满足测地线方程，而同一大圆上的另一段更短。


## 从面积变分到平均曲率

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

> [!info] 补证 · 高维分部积分
> 设 $\Omega$ 有界且边界分段光滑，$u\in C^2(\overline\Omega)$，$\eta\in C^1(\overline\Omega)$ 在边界取零。记 $W=\sqrt{1+u_x^2+u_y^2}$，$P=\nabla u/W$，外单位法向为 $\nu$。面积求导得 $0=A'(0)=\iint_\Omega P\cdot\nabla\eta\,dx\,dy$，这里 $A'(0)$ 指 $A(u_\varepsilon)$ 在零处的导数。将 $\operatorname{div}(\eta P)=P\cdot\nabla\eta+\eta\operatorname{div}P$ 积分，边界项 $\int_{\partial\Omega}\eta P\cdot\nu\,d\ell=0$，故 $\iint_\Omega\eta\operatorname{div}P=0$。若散度在某点非零，取其同号小圆盘，令 $\eta=(\rho^2-|x-x_0|^2-|y-y_0|^2)_+^2$ 支在盘内，积分不为零，矛盾。故 $\partial_x(u_x/W)+\partial_y(u_y/W)=0$。

得

$$
(1+u_y)^2u_x-2u_xu_yu_{xy}+(1+u_x^2)u_{xy}=0.
$$

与平均曲率的关系，$\Longleftrightarrow H=0$。

> [!info] 订正 · 展开并回代
> 因 $W_x=(u_xu_{xx}+u_yu_{xy})/W$，$W_y=(u_xu_{xy}+u_yu_{yy})/W$，将散度乘以 $W^3$ 后得到 $(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0$。原式首项的平方与二阶下标、末项的下标均需订正。向上法向取 $(-u_x,-u_y,1)/W$，第一基本形式矩阵为 $I_2+\nabla u(\nabla u)^T$，第二基本形式矩阵为 $\operatorname{Hess}u/W$，用第一矩阵的逆 $I_2-\nabla u(\nabla u)^T/W^2$ 左乘第二矩阵，取迹即 $2H=\operatorname{div}P$。换向只反转符号。对同边界图形，取 $v=u$ 于 $\partial\Omega$，由柯西不等式有 $|(1,\nabla v)|\ge W+P\cdot\nabla(v-u)$，积分再用相同分部积分，得 $A(v)\ge A(u)$。


## 共形度量与常高斯曲率

★ 变分法，研究高斯曲率。

取 $g_0$ 是度量。

$g=e^{2u}g_0$，〔由 $e^{2u}$ 斜箭指“共形因子”〕。

要求 $k$ 是常数，$\Rightarrow\ \Delta_0u-k_0+\lambda e^{2u}=0$。

得出方程，为临界的，可以得出利维尔泛函。

> [!info] 补证 · 从曲率方程反求泛函
> 用 $\Delta_0=\operatorname{div}_{g_0}\nabla_{g_0}$，以 $\lambda$ 为目标曲率。取 $g_0$ 的局部正交单位余标架 $\theta^1,\theta^2$，约定 $d\theta^1=-\omega\wedge\theta^2$，$d\theta^2=\omega\wedge\theta^1$，$d\omega=k_0\,dA_0$。设 $*\theta^1=\theta^2$、$*\theta^2=-\theta^1$。将新余标架 $e^u\theta^i$ 代入前两式，得 $\widetilde\omega=\omega-*du$。又 $*du=\iota_{\nabla_0u}dA_0$，故 $d*du=(\Delta_0u)dA_0$。比较 $d\widetilde\omega=k e^{2u}dA_0$ 即得原方程。对光滑闭曲面，或对有光滑边界的紧曲面并固定边值，取 $\mathcal L(u)=\int(\tfrac12|\nabla_0u|^2+k_0u-\tfrac\lambda2e^{2u})\,dA_0$，沿 $\eta$ 求导并分部积分，得 $\delta\mathcal L=\int(-\Delta_0u+k_0-\lambda e^{2u})\eta\,dA_0$。这给出临界点方程，未断言解总存在。


## 牛顿方程与作用量

**描述力学**

$$
F(t,x,x')=m\frac{dx^2}{dt^2}.
$$

初值 $\begin{cases}\dot x(0)=x_0,\\x(0)=y_0.\end{cases}$

> [!info] 记号订正
> 分子上的 $2$ 写在 $x$ 右上，按下文 $mx''$ 应写成 $m\,d^2x/dt^2$。这里以原来的字母 $x_0,y_0$ 分别指初速度和初位置。

**拉格朗日表述**

〔左点 $p$、右点 $q$ 之间有上下两条弧线，下弧旁标 $x_i(t)$。〕

$$
J(x)=\int L(t,x,x')\,dt.
$$

〔积分式下方左箭向下，右箭从“牛二”上方向上指回积分式。〕

$$
mx''=-\nabla V=F\quad\text{（保守力）}.
$$

> [!info] 补证 · 两种表述的联系
> 对固定起止时刻和端点的路径，取 $L=\tfrac12m|x'|^2-V(x)$。逐分量代入欧拉–拉格朗日方程，$dL_{x'}/dt=mx''$，$L_x=-\nabla V$，正得牛顿第二定律。反过来，满足该方程时一阶变分为零。图示固定两端与上方给定位置和速度的初值问题须分清。


## 电磁场的四个方程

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
\nabla\cdot B
$$

$$
\nabla\times E+\frac{\partial B}{\partial t}=0.
$$

> [!info] 补全 · 第三式
> 原稿第三式到 $B$ 为止，应补成 $\nabla\cdot B=0$。局部若 $B=\nabla\times A$，混合偏导的交换给出这个恒等式。第四式取散度只给出 $\partial_t(\nabla\cdot B)=0$，仍需给定起始时为零。


## 测地运动与坐标加速度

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

> [!info] 说明 · 曲线法向与曲面法向
> 设 $m>0$，$F=m\ddot r$ 只有曲面法向分量。因速度切于曲面，$d|\dot r|^2/dt=2F\cdot\dot r/m=0$。若常速 $a>0$ 且 $s(0)=0$，则 $s=at$。在曲率 $\kappa>0$ 处，$\ddot r=a^2\kappa N$，方向沿曲线的主法向 $N$，一般并非单位向量。若 $\kappa=0$，加速度为零，不能由它指定主法向。仅有 $F\perp\dot r$ 不足以判定 $F$ 垂直曲面。

$m\vec a=F$。

$$
\frac Fm=-\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'.
$$

〔旁记〕背后是所受外力。

$\Gamma^\gamma_{\alpha\beta}\ne0\Longleftrightarrow$ 是外力。

> [!info] 订正 · 坐标加速度
> 沿 $r(u(t))$ 求导两次，切向系数为 $\ddot u^\gamma+\Gamma^\gamma_{\alpha\beta}\dot u^\alpha\dot u^\beta$，法向系数为 $b_{\alpha\beta}\dot u^\alpha\dot u^\beta$。若仅有法向约束力，前者为零，故原式右端实际给出 $\ddot u^\gamma$。平面极坐标有 $\Gamma^r_{\theta\theta}=-r$，但直线匀速运动无需外力。反向看，平面直角坐标中所有 $\Gamma$ 都为零，仍可施加外力。原双向断言只可用作等效惯性项的比喻。

以 ① 二维空间看（内蕴弯曲），不受外力，反之是测地线，非直线。

② 二维当为欧氏平面，走一条非直线，

受外力 $F=\left(-m\sum\Gamma^\gamma_{\alpha\beta}(u^\alpha)'(u^\beta)'\right)$。

〔“外力”下有一箭头向左下指向“误以为。”〕

该力与 $m$ 无关，$\dfrac F{m_1}$ 与 $\dfrac F{m_2}$ 一样。

$g$ 引力质量 $m$，$a$ 是惯性质量。

> [!info] 辨析 · 力与加速度
> 内蕴自由运动可以在坐标平面上呈弯曲轨迹，平直情形也可以恰为直线。这里比较相同位置、相同速度的自由运动。坐标加速度 $-\Gamma^\gamma_{\alpha\beta}\dot u^\alpha\dot u^\beta$ 与质量无关，相应的等效力 $F_i$ 与 $m_i$ 成正比，故应比较 $F_1/m_1$ 与 $F_2/m_2$。若 $F$ 按字面指同一个非零力，则两质量不等时两商不等。区分引力质量 $m_g$ 和惯性质量 $m_i$，写 $m_i a=m_g g$，当 $m_g/m_i$ 为统一常数时自由落体加速度与物体无关。$a,g$ 本身表示加速度和引力场强。

$n$ 维测地线，即将 $\alpha,\beta,\gamma$ 换成 $1$ 至 $n$。


## 闵可夫斯基空间与零间隔

**$n$ 维闵可夫斯基空间**　$\mathbb R^n+$ 原点可移 $+$ 度量，

$$
\begin{pmatrix}-1&&&\\&1&&\\&&\ddots&\\&&&1\end{pmatrix}.
$$

两向量，$(v-w)^T A(v-w)$，时空距离

$$
=-t^2+\sum_{i=1}^3 x_i^2.
$$

世界线 $(t,x(t),y(t),z(t))$。

位矢 $(t,a_1t,a_2t,a_3t)$。

若 $-t^2+\sum_{i=1}^3 x_i^2=0$，

若时空距离平方 $0=$〔疑 DG37a，斜长笔后接 $t$〕$\ \Rightarrow v=1$。

> [!info] 补证 · 光速单位
> 这里 $A=\operatorname{diag}(-1,1,1,1)$。平移原点不改变 $v-w$。二次型可负，两点不同也可为零，宜称“时空间隔的平方”。以 $c=1$ 为单位，沿直线 $x_i=a_it$，若 $t\ne0$ 且间隔为零，则 $t^2(\sum_i a_i^2-1)=0$，故速率 $v=\sqrt{\sum_i a_i^2}=1$。反代立即得零间隔。若 $t=0$ 则不能由此推出速度。对一般世界线，瞬时速率为 1 应由切向量 $(1,\dot x,\dot y,\dot z)$ 的闵氏平方为零得出。


## 向量的升标和降标

**Gauss-C 方程的完整推导**

以纯矩阵推导。

再讲指标下降。

$1^\circ$ 向量的升标，$V^\alpha$（$\alpha=1,2$）。

$$
\binom{V_1}{V_2}=G\binom{V^1}{V_2}.
$$

$\displaystyle V_1=\sum_{\alpha=1}^2 g_{1\eta}V^\eta$，

即 $\displaystyle V_\alpha=\sum_{\eta=1}^2g_{\alpha\eta}V^\eta$。

对 $V_\alpha$，$\displaystyle\binom{V^1}{V_2}=G^{-1}\binom{V_1}{V_2}$。

$\displaystyle V^1=\sum_{\eta=1}^2 g^{1\eta}V_\eta$，

即 $\displaystyle V_\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta$。

> [!info] 订正 · 上下标与求和字母
> 记 $V=V^1r_1+V^2r_2$，则 $V_\alpha=V\cdot r_\alpha$。两列分别为 $(V^1,V^2)^T$ 和 $(V_1,V_2)^T$。取内积即降标，用逆矩阵升标。第一分量的求和字母应统一为 $\eta$，末行左端应为 $V^\alpha$。代回后 $\sum_\eta g^{\alpha\eta}g_{\eta\beta}=\delta^\alpha_\beta$。


## 矩阵的行指标和列指标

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

$\displaystyle\sum_{\eta=1}^2 V_{\alpha\eta}g^{\eta1}=b_\alpha{}^1$。

$\displaystyle\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta\beta}=b_\alpha{}^\beta$。

> [!info] 订正 · 左升与右升
> 倒数第二式 $V_{\alpha\eta}$ 应按末式读作 $b_{\alpha\eta}$。令 $B=(b_{\alpha\beta})$。升第一指标为 $G^{-1}B$，升第二指标为 $BG^{-1}$。若 $B$ 对称，两者互为转置，未必相等。此页升标本身不带负号，法向导数中的负号须单独处理。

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

> [!info] 说明 · 记号的维数
> 原式 $G^{-1}b_2{}^1$ 表示先左乘整列再取第 2 项，$b_{\eta1}\cdot G^{-1}$ 表示先右乘整行再取第 1 项。直接把矩阵与单个数的乘积当分量会造成维数错误。左、右各乘回 $G$ 即复原 $B$。


## 活动标架的相容条件

固定 $F=(r_1,r_2,n)$。

$$
\partial_\beta r_\alpha=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
$$

$$
\partial_\beta n=-\sum_{\gamma=1}^2 b^\gamma{}_\beta r_\gamma.
$$

> [!info] 说明 · 符号
> $b_{\alpha\beta}=r_{\alpha\beta}\cdot n$，$b^\gamma{}_\beta=\sum_\eta g^{\gamma\eta}b_{\eta\beta}$。对 $n\cdot n=1$、$n\cdot r_\alpha=0$ 求导，得 $n_\beta$ 切向且 $n_\beta\cdot r_\alpha=-b_{\alpha\beta}$。故升标不含负号，法向导数前另写负号。若前文以 $D^\gamma_\beta$ 表示实际展开系数，则 $D^\gamma_\beta=-b^\gamma{}_\beta$。

$C_\beta=(\Gamma^\gamma_{\alpha\beta})$，

$q_\beta=\binom{b_{1\beta}}{b_{2\beta}}$，

$P_\beta=\binom{b^1{}_\beta}{b^2{}_\beta}$，由 $b_{1\beta}$ 与 $b_{2\beta}$ 下降指标求得。

> [!info] 订正与补证 · 分块前的准备
> 这里要**升**第一个指标，$P_\beta=G^{-1}q_\beta$。$C_\beta$ 以 $\gamma$ 为行、$\alpha$ 为列。标架三列线性无关，因此 $F$ 可逆。令 $F$ 为 $C^2$，单有一次可微并不足以交换二阶导。由乘积法则，$\partial_\gamma\partial_\beta F=F(A_\gamma A_\beta+\partial_\gamma A_\beta)$，交换 $\gamma,\beta$ 后两式左乘 $F^{-1}$ 即得相容式。左上块 $(A_\gamma A_\beta)_{11\text{块}}=C_\gamma C_\beta-P_\gamma q_\beta^T$。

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

代入就有 Gauss 方程矩阵版。

$$
\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma=P_\gamma q_\beta^T-P_\beta q_\gamma^T.
$$

是个 $2\times 2$ 的矩阵。

> [!info] 补证 · 其余三个块
> 左下块给出 $\partial_\gamma q_\beta^T+q_\gamma^TC_\beta=\partial_\beta q_\gamma^T+q_\beta^TC_\gamma$。右上块两边同时去负号得到 $\partial_\gamma P_\beta+C_\gamma P_\beta=\partial_\beta P_\gamma+C_\beta P_\gamma$。这两式分别写出 Codazzi 条件及其升标形式。确实，由 $\partial_\gamma G=C_\gamma^TG+GC_\gamma$ 和 $q_\beta=GP_\beta$，左下块转置并代入后，含 $C_\gamma^TG P_\beta$ 与 $C_\beta^TG P_\gamma$ 的项在两边抵消。右下块要求 $q_\gamma^TP_\beta=q_\beta^TP_\gamma$，由 $G^{-1}$ 对称立得。


## 逐项展开曲率矩阵

$$
\begin{pmatrix}\Gamma^1_{1\beta}&\Gamma^1_{2\beta}\\\Gamma^2_{1\beta}&\Gamma^2_{2\beta}\end{pmatrix}.
$$

看 $(11)$ 元素。

$$
\frac{\partial F^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\sum_{\eta=1}^2\Gamma^1_{\eta\gamma}\Gamma^\eta_{1\beta}
$$

$$
-\sum_{\eta=1}^2\Gamma^1_{\eta\beta}\Gamma^\eta_{1\gamma}.
$$

$$
\frac{\partial F^1_{1\beta}}{\partial u^\gamma}-\frac{\partial F^1_{2\gamma}}{\partial u^\beta}+\Gamma^1_{1\gamma}\Gamma^1_{1\beta}+\Gamma^1_{2\gamma}\Gamma^2_{1\beta}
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

〔左缘残式，续 p036 右栏〕$\,{}_{\beta}b_{1\gamma}$。

直接对 $R^1{}_{1\beta\gamma}$ 下降。

$R^1{}_{1\beta\gamma}$ 是 $r_1$ 方向分量，约定下降指标。

$$
\sum_{\eta=1}^2g_{1\eta}R^\eta{}_{1\beta\gamma}=R_{11\beta\gamma}.
$$

是矩阵 $K=GR^1{}_{1\beta\gamma}$ 中的 $(\delta,\alpha)$ 元，是反一下的。

> [!info] 订正与补证 · 按矩阵的行列核对
> 按上一页次序定义 $R^\delta{}_{\alpha\beta\gamma}=(\partial_\gamma C_\beta-\partial_\beta C_\gamma+C_\gamma C_\beta-C_\beta C_\gamma)_{\delta\alpha}$。因此两次写的第二个分子都应为 $\partial\Gamma^1_{1\gamma}$；偏导分子中的 $F$ 形笔画对应矩阵里的 $\Gamma$。乘积展开中 $\Gamma^1_{1\gamma}\Gamma^1_{1\beta}$ 与其交换次序的一项抵消。降标应乘 $g_{1\eta}$，且先取完整一列，不能只乘一个 $R^1$。利用 $GP_\gamma=q_\gamma$，得 $R_{\delta\alpha\beta\gamma}=b_{\delta\gamma}b_{\alpha\beta}-b_{\delta\beta}b_{\alpha\gamma}$，第一指标为行，第二指标为列。故右缘截式接下页左缘，完整的差为 $b_{1\gamma}b_{1\beta}-b_{1\beta}b_{1\gamma}=0$。这只说明降标后的对角元为零，原来的混合分量未必为零。

> [!info] 辨析 · 矩阵与高斯曲率的号数
> 原稿用 $K$ 表示下降后的矩阵，右侧却只写了一个分量。应对固定的 $\beta,\gamma$ 取整个矩阵 $R_{\beta\gamma}=(R^\delta{}_{\alpha\beta\gamma})_{\delta,\alpha}$ 再左乘 $G$。设 $B=(b_{\alpha\beta})$。按本页次序，$R_{1221}=b_{11}b_{22}-b_{12}b_{21}=\det B$，$R_{1212}=-\det B$。形算子矩阵为 $G^{-1}B$，故标量高斯曲率 $K_{\mathrm G}=\det(G^{-1}B)=R_{1221}/\det G=-R_{1212}/\det G$。若交换定义中的最后两个指标，符号同时翻转。

$(\beta,\gamma)$ 是指〔句到此〕。

$(\delta,\alpha)$ 是曲率矩阵的坐标。

> [!info] 说明 · 哪两个指标固定
> 接第 36 页。每固定一对 $(\beta,\gamma)$，就有一个矩阵，行、列坐标依次为 $(\delta,\alpha)$。二者对换时，降标后的矩阵分量变号。


## 沿两族坐标线求解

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

> [!info] 补证 · 为什么第二步保持第一式
> 在小矩形上设 $A,B$ 为 $C^1$ 的 $m\times m$ 矩阵。由线性 ODE 解的唯一性和对参数的可微性，两步确定一个候选函数，已知它满足第二个方程。置 $D=Y_t-AY$，沿第二步有 $D_s=B D+(B_t+BA-A_s-AB)Y$，而第一步给出 $D(t,s_0)=0$。若 $A_s+AB=B_t+BA$，则零初值唯一性推出 $D\equiv0$。反向若有一支解，交换混合偏导只能得到 $(A_s+AB-B_t-BA)Y=0$。若对所有初值都可解，令初值依次为一组基，所得解矩阵起初为单位阵，缩小矩形后仍可逆，才可消去它得到矩阵等式。

> [!info] 说明 · 矩阵乘在何处
> 第 35 页的标架方程中 $A_\beta$ 乘在右边。将 $F$ 转置得 $\partial_\beta F^T=A_\beta^TF^T$。对 $F^T$ 的每一列应用本页方法时，取 $t=u^\beta,s=u^\gamma$，$A=A_\beta^T,B=A_\gamma^T$。将本页相容式转置，就回到第 35 页的乘法顺序。
