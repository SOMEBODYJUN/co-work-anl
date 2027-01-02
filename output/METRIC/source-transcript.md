# 《带度量的空间》保真转写

> 原件：`带度量的空间.pdf`，物理页 1–44。以下按原稿页序合并两段首读稿；方括号记录颜色、版面和无法唯一恢复的字迹。正式冻结前仍需全稿独立二读与三轮终审。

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

## 物理第 4 页

<a id="p04-a"></a>
**P04-A**　Definition　$f(\alpha,\beta)=0\Longleftrightarrow \alpha\perp_f\beta$。定义
$$
 a^{\perp}=\{\beta\in V\mid \beta\perp_f a\}.
$$
对 $S\subset V$，写
$$
S^\perp=\{a\in V\mid a\perp_f\beta,\ \forall\beta\in S\}.
$$
旁注「正交补：$a\perp_f a$」[末句原字迹疑为“正交补”]。

<a id="p04-b"></a>
**P04-B**　Proposition　$\dim_FV=n$，且 $f$ 是（非退化）双线性型。对 $W\subset V$ 写出
$$
\dim V=\dim W+\dim W^\perp,\qquad (W^\perp)^\perp=W.
$$
[原黑笔行“$\dim_FV=n$”后的汉字和“非退化”字样有交叉，具体限制条件待核。]

<a id="p04-c"></a>
**P04-C**　[蓝笔证明] 取 $a_1,\ldots,a_n$，写 $\beta=\sum y_i a_i$、$\alpha=\sum x_i a_i$，并以度量矩阵 $A$ 计算正交条件。出现
$$
\beta^T A\beta=\sum_{i,j}a_{ij}y_i y_j,
$$
以及分块矩阵
$$
A=\begin{pmatrix}A_1&a\\a^T&a_{nn}\end{pmatrix},
\quad \det A=\det A_1\bigl(a_{nn}-a^TA_1^{-1}a\bigr).
$$

<a id="p04-d"></a>
**P04-D**　4. [黑笔] $f$ 的特征值（原首行似为“$f\in K^h\mid_0\to K$”）与 $A^T=A$；写 Rayleigh 商
$$
 z\longmapsto\frac{z^TAz}{z^Tz}.
$$
[蓝笔] 规范化 $x/\lvert x\rvert=y$；令正交矩阵把 $A$ 对角化，写出
$$
P^TAP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n),
$$
并比较 $z^T\operatorname{diag}(\lambda_i)z$ 与 $z^Tz$。蓝笔下方有“全部取 $z=(1,\ldots,0)$”一类的行，末端模糊。

<a id="p04-e"></a>
**P04-E**　5. [黑笔] $B=(b_{ij})$，并写出 $b_{ij}$ 的积分/矩阵表达（分母形似 $a_i+a_j$）。[紫笔] “Lemma：$A,B$ 均正定，则同样可得（$A+B$）也正定”。[后半行疑读，见图像证据。]

## 物理第 5 页

<a id="p05-a"></a>
**P05-A**　“Gram–Schmidt 正交化”。[黑笔] Proposition　$\dim_FV=n$，$f$ 是（斜）对称型；选 $a_1,\ldots,a_n$，令 $A$ 为矩阵。记 $\operatorname{diag}(a_1,\ldots,a_r,0,\ldots,0)$，$r=\operatorname{rank}f$。[“斜”及命题条件有疑字。]

<a id="p05-b"></a>
**P05-B**　[蓝笔证明] $f=0\Rightarrow A=0$；$\dim_FV=1$ 时直接。若 $f(a_1,a_1)\neq0$，对 $j=2,\ldots,n$ 令
$$
\beta_j=a_j-\frac{f(\beta_j,a_1)}{f(a_1,a_1)}a_1,
$$
从而 $f(\beta_j,a_1)=0$。图示 $a_1$ 与各 $\beta_j$ 的正交分解。又写
$$
f(\beta,a_1)=f\!\left(\beta-\frac{f(\beta,a_1)}{f(a_1,a_1)}a_1,a_1\right)=0.
$$
若 $a_1,\beta_2,\ldots,\beta_n$ 构成基，则 $V=\langle a_1\rangle\oplus W$，并继续在 $W$ 中迭代。最后蓝笔写“若 $f(a_i,a_i)=0$（非退化型），仍需换选向量”，紫笔注明原算法的选择限制。

<a id="p05-c"></a>
**P05-C**　[蓝笔] 迹与正定例：
$$
\operatorname{tr}\!\left(\begin{pmatrix}x_1\\\vdots\\x_n\end{pmatrix}^{T}\!\sqrt A\sqrt A\begin{pmatrix}x_1\\\vdots\\x_n\end{pmatrix}\right)
=\operatorname{tr}(P^TP)=\sum_{i,j}x_{ij}^{2}>0.
$$
[根号和列向量的若干笔画不清，按原形保留。]

<a id="p05-d"></a>
**P05-D**　[紫笔] Lemma　$A_{ij}=1/(a_i+a_j)$ 正定，$a_i>0$。 [蓝笔证明]
$$
\frac1{a_i+a_j}=\int_0^\infty e^{-a_it}e^{-a_jt}\,dt,
$$
所以
$$
\sum_{i,j}a_{ij}x_i x_j
=\int_0^\infty\left(\sum_i x_i e^{-a_it}\right)^2dt>0.
$$
页下方继续列出 Hadamard 不等式：$A\in M_n(\mathbb R)$ 正定时
$$
\det A\le a_{11}a_{22}\cdots a_{nn},
$$
并写另一种形式 $\det A\le\prod_i\|\alpha_i\|^2$。[最后一行的乘积上下标模糊。]

## 物理第 6 页

<a id="p06-a"></a>
**P06-A**　Definition　[黑笔标题字迹疑读为“对称矩阵的秩/正定秩……”]。紫笔写
$$
P^TAP=P^TP=A,
\qquad \det A=(\det P)^2\quad[\text{可行方}].
$$
[此处原字迹不足以唯一恢复标题，见 uncertainties。]

<a id="p06-b"></a>
**P06-B**　Lemma（Witt 消去定理）　写分块矩阵
$$
A=\begin{pmatrix}A_1&a\\a^T&a_{nn}\end{pmatrix},\qquad
B=\begin{pmatrix}B_1&b\\b^T&b_{nn}\end{pmatrix},
$$
并注明 $A^T=A$、$B^T=B$，$A_1$ 与 $B_1$ 合同，则 $A$ 与 $B$ 合同（原文行末“则 $A$ 与 $B$ 合同”清楚）。旁注紫笔“$V_1\to V_2$”。

<a id="p06-c"></a>
**P06-C**　[蓝笔证明] 取块初等变换，先把 $A_1$、$B_1$ 的第一列写出，出现
$$
P^TAP=\begin{pmatrix}A_1&0\\0&a_{nn}-a^TA_1^{-1}a\end{pmatrix},
$$
并由 Schur 补得到
$$
\det A=\det A_1\bigl(a_{nn}-a^TA_1^{-1}a\bigr)\le \det A_1a_{nn}.
$$
下方继续写 $ii)$“对 $\det A$ 取 …”，$iii)$“$B$ 也如此”，以及块矩阵乘法的四项展开。[分块乘法中个别转置下标难辨。] 黑笔另写 Fischer 不等式：若 $H=\begin{pmatrix}A&B\\B^T&C\end{pmatrix}$，则 $\det H\le\det A\,\det C$。蓝笔补记 $Q\in O_n$ 时 $Q^TQ=I$（原稿同时出现 $P^TP=I$ 的写法）。

## 物理第 7 页

