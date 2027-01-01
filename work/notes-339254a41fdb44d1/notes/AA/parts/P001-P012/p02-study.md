## 物理第 2 页

**AA-P002-U001｜§4 子群。** Def 1，$|G|$ 或 $O(G)$ 为元素个数，即阶。Def 2，$H\subset G$，且 $(H,*|_H)$ 为群，则 $H$ 为子群。圈标判据：对非空的 $H$，$H<G$ iff 对 $a,b\in H$ 有 $ab^{-1}\in H$。Def 3，非平凡子群 $\{e\}\subsetneq H\subsetneq G$ [手写子集号近读]。例 1 画 $\mathbb Z_4\supset\{\bar0,\bar2\}\supset\{\bar0\}$；$\mathbb Z_2\times\mathbb Z_2$ 下列 $\{e,(01)\}$、$\{e,(10)\}$、$\{e,(11)\}$。

**AA-P002-U002｜例 2，保形式的群。** $SL(V)=\{\sigma\in GL(V):\det\sigma=1\}$。$f$ 是 $V$ 上双线性型，写 $\{\sigma\in\operatorname{End}(V): f(\sigma\alpha,\sigma\beta)=f(\alpha,\beta)\}$ 为等距群。$f(\alpha,\beta)=X^TJY$，$\sigma(\alpha_1,\ldots,\alpha_n)=(\alpha_1,\ldots,\alpha_n)A$，代入得 $A^TJA=J$。$O(V)=\{A\in GL:A^TJA=J,\ J\in GL(V)\}$。a) 对称双线性型，正交空间；b) $F=\mathbb R$ 且 $V$ 为欧氏空间时条件简化为 $A^TA=I_n$；c) 非退化斜对称双线性型，$J=\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix}$，$Sp_n(V)=\{A\in GL_n(F):A^TJA=J\}$，辛群。$V$ 为复线性空间且 $(\cdot,\cdot)$ 为正定 Hermite 型时，$U_n=\{A\in GL_n(\mathbb C):\bar A^TA=I_n\}$。

**AA-P002-U003｜Lemma 6。** $G$ 是群，$H_i<G$（$i\in I$），则 $\bigcap_{i\in I}H_i<G$。证明 $e\in\bigcap H_i$，对 $a,b\in\bigcap H_i$，$ab,ab^{-1}\in H_i$。圈注子群的并一般不是子群。例 $SO(V)=O(V)\cap SL(V)$，$SU_n=U_n\cap SL_n(\mathbb C)$。

**AA-P002-U004｜圆、环面与 $SU_2$。** $SO_2(\mathbb R)$ 的旋转矩阵写为 $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$，箭标指向 $S^1$。$T=S^1\times\cdots\times S^1$（环面），元素逐分量相乘。$SU_2=\{A\in SL_2(\mathbb C):\bar A^TA=I_2\}$。由 $\det A=1$，$A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ 的逆为 $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$，得手写 $A=\begin{pmatrix}a&b\\-\bar b&a\end{pmatrix}$、旁边蓝笔另有带共轭横线的矩阵，继而写 $SU_2\sim S^3$（3 维球面）。

**AA-P002-U005｜其他子群与变换。** $GL_n^+(\mathbb R)=\{A\in GL_n(\mathbb R):\det A>0\}$，$GL_n(\mathbb R)$ 不道路连通，写成 $GL_n^+(\mathbb R)\cup GL_n^-(\mathbb R)$，圈注待证正号部分道路连通。$B_n(F)$（Borel）为对角元非零的上三角矩阵，$N_n(F)$ 为对角元全为 1 的上三角矩阵。仿射变换群用 $W=\{\begin{pmatrix}A&a\\0&1\end{pmatrix}:A\in GL_n(F),a\in F^n\}<GL_{n+1}(F)$ 表示，前一行有 $\sigma(\overrightarrow{pa})$ 与 $\sigma(\vec p),\sigma(\vec a)$ 连写。射影变换群一行写 $\dim_F V=n$、$PGL_n(V)=GL(V)/FI_n$。

**AA-P002-U006｜二面体群。** 写 $n=2k$ 和 $n=2k+1$，画一个正六边形。旋转 $\sigma_k$ 写成角 $2k\pi/n$ 的二维旋转矩阵；列 $\{\sigma_0,\ldots,\sigma_{n-1}\}$ 与含反射 $\tau$ 的一排 $\{\sigma_0\tau,\ldots,\sigma_{n-1}\tau\}$ [近读]，接下一页。

> [!info] 复习校正 · AA-P002-U001–U003
> 子群判据需 $H\ne\varnothing$。取 $a=b$ 得 $e\in H$，取 $a=e$ 得 $b^{-1}\in H$，再对 $a,b^{-1}$ 用判据得 $ab\in H$。交集逐个应用判据即可。保非退化型的线性映射必可逆，因为 $\sigma v=0$ 会推出 $f(v,w)=0$ 对所有 $w$ 成立。欧氏情形取正交归一基才使 $J=I$。交替非退化型的标准矩阵维数为 $2m$。

> [!info] 复习校正 · AA-P002-U004–U006
> $SU_2$ 中 $\bar A^T=A^{-1}$ 给出 $d=\bar a$、$c=-\bar b$，并有 $|a|^2+|b|^2=1$，对应 $\mathbb R^4$ 的 $S^3$。$GL_n(\mathbb R)$ 两种行列式符号不能由路径相连。正号部分可经极分解把正定因子直线收至 $I$，再逐个缩小正交因子的旋转角而接到 $I$。仿射块矩阵以 $(x,1)^T$ 表示 $x\mapsto Ax+a$。射影线性群的分母是非零标量矩阵 $F^\times I$。正 $n$ 边形的对称由旋转及一个反射给出，下页续。
