# 《带度量的空间》保真转写 · 物理第 1–3 页

编者标记放在方括号中。原稿的蓝笔、紫笔和蓝色印刷字分别标记。形似 $\varepsilon_i$ 的单位向量和形似 $a$ 的基向量分别用 $e_i$ 和 $\alpha_i$ 排写。

## 物理第 1 页

<a id="p01-a"></a>
**P01-A**　[无可辨文字。页面偏右上方有一条细淡弧线，左端连接一条向右下方的短痕。]

## 物理第 2 页

<a id="p02-a"></a>
**P02-A**　一．双线形举例

标准内积。（$n$ 维标准欧氏空间）[「氏」形近「几」，见 P2-Q1。]

$$
(\alpha_1\ \,\cdots\ \,\alpha_n)
\begin{pmatrix}b_1\\ \vdots\\ b_m\end{pmatrix}.
$$

[列末下标也可读 $n$，见 P2-Q1。] 矩阵　$f(A,B)=\operatorname{tr}(A^T B)$。

<a id="p02-b"></a>
**P02-B**　二．度量矩阵与内积空间

1. $\alpha=(\alpha_1\ \cdots\ \alpha_n)X$，$\beta=(\alpha_1\ \cdots\ \alpha_n)Y$。

$$
f(\alpha,\beta)=X^TAY,\qquad
A=\begin{pmatrix}
 f(\alpha_1,\alpha_1)& & f(\alpha_1,\alpha_n)\\
 \vdots& & \\
 f(\alpha_n,\alpha_1)&\cdots& f(\alpha_n,\alpha_m)
\end{pmatrix}.
$$

2. 度量矩阵唯一。

[原蓝笔] $X^T(A-B)Y=0$，对 $\forall X,Y\in F^n$。取 $Y=e_j$，$X=e_i$，有 $A-B=0$。

[矩阵右下角的第二个下标也可读 $n$，见 P2-Q1。]

<a id="p02-c"></a>
**P02-C**　3. prop　$\forall\in\operatorname{End}_F V$ [近读，量词后未见清楚的对象，见 P2-Q2]，基为 $(\alpha_1\ \cdots\ \alpha_n)$。记 $\Sigma=\{f\text{ 是 }V\text{ 的双线性函数}\}$ [「函数」为近读]。

$$
\varphi:\Sigma\longrightarrow M_n(F),\qquad
 f\longmapsto A_{n\times n}
$$

是线性同构。

<a id="p02-d"></a>
**P02-D**　4. 改变基，（合同变换）

prop　$\forall\alpha,\beta\in V$。

$$
\begin{aligned}
\alpha&=(\alpha_1\ \cdots\ \alpha_n)X,&
\beta&=(\beta_1\ \cdots\ \beta_n)Y',\\
 f(\alpha,\beta)&=X^TAY=X'^TBY'.
\end{aligned}
$$

基变换下的过渡矩阵为 $P$。

$$
(\beta_1\ \cdots\ \beta_n)=(\alpha_1\ \cdots\ \alpha_n)P.
$$

[原蓝笔]