<a id="p07-a"></a>
**P07-A**　[蓝笔接续 P06] 为分块合同选择参数，列出方程组
$$
\begin{cases}
ab+\beta^TA_2^T\beta=a,\\
aba^T+\beta^TA_2+1=0,\\
aa^T+1^TA_2^{-1}=B_2,\\
aba^T+1^TA_2\beta=0.
\end{cases}
$$
[方程首项的字母可能是 $a,b,\alpha,\beta$，按图保留为原形近读。]

<a id="p07-b"></a>
**P07-B**　写“设 $A,B$ 可逆/合同”，令 $Q=H+\cdots$，并得到
$$
(B_2-aa^T)+\lambda(I+\cdots)\beta a^T+\lambda^2a\beta^TA_2\beta=B_2.
$$
再写
$$
0=-aa^T-2ab\,aa^T+\lambda(1-b^2)aa^T,
$$
以及 $b^2=1,\lambda=-1/(2b)$；$b^2\ne1$ 时列出 $\lambda_1=1/(1-b)$、$\lambda_2=-1/(1+b)$。[此处为引理证明的参数计算，若干项符号疑。]

<a id="p07-c"></a>
**P07-C**　[蓝笔] “$Q\in GL$”，并写 $\det(Q^TA_2Q)=\det B_2$，由 $\det Q\neq0$ 得 $Q\in GL(K)$。紫笔提示“A、B 是斜对称矩阵的情形”应另行处理。

## 物理第 8 页

<a id="p08-a"></a>
**P08-A**　[蓝笔] “因此可取”并写两块矩阵
$$
\begin{pmatrix}-I_p\\0\end{pmatrix}quad\text{与}\quad
\begin{pmatrix}0\\-I_p\end{pmatrix},
$$
同属 $GL$ 作用下的合同类。令 $P\in GL(r)$，取
$$
P^T\begin{pmatrix} -I_p&0\\0&0\end{pmatrix}P
=\begin{pmatrix} -I_p'&0\\0&-I_q'\end{pmatrix}.
$$

<a id="p08-b"></a>
**P08-B**　另写取基向量 $\xi_i$，满足
$$
\xi_i^T\begin{pmatrix}-I_p'&-2a\\0&-I_q'\end{pmatrix}\xi_i>0,
$$
以及 $z=-y_i^2\le0$ 的箭头图。黑笔“初等合同变换”列三步：①消去次对角项；②化记号列向量；③ $P(i,j)=\begin{pmatrix}1&\cdots\\&1\end{pmatrix}$。[矩阵示意，原稿保留。]

<a id="p08-c"></a>
**P08-C**　[黑笔] “（$A$）$确定惯性指标”；“若 $A^T=A$，$\operatorname{rank}A=2k$ 则可归一化为”并画出含 $2,-1$ 的三对角示意矩阵。写 $H_i=\langle\eta_i,\eta_i\rangle$，$H_{i+1}=\langle\eta_{i+1},\eta_{i+1}\rangle$，$V=\bigoplus_i H_i$。[下半页续写到 P09。]

## 物理第 9 页

<a id="p09-a"></a>
**P09-A**　[蓝笔证明] 对非退化斜对称型作消元：取 $\eta_i,\eta_{i-1}$ 使 $f(\eta_i,\eta_{i-1})=1$；令 $\xi_i=\eta_i+a_i\eta_{i-1}+b_i\eta_i$（原式中 $a_i,b_i$ 位置有重叠），逐项使
$$
f(\xi_i,\eta_j)=0\quad(j<i-1),
$$
再取 $b=f(\xi_i,\eta_i)$、$a=f(\xi_i,\eta_{i-1})$，写出递推调整。

<a id="p09-b"></a>
**P09-B**　若取 $\xi_i=\eta_i-\cdots$，则可使 $\xi_i$ 与此前向量正交。紫笔写“逐次正交化”。页下方画出标准斜块
$$
\begin{pmatrix}0&r\\-r&0\end{pmatrix},
$$
并注明 $r\ne0$，取变换后 $A=P^T\begin{pmatrix}0&r\\-r&0\end{pmatrix}P$，所以 $\det A=(\det P)^2$。[参数与列向量个别下标不清。]

<a id="p09-c"></a>
**P09-C**　Proposition　$\dim V=r$，$f$ 是斜对称型，则 $\operatorname{Rad}(f)=0$ 时 $r$ 为偶数；$V=U\oplus U^\perp$。蓝笔继续写 $\operatorname{Rad}(f|_W)=0$，以及 $\dim V=2m$ 的结论。

## 物理第 10 页

<a id="p10-a"></a>
**P10-A**　[蓝笔] 继续 Gram–Schmidt 正交化。选 $a_1,\ldots,a_r$ 使 $f(a_i,a_i)\neq0$，令
$$
\beta_i=a_i-\frac{f(\beta_i,a_1)}{f(a_1,a_1)}a_1,
$$
其中 $f(a_i,a_i)$ 的等式下方紫笔横线并写“可交换 $a_i,\beta_i$”。于是 $f(\beta_i,a_1)=0$，所以 $\langle a_2,\ldots,a_r\rangle\perp W$。若 $\beta=\sum y_i a_i$，则 $\beta=\sum y_i a_i$ 的分解在 $W$ 中逐项成立。

<a id="p10-b"></a>
**P10-B**　[蓝笔] 由于 $f(a_k,a_k)\neq0$，令
$$
 y_k=\frac1{f(a_k,a_k)}\sum_i y_i f(a_i,a_k),
$$
则得到 $W^\perp=\langle a_1,\ldots,a_r\rangle$。紫笔注：若存在 $a\neq0$ 使 $f(a,a)=0$，需先换取非零对角项。另列“正交规范化”（原括号字样疑读）：① 取互相正交的基；② 化为标准基；③ 令 $P\in GL$ 使 $P^TAP=A$；④ 对角线各项化为 $>0$。

<a id="p10-c"></a>
**P10-C**　[蓝笔] 定理（正定型的等价判据）写
$$
A=A^T\text{ 且 }x^TAx>0\ (x\ne0)
\Longleftrightarrow
\text{可取 }P\in GL,\ P^TAP=I_n,
$$
红笔在 $P$ 下方划线并写“待证”（原留白）。

## 物理第 11 页

