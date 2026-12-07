# RA13 原图独立初读 · final-09

实际复核线程 /root/ra13_review_09。先阅仓库 AGENTS.md 和单份任务词。源文件 source.pdf SHA-256 59ef522d79b807cf8cb259856dcc556963b4dc72aca7fea1dd1d4e9b271297fd，PDF 物理页数 13。每页先看整页，再看相邻区域的机械拼图（左 c1、右 c2）。以下保留原稿符号和数学问题，证据优先于规范化。区间重叠处同时记衔接。阶段一未阅正文、映射、台账或其他复核报告。

## p0001

整页从“勒贝格积分”到简单积分的唯一形式；页首、页尾和右边缘有普通留白。
- r1c1 标题，$f\in S^+(E)$，$\int_E f\,dx=\sum_{i=1}^{\ell}c_i m_i(E_i)$，下标 $i$ 在 $m$ 右下可见；$\mathrm{Hypo}(f)=\{(x,t):t<f(x)\}$，笔画像严格小于，无 $0\le t$。
- r1c2 大片空白，左沿只有 Hypo 的 $f(x)\}$ 等尾字，最下接局部积分行。
- r2c1 设 $A\subset E$，“可测”搭在包含号上；“注意”后套用 $A=A\cap E=\bigsqcup^\ell(A\cap E_j)$。下一行 $\int_A f\,dx=\sum_{j=1}^\ell c_j m(A_j\cap E)$，此处笔迹把下标写在 $A$，与上行分割不同。例 $\int_{[0,1]}D=0$；下边接积分线性。
- r2c2 局部积分定义 $\int_A f\,dx=\int_A f|_A\,dx$；中下基本空白，最下接“线性运算也成立”。
- r3c1 $f\in S^+(E)$、积分线性，命题 $J:S^+(E)\to\mathbb R$ 的非负线性和 (2) $J(\chi_E)=m(E)$；末行 $J(f)=\sum_{j=1}^{n}c_i m(E_i)$，求和下标笔迹与被求和记号分别读作 $j$ 和 $i$。
- r3c2 线性句尾、“满足”和“唯一的形式”；右侧、下缘空。

## p0002

整页从不交二分的积分可加到非负可测函数的逼近积分定义；右侧中部文字近纸边。
- r1c1 $E=A\dot\cup B$ 及 $\int_E f\,dx=\int_A f+\int_B f$，取对 $E_i=(A\cap E_i)\dot\cup(B\cap E_i)$。后一命题开头 $\forall f,g\in S^+(E)$。
- r1c2 首个分割式尾部；若 $f\le g$ 则 $\int_E f\le\int_E g$。其余空。
- r2c1 ①“细分化等情形”（末三个字待辨）；② $\int_Eg-\int_Ef=\int_E(g-f)+\int f-\int_Ef$；下接集合单调连续命题，$\lim E_n$ 上短横状是 $E$ 本身顶笔或上划，末式 $\int_E f\,dx=\lim_{n\to\infty}\int_{E_n}f\,dx=$ 悬空。
- r2c2 ②右半“涉及积分无穷情形”，右边可见完整末字，以下空。
- r3c1 悬空等号重叠、“但 黎曼积分并没有这样性质”；$\forall f\in M^+(E)$，$\exists\{\varphi_n\}\subset S^+(E)$，$\lim\varphi_n(x)=f(x)\ \forall x\in E$。公式上、下之间的“定义为”旁注对应积分定义。
- r3c2 “性质”、$S^+(E)$ 与 s.t. 的尾部；$\int_E f(x)\,dx=\lim_{n\to\infty}\int_E\varphi_n(x)\,dx$ 右尾，下方普通空白。

## p0003

