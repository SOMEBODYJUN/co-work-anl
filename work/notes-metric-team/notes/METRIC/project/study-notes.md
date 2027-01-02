# 《带度量的空间》复习稿

> 这是按概念依赖整理的首读提议稿。原稿内容以黑字保留；模型补证、订正和整理以“蓝色补充”文字标出。最终发布前仍需全稿独立二读与三轮终审。

# 《带度量的空间》复习稿（物理第 1–22 页）

> 原稿内容按概念依赖重排。黑色段落是原稿可读内容的整理，`[蓝笔]` 保留原稿蓝笔，`[紫笔]` 保留原稿紫笔，`[红笔待填]` 是原稿明确留下的待证处。编者补证另用蓝色 callout 标记。

## 0. 页段范围

物理第 1 页只有一条淡弧痕。正文从第 2 页开始，至第 22 页末定义伴随映射，物理第 23 页预计继续伴随、自伴与谱定理。

## 1. 双线性型、矩阵与换基（P02–P04）

### 1.1 例子和坐标表示

原稿先举标准内积和迹配对。对坐标列 $X,Y$，写成 $X^TAY$；矩阵例为

$$
f(A,B)=\operatorname{tr}(A^TB).
$$

固定基 $E=(\alpha_1,\ldots,\alpha_n)$，令 $\alpha=EX$、$\beta=EY$。度量矩阵是

$$
A=(f(\alpha_i,\alpha_j))_{1\le i,j\le n},
\qquad f(\alpha,\beta)=X^TAY.
$$

取 $X=e_i,Y=e_j$ 即可逐项唯一确定 $A$。原稿命题写成

$$
\varphi:\Sigma\longrightarrow M_n(F),\qquad f\longmapsto A
$$

是线性同构，其中 $\Sigma$ 是 $V$ 上双线性型空间。[蓝笔补证] 线性由逐项作用得到，单射由 $X^TAY$ 的唯一性得到，满射则给定 $A$ 定义 $f(EX,EY)=X^TAY$。

### 1.2 合同变换

若 $E'=(\beta_1,\ldots,\beta_n)=EP$，同一型在 $E,E'$ 下的矩阵分别为 $A,B$，则

$$
\alpha=EX=E'X',\qquad \beta=EY=E'Y',
$$

且 $X=PX'$、$Y=PY'$。所以

$$
f(\alpha,\beta)=X^TAY=X'^TP^TAPY',
\qquad B=P^TAP.
$$

原稿右上紫笔追问 $P\in GL$ 的原因。因为新基列向量线性无关，$P$ 可逆。原稿把 $f$ 的秩定义为任一度量矩阵的秩，合同变换保持秩。

### 1.3 根、非退化与对称

$$
\operatorname{Rad}_l f=\{\alpha:f(\alpha,\beta)=0,\ \forall\beta\},
\quad
\operatorname{Rad}_r f=\{\alpha:f(\beta,\alpha)=0,\ \forall\beta\},
$$

$$
\operatorname{Rad}f=\operatorname{Rad}_l f\cap\operatorname{Rad}_r f.
$$

有限维时，$f$ 非退化当且仅当 $A$ 可逆。证明在坐标中把 $X^TAY=0$ 对所有 $Y$ 化成 $X^TA=0$，再用奇异矩阵的非零左核；右根同理。对称性和斜对称性分别等价于

$$
A^T=A,\qquad A^T=-A.
$$

## 2. 正交补、非退化分解与 Gram–Schmidt（P04–P11、P15）

### 2.1 正交和正交补

原稿定义 $f(\alpha,\beta)=0\Longleftrightarrow\alpha\perp_f\beta$，并写

$$
a^\perp=\{\beta\in V:\beta\perp_f a\},
\qquad
S^\perp=\{a\in V:a\perp_f\beta,\ \forall\beta\in S\}.
$$

在非退化且有限维的设定下，原稿写出

$$
\dim V=\dim W+\dim W^\perp,
\qquad (W^\perp)^\perp=W.
$$

[蓝笔补证] 取基并把正交条件写为坐标矩阵的核条件，再用秩—零度关系。

### 2.2 正交化

原稿 Gram–Schmidt 公式为

