# 微分几何 · 原序转写（物理页 47–52）

> 本稿是本轮从原 PDF 独立读出的页段提议稿。黑色、红色和蓝色笔迹均按原序保留，红色/蓝色只在说明中标明颜色。公式在原稿未写完处保留停笔，不用后页结果替代。

## 物理页 47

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

## 物理页 48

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

## 物理页 49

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

## 物理页 50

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

## 物理页 51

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

## 物理页 52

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
