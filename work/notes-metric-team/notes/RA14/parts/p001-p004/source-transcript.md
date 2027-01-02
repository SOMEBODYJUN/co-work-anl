# RA14 p001–p004 原图转写

## p0001

页首写“概念”以及“6 有限测度空间，序列极限收敛”样式的标题。定理行写出一列可测函数 (f_n) 与极限函数 (f) 的关系，包含
\[
f(x)\le \liminf_{n\to\infty}f_n(x),
\qquad
\int_E f\le \liminf_{n\to\infty}\int_E f_n.
\]
证明使用 (g_n=\min(f_n,f)) 样式的辅助函数，并写
\[
\lim_{j\to\infty}g_{n_j}(x)=f(x),
\qquad
\int_E g=\lim_{n\to\infty}\int_Eg_n.
\]
页底出现“属于 (M(E))”及集合 (T) 的旁注。原图内容对应 Fatou 引理，条件中的可测性与非负性按原笔迹保留。

## p0002

页首继续写
\[
\liminf_{n\to\infty}\int_E g_n\le \liminf_{n\to\infty}\int_E f_n,
\]
以及
\[
\int_E g\,dx=\lim_{n\to\infty}\int_E g_n,dx
\le \liminf_{n\to\infty}\int_E f_n,dx.
\]
随后列出辅助函数 (g_n) 的条件，能辨认“可测”“(g_n
earrow g)”和“(g_n\le f)”样式。原图再次写出 Fatou 引理
\[
f\in M^+(E),\qquad
\int_E\liminf_{n\to\infty}f_n
\le \liminf_{n\to\infty}\int_E f_n.
\]
证明行用 (g_n) 的单调收敛和极限积分。

## p0003

页首关于极限集合写出
\[
m(\limsup A_n)\ge \limsup m(A_n)
\]
样式的测度不等式，具体箭头和集合下标按原图保留。旁注写“什么叫反例等，相互参考”。

随后继续 Fatou 证明。设 (f_n) 可测，若 (liminf f_n=f)，则有
\[
\int_E f\le \liminf_{n\to\infty}\int_E f_n.
\]
页中写出 (g_n=(f_n-f)^-) 或相邻负部样式，说明若 (int_E f_n) 有界并满足极限条件，则可将负部控制在 (arepsilon) 内。底部留下“(f_n-f\in M^+(E))”和 (max{f_n-f,0}) 的辅助表达，个别不等式保留疑点。

## p0004

页首写出 Fatou 证明的极限差
\[
\lim_{n\to\infty}\int_E(f_n-f)=0,
\]
并继续给出
\[
\liminf_{n\to\infty}\int_E(f_n-f)
\ge -\liminf_{n\to\infty}\int_E(f-f_n)
= -\liminf_{n\to\infty}\int_E(f_n-f)^-.
\]
原图下方标有“Fatou 证明”。

后半页列出“充分列/充分性”样式的条件，能辨认
\[
\sup_n\int_E f_n^p\,dx<\infty,
\qquad
\int_E|f_n^p-f^p|\,dx\to0,
\]
以及含 (O(1)) 的积分差估计。底部写有“和 Fatou 相差 2”样式旁注，说明这一页是在比较 Fatou 引理与另一收敛条件。无法唯一确认的幂次和差分位置均保留为原图疑点。