<a id="p11-a"></a>
**P11-A**　[蓝笔证明 P10-C] 令 $z_k=(z'_k,z_{kk})^T$，先取 $z=(z_{1k},\ldots,z_{nk})^T$，写
$$
z^TAz=(z'_k,0)\begin{pmatrix}A_{k-1}&*\\ *&a_{kk}\end{pmatrix}\binom{z'_k}{0}>0,
$$
并由此得到 $A_{k-1}$ 正定。对任意 $x$ 逐步做合同变换，令
$$
A_k=\begin{pmatrix}A_{k-1}&q\\q^T&a_{kk}\end{pmatrix},
$$
用 $Q=\begin{pmatrix}I_{k-1}&-A_{k-1}^{-1}q\\0&1\end{pmatrix}$ 化成块对角，得到
$$
Q^TA_kQ=\begin{pmatrix}A_{k-1}&0\\0&a_{kk}-q^TA_{k-1}^{-1}q\end{pmatrix}.
$$
因此 $\det A>0$ 时各主子式为正。

<a id="p11-b"></a>
**P11-B**　[蓝笔] 令 $P\in GL$，$P^TAP=\operatorname{diag}(a_1,\ldots,a_n)$，并写 $a_{ii}>0$。原文末句“由 $\det A>0$，$a_i>0$ 可归纳”。[页面下方蓝字“正定等价”接到 P12。]

## 物理第 12 页

<a id="p12-a"></a>
**P12-A**　[蓝笔] 写内积与夹角
$$
|x|=\sqrt{x^Tx},\qquad \cos\theta=\frac{\langle x,y\rangle}{|x|\,|y|},
$$
并记 $i\in B_n(\mathbb R)$（原字母近读）。令
$$
f(y)=y^TAy\quad\text{在 }S^2\text{ 上},
$$
再写 $g(y)=y^T(A+\lambda I)y=f(y)+\lambda$。在 $S^2$ 上有最大值 $m_M$（原写为 $m_M$ 或 $m_n$）且存在 $y\in S^2$ 使 $f(y)=m_M$，于是约束极值给出
$$
\frac{z^TAz}{|z|^2}>0\quad(z\neq0).
$$

<a id="p12-b"></a>
**P12-B**　[黑笔] Theorem　$A$ 为正定型的充要条件是所有顺序主子式为正（Sylvester 判据，原文未写英文名）。[蓝笔] proof　取矩阵的逐阶左上块，利用 $x^TAx$ 的正性与块消元；页末蓝笔写“$k$ 阶顺序主子式 $>0$”。

## 物理第 13 页

<a id="p13-a"></a>
**P13-A**　“二次型”。黑笔写“具有可交换的二次型（对称）”“一定性二次型，正后在”[字迹疑]。蓝笔证明令
$$
q(\alpha)=f(\alpha,\alpha),\qquad
f(\alpha,\beta)=\frac12\bigl(q(\alpha+\beta)-q(\alpha)-q(\beta)\bigr),
$$
并写 $q(\alpha)>0$。

<a id="p13-b"></a>
**P13-B**　[蓝笔] 对 $z^TAz=\gamma^Tx$（原右端形似 $\gamma^Tx$），令 $z=x+y$，得到
$$
z^T(z+z^T)\,z=0,
$$
并由对称性写“$z=\xi_i,\ y=\xi_j$，得 $c_{ij}=0$”。[此处原稿符号 $c,z,y$ 多次交叠。]

<a id="p13-c"></a>
**P13-C**　2. 级数收敛、内积不等式。3. 函数列。紫笔注：“注意开头是否有绝对收敛（生函数型）”“依顺序，将每一步的变换列出”。4. 多元函数：在点 $(x_0,y_0)$ 有 $df=0$，令
$$
H=\begin{pmatrix}F_{xx}&F_{xy}\\F_{yx}&F_{yy}\end{pmatrix},
$$
且 $H$ 为实对称矩阵。蓝笔证明
$$
F(x_0+h,y_0+k)=F(x_0,y_0)+(hF_x+kF_y)_{(x_0,y_0)}
+\frac12(h^2F_{xx}+2hkF_{xy}+k^2F_{yy})_{(x_0,y_0)}+o(\|(h,k)\|^2),
$$
并写
$$
K=\frac12(h^2F_{xx}+2hkF_{xy}+k^2F_{yy})=q(h,k),
\qquad |K|\le\frac12(h^2+k^2).
$$

## 物理第 14 页

<a id="p14-a"></a>
**P14-A**　[蓝笔] 续 Taylor 展开：
$$
F(x_0+h,y_0+k)-F(x_0,y_0)\le h^2F_{xx}+2hkF_{xy}+k^2F_{yy},
$$
并注“极值问题”及 Hessian 的主子式判断。[紫笔] 注“把行列式写成 $F_{xy}$ 的形式，$A$ 正定根本条件”。

<a id="p14-b"></a>
**P14-B**　“欧氏空间”。1. 定义长度
$$
\lvert(a,a)\rvert=\sqrt{(a,a)},\qquad
\cos\theta=\frac{(a,b)}{|a|\,|b|}.
$$
2. 柯西不等式
$$
|(a,b)|\le |a|\,|b|.
$$
[蓝笔] ① 取等时 $a=\lambda b$；② proof　以 $a,b$ 为基定义矩阵
$$
A=\begin{pmatrix}(a,a)&(a,b)\\(a,b)&(b,b)\end{pmatrix},
$$
在正定条件下行列式非负。

<a id="p14-c"></a>
**P14-C**　3. 三角不等式
$$
|a+b|\le|a|+|b|,
$$
[蓝笔 proof] 由 $q(a+b)-q(a)-q(b)=2(a,b)$ 与 Cauchy 得。写
$$
|a+b|^2=|a|^2+|b|^2+2(a,b)\le(|a|+|b|)^2.
$$
4. 斜对称/距离。原稿列出
$$
d(a,b)\ge0,\quad d(a,b)=d(b,a),\quad d(a,c)\le d(a,b)+d(b,c).
$$
[紫笔] 注“距离不一定由范数给出”。5. 正交：若 $\sum_i x_i\alpha_i=0$，则取与各 $\alpha_i$ 的内积逐项得 $x_i=0$（原末行接 P15）。

## 物理第 15 页

<a id="p15-a"></a>
**P15-A**　[紫笔] “用 Gramm–Schmidt 正交化”。令
$$
\beta_1=\alpha_1,\qquad
\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1,
$$
以及一般式
$$
\beta_k=\alpha_k-\sum_{i=1}^{k-1}\frac{(\alpha_k,\beta_i)}{(\beta_i,\beta_i)}\beta_i.
$$
红笔在第一式旁画箭头写“证明”。

<a id="p15-b"></a>
**P15-B**　取 $W=\langle\beta_1,\ldots,\beta_r\rangle$，图示向量 $a_2$ 在 $W$ 上投影。蓝笔 proof：取 $W^\perp$ 的向量 $a$，令
$$
a_1=\sum_{i=1}^r(a,\eta_i)\eta_i,
$$
再令 $a_2=a-a_1$，则 $(a_2,\eta_i)=0$，故 $a_2\in W^\perp$；若 $a-a_1\in W\cap W^\perp$ 则 $a_2=0$。紫笔注：找 $W^\perp$ 需先给定 $a_1$。

<a id="p15-c"></a>
**P15-C**　继续写 $\alpha=\sum_i x_i\xi_i$，$\beta=\sum_i y_i\xi_i$。红笔补注“待证：正交基存在”。另有
$$
\beta=\binom{\xi_1}{\vdots\xi_n},\quad
\alpha=\binom{x_1}{\vdots x_n},\quad
p=A(A^TA)^{-1}A^T x,
$$
以及“若 $a\ne0$ 与 $\beta$ 正交，则 $\beta^T A\beta=0$”[下标部分难辨]。

## 物理第 16 页

<a id="p16-a"></a>
**P16-A**　[蓝笔] 投影与最小二乘续写。若 $d(a,a_1)\le d(a,\beta)$，则 $a-a_1$ 在 $W^\perp$ 中；由分解
$$
d(a,\beta)=d(a_1,\beta)\le d(a_1,\beta),
$$
且当 $a_1\in W$ 时
$$
d(a,\gamma)\le d(a,a_1),
\qquad d(a,a_1)=d(a_1,a).
$$
蓝笔写 $a-a_1\perp a_1$，并以
$$
|a-\beta|^2=|a-a_1|^2+|a_1-\beta|^2
$$
说明最近点性质。

<a id="p16-b"></a>
**P16-B**　[黑笔] 最小二乘法，$y=k_1\gamma_1+\cdots+k_n\gamma_n$。以表格表示 $A=(a_{ij})$ 的列和观测向量 $y$，写
$$
\|y\|^2=\sum_{i=1}^n\left(y_i-\sum_{j=1}^n k_j a_{ji}\right)^2.
$$
紫笔写“同理，$f$ 下亦可如此”。令 $k=(k_1,\ldots,k_n)^T$，$A_k=(a_{1k},\ldots,a_{nk})^T$，并有
$$
\left(y-\sum_{j=1}^n k_jA_j,\ A_i\right)=0,
\qquad A^TAk=A^Ty.
$$

## 物理第 17 页

<a id="p17-a"></a>
**P17-A**　“欧氏空间上的定义”。黑笔写 $(\alpha,\beta)=(\beta,\alpha)$，以及“若 $|\alpha|=|\beta|$”[疑为等距条件]。蓝笔 proof 写双线性极化
$$
G(\alpha,\beta)=\frac12\bigl(q(\alpha+\beta)-q(\alpha)-q(\beta)\bigr),
$$
并说明 $G(\alpha,\beta)$ 可由 $q$ 确定。紫笔 rem：“$G$ 应为内积/双线性型的定义”。

<a id="p17-b"></a>
**P17-B**　Lemma　$G$ 是双线性型时，$G(\eta_i,\eta_j)=\delta_{ij}$（蓝笔 proof 由正交规范基得到）。反向若 $\alpha=\sum(x_i\eta_i)$、$\beta=\sum(y_i\eta_i)$，则
$$
(\alpha,\beta)=x^Ty,
\qquad |\alpha|^2=x^Tx.
$$

<a id="p17-c"></a>
**P17-C**　对正交基变换写
$$
G(\eta_i-\eta_m)=(\eta_i-\eta_m)A,
\qquad (G\eta_i,G\eta_j)=\delta_{ij},
$$
并在页尾写 proposition：$A^TA=I_n$ iff $A$ 是正交矩阵。[蓝笔结论未展开。]

## 物理第 18 页

<a id="p18-a"></a>
**P18-A**　[蓝笔] 设 $\alpha=(h_1,\ldots,h_n)^T$、$\beta=(h_1,\ldots,h_n)^T$（两向量下标原稿重复），写
$$
(\alpha,\beta)=z^Ty,\qquad
G(\alpha,\beta)=z^T A y,
$$
并注明 $A^T=A$。紫笔定义
$$
K=\{Q\in SO(n)\mid \det(Q)=1\},
$$
及 $Q$ 的逆为转置。

<a id="p18-b"></a>
**P18-B**　列出反射/旋转的二维矩阵
$$
A=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},
\quad
A_1=\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&-\cos\theta\end{pmatrix},
$$
以及 $A^{-1}=A$、$A^2=I_n$ 的字样（第二组矩阵的具体符号可能为 $A_1$）。另写 $A=A_1^{-1}(Q^TAQ)$，并注“这给出标准形/合同变换”。