整页比较 Levi-MCT 路线与“Lebegue”用上确界的定义，底行证明痕迹未闭合，接下页。
- r1c1 “需证明良定义 先定义”（“良”笔迹连写，末后无句号）；“马上是 Levi-MCT”；给定 $f\in M^+(E)$，定义 $S_f(E)$。最下上确界与积分开始。
- r1c2 $S_f(E)=\{\varphi\in S^+(E),\ \varphi\le f\}$ 尾部完整；其余空白。
- r2c1 $\int_E f\,dx:\sup_{\varphi\in S_f(E)}\int_E\varphi\,dx$；“且这种定义更解析的”；“Lebegue：$f$ 有另外这种解析”，手写外文未见第二个 s；可测 $A\subset E$，$\int_A f\,dx=\int_A f|_A\,dx$；再列“Prop $A\subset E$”，可测叠写。
- r2c2 “解析”句尾和 逗号，其余空。
- r3c1 命题 $\int_A f\,dx=\int_Ef\chi_A\,dx$；proof $S_{f|_A}(A)=\{\varphi\in S^+(A)\ \varphi\le f|_A$ 后冒出细竖/斜笔，未见明确外花括号；下一行为 $S_{f\chi_A}(A)=\{\varphi\in S^+(E):\psi\le f\chi_A$，左侧域写 $A$、右侧 $\varphi/\psi$ 两种字形。
- r3c2 同两行的 $(A)\ \varphi\le f|_A$、$(E):\psi\le f\chi_A$ 尾部；下右空。

## p0004

整页接 p0003 限制/延拓，再列五条非负积分性质。
- r1c1 “给 $\varphi\in S^+(A)$ 定义”后有 $\bar g={}\to A$ 状速记（内容待辨）；$\widetilde\varphi(x)=\begin{cases}\varphi(x)&x\in A\\0&x\in E/A\end{cases}$；随后帽形量写得更像 $\widetilde g$，$\widetilde g\in S^+(E)$ 且 $\varphi\le f|_A$。
- r1c2 “$\forall x\in A\Longleftrightarrow\widetilde g\le f\chi_A(\forall x\in E)$”，接 Cor 的 $\ge\int_A f\,dx\quad\forall f\in M^+(E)$。
- r2c1 Cor 给定 $A\subset E$，$\int_E f\,dx\ge\int_Af\,dx$；“性质”，$f\in M^+(E)$；(1) $m(E)=0$ 则 $\int_Ef=0$，(2) $f\le g$ 则 $\int_Ef\le\int_Eg$。
- r2c2 重叠 Cor 右部与 (3) 右端，大片空白。
- r3c1 (3) $E=A\dot\cup B$ 的不交两项，(4) $f\le g$ a.e. 于 $E$；另写 “Cor: $f=g$ ae 于 $E$”；(5) Markov，$\forall f\in M^+(E)$ 且 $c>0$。
- r3c2 (3) 末项，(4) 两个积分式；相等 Cor 的右积分下标视觉像 $A$；Markov 邻行右尾 $\frac1c\int_Ef\,dx$，左行 $m(E\langle f>c\rangle)$ 内部符号像 $E\in f>c$ 的课堂记法。

## p0005

顶部承接 p0004 Markov，两段性质与完备性练习，末句铺垫下页。
- r1c1 $f\ge(c\chi_{E[f>c]})$ 状比较式，“由单调性”；(6) $\int_Ef\,dx<+\infty$ 则 $f<+\infty$ a.e.；$E[f=+\infty]=\bigcap_{n=1}^\infty E[f>n]$；(7) 积分为零条件开始。
- r1c2 “单调性”、(6) “a.e.有限”、(7) “a.e. 于 $E$”的各右尾，白边宽。
- r2c1 (7) $\int_E f\,dx=0\Longleftrightarrow f=0$ a.e.于 $E$；正向 $E[f\ne0]=\bigcup_{n=1}^\infty E[f>1/n]$，末“可测”；中部空档后 Ex $(X,\mathcal M,m)$ 下等价，(1) $X$ 完备、(2) 起。
- r2c2 “可测”和 r3c2 可测性尾句的交叠，中央大面积空白。
- r3c1 (2) 若 $f=g$ a.e.于 $X$ 且若 $f$ 可测则 $g$ 可测；Ex 在不完备度量下反例提示；例 $f:\mathbb N\to\mathbb R^1$ 如下，$x\mapsto f(x)=1$，下一行 $f(x)=1\quad f(x)=0$ a.e.于 $\mathbb N$，信号弱处更像字母 $f$ 彼此重复，原文未说明测度；末“在更一般上 可以说体积”字形待第二看。
- r3c2 $f$ 可测则 $g$ 可测、反例句“不是完备的”，以及例中 $\mathbb N$ 末点；其余白。

## p0006

层蛋糕公式、空的 Pf 和 Markov 联系，随后 MCT 与收敛种类。
- r1c1 Prop 设 $f\in M^+(E)$、$(0,\infty)$ 上 $\lambda$；$\int_E f\,dm=\int_0^\infty m(E[f>t])\,dt=$；“层饼原理”、Pf: 后无直接证明，接可推出 Markov。
- r1c2 $\lambda$ “的左记为”状措辞（可能“的度记为”，句法残）；公式尾 $(m\times\lambda)(\mathrm{Hypo}(f))$ 及“不等式”余笔。
- r2c1 MCT (Levi)，设 $f_n$ 有某种逼近收敛，“积分”右接；考察 $f_n,f$，(1) $f_n$ 一致收敛、(2) 依量（或“依测”）列的 a.e. 收敛、(3) 接下。
- r2c2 “积分还能交换顺序”的右半、下面多白，底边 (3) 的 $f$。
- r3c1 (3) 任意子列的子列收敛于 $f$；Prop 设 $f_n$ 与 $f$ 满足 $M^+(E)$ 且满足 (1) $f_n\le f\ \forall n\in\mathbb N^+$；(2) $f_n$ 的任意子列的子列 a.e. 于 $f$；$\lim_{n\to\infty}\int_E f_n\,dx=\int_E f\,dx$。
- r3c2 (3) 尾 $f$、Prop “满足”与其 (2) 尾 $f$；其余空白。

## p0007

单调情形的收敛等价、Riesz 旁注、MCT 缩放和定理重述。
- r1c1 “若 $f_n$ 关于 $n\nearrow$，下述极等”样标题；(1) $f_n\to f$ a.e.；(2) $f_n\to f$ 后继续写“任意子列的子列”并再次写 $\to f$；(3) $g:=\sup_n f_n\to f$ a.e.，字面为箭头。Cor $f_n\nearrow$ 且 $f_n\xrightarrow{m}f$。
- r1c2 (2) “$\to f$ a.e.”和 Cor 后件 $f_n\to f$ a.e.于 $E$；余白。
- r2c1 Cor 两句旁注近“经过…的定理才对 / Riese 定理加强版”保留字形待细看；$\sup_{n\in\mathbb N^+}\{1-1/n\}=1$，下括线标 $a_n$；推出 $(1-\epsilon)$ “技巧、思想”；数值引理 $a,b\in[0,\infty]$。
- r2c2 “技巧、思想”及引理 $a\ge\lambda b,\ \forall\lambda\in(0,1)$ 则 $a\ge b$。末符号像 $\ge$ 的双折小笔。
- r3c1 Th $f_n,f\in M^+(E)$；当 (1) $f_n\le f$ 逐点，(2) 子列的有子子列 a.e. 收敛于 $f$；结论 $\int_E f\,dx=\lim_{n\to\infty}\int f_n\,dx$，右积分无域。
- r3c2 (2) 尾及补注“（没有说 $f_n\to f$）”，最左有结论中的 $x$ 尾，以下留白。

## p0008

全页为 p0007 定理的证明，尾部进入逐点分析，接 p0009。
- r1c1 Pf (1) $\int_E f_n\,dx\le\int_Ef\,dx\ \forall$；从而 $\limsup_{n\to\infty}\int f_n\,dx\le\int_Ef\,dx$；下证 $\int_Ef\,dx\le\liminf_{n\to\infty}\int_E f\,dx$（右侧 $f$ 未写 $n$）。
- r1c2 首行 $\forall n\in\mathbb N^+$、第二行和第三行的积分右尾，右边空。
- r2c1 $\forall\varphi\in S_f^+(E)$，则 $\varphi=\sum_{i=1}^{\ell}c_i\chi_{E_i}$；$\forall\alpha\in(0,1)$ 考虑 $E_{n i}=E[f_n\ge\alpha\varphi]\cap E_i=E[f_n\ge\alpha c_i]\cap E_i$；“由考虑 $E_{ni}$ 可测”，然后“断言” $\lim_{n\to\infty}m(E_{ni})=m(E_i)$，接 lemma。
- r2c2 公式各右部；括注“这个定理和测度的某种定义”；断言尾 $\forall i\in\bar\ell$。
- r3c1 lemma $\{a_n\}\subset[0,+\infty]$，$a_n\to a\Longleftrightarrow a_n$ 的任意子列 $a_{n_k}$ ；任取 $f_n$ 的子列 $f_{n_k}$，再取 a.e. 收敛至 $f$ 的子子列；$\exists$ 零测集 $N$ s.t. $f_{n_{k_j}}\to f$；任取 $x\in E_j/N$。
- r3c2 数列引理的 $a_{n_{k_j}}\to g$ 状末笔，可能是 $a$ 的连带；子子列 a.e.于 $E$；逐点收敛适用域 $\forall x\in E/N=\bigcup_{j=1}^\ell(E_j/N)$；其余白。

## p0009

全页延续对于 $x$ 的嵌入和测度夹逼，有一黑矩形及 $G_j$ 标记。承上 p0008 任取点，末归于 p0010 的夹逼。
- r1c1 $\forall x\in E_i/N,\ f(x)\ge c_i$。若 $c_i>0$，$f(x)>\alpha c_i$。由 (2) 可知 $\exists j(x)$ s.t. 后式续右。下方“若 $c_i=0$ 也成立”。
- r1c2 $f_{n_k}(x)>\alpha c_i\ \forall j\ge j(x)$ 的尾部（左端写 $n_k$ 却用 $j$ 量词），下一行 $\Rightarrow f_{n_{k_j}}(x)\ge\alpha c_i\ \forall j\ge j(x)$。
- r2c1 $x\in\bigcup_{j=1}^\infty\bigcap_{n\ge j}E_{n_{k_n},i}$ 状表达，下一行“则 $E_i/N\subset\bigcup…$”；交集有方框与两斜线连至 $G_j$；则 $G_j\subset E_i$，故 $E_i/N\subset\bigcup_jG_j\subset E_i$；测度夹逼开始。
- r2c2 $G_j$、框右端与“因为 $E_{k n_k}\subset E_i$”状原笔及两条不等式右端；中右普通空白。
- r3c1 “$N$ 是零测集”，$\lim_{j\to\infty}m(G_{i,j})=m(E_i)$，由 $G_{i,j}\subset E_{n_{k_j}}\subset E_i$；末行 $m(G_{ij})\le m(E_{n_{k_j}})\le m(E_i)$。
- r3c2 两个 $m(E_i)$ 尾部和包含式右端，余白。若将 $i$ 固定，$G_{i,j}$ 与框标 $G_j$ 实为同族。

## p0010

结束 MCT 的子列证明，末尾 Levi 测度收敛形式，下一页回扣积分定义。
- r1c1 令 $j\to\infty$，由“夹”（字形）得 $\lim_{j\to\infty}m(E_{n_{k_j},i})=m(E_i)$；令 $E_n=\bigcup^\ell E_{ni}\subset\bigcup^\ell E_i=E$；积分链左 $\int_E f_n\,dx\ge\int_{E_n}f_n\,dx=$。
- r1c2 积分链右 $\sum\int_{E_{ni}}f\,dx\ge\sum_{i=1}^\ell\int_{E_{ni}}\alpha c_i\,dx$，第一个求和积分的被积函数笔迹像无下标 $f$；顶部及中右白。
- r2c1 标 $n\to\infty$ 的等号至 $\alpha\int_E\varphi\,dx$；$\liminf_{n\to\infty}\int_E f_n\,dx\ge\alpha\int_E\varphi\,dx$，得去掉 $\alpha$ 的同式；“对 $\varphi$ 取上确界，即可”。
- r2c2 $\alpha\sum_{j=1}^\ell c_i m(E_{ni})$ 尾（下标视觉 $j$）；两行 $dx$ 各 $x$ 残尾，其余空。
- r3c1 “由该结果可推 Levi 收敛定理”；$f_n$ 关于 $n\nearrow$，非负可测，就是积分极限；$f_n\xrightarrow{m}f$ 也可以得到下式；“因为 $f_n$ 单调 + $f_n\xrightarrow{m}f$”。
- r3c2 “积分极限”右半；$\lim_{n\to\infty}\int_E f_n\,dx=\int_E f\,dx$；$\Longleftrightarrow f_n\xrightarrow{a.e.}f$；余白。

## p0011

从“这个结果也能用简单逼近积分定义一般积分的定义”进入非负线性和逐项积分，末“用部分和即可”。
- r1c1 首句，跨行尾“定义”；“证明 非负可测的线性性质”；$\int_E(af+bg)=a\int_Ef+b\int_Eg$ 起。
- r1c2 首句“简单逼近积分定义一般积分的”余半，线性等式末 $b\int_Eg$，右白。
- r2c1 Pf $f,g$ 有 $\{\varphi_n\},\{\psi_n\}\subset S^+(E)$，$\varphi_n\to f,\psi_n\to g$；$\lim_{n\to\infty}\varphi_n(x)=f(x)$ 且 $\lim\psi(x)=g$（后一式未写 $n$ 下标和 $(x)$ 右参）；$\varphi_n\nearrow,\psi_n\nearrow$，第二箭头顶有交叉多笔；简单积分线性式到 $+b$。
- r2c2 $S^+(E)$、右极限中的 $g$、简单积分式尾 $+b\int_E\psi_n$，右部白。
- r3c1 粗下箭头从积分等式左端到 $\int_E(af+bg)$；“Th 逐项可积 是 $f_n\in M^+$”；$\int\sum f_n(x)\,dx=\sum\int_E f_n\,dx$；“用部分和即可”。
- r3c2 三处公式右尾，其他空。

## p0012

顶部孤行，随后大幅空白。手绘星形在问号紧右。
- r1c1 “但为什么我总都没有有所收”至“收”的左部分。
- r1c2 “收获呢？”及星形；全区其他位置空。
- r2c1 白。
- r2c2 白。
- r3c1 白。
- r3c2 白。

## p0013

整页普通空白，未见字、图或答题线。
- r1c1 白。
- r1c2 白。
- r2c1 白。
- r2c2 白。
- r3c1 白。
- r3c2 白。
