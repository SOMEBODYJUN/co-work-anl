# 《带度量的空间》复习稿 · 物理第 1–3 页

1. [双线性型与矩阵表示](#双线性型与矩阵表示)
2. [换基、合同与秩](#换基合同与秩)
3. [左根、右根与非退化](#左根右根与非退化)
4. [对称与斜对称](#对称与斜对称)
5. [三道习题](#三道习题)

<a id="scope"></a>
[物理第 1 页](source-transcript.md#p01-a)只有淡痕。数学正文从物理第 2 页开始。

## 双线性型与矩阵表示

原稿先举**标准内积**与**矩阵的迹配对**两个例子。坐标计算是行向量乘列向量，矩阵例记作 $f(A,B)=\operatorname{tr}(A^TB)$。右上有蓝色印刷提示“双线型举例”。 [原稿 P02-A](source-transcript.md#p02-a) · [原稿 P02-E](source-transcript.md#p02-e)

> [!info] 补充说明
> 在 $\mathbb R^n$ 上，标准内积为 $\sum_{i=1}^n a_i b_i$；在一般域上同一式子定义标准双线性配对。迹配对的两个矩阵应同型。若 $A,B\in M_{r\times s}(F)$，则 $\operatorname{tr}(A^TB)=\sum_{i=1}^r\sum_{j=1}^s A_{ij}B_{ij}$。原笔列末下标有 $m/n$ 两种近读；计算内积时行和列长度相同。

令 $V$ 为域 $F$ 上的 $n$ 维向量空间，基记为 $E=(\alpha_1,\ldots,\alpha_n)$。对 $\alpha=EX$、$\beta=EY$，双线性型 $f$ 的度量矩阵及坐标表达为

$$
 A=(f(\alpha_i,\alpha_j))_{1\le i,j\le n},
 \qquad f(\alpha,\beta)=X^TAY.
$$

取 $X=e_i$、$Y=e_j$，矩阵的 $(i,j)$ 项由 $f(\alpha_i,\alpha_j)$ 唯一确定。原稿蓝笔用差矩阵写出这个证明：若 $X^T(A-B)Y=0$ 对所有 $X,Y\in F^n$ 成立，则取上述标准列向量得到 $(A-B)_{ij}=0$。 [原稿 P02-B](source-transcript.md#p02-b)

> [!info] 订正与补证
> 原稿矩阵右下角的第二个基向量下标有 $m/n$ 两种近读；标准的方阵写法是 $f(\alpha_n,\alpha_n)$。矩阵公式由双线性展开 $f(\alpha,\beta)=\sum_{i,j}X_iY_j f(\alpha_i,\alpha_j)$ 得到。

原稿命题为 $\varphi:\Sigma\to M_n(F)$、$f\mapsto A_{n\times n}$ 是线性同构。这里 $\Sigma$ 是 $V$ 上的双线性型空间，基 $E$ 固定。 [原稿 P02-C](source-transcript.md#p02-c)

> [!info] 补证
> 采用上文有限维空间与固定基的设定。线性组合逐项作用于 $f(\alpha_i,\alpha_j)$，因而 $\varphi$ 线性。若两个型的矩阵同为 $A$，它们在每对向量 $EX,EY$ 上的值都等于 $X^TAY$，故两个型相同，$\varphi$ 单射。任给 $A\in M_n(F)$，定义 $f(EX,EY)=X^TAY$，则 $f$ 双线性且矩阵为 $A$，所以 $\varphi$ 满射。

## 换基、合同与秩

新基 $E'=(\beta_1,\ldots,\beta_n)$ 与旧基 $E$ 的过渡矩阵是 $P$，且 $E'=EP$。同一双线性型在两基下的矩阵为 $A,B$，结论为 $B=P^TAP$，原稿称为合同变换。右上紫笔追问 $P\in GL$ 的原因。 [原稿 P02-D](source-transcript.md#p02-d) · [原稿 P02-E](source-transcript.md#p02-e)

> [!info] 订正与补证
> 同一对向量用两组坐标写成 $\alpha=EX=E'X'$、$\beta=EY=E'Y'$，于是 $X=PX'$、$Y=PY'$。代入旧基的表达得 $f(\alpha,\beta)=(PX')^TA(PY')=X'^TP^TAPY'$。矩阵唯一性给出 $B=P^TAP$。$P$ 的列是新基在旧基中的坐标，列线性无关，所以 $P$ 可逆。原蓝笔的坐标等式和中间式保留在转写中。

原稿把 $f$ 的秩定义为它的度量矩阵的秩。 [原稿 P03-D](source-transcript.md#p03-d)

> [!info] 补充说明
> $P^T$ 和 $P$ 都可逆，故 $\operatorname{rank}(P^TAP)=\operatorname{rank}A$，从而 $f$ 的秩与基的选择无关。

## 左根、右根与非退化

$$
\begin{aligned}
 \operatorname{Rad}_l(f)&=\{\alpha\in V: f(\alpha,\beta)=0\text{ 对所有 }\beta\in V\},\\
 \operatorname{Rad}_r(f)&=\{\alpha\in V: f(\beta,\alpha)=0\text{ 对所有 }\beta\in V\},\\
 \operatorname{Rad}(f)&=\operatorname{Rad}_l(f)\cap\operatorname{Rad}_r(f).
\end{aligned}
$$

左根、右根都为零子空间时，称 $f$ 非退化。 [原稿 P03-A](source-transcript.md#p03-a)

在实数序列空间 $\ell^2$，原稿先画出平方可和序列、有界序列、全体序列的包含关系，再写两个例子。第一式为 $f(a,b)=\sum_{i\ge1}a_i b_i$，左根为零。第二式为 $f(a,b)=\sum_{i\ge1}a_{i+1}b_i$，左根为 $\{(a_1,0,\ldots):a_1\in\mathbb R\}$。 [原稿 P03-B](source-transcript.md#p03-b)

> [!info] 补证
> $\ell^2=\{(a_i)_{i\ge1}:\sum_i a_i^2<\infty\}$。逐项有 $|a_i|\le(\sum_j a_j^2)^{1/2}$，所以 $\ell^2\subset\ell^\infty\subset\mathbb R^{\mathbb N}$。Cauchy–Schwarz 保证两式绝对收敛，因为移位后的 $(a_{i+1})$ 仍在 $\ell^2$。第一式中取 $b=e_i$ 读出 $a_i$，所以落在左根中的序列逐项为零。第二式中取 $b=e_i$ 读出 $a_{i+1}$，所以左根中的序列从第二项起全为零；反过来，这样的序列代入确实与所有 $b$ 配对为零。

**命题。** 有限维时，$f$ 非退化当且仅当度量矩阵 $A$ 可逆。原蓝笔先记 $X^TA$ 的分量，再用 $e_1,\ldots,e_n$ 逐项取坐标，并提到奇异矩阵存在非零左核向量。 [原稿 P03-C](source-transcript.md#p03-c)

> [!info] 补证与整理
> $X^TAY=0$ 对每个 $Y$ 成立，等价于 $X^TA=0$，逐个取 $Y=e_j$ 即可见。如果 $A$ 可逆，右乘 $A^{-1}$ 得 $X=0$。对右根同样逐个取 $X=e_i$，得到 $AY=0$，由可逆性得 $Y=0$。反之，如果 $\det A=0$，则 $A^T$ 有非零核向量 $X$，即 $X^TA=0$，于是 $EX$ 是非零左根向量，与非退化矛盾。

## 对称与斜对称

双线性型 $f$ 对称（或斜对称）当且仅当其度量矩阵 $A$ 对称（或斜对称）。 [原稿 P03-E](source-transcript.md#p03-e)

> [!info] 补证
> 因为 $f(\beta,\alpha)=Y^TAX=X^TA^TY$，对称性等价于 $X^T(A-A^T)Y=0$ 对所有 $X,Y$ 成立，逐个取标准列向量得 $A=A^T$。若用条件 $f(\alpha,\beta)=-f(\beta,\alpha)$，同理得到 $A=-A^T$。

## 三道习题

### 1. 化二次型为规范形

把 $q(X)=\frac{n-1}{n}\sum x_i^2-\frac2n\sum_{1\le i<j\le n}x_i x_j$ 化为规范形。原笔列出对角元 $(n-1)/n$、非对角元 $-1/n$ 的矩阵，并提示正交对角化和求特征值。 [原稿 P03-F](source-transcript.md#p03-f)

> [!info] 补完解答
> $q=X^T(I-gg^T/n)X$，其中 $g=(1,\ldots,1)^T$。因为 $g^Tg=n$，矩阵在 $\operatorname{span}(g)$ 上为零，在 $g^\perp$ 上为恒等。取 $g^\perp$ 的一组标准正交基，再加 $g/\sqrt{n}$，在这组坐标中 $q=y_1^2+\cdots+y_{n-1}^2$。当 $n=1$ 时是零二次型。

### 2. 积分给出的矩阵正定

证明 $A_{ij}=1/(1+i+j)$ 正定。原笔取次数小于 $n$ 的实多项式，写出 $(f,g)=\int_0^1 f(x)g(x)\,dx$，并在基 $(1,x,\ldots,x^{n-1})$ 下计算矩阵元素。 [原稿 P03-G](source-transcript.md#p03-g)

> [!info] 下标订正与补完解答
> 原稿末式的指数近读为 $i-1,j-1$。这两个幂次的配对等于 $1/(i+j-1)$（$i,j\ge1$）。为得到题写的 $1/(1+i+j)$，取 $i,j=0,\ldots,n-1$，基向量用 $x^i,x^j$。直接积分得 $(x^i,x^j)=\int_0^1 x^{i+j}\,dx=1/(1+i+j)$。任取非零列向量 $c=(c_0,\ldots,c_{n-1})^T$，则 $p(x)=\sum_i c_ix^i$ 为非零多项式，因而在 $[0,1]$ 上有一段区间使 $p(x)^2>0$。所以 $c^TAc=\int_0^1 p(x)^2\,dx>0$，即 $A$ 正定。

### 3. Cartan 三对角矩阵正定

原稿画出 Cartan 矩阵的带状结构，再取欧几空间中全 $1$ 向量的正交补，写出基 $\alpha_i=e_i-e_{i+1}$（$i=1,\ldots,n$）。蓝笔的全 $1$ 向量在下文记为 $g=(1,\ldots,1)^T$，$W=g^\perp$。 [原稿 P03-H](source-transcript.md#p03-h)

> [!info] 补完解答
> 依照蓝笔基向量，取主对角元 $2$、相邻副对角元 $-1$、其余为零的 $n$ 阶方阵 $A$。在 $\mathbb R^{n+1}$ 中，每个 $\alpha_i$ 的坐标和为零，故属于 $W$。若 $\sum_i c_i\alpha_i=0$，比较第一坐标得 $c_1=0$，其后的坐标依次给出 $c_2=\cdots=c_n=0$。由于 $\dim W=n$，它们是 $W$ 的基。直接计算 $\langle\alpha_i,\alpha_j\rangle$，对角为 $2$，相邻为 $-1$，其余为零。故 $A$ 是这组基的 Gram 矩阵，任意 $c\ne0$ 满足 $c^TAc=\left\|\sum_i c_i\alpha_i\right\|^2>0$。