$$
\beta_1=\alpha_1,
$$

$$
\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1,
$$

$$
\beta_k=\alpha_k-\sum_{i=1}^{k-1}
\frac{(\alpha_k,\beta_i)}{(\beta_i,\beta_i)}\beta_i.
$$

每一步都使 $\beta_k$ 与前面所有 $\beta_i$ 正交。对一般双线性型，原稿同样写

$$
\beta_j=a_j-\frac{f(\beta_j,a_1)}{f(a_1,a_1)}a_1,
$$

并将 $V$ 分解为 $\langle a_1\rangle\oplus W$ 后迭代。原稿特别提醒若所取 $a_i$ 满足 $f(a_i,a_i)=0$，需要换选向量。[紫笔注]

### 2.3 正定型与对角化

原稿在 P10–P11 写出正定型判据的目标

$$
A=A^T,\ x^TAx>0\ (x\ne0)
\Longleftrightarrow
\exists P\in GL_n(F),\ P^TAP=I_n.
$$

[红笔待填] 原稿在 $P$ 下方写“待证”。蓝笔通过块消元逐阶处理

$$
A_k=\begin{pmatrix}A_{k-1}&q\\q^T&a_{kk}\end{pmatrix},
$$

并取

$$
Q=\begin{pmatrix}I_{k-1}&-A_{k-1}^{-1}q\\0&1\end{pmatrix},
$$

得到

$$
Q^TA_kQ=\begin{pmatrix}A_{k-1}&0\\0&a_{kk}-q^TA_{k-1}^{-1}q\end{pmatrix}.
$$

因此每阶顺序主子式为正。P12 黑笔 Theorem 写成所有顺序主子式为正的充要条件。

### 2.4 Hadamard 与积分正定例

P05 记录 Hadamard 不等式

$$
\det A\le a_{11}\cdots a_{nn},
$$

以及向量列形式 $\det A\le\prod_i\|\alpha_i\|^2$。对于 $a_i>0$ 的矩阵

$$
A_{ij}=\frac1{a_i+a_j},
$$

原稿用

$$
\frac1{a_i+a_j}=\int_0^\infty e^{-a_it}e^{-a_jt}\,dt
$$

推出

$$
\sum_{i,j}a_{ij}x_ix_j
=\int_0^\infty\left(\sum_i x_ie^{-a_it}\right)^2dt>0.
$$

## 3. 斜对称型与惯性/标准块（P06–P10）

原稿 P06–P09 讨论分块合同、Witt 消去和斜对称块。可读主线如下。

- 对称分块矩阵写成
  $$A=\begin{pmatrix}A_1&a\\a^T&a_{nn}\end{pmatrix},\qquad B=\begin{pmatrix}B_1&b\\b^T&b_{nn}\end{pmatrix}.$$
- 若 $A_1$ 与 $B_1$ 合同，则通过块初等合同变换和 Schur 补逐步消去交叉项，页 6–7 的参数方程属于这一步。
- P08 写“初等合同变换”及惯性指标，示意归一化对角块和含 $2,-1$ 的三对角块。
- 对非退化斜对称型，P09 取 $\eta_i,\eta_{i-1}$ 使 $f(\eta_i,\eta_{i-1})=1$，逐步构造正交的二维块
  $$\begin{pmatrix}0&r\\-r&0\end{pmatrix},\quad r\ne0.$$
- 非退化斜对称空间维数为偶数，原稿写 $\dim V=2m$，并重复分解 $V=U\oplus U^\perp$。

[蓝色补充] 斜对称矩阵的每个非零标准块贡献维数 $2$，所以非退化情形维数必为偶数。P06–P08 若干字母和参数不能唯一恢复，见疑点表。

## 4. 二次型、极化和多元极值（P13–P14）

原稿把二次型写成

$$
q(\alpha)=f(\alpha,\alpha),
$$

并用极化公式恢复双线性型

$$
 f(\alpha,\beta)=\frac12\bigl(q(\alpha+\beta)-q(\alpha)-q(\beta)\bigr).
$$

P13–P14 对二元函数 $F$ 在 $(x_0,y_0)$ 的二阶展开写成

