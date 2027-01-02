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
# RA14 p005–p008 原图转写

## p0005

### P05-A  积分收敛 DCT

原图标题可读为“支配收敛 DCT”。设 (f\in M(E))，定义
\[
f^+=\max\{f,0\},\qquad f^- = \max\{-f,0\},
\]
并写出
\[
f^+=\frac{|f|+f}{2},\qquad f^- =\frac{|f|-f}{2},\qquad f^+(x)f^-(x)=0.
\]
原图接着写“若 (f\in M(E))，若 (int_E f^+) 与 (int_E f^-) 中至少一个有限，则 (f) 可积”，并给出
\[
\int_E f=\int_E f^+-\int_E f^-.
\]
[“至少一个有限”及行末个别字形按原图保留。]

原图性质段可读为

1. 若 (E) 不含某个零测集合，写有 (m(E)=0) 与 (int_E f=0) 的条件行，具体限定词模糊。
2. 若 (f\in L(E))，则 (m(E\cap\{f\ne0\})=0) 的形式清楚。

证明行写出若 (int_E f^+) 与 (int_E f^-) 有限，则 (f) 可积。并注明“若 (f) 在 (E) 上可积，则 (int_E f^+ - int_E f^-) 有限”。[原图还出现 “Properties” 以及“特别地 (int_E f^+<\infty) 且 (int_E f^-<\infty)” 的旁注，部分英文和条件重叠，保留疑点。]

## p0006

页首续写积分性质，能辨认 (E(f\mid f|=\infty)) 与 (E(f^{-1}=\infty),/,E(|f|=\infty)) 样式的一行，末项无法唯一辨认。[该行的算子与条件符号在原图中粘连，仅按可见笔画记录，未用定理补全。]

随后列出编号性质。

3. “若 (A\subset E)，则……”正文写有积分可加性/限制样式的说明。可辨公式为
\[
\int_E f=\int_A f+\int_B f
\]
其中 (E=A\cup B) 的分割条件在行中出现。证明继续写
\[
\int_A f^-<\infty,\qquad \int_E f^-<\infty,\qquad \int_A f^-\le \int_E f^-<\infty.
\]
[A、B 是否互不相交的字样不够清楚。]

4. 若 (E_n) 两两不交且 (E=\bigcup_{n=1}^{\infty}E_n)，则写有
\[
\int_E f=\sum_{n=1}^{\infty}\int_{E_n}f.
\]
底部定义部分和
\[
X_n=\sum_{r=1}^{n}\chi_{E_r},
\qquad
\int_E f=\lim_{n\to\infty}\sum_{r=1}^{n}\int_{E_r}f,
\]
并写出逐点/集合指标形式，末行含“(f\in M')”与积分极限符号。[部分和最后一项的指标按原图保留。]

## p0007

原图仅有一行总括说明

> 一般地，(f) 在 (E) 上积分，(f\in M(E))，改 (f) 绝对可积。

“改”字也可能为“且”，因此记录为 (f\in M(E))，(f) 在 (E) 上积分，(f) 绝对可积，并保留“改/且”的疑字。页下方没有其他可辨正文。

## p0008

整页空白，没有可辨正文、公式、旁注或图形。按空白页记录，不把留白标成待填任务。
