# 实分析第 15 讲｜来源转写

> [!info] 来源
> 原件为 `input/pdf/实分析15.pdf`，物理页 1–5。教师补充板书照片列在项目 evidence 中，重叠处标注为补充来源。

## p0001

**控制收敛**

原稿条件可读为

$$
f_n,f\in M^+(E),\qquad \exists g\in L(E),\qquad |f_n|\le g\ \text{a.e. }(\forall n).
$$

页中继续写

$$
\lim_{n\to\infty}\int_E|f_n-f|\,d\mu=0
\quad\Longrightarrow\quad
\lim_{n\to\infty}\int_E f_n\,d\mu=\int_E f\,d\mu,
$$

末尾附“在有界情况下”样式的中文旁注。原稿下半页给出例

$$
\lim_{n\to\infty}\int_0^\infty
\frac{dx}{(1+x/n)^n x^{1/n}},
$$

并列两个控制函数候选，第一项含 `e^{-x}`，第二项含 `1/\sqrt{x}`（`x\in(0,1)`）与 `4/x`（`x\in(1,\infty)`）样式。区间端点和例题的函数命名在原图中有粘连，保留为候选读法。

原稿还写出推论样式

$$
\operatorname{Cor.}\quad \lim\int_E|f_n-f|\,dx=0
\Longrightarrow \int_E f_n\to\int_E f,
$$

并在旁边标出 Fatou/控制收敛方向的提示。

## p0002

**多次积分**

页首写

$$
f_n\in L(E)\Longrightarrow \int_E|f_n|<\infty,
$$

随后给出非负函数列的求和交换

$$
\sum_{n=1}^{\infty}\int_E f_n(x)\,dx
=
\int_E\sum_{n=1}^{\infty}f_n(x)\,dx.
$$

原稿另写 `Σ f_n(x)` 几乎处处收敛的条件。证明段落定义部分和

$$
g_n(x)=\sum_{k=1}^{n}f_k(x),\qquad g_n(x)\le f(x),
$$

并在下方转向二变量函数 `f(x,y)`，写出

$$
g(y)=\int_E f(x,y)\,dx
$$

及含 `y\to y_0` 的参数积分极限问题。函数空间的上标在原图中不清，正文保留 `C^{\llbracket ?\rrbracket}` 记号。

## p0003

页首继续参数积分，原稿可辨的关系为

$$
\lim_{y\to y_0}g(y)\ \text{与}\ \lim_{y\to y_0}\int_E f(x,y)\,dx
$$

并写页首等式

$$
\lim_{y\to y_0}g(y)=\int_E\lim_{y\to y_0}f(x,y)\,dx,
$$

随后写条件

$$
\lim_{y\to y_0}f(x,y)=f(x,y_0)\quad\text{a.e. }x\in E,
$$

再以 `|f(x,y)|≤g(x)` 样式的支配条件调用控制收敛。中部有 `Th2` 及证明行，页下写可积函数在 `L(a,b)` 中由连续函数逼近的结论样式

$$
f\in L(a,b),\quad \forall\varepsilon>0\Longrightarrow \exists g\in C(a,b),
\qquad \int_a^b|f(x)-g(x)|\,dx<\varepsilon.
$$

页末关于连续性、逼近和点态收敛的句子字迹不完整，不能确认是否含“a.e. 连续”，按原样保留为疑点。

## p0004

**反常积分与 Lebesgue 可积性**

原稿列出“极限积分”“DCT 定理应用”等标题和短证明提示。可辨内容涉及逐点收敛、积分极限和 `a.e.` 可积性的条件关系。原稿没有给出足够清楚的完整公式，转写保留可读片段并用 `⟦…⟧` 标记字形缺口，不用标准定理补写。

## p0005

原稿物理页为空白。记录页序和留白，没有添加正文。
