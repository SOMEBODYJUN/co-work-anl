# 微分几何原序转写 · 物理页 15–22

## 第 15 页

### 15A 分式线性变换

$f(z)=\dfrac{az+b}{cz+d}$，$a,b,c,d\in\mathbb C$，共形。

proof　$z\mapsto az$，$z\mapsto z+b$，$z\mapsto1/z$（共轭反射），反演反射。

平面保定向的全部共形变换。$f(z)=z$ 时，〔短句至此〕

### 15B 三支图与迹分类

分式线性变换群 $\operatorname{PGL}(2,\mathbb C)\cong\operatorname{GL}(2,\mathbb C)/\lambda I$。图中群名下同一点分出三支，左接“共形变换”，中接“射影变换”，右接“复自同构”。

对分类，在齐次坐标下，

$$
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad \det A=1,\qquad t=\operatorname{tr} A.
$$

- $t\in\mathbb R,\ |t|<2$，$A$ 是旋转，$z\mapsto e^{i\theta}z$。
- $t=\pm2$，平移。
- $t\in\mathbb R,\ |t|>2$，伸缩。
- $t\in$ 其它，结合伸缩旋转。

例　$f(z)=i\dfrac{1-z}{1+z}$，凯莱变换。

**曲面上的等距变换**　在 $S^2$ 上，嵌入 $\mathbb R^3$，$O(3)$，旋转、反射。$n$ 维度量空间等距群维数 $\le n(n+1)/2$。

### 15C 圆盘自同构与凯莱逆变换

① 圆盘自同构。$\phi_a(z)=\dfrac{z-a}{1-\bar a z}$，$a\in D$。满足 $\phi_a(a)=0$，$\phi_a^{-1}=\phi_{-a}$。从而将 $D$ 上点送至 $0$，全纯，可以复合了。圆盘几何平移。

② 凯莱变换的逆，$C^{-1}(w)=\dfrac{w-i}{w+i}$〔末字母据上下文恢复〕。

### 15D 三点正规化与两不动点

③ 三点正规化。$\forall z_1,z_2,z_3$，找一个 $T$，使 $z_1\mapsto0,\ z_2\mapsto1,\ z_3\mapsto\infty$。这个 $T$ 是交比。

④ 共轭到标准型。若 $T$ 有两个不动点 $p,q$，找 $\phi$ 使〔下文改记 $\psi$〕
$$
\psi(p)=0,\quad\psi(q)=\infty,\quad\psi(z)=\frac{z-p}{z-q}.
$$
$$
S=\psi T\psi^{-1}(w)=\lambda w.
$$

### 15E 圆盘两点不等式

例 1　$f:D\to D$ 全纯，$\forall a,z\in D$ 有
$$
\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|
\le\left|\frac{z-a}{1-\bar a z}\right|.
$$

〔原蓝笔〕任两点，有 $\phi_{f(a)},\phi_a$ 是全纯。$g=\phi_{f(a)}\circ f\circ\phi_a^{-1}$，$g(0)=0$。由柯西 Schwarz 引理，$g(w)\le|w|$。$w=\phi_a(z)$，则 $|\phi_{f(a)}(f(z))|\le\phi_a(z)$。

取等 iff $f$ 为圆盘自同构。

〔原蓝笔〕由 Schwarz 取等 iff $g(w)=e^{i\theta}w$，$\exists\theta$。

### 15F 迭代问题

例 2　迭代的，用相似。$T(z)=\dfrac{3z+1}{z+3}$，求 $T^n$。

## 第 16 页

### 16A 共轭求迭代

不动点是 $1$ 与 $-1$。$\psi(z)=\dfrac{z-1}{z+1}$，$S=\psi\circ T\psi^{-1}=\lambda w$。则算 $\lambda$ 代入 $z=0$，
$$
S^n=\left(\frac12\right)^nw=\psi^{-1}=\frac{1+w}{1-w}.
$$
$T^n=\psi^{-1}S^n\psi$。

### 16B 透镜域的映射

例 3　$\Omega$ 是图中区域，构造 $\Omega\to H$ 的保角映射。$H$ 为上半平面。图中左大右小两圆相交，公共透镜区画斜线，上交点 $p$ 引箭头向右上到 $0$，下交点 $q$ 引箭头向右下到 $\infty$。

用 $M$ 将边界拉直，$M(z)=\dfrac{z-p}{z-q}$。〔原解止此〕

### 16C 原页备忘

〔原红笔〕Task 1，记 × 乘公式〔据字形及语境恢复〕。2，改前面笔记。
