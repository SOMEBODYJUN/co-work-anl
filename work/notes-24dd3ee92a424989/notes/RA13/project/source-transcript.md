# 实分析第 13 讲 · 保真转写

按 13 页 PDF 的物理页序保留原稿，页码由编辑补入。〔识读编号〕指向来源记录。

## 原稿第 1 页

勒贝格积分。

$f\in S^+(E)$。

定义 $\displaystyle\int_E f\,dx=\sum_{j=1}^{\ell}c_jm_i(E_i)$。〔末个集合的下标为短点笔迹〕

$\operatorname{Hypo}(f)=\{(x,t);\,t\le f(x)\}$。

设 $A\subset E$（$\subset$ 上写「可测」）。

定义 $f$ 在 $A$ 上积分。$\displaystyle\int_A f\,dx=\int_A f|_A\,dx$。

注意 $A=A\cap E=\bigcup^{\ell}(A\cap E_j)$。

$\displaystyle\int_A f\,dx=\sum_{j=1}^{\ell}c_jm(A_j\cap E)$。

eg $\displaystyle\int_{[0,1]}D=0$。

$f\in S^+(E)$，积分关于线性运算也成立。

Prop. $Z:S^+(E)\to\mathbb R$，满足。

(1) 非负线性。

(2) $J(\chi_E)=m(E)$。

则 $\displaystyle Z(f)=\sum_{j=0}^{k}c_i m(E_i)$，唯一的形式。

## 原稿第 2 页

Prop. 设 $E=A\mathbin{\dot\cup}B$。

$\displaystyle\int_E f\,dx=\int_A f+\int_B f$。

找到 $E_i=(A\cap E_i)\mathbin{\dot\cup}(B\cap E_i)$。

Prop. $\forall f,g\in S^+(E)$，且 $f\le g$，则 $\displaystyle\int_E f\le\int_E g$。

① 细分化单调性。〔末三字按草书近读，另有「简明性」异读〕

② $\displaystyle\int_E g-\int_E f=\int_E(g-f)+f-\int_E f$。

需讨论积分无穷情况。

Prop. 设 $E_n$ 是递增系列。

$\lim E_n$。

$\displaystyle\int_E f\,dx=\lim_{n\to\infty}\int_{E_n}f\,dx=$ <span style="color:red">【原稿待填】</span>

但黎曼积分并没有这样做。

$\forall f\in M^+(E)\quad\exists\{\varphi_n\}\subset S^+(E)\ \text{s.t.}$

$\lim\varphi_n(x)=f(x)\quad\forall x\in E$。

定义为。

$\displaystyle\int_E f(x)\,dx=\lim_{n\to\infty}\int_E\varphi_n(x)\,dx$。

## 原稿第 3 页

请验证定义是良定义。〔前半连笔近读，原行两次写「定义」〕

本质上是 Levi-MCT。

给定 $f\in M^+(E)$，定义 $S_f(E)=\{\varphi\in S^+(E),\,\varphi\le f\}$。

$\displaystyle\int_E f\,dx:\ \sup_{\varphi\in S_f(E)}\int_E\varphi\,dx$。

且这两种定义是等价的。

Lebegue：$f$ 有界时，3 种等价。〔「时」据笔迹和语境恢复〕

$A\subset E$ 可测，$\displaystyle\int_A f\,dx=\int_A f|_A\,dx$。

Prop. $A\subset E$（可测）。

$\displaystyle\int_A f\,dx=\int_E f\chi_A\,dx$。

Pf: $S_{f|_A}(A)=\mathopen{\{}\varphi\in S^+(A),\ \varphi\le f|_A\mathclose{)}$。〔集合末尾为一右弧〕