<a id="p18-c"></a>
**P18-C**　Lemma　若 $W\subset V$，则 $W\cap W^\perp=\{0\}$，并写 $V=W\oplus W^\perp$。蓝笔证明：若 $a\in W^\perp$ 且 $(a,\beta)=0$ 对所有 $\beta\in W$，则 $a\in W$ 时同时属于交集，因非退化故 $a=0$。Proposition　$A$ 可由正交基化成对角形（原文写“$A$ 可…$operatorname{diag}$”）。

## 物理第 19 页

<a id="p19-a"></a>
**P19-A**　[蓝笔] 对实对称矩阵的特征向量，写
$$
A\bar z=\lambda\bar z,\qquad
A\bar z=\bar\lambda\bar z,\qquad
\bar z^TA\bar z=\lambda\bar z^T\bar z,
$$
并由
$$
\bar z^T A\bar z=\bar\lambda\,\bar z^T\bar z
$$
比较得 $\lambda=\bar\lambda$；页上另写 $\bar z^T\bar z=\lvert z\rvert^2$、$\lambda=e^{i\theta}$（此处疑为正交矩阵情形）。

<a id="p19-b"></a>
**P19-B**　Lemma　$V\in\operatorname{End}V$ 有特征值/特征向量（原文“V 一定有特征值”）。黑笔 Theorem　$G$（或 $O(V)$）一定有一个二维不变内积子空间。矩阵
$$
M=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}
$$
并写 $P^TAP=M$。

<a id="p19-c"></a>
**P19-C**　[蓝笔 proof] $V=V_1\oplus V_1^\perp$，对 $V_1^\perp$ 重复分解。写 $V_i=V_{i-1}\oplus V_i'$，取旋转矩阵
$$
T_i=\begin{pmatrix}\cos\theta_i&-\sin\theta_i\\\sin\theta_i&\cos\theta_i\end{pmatrix},
$$
并得块对角标准形；页底注明“若没有实特征向量，先取复特征向量”。

## 物理第 20 页

<a id="p20-a"></a>
**P20-A**　[紫笔] 由投影减法继续构造旋转平面：
$$
\beta-2\left(\beta,\frac{\alpha}{|\alpha|}\right)\frac{\alpha}{|\alpha|}
=\beta-2(\beta,\eta_i)\eta_i.
$$
对 $\langle\eta_i-\eta_{n-1},\eta_i\rangle$ 写分解，并画出二维旋转小图。黑笔写“正交变换/保持长度”
$$
(\xi_i-\xi_m)=(\eta_i-\eta_m)P,
$$
蓝笔列出
$$
A(\xi_i-\xi_m)=(\xi_i-\xi_m)\begin{pmatrix}\cos\theta_i&-\sin\theta_i\\\sin\theta_i&\cos\theta_i\end{pmatrix},
$$
以及
$$
A\xi_i=\cos\theta\,\xi_i+\sin\theta\,\xi_2,\qquad
A\xi_2=-\sin\theta\,\xi_1+\cos\theta\,\xi_2.
$$

<a id="p20-b"></a>
**P20-B**　对 $j=2r+1,\ldots,2r+p$ 写 $A\xi_j=-\xi_j$ 或相应符号，并以
$$
V=\langle\xi_1,\xi_2\rangle\oplus\cdots\oplus\langle\xi_{2r-1},\xi_{2r}\rangle\oplus\langle\xi_j\rangle
$$
表示分解。紫笔写“在 $\xi_j$ 的正交补中继续寻找”。最后写：若 $\eta=\alpha+i\beta$ 为复特征向量，则
$$
A\eta=e^{i\theta}\eta,
\qquad \eta=\xi+i\xi',
$$
且 $\xi^T\xi=0$（原末行疑为 $\xi^T\bar\xi=0$）。

## 物理第 21 页

<a id="p21-a"></a>
**P21-A**　“特殊的”双线性型。定义
$$
(G\alpha,\beta)=(\alpha,G\beta).
$$
Proposition　若 $G$ 在某个正交基下矩阵为 $A$，则该条件等价于 $A^T=A$。蓝笔 proof 取坐标
$$
(G\alpha,\beta)=(A x)^Ty=x^TA^Ty,\qquad
(\alpha,G\beta)=x^TAy.
$$

<a id="p21-b"></a>
**P21-B**　[紫笔] 注：若内积不变，则存在 $G^*$；另记 $\beta=(\eta_1-\eta_m)P$，$P$ 为过渡矩阵。矩阵写
$$
A=P^TAP-P^TAP,
\qquad P^TP=\bigl((\eta_i,\eta_j)\bigr).
$$
[该行重复项和减号疑为笔误。]

<a id="p21-c"></a>
**P21-C**　Lemma　$A^T=A$ 时不同特征值对应的特征向量正交。蓝笔 proof：若 $A\alpha_1=\lambda_1\alpha_1$、$A\alpha_2=\lambda_2\alpha_2$，则
$$
(A\alpha_1,\alpha_2)=\lambda_1(\alpha_1,\alpha_2)
=(\alpha_1,A\alpha_2)=\lambda_2(\alpha_1,\alpha_2),
$$
所以 $(\alpha_1,\alpha_2)(\lambda_1-\lambda_2)=0$。

## 物理第 22 页

<a id="p22-a"></a>
**P22-A**　Theorem　$A^T=A$ 则 $A$ 可对角化（黑笔标题）。[蓝笔归纳证明] 若 $\dim V=n$，取特征向量 $\eta_1$，对应特征值 $\lambda_1$；令
$$
V=\langle\eta_1\rangle\oplus\langle\eta_1\rangle^\perp.
$$
则 $\dim\langle\eta_1\rangle^\perp=n-1$，并且对任意 $\lambda\in K$、$\eta\in\langle\eta_1\rangle^\perp$，有 $A\eta=\lambda\eta$ 时 $A\eta\in\langle\eta_1\rangle^\perp$。归纳得到正交特征向量基。

