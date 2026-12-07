# 实分析第 13 讲 · Lebesgue 积分

正文保留原稿。蓝色提示标示编者补证、例题解答和订正。红色标示原稿有明确预留的待填内容。

## 目录

- [一、非负简单函数的积分](#simple)
- [二、非负可测函数积分的上确界定义](#definition)
- [三、积分性质、Markov 不等式和完备测度](#properties)
- [四、子列条件与单调收敛定理](#convergence)
- [五、非负线性与逐项积分](#linearity)
- [六、层饼公式](#layer)
- [原稿第 13 页](#blank)

<a id="simple"></a>

## 一、非负简单函数的积分

勒贝格积分。

$f\in S^+(E)$。

定义 $\displaystyle\int_E f\,dx=\sum_{j=1}^{\ell}c_jm_i(E_i)$。〔末个集合的下标为短点笔迹〕

$\operatorname{Hypo}(f)=\{(x,t);\,t\le f(x)\}$。

设 $A\subset E$（$\subset$ 上写「可测」）。

定义 $f$ 在 $A$ 上积分。$\displaystyle\int_A f\,dx=\int_A f|_A\,dx$。

注意 $A=A\cap E=\bigcup^{\ell}(A\cap E_j)$。

$\displaystyle\int_A f\,dx=\sum_{j=1}^{\ell}c_jm(A_j\cap E)$。

> [!info] 【订正】
> 在限制积分的求和中，第 $j$ 块是 $A\cap E_j$，因此 $\int_A f\,dm=\sum_{j=1}^{\ell}c_jm(A\cap E_j)$。简单函数可先写成可测分划上的取值函数，且 $0\cdot\infty=0$。若采用两种有限分划，用两者的交集作共同加细，每个原块的测度等于其子块测度之和，因此两种求和结果相同。 第一次定义里 $m$ 后有近似下标的笔迹，后文使用的是同一个底层测度 $m$，指标统一为 $j$；无需为各块另设测度。

eg $\displaystyle\int_{[0,1]}D=0$。

> [!info] 【例题解答】
> 按 Dirichlet 函数的常用记号，取 $D=\mathbf 1_{\mathbb Q}$。在 $[0,1]$ 上，取值 1 的集合是 $[0,1]\cap\mathbb Q$，为可数零测集，取值 0 的部分贡献 0，所以 $\int_{[0,1]}D\,dm=0$。原页只写 $D$，这里补明该例所用记号。

$f\in S^+(E)$，积分关于线性运算也成立。

> [!info] 【补证】
> 把 $f$、$g$ 的取值分划共同加细为可测分划 $(B_r)$，并记在 $B_r$ 上的取值分别为 $u_r$、$v_r$。对 $a,b\ge0$，$af+bg$ 在 $B_r$ 上取值 $au_r+bv_r$，因此 $\int_E(af+bg)\,dm=\sum_r(au_r+bv_r)m(B_r)=a\int_Ef\,dm+b\int_Eg\,dm$。计算只用非负项，零系数与无穷测度按 $0\cdot\infty=0$ 处理。

Prop. $Z:S^+(E)\to\mathbb R$，满足。

(1) 非负线性。

(2) $J(\chi_E)=m(E)$。

则 $\displaystyle Z(f)=\sum_{j=0}^{k}c_i m(E_i)$，唯一的形式。

> [!info] 【订正与补证】
> 正常化条件应对每个可测 $A\subset E$ 要求 $I(\chi_A)=m(A)$。非负线性立即给出 $I(f)=I(\sum_jc_j\chi_{E_j})=\sum_jc_j m(E_j)$。只规定 $I(\chi_E)$ 一般不能保证唯一，例如在两点计数空间中，$f\mapsto f(1)+f(2)$ 和 $f\mapsto2f(1)$ 都把常数 1 映为 2。允许无限测度时值域用 $[0,\infty]$。

Prop. 设 $E=A\mathbin{\dot\cup}B$。

$\displaystyle\int_E f\,dx=\int_A f+\int_B f$。

找到 $E_i=(A\cap E_i)\mathbin{\dot\cup}(B\cap E_i)$。

> [!info] 【补证】
> 设 $f$ 的简单函数分划为 $(E_i)$，取值为 $c_i$。因 $A,B$ 可测且不交，$m(E_i)=m(A\cap E_i)+m(B\cap E_i)$。乘以 $c_i$ 后逐层相加，即得 $\int_E f=\int_A f+\int_B f$。

Prop. $\forall f,g\in S^+(E)$，且 $f\le g$，则 $\displaystyle\int_E f\le\int_E g$。

① 细分化单调性。〔末三字按草书近读，另有「简明性」异读〕

② $\displaystyle\int_E g-\int_E f=\int_E(g-f)+f-\int_E f$。

需讨论积分无穷情况。

> [!info] 【补证】
> 把两个简单函数的取值分划共同加细，$f\le g$ 就成为每个非空分划块上的系数大小比较，乘以非负块测度后逐项相加得到单调性。这一证法也适用于无穷积分。原稿中用 $g-f$ 的办法应写成 $\int_Eg=\int_E(g-f)+\int_Ef\ge\int_Ef$，避免对 $\infty-\infty$ 运算。

Prop. 设 $E_n$ 是递增系列。

$\lim E_n$。

$\displaystyle\int_E f\,dx=\lim_{n\to\infty}\int_{E_n}f\,dx=$ <span style="color:red">【原稿待填】</span>

> [!info] 【补证】
> 递增的可测集合 $E_n\uparrow E$ 上，若 $f=\sum_jc_j\chi_{A_j}$ 是非负简单函数，则 $A_j\cap E_n\uparrow A_j$，由测度从下连续性可将原稿末尾等号补为 $\sum_j c_j\lim_n m(A_j\cap E_n)=\sum_j c_jm(A_j)$，各零系数项按零处理。故 $\int_{E_n}f\to\int_Ef$。一般非负可测函数的域连续性在单调收敛定理之后证明。若仅假设集合递减，还需首项积分有限等条件。

但黎曼积分并没有这样做。

> [!info] 【例解】
> 枚举 $[0,1]\cap\mathbb Q$ 为 $q_1,q_2,\ldots$，令 $E_n=\{q_1,\ldots,q_n\}$。每个 $\chi_{E_n}$ 在 $[0,1]$ 上黎曼可积且积分为 0；极限函数 $\chi_{\mathbb Q\cap[0,1]}$ 在任意非退化子区间都取 0 和 1，上下 Darboux 和分别为 1 和 0，所以黎曼不可积。

$\forall f\in M^+(E)\quad\exists\{\varphi_n\}\subset S^+(E)\ \text{s.t.}$

$\lim\varphi_n(x)=f(x)\quad\forall x\in E$。

定义为。

$\displaystyle\int_E f(x)\,dx=\lim_{n\to\infty}\int_E\varphi_n(x)\,dx$。

<a id="definition"></a>

## 二、非负可测函数积分的上确界定义

请验证定义是良定义。〔前半连笔近读，原行两次写「定义」〕

本质上是 Levi-MCT。

给定 $f\in M^+(E)$，定义 $S_f(E)=\{\varphi\in S^+(E),\,\varphi\le f\}$。

$\displaystyle\int_E f\,dx:\ \sup_{\varphi\in S_f(E)}\int_E\varphi\,dx$。

且这两种定义是等价的。

> [!info] 【构造】
> 定义中 $S_f(E)$ 表示满足 $0\le\varphi\le f$ 的可测简单函数。可以取 $\varphi_n(x)=2^{-n}\lfloor 2^n\min(f(x),n)\rfloor$。每项只有有限多个值并且可测，截断高度逐步升高、二进网格逐步变细，故 $0\le\varphi_n\uparrow f$，在 $f(x)=\infty$ 处也成立。采用上确界作为一般非负积分的定义。若 $s$ 已是非负简单函数，则 $s$ 属于 $S_s(E)$，且其中任何 $u\le s$ 的简单积分至多为 $s$ 的简单积分，所以新定义延续旧定义。
>
> 对任一列满足 $0\le\varphi_n\uparrow f$ 的可测简单函数，$\int_E\varphi_n\le\int_E f$。反向固定 $s=\sum_i c_i\chi_{E_i}\le f$，取 $0<\alpha<1$，令 $B_{n,i}=E_i\cap\{\varphi_n\ge\alpha c_i\}$。若 $c_i>0$，在 $E_i$ 上有 $f\ge c_i>\alpha c_i$，故 $B_{n,i}\uparrow E_i$；若 $c_i=0$，由非负性每个 $B_{n,i}$ 已等于 $E_i$。简单积分比较给出 $\int_E\varphi_n\ge\alpha\sum_i c_im(B_{n,i})$。由测度从下连续性，令 $n\to\infty$ 得下界 $\alpha\int_Es$，零系数项始终为零；再令 $\alpha\uparrow1$ 并对 $s$ 取上确界，得到 $\lim_n\int_E\varphi_n=\int_E f$。所以极限与逼近列的选择无关。任意逐点近似一般不够，例如 $f_n=\mathbf1_{[n,n+1]}\to0$ 而积分恒为 1。

Lebegue：$f$ 有界时，3 种等价。〔「时」据笔迹和语境恢复〕

> [!info] 【说明】
> 原页提到有界时三种等价，本处没有逐一定义三个对象。基于可定位的原稿，前两种是从下单调逼近的极限与简单下逼近的上确界，详见后文的 Levi 定理。

$A\subset E$ 可测，$\displaystyle\int_A f\,dx=\int_A f|_A\,dx$。

Prop. $A\subset E$（可测）。

$\displaystyle\int_A f\,dx=\int_E f\chi_A\,dx$。

Pf: $S_{f|_A}(A)=\mathopen{\{}\varphi\in S^+(A),\ \varphi\le f|_A\mathclose{)}$。〔集合末尾为一右弧〕

$S_{f\chi_A}(A)=\{\varphi\in S^+(E):\psi\le f\chi_A$（原行无右大括号）。

给定 $\varphi\in S^+(A)$。

定义 $\bar g:E\to\mathbb R^+$。

$\displaystyle\widetilde\varphi(x)=\begin{cases}\varphi(x),&x\in A,\\0,&x\in E\setminus A.\end{cases}$

$\widetilde\varphi\in S^+(E)$，且

$\varphi\le f|_A\ (\forall x\in A)\iff\widehat g\le f\chi_A\ (\forall x\in E)$。〔等价式右侧的延拓字母近带帽 $g$〕

Cor. 给定 $A\subset E$，则 $\displaystyle\int_E f\,dx\ge\int_A f\,dx$，$\forall f\in M^+(E)$。

> [!info] 【补证】
> 从 $A$ 到 $E$ 将非负简单函数零延拓，和从 $E$ 到 $A$ 将受 $f\chi_A$ 控制的简单函数限制，为两边简单积分提供相同的取值，故取上确界得 $\int_Af=\int_Ef\chi_A$。由 $0\le f\chi_A\le f$ 有 $S_{f\chi_A}(E)\subseteq S_f(E)$，直接比较上确界即得域单调性。 原页把延拓后的集合左侧写成 $S_{f\chi_A}(A)$，按该集合的右侧条件和下一页的零延拓构造，参数应为 $E$，右侧用同一变量 $\varphi$，即 $S_{f\chi_A}(E)=\{\varphi\in S^+(E):\varphi\le f\chi_A\}$。 比较函数与零延拓时可明确以 $[0,\infty)$ 为简单函数的值域，包含零。 原页定义行的 $\bar g$ 与比较式的近 $\widehat g$ 笔迹都指分段定义的同一个零延拓，证明统一记为 $\widetilde\varphi$。 限制上的类用通常的大括号写为 $S_{f|_A}(A)=\{\varphi\in S^+(A):\varphi\le f|_A\}$。

<a id="properties"></a>

## 三、积分性质、Markov 不等式和完备测度

假〔原稿单写一字，引出下行的函数假设〕。

$f\in M^+(E)$。

(1) 若 $m(E)=0$，则 $\displaystyle\int_E f=0$。

(2) 若 $f\le g$，则 $\displaystyle\int_E f\le\int_E g$。

(3) 若 $E=A\mathbin{\dot\cup}B$，则 $\displaystyle\int_{A\cup B}f=\int_A f+\int_B f$。

(4) 若 $f\le g$ a.e. 于 $E$，则 $\displaystyle\int_E f\le\int_E g$。

(or: $f=g$ a.e. 于 $E$，则 $\displaystyle\int_E f=\int_A g$。)

> [!info] 【订正与补证】
> 零测集上的每个简单积分都为零。点态单调性来自 $S_f(E)\subset S_g(E)$。若 $E=A\sqcup B$，则每个 $\varphi\in S_f(E)$ 的积分是其两部分简单积分的和，得 $\int_Ef\le\int_Af+\int_Bf$。反向独立选取 $A,B$ 上的下方简单函数并拼接，再对两者各取上确界。若两集合有交集，原式需要求交集零测或改用不交分割。若 $f\le g$ a.e.，先删除可测零测异常集，利用上述可加性和零测性质回到 $E$，得到积分不等式。若 $f=g$ a.e. 于 $E$，交换二者再用一次不等式，得 $\int_E f=\int_E g$。原稿等式的右积分写成 $\int_A g$，但等式两边应在同一域 $E$ 上。

(5) Markav。

$\forall f\in M^+(E)$，且 $c>0$，则

$\displaystyle m\bigl(E\mathopen{[}f\ge c\mathclose{)}\bigr)\le\frac1c\int_c f\,dx$。〔阈值条件右括号原形近弧〕

> [!info] 【订正与补证】
> 原稿右端积分下标形近 $c$。由在 $E$ 上的比较，右侧应为 $c^{-1}\int_E f$。设 $c>0$，$B_c=\{x\in E:f(x)\ge c\}$。由 $f\ge c\chi_{B_c}$ 与点态单调性，$\int_E f\ge c\,m(B_c)$。因此 $m(B_c)\le c^{-1}\int_E f$。若采用严格超水平集 $\{f>c\}$，它是 $B_c$ 的子集，同式仍成立。

$f\ge\bigl(\chi_{E(f\ge c)}\bigr)$，由单调性。〔首个弧形也可近读作 $c$；若读作 $c$，原行末尾有额外闭弧〕

> [!info] 【订正与补证】
> 此行首个弧形近左括号或 $c$。对 $c>0$，用于证明的是 $f\ge c\chi_{E(f\ge c)}$：阈值集上 $f\ge c$，其余点右端为零。若把左弧读成括号，原式缺少 $c$，例如在单点上取 $f=c=1/2$，下界将错误地要求 $1/2\ge1$。对正确不等式积分，便得到前页的 Markov 估计。

(6) 若 $\displaystyle\int_E f\,dx<+\infty$，则 $f<+\infty$ a.e. 于 $E$，有限。

$\displaystyle E(f=+\infty)=\bigcap_{n=1}^{\infty}E(f\ge n)$。

(7) $\displaystyle\int_Ef\,dx=0\iff f=0$ a.e. 于 $E$。

$\displaystyle\Rightarrow E[f\ne0]=\bigcup_{n=1}^{\infty}E(f\ge 1/n)$ 即可。

> [!info] 【补证】
> 若 $\int_Ef<\infty$，集合 $\{f=\infty\}$ 包含于每个 $\{f\ge n\}$，后者的测度由 Markov 不等式至多为 $\int_E f/n$，故 $f<\infty$ a.e.。若 $\int_Ef=0$，对每个 $n$，$m(\{f\ge1/n\})=0$，取并即知 $\{f>0\}$ 零测。反向用零测例外集的积分为零。

Ex $(X,\mathcal M,m)$，下述等价。

(1) $X$ 完备。

(2) 若 $f=g$ a.e. 于 $X$，且若 $f$ 可测，则 $g$ 可测。

Ex 在常见的定义下的概率测度不是完备的。

eg 定义 $f:N\to\mathbb R^+$ 如下。〔$\mathbb R$ 的上标有短横，近 $+$；旧读为 $1$〕

$x\mapsto f(x)=1$。

$f(x)=1$，$f(x)=0$ a.e. 于 $N$。

在零测度上可以谈任意。

> [!info] 【例题解答】
> 原稿此处说「零测度」，下文用「零测集」指测度为零的可测集合。在完备测度空间中，若 $f$ 可测且 $f=g$ 在一个可测零测集之外成立，则 $g^{-1}((a,\infty])$ 与 $f^{-1}((a,\infty])$ 的对称差是该零测集的子集，因完备性而可测。反之，测度完备性可由此性质推出：对可测零测集 $N$ 的任意子集 $A$，$\chi_A=0$ a.e.；若 a.e. 修改总保持可测性，则 $A=\{\chi_A>1/2\}$ 可测。反例可取$[0,1]$ 上的 Borel σ-代数与 Lebesgue 概率测度的 Borel 限制，从 Cantor 零测集中选非 Borel 子集 $A$。 在可测零测集 $N$ 上，常值 1 与常值 0 逐点不同仍然 a.e. 相等，例外集是 $N$ 本身。 例中的 $N$ 若指可测零测集，常值 1 与 0 的 a.e. 比较成立；若指自然数集并配计数测度，则不成立。单凭原写法不能把该例解释为计数测度。

<a id="convergence"></a>

## 四、子列条件与单调收敛定理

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

> [!info] 【补证】
> 若 $0\le f_n\le f$，任意子列含几乎处处趋于 $f$ 的再子列，那么积分收敛仍然成立。下三页给出按简单函数分划和集合从下连续性证明的路线。非负可测函数的单调收敛定理是其特例。

Prop. 若 $f_n$ 对 $n$ 递增，下述相当。

(1) $f_n\to f$ a.e.。

(2) $f_n\to f$，任意子列有子列 $\to f$ a.e.。

(3) $g:=\sup_n f_n\to f$ a.e.。

Cor. 若 $f_n\uparrow$ 且 $f_n\xrightarrow{m}f$，则 $f_n\to f$ a.e. 于 $E$。

倒过来测度有限才对。

Riere 定理加强版。

> [!info] 【补证】
> 若 $f_n$ 逐点非减，就有点态极限 $g=\sup_n f_n$，任一无限子列也收敛于同一个 $g$。因此存在 a.e. 收敛至 $f$ 的再子列便已足以推出 $f=g$ a.e.。原稿第三项的 $g$ 是单个函数，「趋于」应理解为 $g=f$ a.e.；有了这个等式，整列及其子列都 a.e. 收敛于 $f$。若 $f_n\to f$ 依测度，从每个子列中抽出再子列 $f_{n_k}$ 使 $m(\{d(f_{n_k},f)>2^{-k}\})\le2^{-k}$。实值时可用 $d(s,t)=|s-t|$；允许非负扩展值并采用扩展值依测度定义时，可用 $d(s,t)=|q(s)-q(t)|$，其中 $q(t)=t/(1+t)$ 且 $q(\infty)=1$，用尾并集的测度趋零即可排除 a.e. 意义下的无限次超过。这也说明原推论的方向在无限测度空间中成立。

$\displaystyle\sup_{n\in\mathbb N^+}\{1-\tfrac1n\}=1\quad\Rightarrow\quad(1-\varepsilon)$ 放缩思想。

$1-\frac1n$ 下画线并标 $a_n$。

lemma $a,b\in[0,\infty]$，$a\ge\lambda b$，$\forall\lambda\in(0,1)$，则 $a\ge b$。

> [!info] 【订正与补证】
> 若 $m(E)<\infty$ 且 $f_n\to f$ a.e.，固定 $\varepsilon>0$，令 $B_N=\bigcup_{n\ge N}\{d(f_n,f)>\varepsilon\}$。则 $B_N$ 递减至零测集，且 $m(B_1)<\infty$，由测度从上连续性有 $m(B_N)\to0$，于是单项误差集的测度也趋于零。只在无限测度空间上假设单调时，反向可能失败，例如在 $\mathbb R$ 上 $f_n=\mathbf1_{[-n,n]}\uparrow1$，但 $m(\{|f_n-1|>1/2\})=\infty$。另一个可用于原稿 (1−ε) 思路的事实是，$a,b\in[0,\infty]$ 且对每个 $0<\lambda<1$ 都有 $a\ge\lambda b$，则 $a\ge b$。$b<\infty$ 时取 $\lambda\uparrow1$，$b=\infty$ 时任意正 $\lambda$ 已迫使 $a=\infty$。

Th. $f_n,f\in M^+(E)$。

当 (1) $f_n\le f$，逐点。

(2) $f_n$ 子列均有子子列 a.e. 收敛于 $f$。（没有说 $f_n\to f$。）

则 $\displaystyle\int_E f\,dx=\lim_{n\to\infty}\int f_n\,dx$。

Pf. (1) $\displaystyle\int_Ef_n\,dx\le\int_E f\,dx\quad\forall n\in\mathbb N^+$。

从而 $\displaystyle\limsup_{n\to\infty}\int f_n\,dx\le\int_E f\,dx$。

下证 $\displaystyle\int_E f\,dx\le\liminf_{n\to\infty}\int_E f\,dx$。〔右端极限与积分之间另有一笔形似 $f$，末项无 $n$〕

> [!info] 【订正】
> 待证不等式的右边被积函数应为 $f_n$，即 $\int_Ef\le\liminf_n\int_Ef_n$。上极限不等式已经由逐点控制 $f_n\le f$ 得到。

$\displaystyle\forall\varphi\in S_f^+(E)$，则 $\displaystyle\varphi=\sum_{j=1}^{\ell}c_i\chi_{E_i}$。〔和式下限近 $j=1$〕

$\forall\alpha\in(0,1)$，考虑下述集合。

$E_{n,i}=E[f_n\ge\alpha\varphi]\cap E_i=E[f_n\ge\alpha c_i]\cap E_i$。

且易验证 $E_{n,i}$ 可测，（这个定理对抽象测度也成立）。

> [!info] 【说明】
> $E_{n,i}$ 可测，因为 $f_n$ 可测，且 $E_i$ 可测。原稿说定理对抽象测度也成立。证明仅用一般正测度的从下连续性及非负简单函数积分的定义，所以可在一般测度空间上重复。

断言 $\displaystyle\lim_{n\to\infty}m(E_{n,i})=m(E_i)\quad\forall j\in\bar\ell$。〔末行量词后的下标近 $j$，$\ell$ 上有横线〕

lemma. $\{a_n\}\subset[0,+\infty)$。〔原行右端近圆括号〕

$a_n\to a\iff a_n$ 的任意子列 $a_{n_k}$ 有 $a_{n_{k_j}}\to g$。

> [!info] 【补证】
> 原稿引理起首的右端近圆括号，按 $[0,+\infty)$ 转写。应用于各阈值集的测度时应将数列及其目标极限允许在 $[0,+\infty]$ 中取值，因为集合测度可以是 $+\infty$。扩展非负数列 $a_n\to a$ 当且仅当每个子列都有趋于 $a$ 的再子列。必要性直接；若不收敛，取 $a$ 的一个邻域，能选一条每项均在其外的子列，矛盾。可用 $x\mapsto x/(1+x)$ 把 $\infty$ 映到 1 来理解端点邻域。 这一步的目标极限记号始终是 $a$；原稿右端手写的 $g$ 在此没有定义，统一作 $a$。

任取 $f_n$ 的子列 $f_{n_k}$，$\exists f_{n_{k_j}}\to f$ a.e. 于 $E$。

$\exists$ 零测集 $N$ s.t. $\displaystyle f_{n_{k_j}}\to f\quad\forall x\in E\setminus N=\bigcup_{j=1}^{\ell}(E_i\setminus N)$。〔并号下限近 $j=1$〕

任取 $x\in E_i\setminus N$。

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

> [!info] 【订正】
> 原稿这行在三个测度值之间画了类似 $\subset$ 的符号。集合层面是 $G_{i,j}\subseteq E_{n_{k_j},i}\subseteq E_i$；取测度后应为 $m(G_{i,j})\le m(E_{n_{k_j},i})\le m(E_i)$。 原稿严格阈值行未给函数下标写足 $j$，尾交中的阈值集有一行写了额外的 $f$，下一行框内下标连写，几处包含式和测度夹逼也没有写出完整的层下标。计算中都沿选出的再子列 $f_{n_{k_j}}$，并把相应阈值集写作 $E_{n_{k_j},i}$。

令 $j\to\infty$，由而〔后一个字有改笔〕 $\displaystyle\lim_{i\to\infty}m(E_{n_{k_j},i})=m(E_i)$。〔极限下标近 $i$，与上行有回弯的 $j$ 不同〕

令 $\displaystyle F_n=\bigcup_{i=1}^{\ell}E_{n,i}\subset\bigcup_{i=1}^{\ell}E_i=E$。

$\displaystyle\int_E f_n\,dx\ge\int_{F_n}f_n\,dx=\sum\int_{E_{n,i}}f\,dx\ge\sum_{j=1}^{\ell}\int_{E_{n,i}}\alpha c_i\,dx$。〔首个和号无下限；末个和号下限近 $j=1$〕

$\displaystyle=\alpha\sum_{j=1}^{\ell}c_i m(E_{n,i})$。〔和式下限近 $j=1$〕

$\displaystyle\overset{n\to\infty}{=}\alpha\int_E\varphi\,dx$。

$\displaystyle\liminf_{n\to\infty}\int_E f_n\,dx\ge\alpha\int_E\varphi\,dx$。〔原稿下极限与右随积分之间另写有 $f$ 形笔迹〕

得 $\displaystyle\liminf\int_E f_n\,dx\ge\int_E\varphi\,dx$。

对 $\varphi$ 取上确界即可。

> [!info] 【补证与订正】
> 为避免原稿交替使用的下标，固定任意子列后取 $f_{n_{k_j}}\to f$ a.e.，其异常集为 $N$。固定 $0<\alpha<1$ 和简单函数 $\varphi=\sum_i c_i\chi_{E_i}\le f$，令 $E_{n,i}=E_i\cap\{f_n\ge\alpha c_i\}$ 以及 $G_{i,j}=\bigcap_{r\ge j}E_{n_{k_r},i}$。若 $c_i>0$，在 $E_i\setminus N$ 上有 $f\ge c_i>\alpha c_i$，所以每点终会进入所有后续集合；若 $c_i=0$ 则由非负性直接成立。故 $E_i\setminus N\subseteq\bigcup_jG_{i,j}\subseteq E_i$，而 $G_{i,j}\uparrow$ 且 $G_{i,j}\subseteq E_{n_{k_j},i}\subseteq E_i$。从下连续性和夹逼给出沿再子列的测度极限 $m(E_i)$。每个子列都有这样的再子列，故整列 $m(E_{n,i})\to m(E_i)$。写积分估计时，各块被积函数应为 $f_n$：$\int_E f_n\ge\sum_i\int_{E_{n,i}} f_n\ge\alpha\sum_i c_i m(E_{n,i})$。最后一和依 $n$ 取极限为 $\alpha\int_E\varphi$；系数为零的项始终按零贡献计。先取 $\alpha\uparrow1$，再对 $\varphi$ 取上确界，与积分上界合并即得结论。 原稿第 8 页和本页的和式有 $j/i$ 混写，计算中统一用 $i$ 遍历简单函数的各层。第 8、10 页下极限旁的额外 $f$ 形笔迹不参加运算，按上面写出的 $\liminf_n\int_Ef_n$ 理解。 本页第一条极限原稿下标近 $i$，但分层指标 $i$ 固定，趋于无穷的是再子列指标 $j$，因此应读作 $\lim_{j\to\infty}m(E_{n_{k_j},i})=m(E_i)$。 第 8 页断言末尾的 $\bar\ell$ 依分层式理解为 $\{1,\ldots,\ell\}$，应写「每个 $i$ 属于该指标集」，与再子列的运行指标 $j$ 区分。 原稿把 $n\to\infty$ 写在等号上，完整写成 $\lim_{n\to\infty}\alpha\sum_i c_im(E_{n,i})=\alpha\int_E\varphi\,dx$。

由该结果可得 Levi 收敛定理。

$f_n$ 对 $n$ 递增，非负可测，就有积分极限。

$f_n\xrightarrow m f$ 也可以得到 $\displaystyle\lim_{n\to\infty}\int_E f_n\,dx=\int_Ef\,dx$。

因为 $f_n$ 单调 $+$ $f_n\xrightarrow m f\iff f_n\xrightarrow{\mathrm{a.e.}}f$。

> [!info] 【订正】
> 单调收敛定理用 $0\le f_n\uparrow f$ a.e. 即可，先删除零测异常集。原稿末行的双向箭头应按适用范围使用：依测度收敛加单调性推出 a.e. 收敛；如果已知 a.e. 收敛，则在有限测度域上还能推出依测度收敛。「依测度收敛也可以得到积分极限」沿用本段的非负和单调条件。一般依测度收敛不够，例如在 $E=(0,1)$，$f_n=n\chi_{(0,1/n)}$ 依测度趋于 0，而积分恒为 1。

<a id="linearity"></a>

## 五、非负线性与逐项积分

这个结果说明用简单函数积分定义一般积分的良定义。

> [!info] 【补证】
> 对任意非负简单函数列 $\varphi_n\uparrow f$，刚证明的 Levi 定理直接给出 $\lim_n\int_E\varphi_n=\int_Ef$，与第二节的从下逼近证明一致。
>
> 同一结论也补足原稿第 2 页的域连续性。对可测集 $E_n\uparrow E$ 和一般非负可测 $f$，有 $f\chi_{E_n}\uparrow f$。先用零延拓的积分等式，再应用 Levi 定理，得到 $\lim_n\int_{E_n}f=\lim_n\int_E f\chi_{E_n}=\int_E f$。

证明：非负可测的线性性质。

$\displaystyle\int_E(af+bg)=a\int_E f+b\int_Eg$。

Pf. $f,g$ 有 $\{\varphi_n\},\{\psi_n\}\subset S^+(E)$。

$\varphi_n\to f,\quad\psi_n\to g$。

$\displaystyle\lim_{n\to\infty}\varphi_n(x)=f(x)$，且 $\lim\psi(x)=g$。

$\varphi_n\uparrow,\quad\psi_n\uparrow$。

$\displaystyle\int_E(a\varphi_n+b\psi_n)=a\int_E\varphi_n+b\int_E\psi_n$。

左积分下方画向下箭头，指向 $\displaystyle\int_E(af+bg)$。

> [!info] 【订正与补证】
> 在非负可测函数范围内，线性公式的系数取 $a,b\ge0$。选取非负简单函数 $\varphi_n\uparrow f$ 与 $\psi_n\uparrow g$，则 $a\varphi_n+b\psi_n\uparrow af+bg$。简单函数按共同分划满足公式，再由单调收敛分别取极限。$a=0$ 或 $b=0$ 时相应项按 $0\cdot\infty=0$。若要允许负系数，应先建立有符号可积函数积分，再在可积范围内使用通常线性公式。 原稿第二个逐点极限写作 $\lim\psi(x)=g$，与所选逼近列对应的完整写法为 $\lim_{n\to\infty}\psi_n(x)=g(x)$。

Th. 逐项可积，设 $f_n\in M^+$。

$\displaystyle\int\sum f_n(x)\,dx=\sum\int_E f_n\,dx$。

用部分和即可。

> [!info] 【补证】
> 令 $s_N=\sum_{n=1}^Nf_n$。由非负性 $s_N\uparrow\sum_{n=1}^\infty f_n$，有限项可加性给出 $\int_Es_N=\sum_{n=1}^N\int_Ef_n$，再用单调收敛定理即得逐项积分公式，允许两边均为 $+\infty$。若一般有符号函数替代非负函数，需要额外条件，例如 $\sum_n\int_E|f_n|<\infty$；原稿本处只讨论 $f_n\in M^+$。

但为什么我看〔据语境恢复，原字见裁图〕都没有有界和收敛呢？

> [!info] 【答旁注】
> 原问题紧接非负逐项积分。设 $s_N=\sum_{n=1}^N f_n$，非负性已保证 $s_N$ 递增并在 $[0,\infty]$ 中逐点有极限。单调收敛定理允许极限和积分为 $+\infty$，所以不必另设统一有界或事先收敛到有限值。例如 $f_n=\chi_{[0,1]}$ 时，$[0,1]$ 上的和为 $+\infty$，积分级数也为 $+\infty$，仍有逐项积分等式。 若要求和函数 a.e. 有限，可加 $\sup_N\int_E s_N<\infty$。若另外关心有界收敛定理，在 $m(E)<\infty$、$|f_n|\le M$ 且 $f_n\to f$ a.e. 时，$|f|\le M$ a.e.，对任意 $\varepsilon>0$ 有 $\int_E|f_n-f|\le\varepsilon m(E)+2M m(\{|f_n-f|>\varepsilon\})$；右端第二项趋零，再令 $\varepsilon\downarrow0$ 即可。

问号右侧有黑笔圈叉状标记。

［原稿旁注下方留空。］

<a id="layer"></a>

## 六、层饼公式

Prop. 设 $f\in M^+(E)$。

$(0,\infty)$ 上 b〔原稿缩记形似 b，按公式指 Lebesgue 测度〕测度记为 $\lambda$。

$\displaystyle\int_Ef\,dm=\int_0^\infty m\bigl(E\mathopen{[}f>t\mathclose{)}\,dt\bigr)=m\times\lambda\,(\operatorname{Hypo}(f))$。〔原稿阈值条件右括号为弧形，$dt$ 在 $m$ 的外括号内〕

层饼原理。

Pf: <span style="color:red">【原稿待填证明】</span>

> [!info] 【订正与补证】
> 订正后的等式为 $\int_E f\,dm=\int_0^\infty m(E[f>t])\,dt=(m\times\lambda)(H_f)$。面积公式的下图集取 $H_f=\{(x,t):x\in E,\ 0<t<f(x)\}$。如果允许所有负 $t$，集合会包含 $E\times(-\infty,0)$。先对非负简单函数 $\varphi=\sum_jc_j\chi_{E_j}$ 用不交矩形 $E_j\times(0,c_j)$ 计算：乘积测度、$\int_E\varphi$ 与 $\int_0^\infty m(\{\varphi>t\})\,dt$ 都等于同一个简单函数求和。取 $\varphi_n\uparrow f$ 后，$H_{\varphi_n}\uparrow H_f$，且对每个 $t>0$ 有 $\{\varphi_n>t\}\uparrow\{f>t\}$。对集合用从下连续性，对积分用单调收敛定理，得到三者相等。乘积测度项使用满足矩形乘积公式的通常乘积测度，本讲的 Lebesgue 测度情形适用。若在 $t>0$ 内把下图的 $t<f(x)$ 改为 $t\le f(x)$，只多出 $f$ 取有限值时的边界图形。对任一有限测度的可测子域 $A$，在 $A$ 上把 $f$ 的有限取值按区间 $[k2^{-n},(k+1)2^{-n})$ 分层。每层上的边界以该层与对应闭区间的矩形覆盖，总测度至多 $2^{-n}m(A)$，令 $n\to\infty$ 得零。若 $m$ 为 $\sigma$-有限，取可数个这样的 $A$ 覆盖 $E$ 即可。原页的层饼公式与 Markov 可互相联系：固定 $c$ 时，区间 $0<t<c$ 内 $\{f\ge c\}\subseteq\{f>t\}$，把这段面积估计代回即得 Markov。

由这个 Prop. 可以推 Markov 不等式。

<a id="blank"></a>

## 原稿第 13 页

［本页空白。］
