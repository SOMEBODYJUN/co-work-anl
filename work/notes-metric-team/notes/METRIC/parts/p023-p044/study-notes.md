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
若 \(A^*A=I\)，则 \((Aa,A\beta)=(a,\beta)\)，且正交矩阵满足 \(\det A=\pm1\)。平移 \(\tau_\eta(a)=a+\eta\) 满足
\[
\tau_0=\mathrm{id},\quad \tau_{\eta_1}\tau_{\eta_2}=\tau_{\eta_1+\eta_2},\quad \tau_\eta^{-1}=\tau_{-\eta}.
\]

## 4. 反射、特征值与倒数根（P42–P43）

在 \(V=H\oplus H^\perp\) 下，Householder 型反射固定 \(H\)，并把选定的 \(\eta\in H^\perp\) 变为 \(-\eta\)。原稿将它写成 \(A=I+B\) 的秩一/低秩修正，且 \(\det A=1\)（符号有疑）。

正交变换的特征值在单位圆上。若 \(\delta a=\lambda a\)、\(\delta\beta=\mu\beta\)，由保持配对得到
\[
(a,\beta)=\lambda\overline\mu\,(a,\beta)
\]
（原稿实数写成 \(\lambda\mu\)），故不同特征值的特征向量正交。特征多项式满足倒数根关系，原稿近读为
\[
\chi_A(\lambda)=\lambda^n\chi_A(\lambda^{-1}),
\]
可能还缺 \((-1)^n\) 因子；应与具体定义的 \(\chi_A(\lambda)=\det(\lambda I-A)\) 一起核对。

## 5. 页序备注（P44）

物理第 44 页为空白页。P22 末定义 \((T\alpha,\beta)=(\alpha,T^*\beta)\)，P23 由伴随和奇异值分解承接。P31–P37 从正规算子转入 Witt 延拓/根空间分解，P38–P43 转入幺正变换、平移反射及正交矩阵特征值。