<a id="p22-b"></a>
**P22-B**　蓝笔继续：若 $\beta\in\langle\eta_1\rangle^\perp$，则 $(\beta,\eta_1)=0$；由自伴性
$$
(A\beta,\eta_1)=(\beta,A\eta_1)=\lambda_1(\beta,\eta_1)=0,
$$
故正交补不变。紫笔注“任意两个 $\lambda_i,\lambda_j$ 对应特征向量正交”。黑笔再写“$A^T=A\Rightarrow A$ 可对角化；若 $A$ 有不同特征值……”。

<a id="p22-c"></a>
**P22-C**　“伴随映射”定义：对 $T\in\operatorname{Hom}(V,V)$，存在 $T^*$ 使
$$
(T\alpha,\beta)=(\alpha,T^*\beta),
$$
并写 $T^*:V\to V$，$\alpha\mapsto T^*\alpha$。[最后两行在物理页底，接缝指向第 23 页的伴随/自伴算子继续内容。]


---

# 《带度量的空间》物理页 23–44 保真转写（提议稿）

> 原件：input/pdf/带度量的空间.pdf，SHA-256 e0085f736735c095d32df2337d8447905f22f9089a9d5ea6a3350e13ff15801a。黑色为原稿黑字，蓝色/紫色为原稿批注或证明，红色为原稿疑问。⟦…⟧ 表示字迹无法唯一恢复。

## p23（证据：project/pages/p0023.png；局部 p23_0.png–p23_3.png）

[黑] Thm 任意（线性）映射都可以写成如下形式（标题末疑似“分解”）。

[蓝] proof：设 V 中取正交规范基 a_1,…,a_n，W 中取 β_1,…,β_m。
\[
\alpha=(a_i)^T,\quad \beta=(\beta_i)^T,\quad \delta a=(\beta_1-\beta_m)A\beta.
\]
[蓝]
\[
(\delta a,\beta)=(A\delta)^T\beta=\delta^TA\beta,\qquad
\delta^*(\beta_1-\beta_m)=(a_1,\ldots,a_n)A^T.
\]
[蓝] 记 δ^*(β_1−β_m)=(a_1,…,a_n)A^T，r=rank(δ)。

[黑] “奇异值”：
\[
\dim V=n,\quad\dim W=m,\quad a\in V,\quad\beta\in W,\quad
\delta a=\lambda\beta,\quad\delta^*\beta=\lambda a,\quad\lambda>0.
\]
[黑] “a …奇异向量 / β …奇异向量”（原字迹疑似“右/左奇异向量”）。

[黑] Thm δ 存在奇异值分解（标题中的“任意”字样不清）。
[蓝]
\[
\delta(a_1-\cdots-a_n)=(\beta_1-\cdots-\beta_n)
\begin{pmatrix}\lambda_1&&&0\\&\ddots&&\\&&\lambda_r&\\0&&&0\end{pmatrix},\qquad r=\operatorname{rank}(\delta).
\]

## p24（证据：project/pages/p0024.png；局部 p24_0.png–p24_2.png）

[蓝] proof：
\[
V\xrightarrow{\ \delta\ }W\xrightarrow{\ \delta^*\ }V,\qquad
\delta^*\delta\in\operatorname{End}(V),\quad\delta\delta^*\in\operatorname{End}(W).
\]
\[
(\delta^*\delta a,a)\ge0,\qquad \delta a\in V.
\]
[蓝] 取正交规范基并记特征值：
\[
\delta^*\delta(a_i)=\begin{cases}\lambda_i^2a_i,&i\le r,\\0,&i>r,\end{cases}\qquad
\beta_i=\frac1{\lambda_i}\delta(a_i)\quad(1\le i\le r).
\]
[紫] “由正交可知：若不同特征值，对应特征向量正交”。
[蓝]
\[
(\delta^*\delta a,a)=(A^*Aa,a)=\delta^*(\delta a,a)\ge0,\qquad
\delta^*(a_i)=\begin{cases}\lambda_i a_i,&i\le r,\\0,&i>r.\end{cases}
\]
[蓝]
\[
(\beta_i,\beta_j)=\left(\frac{\delta a_i}{\lambda_i},\frac{\delta a_j}{\lambda_j}\right)=\frac1{\lambda_i\lambda_j}(\delta a_i,\delta a_j).
\]

## p25（证据：project/pages/p0025.png；局部 p25_0.png–p25_3.png）

[蓝] 续正交计算：
\[
(\beta_i,\beta_j)=\frac1{\lambda_i\lambda_j}(\delta a_i,\delta a_j)
=\frac1{\lambda_i\lambda_j}(a_i,\delta^*\delta a_j)=\delta_{ij}.
\]
[蓝]
\[
\delta(a_1-\cdots-a_n)=(\beta_1-\cdots-\beta_r)
\begin{pmatrix}\lambda_1&&&0\\&\ddots&&\\&&\lambda_r&\\0&&&0\end{pmatrix},\qquad
(\delta a_{r+1})^2=(a_{r+1},\delta^*\delta a_{r+1})=0.
\]
[蓝]
\[
(\delta a_i,\beta_j)=\lambda_j(a_i,\beta_j)=\lambda_j\delta_{ij},\qquad
(a_j,\delta^*\beta_i)=\lambda_i(a_j,a_i)=\lambda_i\delta_{ij}.
\]
[紫] 页下部另列“注意/另一条证明”式的 β_i−β_r 与 (a_i−a_r) 关系，公式有擦淡，见 U23-25-1。

## p26（证据：project/pages/p0026.png）

[黑] 复数的二维实矩阵表示：
\[
a+bi\longmapsto\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad z=re^{i\theta}.
\]
\[
\begin{pmatrix}a&-b\\b&a\end{pmatrix}=
\begin{pmatrix}\sqrt{a^2+b^2}&0\\0&\sqrt{a^2+b^2}\end{pmatrix}
\begin{pmatrix}\dfrac a{\sqrt{a^2+b^2}}&-\dfrac b{\sqrt{a^2+b^2}}\\[2pt]\dfrac b{\sqrt{a^2+b^2}}&\dfrac a{\sqrt{a^2+b^2}}\end{pmatrix}.
\]
[黑] A∈M_n(C)，写“存在 P∈M_n(C)”及对角化形式。蓝笔出现
\[
A=Q\Lambda Q^{-1},\qquad A^*=Q\Lambda^*Q^{-1},\qquad A^*A=Q\Lambda^*\Lambda Q^{-1}.
\]
[蓝] “若 A 可对角化”后写 \(P^{-1}AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\)，并注明“注意 AA^* 可对角化”。

## p27（证据：project/pages/p0027.png）

[蓝]
\[
P^*CP=P^{-1}CP,\qquad P^{-1}(\lambda)=\begin{pmatrix}\lambda_1&&\\&\ddots&\\&&\lambda_n\end{pmatrix}.
\]
[蓝] 对特征向量写
\[
Av=\lambda v,\qquad A^*v=\overline\lambda\,v\quad\text{（页上有橙色问号）}.
\]
[蓝] 取 u_i 的共轭/复共轭后写 \(U^{-1}BU=(\lambda_i\delta_{ij})\)，并注明“同时对角化”。
[黑] Def：G 是 V 上的（共轭）双线性型；
\[
G(a,b)\ge0\quad\text{（“正定/半正定”候选）}.
\]

## p28（证据：project/pages/p0028.png）

