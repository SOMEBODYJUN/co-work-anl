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