$S_{f\chi_A}(A)=\{\varphi\in S^+(E):\psi\le f\chi_A$（原行无右大括号）。

## 原稿第 4 页

给定 $\varphi\in S^+(A)$。

定义 $\bar g:E\to\mathbb R^+$。

$\displaystyle\widetilde\varphi(x)=\begin{cases}\varphi(x),&x\in A,\\0,&x\in E\setminus A.\end{cases}$

$\widetilde\varphi\in S^+(E)$，且

$\varphi\le f|_A\ (\forall x\in A)\iff\widehat g\le f\chi_A\ (\forall x\in E)$。〔等价式右侧的延拓字母近带帽 $g$〕

Cor. 给定 $A\subset E$，则 $\displaystyle\int_E f\,dx\ge\int_A f\,dx$，$\forall f\in M^+(E)$。

假〔原稿单写一字，引出下行的函数假设〕。

$f\in M^+(E)$。

(1) 若 $m(E)=0$，则 $\displaystyle\int_E f=0$。

(2) 若 $f\le g$，则 $\displaystyle\int_E f\le\int_E g$。

(3) 若 $E=A\mathbin{\dot\cup}B$，则 $\displaystyle\int_{A\cup B}f=\int_A f+\int_B f$。

(4) 若 $f\le g$ a.e. 于 $E$，则 $\displaystyle\int_E f\le\int_E g$。

(or: $f=g$ a.e. 于 $E$，则 $\displaystyle\int_E f=\int_A g$。)

(5) Markav。

$\forall f\in M^+(E)$，且 $c>0$，则

$\displaystyle m\bigl(E\mathopen{[}f\ge c\mathclose{)}\bigr)\le\frac1c\int_c f\,dx$。〔阈值条件右括号原形近弧〕

## 原稿第 5 页

$f\ge\bigl(\chi_{E(f\ge c)}\bigr)$，由单调性。〔首个弧形也可近读作 $c$；若读作 $c$，原行末尾有额外闭弧〕

(6) 若 $\displaystyle\int_E f\,dx<+\infty$，则 $f<+\infty$ a.e. 于 $E$，有限。

$\displaystyle E(f=+\infty)=\bigcap_{n=1}^{\infty}E(f\ge n)$。

(7) $\displaystyle\int_Ef\,dx=0\iff f=0$ a.e. 于 $E$。

$\displaystyle\Rightarrow E[f\ne0]=\bigcup_{n=1}^{\infty}E(f\ge 1/n)$ 即可。

Ex $(X,\mathcal M,m)$，下述等价。

(1) $X$ 完备。

(2) 若 $f=g$ a.e. 于 $X$，且若 $f$ 可测，则 $g$ 可测。

Ex 在常见的定义下的概率测度不是完备的。

eg 定义 $f:N\to\mathbb R^+$ 如下。〔$\mathbb R$ 的上标有短横，近 $+$；旧读为 $1$〕

$x\mapsto f(x)=1$。

$f(x)=1$，$f(x)=0$ a.e. 于 $N$。

在零测度上可以谈任意。

## 原稿第 6 页

Prop. 设 $f\in M^+(E)$。

$(0,\infty)$ 上 b〔原稿缩记形似 b，按公式指 Lebesgue 测度〕测度记为 $\lambda$。

$\displaystyle\int_Ef\,dm=\int_0^\infty m\bigl(E\mathopen{[}f>t\mathclose{)}\,dt\bigr)=m\times\lambda\,(\operatorname{Hypo}(f))$。〔原稿阈值条件右括号为弧形，$dt$ 在 $m$ 的外括号内〕

层饼原理。

Pf: <span style="color:red">【原稿待填证明】</span>

由这个 Prop. 可以推 Markov 不等式。

MCT (Levi)。

设 $f_n\uparrow$，关于 $n$ 逐点收敛，$\Rightarrow$ 积分极限交换顺序。

考虑 $f_n,f$。

(1) $f_n$ 存在子列收敛。

(2) $f_n$ 任意子列均有子子列收敛。

(3) $f_n$ 任意子列均有子子列收敛于 $f$。

Prop. 设 $f_n$ 与 $f$ 属于 $M^+(E)$，且满足

(1) $f_n\le f\quad\forall n\in\mathbb N^+$。

(2) $f_n$ 的任意子列均有子子列 a.e. 于 $f$。

则 $\displaystyle\lim_{n\to\infty}\int_E f_n\,dx=\int_E f\,dx$。

## 原稿第 7 页

Prop. 若 $f_n$ 对 $n$ 递增，下述相当。

(1) $f_n\to f$ a.e.。

(2) $f_n\to f$，任意子列有子列 $\to f$ a.e.。

(3) $g:=\sup_n f_n\to f$ a.e.。

Cor. 若 $f_n\uparrow$ 且 $f_n\xrightarrow{m}f$，则 $f_n\to f$ a.e. 于 $E$。

倒过来测度有限才对。

Riere 定理加强版。

$\displaystyle\sup_{n\in\mathbb N^+}\{1-\tfrac1n\}=1\quad\Rightarrow\quad(1-\varepsilon)$ 放缩思想。

$1-\frac1n$ 下画线并标 $a_n$。

lemma $a,b\in[0,\infty]$，$a\ge\lambda b$，$\forall\lambda\in(0,1)$，则 $a\ge b$。

Th. $f_n,f\in M^+(E)$。

当 (1) $f_n\le f$，逐点。

(2) $f_n$ 子列均有子子列 a.e. 收敛于 $f$。（没有说 $f_n\to f$。）

则 $\displaystyle\int_E f\,dx=\lim_{n\to\infty}\int f_n\,dx$。

## 原稿第 8 页

Pf. (1) $\displaystyle\int_Ef_n\,dx\le\int_E f\,dx\quad\forall n\in\mathbb N^+$。

从而 $\displaystyle\limsup_{n\to\infty}\int f_n\,dx\le\int_E f\,dx$。

下证 $\displaystyle\int_E f\,dx\le\liminf_{n\to\infty}\int_E f\,dx$。〔右端极限与积分之间另有一笔形似 $f$，末项无 $n$〕

$\displaystyle\forall\varphi\in S_f^+(E)$，则 $\displaystyle\varphi=\sum_{j=1}^{\ell}c_i\chi_{E_i}$。〔和式下限近 $j=1$〕

$\forall\alpha\in(0,1)$，考虑下述集合。

$E_{n,i}=E[f_n\ge\alpha\varphi]\cap E_i=E[f_n\ge\alpha c_i]\cap E_i$。

且易验证 $E_{n,i}$ 可测，（这个定理对抽象测度也成立）。

断言 $\displaystyle\lim_{n\to\infty}m(E_{n,i})=m(E_i)\quad\forall j\in\bar\ell$。〔末行量词后的下标近 $j$，$\ell$ 上有横线〕

lemma. $\{a_n\}\subset[0,+\infty)$。〔原行右端近圆括号〕

$a_n\to a\iff a_n$ 的任意子列 $a_{n_k}$ 有 $a_{n_{k_j}}\to g$。

任取 $f_n$ 的子列 $f_{n_k}$，$\exists f_{n_{k_j}}\to f$ a.e. 于 $E$。

$\exists$ 零测集 $N$ s.t. $\displaystyle f_{n_{k_j}}\to f\quad\forall x\in E\setminus N=\bigcup_{j=1}^{\ell}(E_i\setminus N)$。〔并号下限近 $j=1$〕

任取 $x\in E_i\setminus N$。

## 原稿第 9 页

$\forall x\in E_i\setminus N,\ f(x)\ge c_i$。

若 $c_i>0$，则 $f(x)>\alpha c_i\quad\forall\alpha\in(0,1)$。

由 (△) 可知，$\exists j(x)$ s.t. $f_{n_k}(x)>\alpha c_i\quad\forall j\ge j(x)$。

$\Rightarrow f_{n_{k_j}}(x)\ge\alpha c_i\quad\forall j\ge j(x)$。

若 $c_i=0$，也成立。

$\displaystyle x\in\bigcup_{j=1}^{\infty}\bigcap_{r\ge j}E_{f_{n_{k_r}},i}$。〔原行阈值集下标写有 $f$〕

则 $\displaystyle E_i\setminus N\subset\bigcup_{j=1}^{\infty}\bigcap_{r\ge j}E_{n_{k_r},i}$。〔框内取尾交，所用下标连写〕

右上写 $G_j$，两道短斜线指向黑色矩形框圈出的尾交 $\displaystyle\bigcap_{r\ge j}E_{n_{k_r},i}$。

因为 $E_{knk}\subset E_i$。〔左侧三连笔近似 $knk$，此处未另写 $i$〕

则 $G_j\subset E_i$。

则 $\displaystyle E_i\setminus N\subset\bigcup_{j=1}^{\infty}G_j\subset E_i$。

$\displaystyle m(E_i\setminus N)\le m\left(\bigcup_{j=1}^{\infty}G_j\right)\le m(E_i)$。

$N$ 是零测集。

$\displaystyle\lim_{j\to\infty}m(G_{i,j})=m(E_i)$。

且 $G_{i,j}\subset E_{n_{k_j}}\subset E_i$。

$m(G_{i,j})\subset m(E_{n_{k_j}})\subset m(E_i)$。

## 原稿第 10 页

令 $j\to\infty$，由而〔后一个字有改笔〕 $\displaystyle\lim_{i\to\infty}m(E_{n_{k_j},i})=m(E_i)$。〔极限下标近 $i$，与上行有回弯的 $j$ 不同〕

令 $\displaystyle F_n=\bigcup_{i=1}^{\ell}E_{n,i}\subset\bigcup_{i=1}^{\ell}E_i=E$。

$\displaystyle\int_E f_n\,dx\ge\int_{F_n}f_n\,dx=\sum\int_{E_{n,i}}f\,dx\ge\sum_{j=1}^{\ell}\int_{E_{n,i}}\alpha c_i\,dx$。〔首个和号无下限；末个和号下限近 $j=1$〕

$\displaystyle=\alpha\sum_{j=1}^{\ell}c_i m(E_{n,i})$。〔和式下限近 $j=1$〕

$\displaystyle\overset{n\to\infty}{=}\alpha\int_E\varphi\,dx$。

$\displaystyle\liminf_{n\to\infty}\int_E f_n\,dx\ge\alpha\int_E\varphi\,dx$。〔原稿下极限与右随积分之间另写有 $f$ 形笔迹〕

得 $\displaystyle\liminf\int_E f_n\,dx\ge\int_E\varphi\,dx$。

对 $\varphi$ 取上确界即可。

由该结果可得 Levi 收敛定理。

$f_n$ 对 $n$ 递增，非负可测，就有积分极限。

$f_n\xrightarrow m f$ 也可以得到 $\displaystyle\lim_{n\to\infty}\int_E f_n\,dx=\int_Ef\,dx$。

因为 $f_n$ 单调 $+$ $f_n\xrightarrow m f\iff f_n\xrightarrow{\mathrm{a.e.}}f$。

## 原稿第 11 页

这个结果说明用简单函数积分定义一般积分的良定义。

证明：非负可测的线性性质。

$\displaystyle\int_E(af+bg)=a\int_E f+b\int_Eg$。

Pf. $f,g$ 有 $\{\varphi_n\},\{\psi_n\}\subset S^+(E)$。

$\varphi_n\to f,\quad\psi_n\to g$。

$\displaystyle\lim_{n\to\infty}\varphi_n(x)=f(x)$，且 $\lim\psi(x)=g$。

$\varphi_n\uparrow,\quad\psi_n\uparrow$。

$\displaystyle\int_E(a\varphi_n+b\psi_n)=a\int_E\varphi_n+b\int_E\psi_n$。

左积分下方画向下箭头，指向 $\displaystyle\int_E(af+bg)$。

Th. 逐项可积，设 $f_n\in M^+$。

$\displaystyle\int\sum f_n(x)\,dx=\sum\int_E f_n\,dx$。

用部分和即可。

## 原稿第 12 页

但为什么我看〔据语境恢复，原字见裁图〕都没有有界和收敛呢？

问号右侧有黑笔圈叉状标记。

［旁注下方及页尾留空。］

## 原稿第 13 页

［本页空白。］