[黑] “复空间（复数） 1. Hermite 型”。
[黑] Def \(f:V\times V\to\mathbb C\)，满足
\[
\begin{aligned}
f(a,\lambda\beta_1+\beta_2)&=\lambda f(a,\beta_1)+f(a,\beta_2),\\
f(\lambda_1a_1+\lambda_2a_2,\beta)&=\bar\lambda_1f(a_1,\beta)+\bar\lambda_2f(a_2,\beta).
\end{aligned}
\]
若还满足 \(\overline{h(a,\beta)}=h(\beta,a)\)，称为 Hermite 型（原稿 f/h 交替，保留）。
[黑] “因而 Hermite 型可由 f(a,a) 唯一决定”。
[蓝]
\[
\begin{aligned}
f(a+\beta,a+\beta)&=f(a,a)+f(a,\beta)+f(\beta,a)+f(\beta,\beta),\\
f(a+\beta,a-\beta)&=f(a,a)-f(a,\beta)+f(\beta,a)-f(\beta,\beta).
\end{aligned}
\]
[蓝]
\[
f(a,\beta)+f(\beta,a)=f(a+\beta,a+\beta)-f(a,a)-f(\beta,\beta),
\]
并以 iβ、−iβ 得差值。页底极化式候选：
\[
f(a,\beta)=\frac14\sum_{k=0}^{3}i^k f(i^ka+\beta,i^ka+\beta).
\]

## p29（证据：project/pages/p0029.png）

[蓝]
\[
\begin{aligned}
H(a+\beta)&=H(a)+H(a,\beta)+H(\beta,a)+H(\beta),\\
H(-a+\beta)&=H(a)-H(a,\beta)-H(\beta,a)+H(\beta),\\
H(a+\beta)-H(-a+\beta)&=4\operatorname{Re}H(a,\beta).
\end{aligned}
\]
[蓝]
\[
\tfrac14H(a,\beta)-\tfrac14H(-a,\beta)=\operatorname{Re}H(a,\beta),\qquad
iH(a+\beta)-iH(-ia+\beta)=\operatorname{Im}H(a,\beta).
\]
[黑] “如用 \(H(a,\beta)=\bar a^TA\beta\)，A 为度量矩阵；从定义可知 \(A^*=A\) 为 Hermite 矩阵”。“Hermite 型 iff 任意复数域上的 Hermite 矩阵”。
[黑] Thm \(A\in M_n(\mathbb C), A=A^*\)，存在 \(P\in GL_n(\mathbb C)\)，使
\[
P^*AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\quad\text{（原稿另处写 \(P^{-1}AP\)）}.
\]
[黑] Definition（正定型）列出正定性、对称/Hermite 对称、相似形式及 A 的特征值均 \(>0\)。

## p30（证据：project/pages/p0030.png；局部 p30_0.png–p30_2.png）

[黑] “欧式空间（基本知识）”（也可能是“内积空间（基本知识）”）。
[黑] \((V,\mathbb C,\langle\ ,\ \rangle)\) 为内积空间，
\[
|a|=\sqrt{\langle a,a\rangle}.
\]
[黑] 列“柯西不等式、三角不等式、勾股定理、正交向量、正交基”，并写
\[
\frac{|\langle a,\beta\rangle|}{|a|\,|\beta|}\in[0,1].
\]
[黑] “内变换，Hermite 变换”（疑似“内积变换/酉变换”）。
[黑] 定义保持范数的线性映射；Lemma：V 为 n 维复空间，若相关型满足 Hermite 对称，则矩阵为 Hermite 型。
[黑] Thm \(A^*=A\)，存在 \(P\in U_n(\mathbb C)\) 使
\[
P^{-1}AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\quad\text{（原稿写法）}.
\]
[紫] “将任意复矩阵的形状写成 \(A^*A\)”；另记 \(\langle a+\tau,\beta+\tau\rangle=\langle a,\beta\rangle\)（疑）。

## p31（证据：project/pages/p0031.png）

[蓝] proof 段以伴随定义展开：
\[
 (\beta,\delta^*a)=(\delta\beta,a)\Rightarrow 0
\]
（首行量词与向量符号有疑，见 U31-1）。[黑] 记 \(\dim V=n\)，以正交规范基 \(\xi_1,\ldots,\xi_n\) 写矩阵/特征向量关系；页中出现
\[
\delta(\xi_1-\cdots-\xi_n)=(\xi_1-\cdots-\xi_n)\operatorname{diag}(\lambda_1,\ldots,\lambda_n)
\]
及 \(\delta^*(\xi_1-\cdots-\xi_n)\) 的对应列式（部分下标淡）。[黑] 有 \(\delta\delta^*=\delta^*\delta\) 的正规性条件。

[黑] Def：\(\delta^*\delta=\delta^*\delta\)（应为“正规变换/正规矩阵”，原字首项模糊）；并写“\(AA^H=A^HA\) 为正规矩阵”。[黑] Lemma：
\[
A=\begin{pmatrix}A_1&A_2\\0&A_3\end{pmatrix}\in M_n(\mathbb C),
\]
若 \(A^*A=AA^*\)，则（由块乘法及迹）\(A_2=0\)。[蓝] “做 Schur 分解”；写出 \(A^*A,AA^*\) 的块并比较 \(\operatorname{tr}(A_2^*A_2)\) 与 \(\operatorname{tr}(A_2A_2^*)\)，再由 \(\operatorname{tr}(A_2^*A_2)=0\) 得 \(A_2=0\)。[蓝] 进一步记 \(n=\operatorname{span}(\xi_1-\cdots-\xi_m)\)、\(n^\perp\)，以及 \(V=n\oplus n^\perp\)；下方写矩阵分块的伴随关系（具体下标不清）。

## p32（证据：project/pages/p0032.png）

[蓝] proof：对 \(w\in W\)、\(w'\in W'\) 写
\[
(\delta^*w,w')=(\delta^*w',w)^*\quad\text{（页上写作 }(\delta^*w)=(\delta w)^*\text{ 的等价式）}.
\]
[黑] proposition：在“面空间/内积空间”上，一定存在正交规范基。记
\[
\delta(\xi_1-\cdots-\xi_n)=(\xi_1-\cdots-\xi_n)\operatorname{diag}(\lambda_1,\ldots,\lambda_n).
\]
[蓝/紫] 取不变子空间
\[
V=V_1\oplus V_1^\perp.
\]
由 \(\delta(\xi_i)=\lambda_i\xi_i\)（\(\lambda_i\) 为特征值）及正交性，得到 \(\delta^*\) 对每个特征子空间也不变；写“特征值对应的特征空间正交，正规矩阵可酉对角化”。[蓝] 若 \(\lambda_i\ne\lambda_j\)，则
\[
(\xi_i,\xi_j)=0,\qquad \dim V_{\lambda_i}<n,
\]
并用归纳/正交补降维证明。页中紫色记 \(A=\begin{pmatrix}a&-b\\b&a\end{pmatrix}\)、\(\begin{pmatrix}a&b\\b&a\end{pmatrix}\)，指出二维实块可由旋转矩阵 \(e^{i\theta}\)（页写作 \(e^{i\theta}\)）化简。[黑] 下方定义“正交对称变换/正规变换”：在正交基下矩阵可由酉（或正交）变换化为对角形。

## p33（证据：project/pages/p0033.png）

