# RA14 p001–p004 学习稿片段

## Fatou 引理

原稿围绕非负可测函数列的下极限展开。核心关系是
\[
\int_E\liminf_{n\to\infty}f_n\,dx
\le
\liminf_{n\to\infty}\int_E f_n\,dx.
\]
证明中取辅助函数 (g_n)，使其单调增加到目标函数 (f)，再用单调收敛定理得到
\[
\int_E g=\lim_{n\to\infty}\int_E g_n.
\]
再由 (g_n\le f_n) 取得上面的下极限不等式。原稿多次用 (g_n=min(f_n,f)) 或负部控制的写法推进证明，个别辅助函数下标保持疑点。

## 证明中的负部估计

原稿在 p0003–p0004 讨论 (f_n-f) 的正负部，并写出
\[
\int_E(f_n-f)^- \quad\text{以及}\quad
\liminf_{n\to\infty}\int_E(f_n-f).
\]
这部分用于控制极限差，旁注将其与 Fatou 引理的证明比较。后半页出现 (sup_nint_Ef_n^p<\infty) 和 (int_E|f_n^p-f^p|\to0) 样式的附加条件，幂次和具体差分保留原稿形式。
# RA14 p005–p008 学习稿片段

## Lebesgue 可积函数的正负部

对可测函数 (f)，原稿定义
\[
f^+=\max(f,0),\qquad f^- = \max(-f,0),
\]
并给出
\[
f=f^+-f^-,\qquad |f|=f^++f^-,\qquad f^+f^-=0.
\]
按原稿的口径，(f) 可积时使用
\[
\int_E f=\int_E f^+-\int_E f^-.
\]
正负部的有限性是判断积分是否可定义的核心。原稿把“至少一个积分有限”等条件写在定义附近，个别限定词仍保留疑点。

## 积分的可加性

原稿在 p0006 写出集合分割的加法关系
\[
\int_E f=\int_A f+\int_B f,
\]
并在编号性质 4 中写出两两不交集合 (E_n) 的可数可加性
\[
E=\bigcup_{n=1}^{\infty}E_n
\quad\Longrightarrow\quad
\int_E f=\sum_{n=1}^{\infty}\int_{E_n}f.
\]
页底用 (X_n=\sum_{r=1}^n\chi_{E_r}) 和积分极限展开这一关系。原稿中的 (A,B) 是否明确要求不交，保留为局部疑点。

## 原稿保留项

p0005 的标题可读为“支配收敛 DCT”，但本四页中没有完整写出定理条件。p0007 只写总括句，p0008 为空白页。对 p0006 页首一行无法唯一辨认的算子和条件不作标准定理化改写。