$$
F(x_0+h,y_0+k)=F(x_0,y_0)+(hF_x+kF_y)_{(x_0,y_0)}
+\frac12(h^2F_{xx}+2hkF_{xy}+k^2F_{yy})_{(x_0,y_0)}+o(\|(h,k)\|^2).
$$

Hessian 为

$$
H=\begin{pmatrix}F_{xx}&F_{xy}\\F_{yx}&F_{yy}\end{pmatrix},
$$

在临界点 $dF=0$ 时，二次项给出极值判据。原稿还写 $K=q(h,k)$ 及 $|K|\le\frac12(h^2+k^2)$。[蓝笔补充] 实际不等式需附带相应的矩阵范数或归一化条件，原稿未写全。

## 5. 欧氏空间公理、Cauchy 与距离（P14–P17）

### 5.1 范数和 Cauchy

$$
|a|=\sqrt{(a,a)},\qquad
\cos\theta=\frac{(a,b)}{|a|\,|b|}.
$$

Cauchy 不等式为

$$
|(a,b)|\le |a|\,|b|,
$$

等号情形是 $a=\lambda b$。原稿用 Gram 矩阵

$$
\begin{pmatrix}(a,a)&(a,b)\\(a,b)&(b,b)\end{pmatrix}
$$

的行列式非负来证明。

### 5.2 三角不等式和距离

$$
|a+b|^2=|a|^2+|b|^2+2(a,b)\le(|a|+|b|)^2,
$$

故 $|a+b|\le|a|+|b|$。原稿列距离条件

$$
d(a,b)\ge0,\quad d(a,b)=d(b,a),\quad d(a,c)\le d(a,b)+d(b,c).
$$

紫笔提醒距离不一定由范数给出。

### 5.3 正交投影和最小二乘

令 $W=\langle\beta_1,\ldots,\beta_r\rangle$。对任意向量 $a$ 写

$$
a_1=\sum_{i=1}^r(a,\eta_i)\eta_i,\qquad a_2=a-a_1,
$$

则 $a_2\perp W$，从而 $V=W\oplus W^\perp$。最近点性质由

$$
|a-\beta|^2=|a-a_1|^2+|a_1-\beta|^2
$$

给出。P16 的最小二乘写成 $y=\sum_j k_j\gamma_j$，误差

$$
\|y\|^2=\sum_i\left(y_i-\sum_j k_j a_{ji}\right)^2,
$$

正交残差条件为

$$
\left(y-\sum_jk_jA_j,A_i\right)=0,
\qquad A^TAk=A^Ty.
$$

## 6. 正交矩阵、旋转块与谱分解（P17–P22）

### 6.1 正交变换

若标准正交基下矩阵为 $A$，则

$$
A^TA=I_n
$$

等价于 $A$ 为正交矩阵。P18–P20 写二维旋转块

$$
R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},
$$

并将空间逐次分解为旋转不变二维平面及其正交补。P20 继续写

$$
A\xi_1=\cos\theta\,\xi_1+\sin\theta\,\xi_2,
\qquad
A\xi_2=-\sin\theta\,\xi_1+\cos\theta\,\xi_2.
$$

若实特征向量不存在，则取复特征向量 $\eta=\xi+i\xi'$，相应特征值写作 $e^{i\theta}$。[原稿末行有疑字。]

### 6.2 自伴算子与不同特征值正交

P21 定义特殊的双线性型/自伴条件

$$
(G\alpha,\beta)=(\alpha,G\beta).
$$

在坐标中这等价于 $A^T=A$。若

$$
A\alpha_1=\lambda_1\alpha_1,\qquad A\alpha_2=\lambda_2\alpha_2,
$$

则

$$
\lambda_1(\alpha_1,\alpha_2)
=(A\alpha_1,\alpha_2)
=(\alpha_1,A\alpha_2)
=\lambda_2(\alpha_1,\alpha_2).
$$

因此当 $\lambda_1\ne\lambda_2$ 时，$(\alpha_1,\alpha_2)=0$。

### 6.3 对称矩阵正交对角化

P22 Theorem 的归纳主线：若 $A^T=A$，取单位特征向量 $\eta_1$，令

$$
V=\langle\eta_1\rangle\oplus\langle\eta_1\rangle^\perp.
$$