[紫] “也有从 \(V\to V'\) 都可以嵌入（置换）”的旁注（字样略）。[黑] **Witt 消去定理/引理**（标题首字可能为 Witt）：\(V'\) 是内积空间，若 \(V\) 的内积限制与 \(V'\) 相同，则存在保持内积的线性映射/同构；“若 \(V\) 有正交基，则 …”。

[蓝] proof：取正交规范基，以 Gram 矩阵写
\[
(a_i,a_j)\;\Longrightarrow\; (\delta_{ij}),\qquad (\alpha_i,\alpha_j)\;\Longrightarrow\;(\delta_{ij}).
\]
记 \(E=\operatorname{span}(\alpha_i)\)，\(\beta=P^*AP\)（原稿写作 \(\beta=P^TAP\) 亦可能），并将
\[
(r_1- r_n)=(a_1- a_n)P
\]
作为基变换。蓝字写“把 \(V\to V'\)，正交基对应映射”；后续“满秩/延拓到 \(V'\)”（原稿符号残缺）。

[黑] Witt 相关结论/例：设 \(A=\operatorname{diag}(A_1,A_2)\)、\(B=\operatorname{diag}(B_1,B_2)\)，则在正交基下可分块处理；“若 \(V=V_1\oplus V_1^\perp\)，则 \(V' =V_1'\oplus (V_1')^\perp\)”。

## p34（证据：project/pages/p0034.png）

[蓝] “同构 A 与 \(\delta\) 的关系；同一 \((\ ,\ )\) 内积下为酉/正交同构”。[黑] Witt 延拓（续）：若 \((V,\langle\ ,\ \rangle)\) 与 \((V',\langle\ ,\ \rangle')\) 等距，取 \(w\in W^\perp\)，则存在 \(w'\in (W')^\perp\) 使相应内积保持；若 \(w\mapsto w'\) 为同构，则其逆也保持内积。

[蓝] 由分解
\[
V=W\oplus W^\perp,
\qquad V'=\delta(W)\oplus\delta(W)^\perp
\]
（页中另写 \(V'=\delta W\oplus(\delta W)^\perp\)）证明延拓；并记 \(\dim W^\perp=\dim V-\dim W\)。[紫] 旁注“当 \(w\) 直时，将 \(w\) 投影到某个 \(\hat w\)，再作正交补”；红色问号标记“是否任何向量均可如此延拓”。

[黑] Lemma：若 \(V\) 有正交规范基，且 \(V\) 由 \(k=\dim V\) 个向量生成，则 \(V=\operatorname{Rad}f\oplus V_1\)（页上写“\(V\) 是 Rad f 的正交补/非退化部分”）；\(V\) 不是 Rad 的情形记为 \(V=\operatorname{Rad}f\oplus V_1\)。[蓝] proof：对 \(a\in V\)、\(\beta\in V\) 取 \(f(a,\beta)=0\)，故 \(a\perp\operatorname{Rad}f\)；并写 \(\operatorname{Rad}f^\perp\) 的限制。

## p35（证据：project/pages/p0035.png）

[黑] Lemma：若 \(V\) 是内积空间，\(a\in V\) 且 \(a\perp V\)，则 \(a=0\)。[黑] “\(\operatorname{Rad}f\) 中 \(a\) 满足 \((a,\beta)=0\;(\forall\beta\in V)\)；若 \(a\in\operatorname{Rad}f\cap V\)，则 \((a,\beta)=0\)”。[紫] 注：对非退化内积 \(|a|=\sqrt{(a,a)}\)；若 \(\beta\in V\) 且 \((a,\beta)=1\)，取 \(\beta-(\beta,a)a\) 作正交化。

[蓝] proof：伴随满足 \((w')^*=w\)（页上解释“\(w\) 为正交规范/内积共轭”）；\(\dim V-\dim V'=\dim V^\perp\)。若 \(a\in W\)、\(\eta\in W^\perp\)，则
\[
(a,\eta)=0.
\]
由此取 \(\beta\in W^\perp\) 使 \((a,\beta)=1\)，并令 \(\beta' = \beta-(\beta,a)a\)，得到 \(\beta'\perp a\)。[蓝] 写出 \(a\notin W\)、\((a,\beta)=0\Rightarrow a\perp\beta\) 的两个对称情形。

[黑] Thm：\(V\) 有正交规范基，且 \(W=\operatorname{Rad}f\)，则 \(W^\perp\) 为非退化子空间；若 \(W\) 非退化，存在正交分解 \(V=W\oplus W^\perp\)。列出证明步骤：1) \(\beta\in W^\perp\)；2) \(w\in W^\perp\Rightarrow \hat w\)；3) 定义正交投影后得到 \(W'\)。

## p36（证据：project/pages/p0036.png）

[蓝] proof 续：先取 \(d=1\)，则存在 \(\beta\perp W\)。记
\[
W=\langle a_1\rangle^\perp\oplus\langle a_2,\ldots,a_n\rangle^\perp,
\qquad W_2=\langle a_1\rangle^\perp\oplus W_1.
\]
以 \(\operatorname{Rad}W_2\) 表示相对于内积的根空间，并写
\[
\operatorname{Rad}W_2=\{a\in W_2:(a,\beta)=0,\ \forall\beta\in W_2\}.
\]
[蓝] 逐步取 \(a_2,\ldots,a_n\)，得到 \(W\subset\langle a_1\rangle^\perp\oplus H_1\)，再证 \(\operatorname{Rad}H_2=H_1\)。[蓝] 关键正交计算：若 \(a\in W\)，\(\beta\in W^\perp\)，则 \((a,\beta)=0\)；于是 \(\operatorname{Rad}W_2=\operatorname{Rad}W_1\)。[蓝] 归纳构造
\[
W=\operatorname{Rad}W\oplus W_1,
\qquad W'=\operatorname{Rad}W'\oplus W_1'.
\]
[蓝] 将 \(w,w'\) 分解为正交部分，记 \(\widehat{W}\) 与 \(\widehat{W'}\)，并写
\[
\langle a_1-\cdots-a_r,\beta_1-\cdots-\beta_r\rangle,
\quad
\langle a_1-\cdots-a_r,\beta_1'-\cdots-\beta_r'\rangle.
\]

## p37（证据：project/pages/p0037.png）

[蓝] 归纳证明的结尾：“由此归纳，\(\widehat W\) 可与 \(\widehat{W'}\) 对应”。[黑] **极大正交组/正交基**：1) \(V\) 是正交空间，\(V\) 的正交部分为正交规范；2) 若 \(W\perp W'\)，则 \(V=W\oplus W'\)。[黑] 例：\((\xi_1,\ldots,\xi_n)\) 的标准正交变换/矩阵，页上画出带 \(\pm1\)、\(\alpha\) 的块矩阵。

[紫] 矩阵变换示意
\[
\begin{pmatrix}p&\cdots& p\\ \cdots&1&\cdots\\ q&\cdots&-1\end{pmatrix},
\qquad
\begin{pmatrix}p&\cdots\\ \cdots&0&\cdots\\ q&\cdots\end{pmatrix},
\]
并写 \((\xi_i+\xi_{n+1},\xi_i-\xi_{n+1})=0\)、\((\xi_i+\xi_{n+1},\xi_i-\xi_{n+1})=2\)（第二式原稿可能为范数平方）。

[黑] “对角化”：\(\{\xi_1,\ldots,\xi_n\}\) 下矩阵为对角形；正交规范化后得到 \(\operatorname{diag}(\pm1)\)。[黑] \(G\)-型定义：\((a\alpha,\beta)=(a,\alpha\beta)\)（首项符号疑），并写“\((a,\beta)=(\alpha,\beta)\) 为内积/配对”。

## p38（证据：project/pages/p0038.png）

[黑] **幺正变换**（标题也可能为“酉变换”）。Def：\(\lVert v\rVert\)（或 \(|v|\)）为长度；变换保持长度与内积。Thm：在标准正交基下矩阵
\[
\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix}
\]
为幺正/正交变换；另列 \(\begin{pmatrix}0&I_m\\ I_m&0\end{pmatrix}\) 的对称情形。

[黑] Thm：若 \(W\subset V\)，则
\[
\dim W+\dim W^\perp=\dim V,
\qquad
\dim W^\perp=\dim V-\dim W.
\]
[黑] Definition：\(w\subset W^\perp\) 的正交补；若 \(w=w^\perp\) 则为自正交/全等向量（原稿词义不清）。[紫] 注：“同构对应下内积保持，\(w\) 非退化”。[黑] Lemma：\(W^\perp\) 是子空间，且
\[
W\cap W^\perp=\{0\},\qquad W^{\perp\perp}=W
\]
（后者在有限维情形）。

## p39（证据：project/pages/p0039.png）

[蓝] 若 \((\xi_i,\xi_j)=0\)（\(i\ne j\)），令
\[
W_i=\langle\xi_1,\ldots,\xi_{i-1},\xi_{i+1},\ldots,\xi_m\rangle\subset W,
\]
则 \(\dim W_i=\dim W-1\)；\(\dim W_i^\perp=\dim W^\perp+1\)。[蓝] 由 \((\xi_i,\xi_i)=1\)，存在 \(\beta\in W_i^\perp\) 使 \((\beta,\xi_i)=1\)，且 \(W_i^\perp\) 中满足 \((a,\xi_i)=0\) 的向量构成 \(W^\perp\)。[蓝] 记
\[
\dim W_i^\perp=\dim W+1,\qquad \xi_i\notin W_i^\perp\;(\text{若不然矛盾}).
\]

[黑] “正交投影”：对 \((a,\beta)=(a,\beta)\) 且 \(A=A^*\)，由 \(A^TA=I\)（或 \(A^*A=I\)）保持内积。proof 写 \((Aa,A\beta)=(a,A^*A\beta)=(a,\beta)\)。[蓝] \(A^TA=I\Rightarrow \det A=\pm1\)；\(A\in O(n)\) 时 \(\det A=\pm1\)。

[黑] 定义平移
\[
\tau_\eta(a)=a+\eta,qquad \eta\in\mathbb R^n,
\]
并列性质
\[
\tau_0=\mathrm{id},\qquad \tau_{\eta_1}\tau_{\eta_2}=\tau_{\eta_1+\eta_2},\qquad \tau_\eta^{-1}=\tau_{-\eta}.
\]

## p40（证据：project/pages/p0040.png）

[黑] 平移的第4条：\(\tau_{c,\eta}=\tau_{c\eta}\)（原稿左侧下标/上标有疑）。Lemma：设 \(V\) 为内积空间。

1. 若 \(u,u'\in V\)，则存在等距变换 \(\tau\) 使 \(\tau(u)=u'\)。
2. 令 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)。若
\[
(u,v)=(u',v')=1,
\]
则存在 \(\tau\) 使 \(\tau(u)=u'\)、\(\tau(v)=v'\)。
3. 若 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)，且
\[
(u,v)=1=(u',v'),
\]
则存在 \(\tau\) 使 \(\tau(u)=u'\)、\(\tau(v)=v'\)。

[蓝] proof 1：取
\[
\eta=\frac{1}{(u,u')}\tau_\eta,
\]
令 \(\eta=u'-u\)，则 \((u,u')=0\) 的情形先取与 \(u,u') 正交的向量，再令 \(v=u+w\)。由 \((u,w)=0\)、\((u',w')=0\) 和 \(\dim V\) 归纳，得到保持内积的 \(\tau\)。[蓝] proof 2：设 \(c=1/(u,u')\)，若 \((u,w)=0\)，则 \((u',w')=0\)；取 \(w'=w+\eta\) 使 \((u',w')=(u,w)\)。[蓝] proof 3：若 \(u=w+w'\) 且 \((u,w)=0=(u',w')\)，则 \(\tau(u)=u'\)。

[蓝] 结尾写 \(\langle u,v\rangle\xrightarrow{\tau}\langle u',v'\rangle\)，以及“由 \(n=2\) 归纳”；下端为正交补/反射的补充证明（符号 \(\tau^{-1}(u)=u\)）。

## p41（证据：project/pages/p0041.png）

[蓝] 续证：若 \(\tau(u)=u'\)、\(\tau(v)=v'\)，记 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)，则存在 \(\tau\) 保持配对。由 \(\tau^{-1}\) 同样保持内积，得 \(\tau^{-1}(u')=u\)、\(\tau^{-1}(v')=v\)。[黑] Lemma：若 \(V\) 是有限维内积空间，且 \(\sigma\) 是 \(V\) 上等距变换，则 \(\sigma\) 可延拓到整个空间；在 \(W\subset V\) 上给定等距 \(\sigma:W\to W'\)，可延拓到 \(V\to V\)。

[蓝] proof：取 \(W\) 的正交基 \((a_1-\cdots-a_r)\)，令 \(\sigma(a_i)=a_i'\)，并将 \(W^\perp\) 中基映到 \((W')^\perp\) 中基。若 \(n=\dim W\)，则 \(\langle W,W\rangle\) 与 \(\langle W',W'\rangle\) 相同；由 p40 的引理逐层延拓。结尾写“候选 \(\sigma\) 的定义在 \(W^\perp\) 上任意，只要保持内积”。

## p42（证据：project/pages/p0042.png）

[蓝] **Householder/正交反射的构造**：记 \(V=H\oplus H^\perp\)，取 \(\eta\in H^\perp\)，定义平移/反射 \(\tau_\eta\)，使
\[
\tau_\eta(a)=a\quad(a\in H),
\qquad
\tau_\eta(\eta)=-\eta.
\]
[蓝] 若 \(\tau_i-1\) 为可逆算子，令
\[
\tau_i^{-1}\eta=\eta',\qquad \tau_i(a)=a\ (a\in H),
\]
并把 \(\eta\) 分解为 \(\eta=\sum_i x_i\xi_i+\sum_j y_j\xi_j'\)。[蓝] 记 \(\phi=\tau_i^{-1}b=\tau_i'-\cdots-\tau_s\)，其中 \(\tau_i\) 为逐步反射，\(\phi=\tau_i^{-1}b\) 与 \(\sigma=\tau_i^{-1}\tau_r\)（下标有疑）用于消去坐标。

[蓝] 取 \(V\) 的正交基 \(\xi_1,\ldots,\xi_m\)，构造
\[
\tau_i(\xi_i)=\xi_i+a_i\Big(\sum_jx_j\xi_j+\sum_jy_j\xi_j'\Big).
\]
矩阵写成
\[
A=I_m+B,
\qquad
B=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}
\begin{pmatrix}y_1&-y_1&\cdots&y_m&-y_m\end{pmatrix},
\]
并记
\[
\det A=\det(I+B)=1
\]
（原稿底部“\(\det(I+\rho^i)=1\)”疑似同式）。

## p43（证据：project/pages/p0043.png）

[黑] “特征多项式的特征值/根”：
\[
\chi_B(\lambda)=\lambda^n\chi_B(\lambda^{-1})
\]
（原稿写作 \(\chi_B(\lambda)=\lambda^n\chi_B(\lambda^{-1})\)；可能应带 \((-1)^n\) 因子）。[紫] 注：“正交矩阵的特征值模为 1”。[蓝] proof：设 \(AJA=J\)（或 \(A^TJA=J\)），且 \(\det A=\det J=1\)。令
\[
\chi(\lambda)=\det(\lambda I-A),
\qquad A=J(AJ)^{-1}J
\]
（等式局部字迹不清），则
\[
\chi(\lambda)=\det(\lambda I-A)
=\det(\lambda A^{-1}-I)\det A
=\lambda^n\det(\lambda^{-1}I-A)
\]
并得到倒数根关系。

[黑] Thm：若 \(\lambda\) 是正交变换的特征值，则 \(|\lambda|=1\)。[蓝] proof 1：若 \(\delta a=\lambda a\)、\(\delta\beta=\mu\beta\)，则
\[
(a,\beta)=\lambda\mu(a,\beta)
\]
（复内积应为 \(\lambda\bar\mu\)；原稿写法保留），若 \(\lambda\mu\ne1\)，则 \((a,\beta)=0\)。proof 2：取 \(a\perp\beta\)，由 \(\delta\) 保持内积得 \(\lambda^2(a,\beta)=(a,\beta)\)，故不同特征值的特征向量正交。

## p44（证据：project/pages/p0044.png）

[黑] 空白页，无可读数学内容；保留页序与空白来源记录。
