---
doc_id: ZH-78A6CE8ED4
平台: 知乎
年份: 2026
标题: 山东大学数学学院2025级高等代数I期末考试试题&amp;思路简述
关键词: 高等代数期末试卷
作者: M***3
点赞: 34
评论数: 6
字数: 2774
来源: https://zhuanlan.zhihu.com/p/1995170754573120456
---

# 山东大学数学学院2025级高等代数I期末考试试题&amp;思路简述

整体难度高于往日（考察内容:吴臻 王鹏辉《高等代数》行列式 多项式(除多元多项式,结式与判别式) 线性方程组 矩阵 线性空间时长:2h描述与原题可能不同一.(15&#39;)(1).  ,求  .(2).求  所有的极大线性无关组.二.(10&#39;)求解:  三.(15&#39;).矩阵  的各行元素和为  ,求证:(1).  :  行元素和为  .(2).  可逆且  ,求证  的各行元素和为  .四.(10&#39;).  为  阶矩阵,且  .求证:  五.(15&#39;).数域  上的线性空间  有一组基  ,且又有一组向量  满足  .(1).证明  也为  的一组基;(2).计算从  到  的过渡阵;(3).求在两组基向量下坐标相等的所有向量.六.(10&#39;)证明  在有理数域不可约.七.(10&#39;)非常值多项式函数  满足 求证:  的根仅有  或  的方根.其中  的方根指的是使得  的  .八.(15&#39;)数域  上的线性空间  有线性子空间  满足  :(1).证明  并给出一组满足真包含成立的实例.(2).若  成立,是否有  ?请证明或证伪.一.(1).取所有对角元项即可求出  系数,而行列式其他项因  的分布而不包含  的项.取  即可求出  .三.  .自然  .四.由  不等式:  ,递推即可.而  不等式可由  得到.六.  ,取  使用  判别法即可.七.整除  ,则  ,故若  则  会有无数根,矛盾.而  必有题述要求.八.(1).由题设  即证.取  即可.(2).   :\begin{align*}
&amp;\text{一、(15&#39;)} \\
&amp;\text{(1). } f(x) = 
\begin{vmatrix}
x + a_{11} &amp; a_{12} &amp; \cdots &amp; a_{1n} \\
a_{21} &amp; x + a_{22} &amp; \cdots &amp; a_{2n} \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
a_{n1} &amp; a_{n2} &amp; \cdots &amp; x + a_{nn}
\end{vmatrix}
= a_n x^n + a_{n-1} x^{n-1} + \cdots + a_0, \quad \text{求 } a_n, a_{n-1}, a_{n-2}, \cdots \\
&amp;\text{(2). 求 } \alpha_1 = (1, -1, 2, 4), \alpha_2 = (0, 3, 1, 2), \alpha_3 = (3, 0, 7, 14), \alpha_4 = (1, -1, 2, 0), \alpha_5 = (2, 1, 5, 6) \text{ 所有的极大线性无关组。} \\
&amp;\text{二、(10&#39;) 求解：} \\
&amp;\quad \begin{cases}
x_1 + x_2 + x_3 + x_4 + x_5 = 1 \\
3x_1 + 2x_2 + x_3 + x_4 - 3x_5 = -2 \\
5x_1 + 4x_2 + 3x_3 + 3x_4 - x_5 = 0
\end{cases} \\
&amp;\text{三、(15&#39;) 矩阵 } A \text{ 的各行元素和为 } c, \text{ 求证：} \\
&amp;\text{(1). } \forall k \in \mathbb{Z}^+ : A^k \text{ 行元素和为 } c^k. \\
&amp;\text{(2). } A \text{ 可逆且 } c \neq 0, \text{ 求证 } A^{-1} \text{ 的各行元素和为 } \frac{1}{c}. \\
&amp;\text{四、(10&#39;) } \{A_i\}_{i=1}^k \text{ 为 } n \text{ 阶矩阵, 且 } \prod_{i=1}^k A_i = O. \text{ 求证: } \sum_{i=1}^k r(A_i) \leq (k-1)n. \\
&amp;\text{五、(15&#39;) 数域 } K \text{ 上的线性空间 } V \text{ 有一组基 } \{\alpha_i\}_{i=1}^m, \text{ 且又有一组向量 } \{\beta_i\}_{i=1}^m \text{ 满足 } \beta_k = \sum_{i=1}^k \alpha_i. \\
&amp;\text{(1). 证明 } \{\beta_i\}_{i=1}^m \text{ 也为 } V \text{ 的一组基;} \\
&amp;\text{(2). 计算从 } \beta \text{ 到 } \alpha \text{ 的过渡阵;} \\
&amp;\text{(3). 求在两组基向量下坐标相等的所有向量.} \\
&amp;\text{六、(10&#39;) 证明 } x^8 + 1 \text{ 在有理数域不可约.} \\
&amp;\text{七、(10&#39;) 非常值多项式函数 } f(x) \text{ 满足 } f(x) \mid f(x^m), m \geq 1, m \in \mathbb{Z}. \text{ 求证: } f(x) \text{ 的根仅有 } 0 \text{ 或 } 1 \text{ 的方根.} \\
&amp;\quad \text{其中 } 1 \text{ 的方根指的是使得 } \exists k \in \mathbb{Z}^+, a^k = 1 \text{ 的 } a. \\
&amp;\text{八、(15&#39;) 数域 } K \text{ 上的线性空间 } V \text{ 有线性子空间 } V_1, V_2, W \text{ 满足 } W \subseteq V_1 + V_2: \\
&amp;\text{(1). 证明 } (W \cap V_1) + (W \cap V_2) \subseteq W \text{ 并给出一组满足真包含成立的实例.} \\
&amp;\text{(2). 若 } V_1 \subseteq W \text{ 成立, 是否有 } (W \cap V_1) + (W \cap V_2) = W? \text{ 请证明或证伪.}
\end{align*}