$$
\begin{aligned}
 (\beta_1\ \cdots\ \beta_n)X'&=(\alpha_1\ \cdots\ \alpha_n)PX'=X,\\
 \text{则}\quad f(\alpha,\beta)&=(PX')^TBPY'.
\end{aligned}
$$

[原蓝笔] 得　[黑笔] $P^TAP=B$。

<a id="p02-e"></a>
**P02-E**　[右上，原紫笔] 注：合同变换要求：$P\in GL$ 的原因。

[右上，原蓝色印刷字] 双线型举例。

[印刷字下方有一孤立淡紫点。]

## 物理第 3 页 · 左栏

<a id="p03-a"></a>
**P03-A**　5. Definition

$$
\operatorname{Rad}_l f=\{\alpha\in V\mid f(\alpha,\beta)=0,\ \forall\beta\in V).
$$

[首式右端按原圆括形排写。] 记为 $f$ 在 $V$ 中的左根。同理 $\operatorname{Rad}(\alpha\in V,\ f(\beta,\alpha)=0,\ \forall\beta\in V)$，记为右根。[此行 Rad 后未见清楚下标。]

$$
\operatorname{Rad}_l f\cap\operatorname{Rad}_r f=\operatorname{Rad}.
$$

Definition　$\operatorname{Rad}_l f=\operatorname{Rad}_r f=0$，称 $f$ 为非〔末字近「奇」或「异」，见 P3-Q1〕。

<a id="p03-b"></a>
**P03-B**　eg.　

$$
\ell^2=\{\{a_n\},\ \sum_{i=1}^{\infty}a_i^2\text{ 收敛}\}\subset\ell^\infty\subset K^\infty.
$$

[末个底字也可近读为 $R$，见 P3-Q1。]

那么，定义 $(\alpha,\beta)=\sum_{i=1}^{\infty}a_i b_i$，可得 $\operatorname{Rad}_l f=0$。

记 $(\alpha,\beta)=\sum_{i=1}^{\infty}a_{i+1}b_i$，则 $\operatorname{Rad}_l f(V)=\{(a_1,0,\ldots,0)$。[末尾未见集合右括号，$f$ 后小字近 $V$。]

<a id="p03-c"></a>
**P03-C**　prop　$f$ 非退化 iff 度量矩阵可逆。

[原蓝笔] proof　$X^TAY$ 中，记 $X^TA=(z_1\ \cdots\ z_n)$。[式首有交叉笔迹，末项的横笔与 $z$ 字身相接。]

$$
X^TAY=(z_1\ \cdots\ z_n)
\begin{pmatrix}y_1\\ \vdots\\ y_n\end{pmatrix}\,\cdot 0.
$$

[列向量与 $0$ 之间的笔迹似点，未见清楚等号，见 P3-Q4。]

取 $e_1\ \cdots\ e_n$，可得 $X^T=0$。

$\Leftarrow$（反证法）$X^TAY=0$，$\forall Y\in V$，取 $Y=(e_1\ \cdots\ e_n)$。

则 $X^TA=0$。若 $\det A=0$，则 $\exists X$ s.t. $X\ne 0$，矛盾。

<a id="p03-d"></a>
**P03-D**　Definition　$f$ 是双线性型，$f$ 的 rank 为度量矩阵的 rank。

<a id="p03-e"></a>
**P03-E**　三．对称双线性型

proposition　$f$ 是 $V$ 上一个双线性型，则 $f$ 是（斜）对称 iff 度量矩阵（斜）对称。

[原蓝笔] proof

$$
f(\alpha,\beta)=X^TAY=Y^TA^TX=f(\beta,\alpha),
\qquad \text{则 } A=A^T.
$$

## 物理第 3 页 · 右栏

<a id="p03-f"></a>
**P03-F**　习题

1. $\dfrac{n-1}{n}\sum x_i^2-\dfrac{2}{n}\sum_{1\le i<j\le n}x_i x_j$，化为规范形。

[原蓝笔]

$$
X^T\!
\begin{pmatrix}
 \frac{n-1}{n}&-\frac1n&\cdots\\
 -\frac1n&\ddots&\vdots\\
 \vdots&\ddots&\frac{n-1}{n}
\end{pmatrix}
$$

[矩阵右边还有一条长竖笔和一条弧笔，未见明写的右乘 $X$。]

正交对角化，找特征值。〔因／令〕$\bigl(\frac{n-1}{n}\bigr)-\lambda=\frac1{-n}$。下一行「〔起笔见 P3-Q2〕$\lambda$ 是」，后面没有续写。

<a id="p03-g"></a>
**P03-G**　2. 矩阵 $A(i,j)=\bigl(\dfrac{1}{1+i+j}\bigr)$ 正定。

[原蓝笔] 写成某个空间内积。

$$
\begin{aligned}
\mathbb R(x)&=\left(\sum_{i=0}^{n-1}a_ix^i\ \middle|\ a_i\in\mathbb R\right),\\
(f,g)&=\int_0^1 f(x)g(x)\,dx.
\end{aligned}
$$

在基 $(1,x,\ldots,x^{n-1})$ 下度量矩阵：

$$
A(i,j)=(x^{i-1},x^{j-1})=\frac{1}{1+i+j}.
$$

[两个指数各有附笔，近读为 $-1$，见 P3-Q5。]

<a id="p03-h"></a>
**P03-H**　3. Cartan 矩阵

$$
A:\quad
\begin{pmatrix}
2&-1&&&\\
-1&\ddots&\ddots&&\\
&\ddots&\ddots&\ddots&\\
&&-1&2&-1
\end{pmatrix}
\quad\text{是正定的}.
$$

[矩阵是示意排写。最下方可见同排 $-1,2,-1$，其下没有明写一行。]

[原蓝笔] 在 $\mathbb R^{n+1}$ 欧几空间中有标准内积。

$$
\begin{aligned}
 \text{记 }\xi&=(1\ \cdots\ 1)^T,& W&=\xi^\perp,\\
 \alpha_1&=e_1-e_2,& \ldots\quad \alpha_n&=e_n-e_{n+1}.
\end{aligned}
$$

是 $W$ 一组基。 [全 1 向量的记号为近读，见 P3-Q3。下方有一细小蓝斜笔，无可辨文字。]