若 $\beta\in\langle\eta_1\rangle^\perp$，则

$$
(A\beta,\eta_1)=(\beta,A\eta_1)=\lambda_1(\beta,\eta_1)=0,
$$

故正交补在 $A$ 下不变。对维数 $n-1$ 的正交补归纳，得到正交特征向量基和对角矩阵。物理第 22 页末定义伴随映射

$$
(T\alpha,\beta)=(\alpha,T^*\beta),
\qquad T^*:V\to V,
$$

第 23 页应继续其存在性、矩阵表示和自伴/正规算子关系。

## 7. 原稿保留的疑点与蓝色补证说明

- P04–P08 的分块合同参数有若干 $a,b,\alpha,\beta$ 混写，保留原式并标注候选，不把标准 Schur 补公式冒充逐字原文。
- P10 的“$A=A^T$ 且 $x^TAx>0$”到 $P^TAP=I$ 的待证处已在原位保留红色待填标记，蓝色文字只整理证明路线。
- P12 的极值记号 $m_M/m_n$ 和 P13 的 $z,y,c$ 需回看局部裁图，当前按可辨主线记录。
- P17–P20 的 $G,V,A$ 在不同段落承担算子、矩阵和双线性型三种记号，复习稿保留原记号并在段首提示语境。


---

# 物理页 23–44：奇异值、复内积与正交分解

# 《带度量的空间》复习稿（物理页 23–44）

> 依据页 23–44 的原稿顺序重排。黑色为原稿正文，蓝/紫色为原稿证明或旁注，红色问号保留为待复核。下文把能从公式确定的标准结论写成复习顺序，疑字仍回指 `uncertainties.md`。

## 1. 伴随、奇异值分解与正规算子（P23–P32）

对线性映射 \(\delta:V\to W\)，伴随由
\[
(\delta a,\beta)=(a,\delta^*\beta)
\]
确定。取正交规范基后，若矩阵为 \(A\)，则 \(\delta^*\) 的矩阵为 \(A^*\)（实数情形为 \(A^T\)）。考虑
\[
\delta^*\delta\in\operatorname{End}(V),\qquad \delta\delta^*\in\operatorname{End}(W),
\]
它们是半正定自伴算子。令
\[
\delta^*\delta(a_i)=\lambda_i^2a_i,\quad \lambda_i>0,
\qquad \beta_i=\lambda_i^{-1}\delta(a_i),
\]
则 \((\beta_i,\beta_j)=\delta_{ij}\)，且
\[
\delta(a_1,\ldots,a_n)=(\beta_1,\ldots,\beta_r)
\begin{pmatrix}\lambda_1&&&0\\&\ddots&&\\&&\lambda_r&\\0&&&0\end{pmatrix},
\quad r=\operatorname{rank}\delta.
\]
这给出奇异值分解。\(\delta a=\lambda\beta\)、\(\delta^*\beta=\lambda a\) 中的 \(a,\beta\) 是对应右、左奇异向量。

复数在二维实矩阵中的表示为
\[
a+bi\longmapsto\begin{pmatrix}a&-b\\b&a\end{pmatrix}=r\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
\]
对可对角化复矩阵，原稿写 \(A=Q\Lambda Q^{-1}\)、\(A^*=Q\Lambda^*Q^{-1}\)、\(A^*A=Q\Lambda^*\Lambda Q^{-1}\)。Hermite 型满足共轭线性/线性及 \(\overline{h(a,\beta)}=h(\beta,a)\)，由极化恒等式可由 \(h(a,a)\) 唯一决定。矩阵判据为 \(A=A^*\)，并可作 \(P^*AP=\operatorname{diag}(\lambda_i)\)。正定时所有 \(\lambda_i>0\)。

## 2. 正交分解、Witt 延拓与非退化部分（P32–P37）

正规矩阵满足 \(A^*A=AA^*\)。若在不变子空间分解下
\[
A=\begin{pmatrix}A_1&A_2\\0&A_3\end{pmatrix},
\]
正规性与迹比较给 \(\operatorname{tr}(A_2^*A_2)=0\)，从而 \(A_2=0\)。这条块消元是 Schur 分解证明正规矩阵酉对角化的核心。

Witt 消去/延拓主线是：若两个子空间上的内积配对相同，先把正交基对应起来，再把映射延拓到正交补。有限维时
\[
V=W\oplus W^\perp,qquad \dim W^\perp=\dim V-\dim W.
\]
给定 \(W\to W'\) 的等距映射，分别取 \(W^\perp\)、\((W')^\perp\) 的正交基即可延拓为整个空间的等距同构。若 \(\operatorname{Rad}f\) 表示根空间，则可分解
\[
V=\operatorname{Rad}f\oplus V_1,
\]
其中 \(V_1\) 是非退化部分。若 \(a\perp V\)，则 \(a=0\) 是非退化性的直接检验。

## 3. 幺正/正交变换与正交补（P38–P41）

幺正变换保持范数及内积。典型块矩阵为
\[
\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix},
\qquad \begin{pmatrix}0&I_m\\I_m&0\end{pmatrix}.
\]
对有限维内积空间和子空间 \(W\)，有
\[
\dim W+\dim W^\perp=\dim V,
\qquad W\cap W^\perp=\{0\},
\qquad (W^\perp)^\perp=W.
\]
若 $A^*A=I$，则 $(Aa,A\beta)=(a,\beta)$，且正交矩阵满足 $\det A=\pm1$。平移 $\tau_\eta(a)=a+\eta$ 满足
\[
\tau_0=\mathrm{id},\quad \tau_{\eta_1}\tau_{\eta_2}=\tau_{\eta_1+\eta_2},\quad \tau_\eta^{-1}=\tau_{-\eta}.
\]
P07 的分块合同参数保留为 $ab^2+\beta^TA_2\beta=a$ 等四行，二、三行的标量和转置仍有疑。P07 后续给出 $X=\lambda\beta\alpha^T$ 样式、$b^2=1$ 时 $\lambda=-1/(2b)$，以及 $\det(Q^TA_2Q)=\det B_2$。P08 的合同块按原稿保持竖向列形式，出现 $P\in GL(r)$、$p'-q$ 与 $q'$ 标签，不能压成横向对角矩阵。

## 4. 反射、特征值与倒数根（P42–P43）

P40 的引理逐条保留原稿条件。第 2 条写 $(u,v)=(u',v')=1$，第 3 条写 $(u,v)=1=(u',v')$，两条可能重复。蓝笔 proof 能确认 $\eta=u'-u$，但若干系数和分支向量不可分离，不能用标准等距延拓证明替代。

P42 标题首字母为 $H$，正文写“对称变换”，并出现 $V=H\oplus H^\perp$、$\tau_\eta(a)=a$（$a\in H$）和 $\eta=\sum x_i\xi_i+\sum y_i\xi_i'$。矩阵段落把 $A$ 写成 $I+B$，$B$ 是列与行的外积候选，行向量近读为 $(y_1,-x_1,\ldots,y_m,-x_m)$。页底有 $\det A=\det(I+B)=\det(1+\operatorname{tr}B)=1$ 样式，$c$、列向量次序和最后一项均保留疑点。括号中的 Householder/正交反射只作为可能的解释。

正交变换的特征值在单位圆上。若 $\delta a=\lambda a$、$\delta\beta=\mu\beta$，由保持配对得到
\[
(a,\beta)=\lambda\overline\mu\,(a,\beta)
\]
（原稿实数写成 $\lambda\mu$），故不同特征值的特征向量正交。特征多项式的黑笔定理近读为
\[
\chi_A(\lambda)=\lambda^n\chi_A(\lambda^{-1}),
\]
蓝笔推导中明确出现 $A^TJA=J$、$A=J^{-1}(A^T)^{-1}J$ 样式和带 $(-1)^n$ 的中间行。分式分子、$A/A^T$ 位置及 $(-1)^n$ 是否被定义吸收仍未决，不能按定理删除该候选。

## 5. 页序备注（P44）

物理第 44 页为空白页。P22 末定义 \((T\alpha,\beta)=(\alpha,T^*\beta)\)，P23 由伴随和奇异值分解承接。P31–P37 从正规算子转入 Witt 延拓/根空间分解，P38–P43 转入幺正变换、平移反射及正交矩阵特征值。
