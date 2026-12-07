# RA13 final-11 · 独立原图初读

复核线程 /root/ra13_review_11，角色 REVIEW，此轮此前未参与 RA13。协调者提供冻结快照 3770f3f3c259dc2b1470a3f16be11e87ea02540777aa83d7cbe4b1640ab8aa6c。直接验证 source.pdf SHA-256 为 59ef522d79b807cf8cb259856dcc556963b4dc72aca7fea1dd1d4e9b271297fd，物理页数为 13。本阶段读取工作合同、原图和机械缩放件，保存本清单前未打开冻结正文、台账、恢复结论或其他复核正文。

每页先看 whole，再看 row1–row3 的左右六区。机械显示件位于工作区 ra13-review-visuals，双区有重叠。上下文恢复与数学上应有的写法各自记录。

## p0001

主题在左，A 上积分一行向右延展，下部为泛函命题。右半空白大。

- r1c1：自「勒贝格积分」至 Hypo 定义及下缘的「可测」。$f\in S^+(E)$。首和写有 $c_j$ 与 $m_i(E_i)$，$m$ 的右下笔画独立带点。上界为 $\ell$，下界首符号草写。Hypo 只书 $(x,t);\,t\le f(x)$，比较号有两个分立笔划，未见下限。
- r1c2：见 Hypo 的 $f(x)$ 和右花括号，末缘入 A 上积分的等式。上部白边。
- r2c1：自设 A 可测子集至 Dirichlet 简例；「注意 $A=A\cap E=\bigcup^\ell(A\cap E_j)$」及 $\int_Af dx=\sum_{j=1}^\ell c_j m(A_j\cap E)$，后式首集合确似 A 随小 j，随后是无下标 E。例 $\int_{[0,1]}D=0$，边缘进入 $f\in S^+(E)$ 重述。
- r2c2：接「积分」及 $\int_A f dx=\int_A f|_A dx$。第二个积分下仍是 A，函数后有限制线及 A。下缘接运算句。
- r3c1：从「积分线性运算……」到 Prop $Z:S^+(E)\to\mathbb R$、(1) 非负线性、(2) $J(\chi_E)=m(E)$、$Z(f)=\sum_{i=0}^n c_i m(E_i)$。条件 (2) 有 J 顶横竖钩，与标题及结论 Z 不同。下界末端是闭合环，像 0。
- r3c2：接「线性运算也成立」「满足」「唯一的形式」。底部页边白。

## p0002

区域可加性、简单函数单调性、递增集合及非负函数逼近四段。

- r1c1：$E=A\dot\cup B$ 与积分可加，「对 $E_i=(A\cap E_i)\dot\cup(B\cap E_i)$」，再进 $\forall f,g\in S^+(E)$ 且 $f$……。
- r1c2：分拆末项与 $f\le g$ 则 $\int_Ef\le\int_Eg$，比较号可见附加短笔。其余右上白。
- r2c1：①「细化等价类」；② $\int_Eg-\int_Ef=\int_E(g-f)+f-\int_Ef$，第一对括号只围 $g-f$。下有 $E_n$ 递增、独立 $\lim E_n$、悬等号 $\int_Ef\,dx=\lim_{n\to\infty}\int_{E_n}f\,dx=$，该式下跨 r3。
- r2c2：②的 $+f-\int_E f$ 与边批，尾明确写「积分无穷情况」，前字相连。下段右部白。
- r3c1：接悬等号与「但希望积分并设在这种函数」一句，$\forall f\in M^+(E)\Rightarrow\{\varphi_n\}\subset S^+(E)$，逐点 lim 与「定义为」向下箭头，末式 $\int_E f(x)dx=\lim_n\int_E\varphi_n(x)dx$。
- r3c2：「种函数」句末、$S^+(E)$ 与 s.t.，$\forall x\in E$ 的 E，页末极限式的 $dx$。

## p0003

前页的极限定义过渡到良定义及上确界，局部有历史旁注，下方命题跨页。

- r1c1：「需验证良定义 先定义」「和涉及 Levi–MCT」，给定 $f\in M^+(E)$ 与 $S_f(E)$，下缘开始 Sup 式。
- r1c2：承 $S_f(E)=\{\varphi\in S^+(E),\,\varphi\le f\}$。底边上确界式的 x 尾笔，上右白。
- r2c1：$\int_E f\,dx:\sup_{\varphi\in S_f(E)}\int_E\varphi dx$；「由这两种定义是等价的」；Lebegue 旁注近「$f$ 有界时这种积分」，另列 $A\subset E$ 可测及 $\int_Af dx=\int_A f|_A dx$，之后再列可测子集 Prop。
- r2c2：上确界式右尾，Lebegue 行「积分」末部，下方白。
- r3c1：承 A 可测，$\int_Af dx=\int_E f\chi_A dx$。Pf 列两种下逼近族。第二族左端读 $S_{f\chi_A}(A)$（末 A 有交叉笔），其右写 $S^+(E)$。
- r3c2：首族 $\varphi\le f|_A$，第二行冒号后另用近似 $\psi$ 的起笔接 $\le f\chi_A$，未见清楚闭花括号。字面的 $A/E$ 和 $\varphi/\psi$ 有别，零延拓证法续 p0004。

## p0004

顶横跨为 p0003 零延拓的接续。下半「性质」(1)–(5)，Markov 证首接次页。

- r1c1：给定 $\varphi\in S^+(A)$，另有 $\bar g:E\to\mathbb R^+$ 草写。$\widetilde\varphi(x)=\varphi(x)$ 于 A，为 0 于 $E\setminus A$。末缘入 Cor。
- r1c2：接 $\mathbb R^+$、$\varphi\le f|_A$ 之后 $\forall x\in A\Longleftrightarrow\widehat g\le f\chi_A\,(\forall x\in E)$。左端是 $\varphi$ 字形，右边 g 有帽笔。Cor 为 $\int_E f\ge\int_A f$ 对 $f\in M^+(E)$。
- r2c1：从 Cor 开首到「性质」$f\in M^+(E)$、(1) $m(E)=0\Rightarrow\int_Ef=0$、(2) $f\le g\Rightarrow\int_Ef\le\int_Eg$；(3) 露于下边。
- r2c2：Cor 末和底边 (3) 右项，其余白。
- r3c1：(3) $E=A\dot\cup B$ 的积分可加；(4) a.e. 单调与等号 cor；(5) Markav 字样、$f\in M^+(E)$ 且 $c>0$，$m(E(f\ge c))\le c^{-1}\int_{\text{短c形}}f\,dx$。
- r3c2：承 (3) 的两项；(4) 第一行右积分下标类似 E，下一行 a.e. 等式的右积分下标是鲜明的 A。Markov 行末 $f dx$ 接次页。

## p0005

上半续性质 (5)–(7)，留排版间隔，下半是完备性练习、计数空间例与旁注。

- r1c1：p0004 的 Markov 续行 $f\ge(\chi_{E(f\ge c)})$ 没有外乘 c，注「由单调性」。性质 (6) 积分有限，a.e. 语与「有界」可见，$\{f=+\infty\}=\bigcap_{n=1}^\infty\{f\ge n\}$；(7) 零积分 iff $f=0$。
- r1c2：接「调性」「a.e. ……有界」「a.e. 于 E」。有限 a.e. 与本质有界在复习稿需要数学区分。
- r2c1：承 (7)，$\{f\ne0\}=\bigcup_{n=1}^\infty\{f\ge1/n\}$「可测」；空隙后 Ex $(X,\mathcal A,m)$ 下述等价，(1) X 完备、(2) 的前半接下区。
- r2c2：承「a.e. 于 E」「可测」和 (2) 可测结论尾。大间隔同纸排版。
- r3c1：(2) $f=g$ a.e. 于 X 且 $f$ 可测，$g$ 可测。再有 Ex 讨论度量/拓扑与完备；「计数」，$f:\mathbb N\to R^1$、$x\mapsto f(x)=1$。下再写 $f(x)=1$ 接 $f(x)=\infty$ a.e. 于 $\mathbb N$ 形，近闭合环贴近等号，需核对是否有省写运算。页脚另有「在……上……谈任意」草笔。
- r3c2：接「可测则 $g$ 可测」、拓扑句末「……不是完备的」，及 $\mathbb N$ 例的尾点。

## p0006

层饼式与标 Pf 的明确留空，继而 MCT (Levi) 的概念和命题。

- r1c1：$f\in M^+(E)$，$(0,\infty)$ 上的测度；$\int_E fdm=\int_0^\infty m(E[f>t])\,dt$，旁题「层饼原理」。Pf 后留白，接「由这个 Prop 还能推出 Markov……」。
- r1c2：测度记作 $\lambda$，其前像 6/L；长式右 $m\times\lambda(\operatorname{Hypo}(f))$，中间手写括号与 $dt$ 相接；Markov 不等式尾。
- r2c1：MCT (Levi)，「设 $f_n$ 关于 n 单调逐点收敛」，后「考虑 $f_n,f$」，(1) $\exists$ 子列收敛，(2) 有任意子列及再子列收敛字样；(3) 下跨。
- r2c2：接「积分极限交换次序」与 (3) 的 $f$ 尾，其余白。
- r3c1：承 (2)，(3) 意近任意子列都有再子列收敛于 f；Prop $f_n,f\in M^+(E)$，(1) $f_n\le f,\ \forall n\in\mathbb N^+$，(2) 任意子列均有子子列 a.e. 于 f，末 $\lim\int_Ef_ndx=\int_Ef dx$。
- r3c2：(3) 的 f、命题「且满足」、(2) 的「于 f」三处续笔。之后右下白。

## p0007

单调序列的等价与推论、$(1-\varepsilon)$ 技巧、测度收敛版定理。

- r1c1：「若 $f_n$ 关于 $n$ ↑，下述等价」；(1) $f_n\to f$ a.e.；(2) 行前仍有 $f_n\to f$，后写任意子列的子列近义与再次箭头；(3) $g:=\sup_n f_n\to f$ a.e.，是箭头，无迭代下标。
- r1c2：「等价」尾、(2) 的 $\to f$ a.e.，和 Cor 的 $f_n\to f$ a.e. 于 E。
- r2c1：Cor 条件 $f_n\uparrow$ 且 $f_n\xrightarrow m f$。下有「得到真的点态收敛……」与开头形似 Kiere/Here 的旁记。$\sup_{n\in\mathbb N^+}\{1-1/n\}=1$，$a_n$ 波线标注。底缘入 lemma。
- r2c2：Cor 结果续，$(1-\varepsilon)$「极限思想」尾；lemma $a\ge\lambda b,\forall\lambda\in(0,1)$，则 $a\ge b$。
- r3c1：Th $f_n,f\in M^+(E)$、(1) $f_n\le f$「逐点」、(2) 任意子列的子子列 a.e. 收敛于 f，结论积分极限。右积分未见域下标。
- r3c2：(2) 右括号「没有说 $f_n\to f$」，结论末 $dx$，右下空白。接次页证明。

## p0008

前页积分定理的 limsup/liminf、阈值集与数列判据；末句固定点跨页。

- r1c1：Pf (1) 对各 n 的积分上界，「从而」$\limsup_n\int f_n dx\le\int_Ef dx$，「下证」向 liminf 的另一个方向。
- r1c2：接 $\forall n\in\mathbb N^+$、上界尾及反向式。反向 $\liminf$ 后的 $\int_Ef dx$ 无 n 的迹象，下面实质证明改看 $f_n$。
- r2c1：$\forall\varphi\in S_f^+(E)$，$\varphi=\sum_{i=1}^{\ell}c_i\chi_{E_i}$。对 $\alpha\in(0,1)$ 考虑 $E_{n,i}=E[f_n\ge\alpha\varphi]\cap E_i=E[f_n\ge\alpha c_i]\cap E_i$。可测一行带括注，继而欲证 $\lim m(E_{n,i})=m(E_i)$。
- r2c2：求和和阈值式右尾、括注近「这个定理和前面……基础……改变」，中间草写。末端编号近 $\forall i\in\ell$。
- r3c1：数列 lemma $\{a_n\}\subset[0,+\infty)$（原末端形似右圆括号），$a_n\to a$ iff 每个子列都有趋于 a 的子子列。任取 $f_{n_k}$ 后取 $f_{n_{k_j}}\to f$ a.e.，引入零测集 N；「任选 $x\in E_i\setminus N$」。
- r3c2：lemma 子子列及目标 a，随后 a.e. 于 E；N 外逐点且 $E\setminus N=\bigcup_{i=1}^\ell(E_i\setminus N)$。右下白。

## p0009

继续选点和取尾交。实画矩形框加双斜线指示 $G_j$；挤压跨 p0010。

- r1c1：$x\in E_i\setminus N$ 有 $f(x)\ge c_i$，$c_i>0$ 时 $f(x)>\alpha c_i$ 对 $\alpha\in(0,1)$。由 (2) 取 $j(x)$，先严格号再非严格号。末「若 $c_i=0$ 也成立」。
- r1c2：上方空，自 $\alpha\in(0,1)$ 的末端至阈值两行 $\forall j\ge j(x)$。严格式下标似 $f_{n_k}$，非严格式较明确添了 j。
- r2c1：先写 $x\in\bigcup_{j=1}^\infty\bigcap_{n\ge j} E_{\ldots,i}$（E 样索引有多续笔），继而 $E_i\setminus N\subset\bigcup_jG_j$, $G_j\subset E_i$，完整包含链与测度链左段。
- r2c2：双斜线与 $G_j$ 标签，框只围尾交项，右有「因为 $E_{\ldots}\subset E_i$」。结合前页和后式，尾交恢复作 $\bigcap_{n\ge j}E_{n_{k_n},i}$，原下标 n/k/n/i 互有异体。测度链末 $\le m(E_i)$。
- r3c1：「N 是零测集」，$\lim_{j\to\infty}m(G_{i,j})=m(E_i)$；$G_{i,j}\subset E_{n_{k_j}}\subset E_i$ 及测度夹逼。夹逼号两处像单弧 <，原集合可能取等，数学需 $\le$。
- r3c2：接 $m(E_i)$、$E_i$ 和夹逼终项，$G_j$ 到 $G_{i,j}$ 为同页切记。次页取 $j\to\infty$。

## p0010

收束阈值论证，接 Levi 推论及单调情形依测度／几乎处处关系。

- r1c1：令 $j\to\infty$ 由 m 夹逼得到 $\lim m(E_{n_{k_j},i})=m(E_i)$。令 $E_n=\bigcup_{i=1}^{\ell}E_{n,i}\subset\bigcup_{i=1}^\ell E_i=E$；长式开始 $\int_E f_n\ge\int_{E_n}f_n$。
- r1c2：$\sum\int_{E_{n,i}}f dx\ge\sum_{i=1}^{\ell}\int_{E_{n,i}}\alpha c_i dx$，中间 f 写法无 n，右下为 $\alpha\sum_i c_i m(E_{n,i})$。
- r2c1：$n\to\infty$ 写在等号上，接 $\alpha\int_E\varphi dx$。$\liminf\int_Ef_n\ge\alpha\int_E\varphi$，再 $\liminf\int_Ef_n\ge\int_E\varphi$，「对 $\varphi$ 取上确界即可」。
- r2c2：上方有限和末项及中部两个 $dx$ 尾笔；其余白。
- r3c1：「由该结果可证 Levi 收敛定理」，$f_n$ 对 n ↑、非负可测、求和积分交换；若 $f_n\xrightarrow mf$ 可得积分极限；末「因为 $f_n$ 单调」。
- r3c2：接「求和积分交换」、$\lim\int_E f_n=\int_E f$ 尾、$\Longleftrightarrow f_n\xrightarrow{\mathrm{ae}}f$，下面白。

## p0011

重述简单积分与一般定义、线性和逐项积分。末有部分和证明提示。

- r1c1：「这个结果说明用简单……积分定义一般积分的定义」；证明「非负可测的线性性质」，$\int_E(af+bg)=a\int_E f+b\int_Eg$，下缘接 Pf。
- r1c2：首句右尾及 $b\int_Eg$；未见额外系数条件。
- r2c1：Pf $f,g$ 对应 $\{\varphi_n\},\{\psi_n\}\subset S^+(E)$，各趋 f、g；又写逐点 lim 和两条升箭。长式自 $\int_E(a\varphi_n+b\psi_n)$ 起。第二个 lim 后读 $\psi(x)$，未见 n。
- r2c2：接 $S^+(E)$、第二极限等式的 g（未见 $(x)$）、及长等式末 $b\int_E\psi_n$。
- r3c1：近似式纵箭指 $\int_E(af+bg)$。Th.「逐项可积」$f_n\in M^+$；$\int\sum f_n(x)dx=\sum\int_E f_n dx$；末行「用部分和即可」。左积分未标域。
- r3c2：上缘 $\psi_n$ 项及底式右 $f_n dx$，其余白。

## p0012

仅上缘有原问题「但为什么我会希望有有符号收敛呢？」和实画的星状交叉环。

- r1c1：自「但为什么」至「有有符号收……」，两个「有」各有独立笔迹。
- r1c2：接「收敛呢？」和星形圈，右边与下方无文字。
- r2c1：白，无向下箭头。
- r2c2：白，右边无旁注。
- r3c1：白，未写答案。
- r3c2：白，无页末标注。

## p0013

全页及六区分别查看，未见淡笔、文字、框、页码或上页续语。

- r1c1：左上白，无题头。
- r1c2：右上白，无上页星形或续字。
- r2c1：左中白。
- r2c2：右中白。
- r3c1：左下白。
- r3c2：右下白。终页空白按物理页来源记录。

## 定向回图与数学核对重点

原 PDF 在工作区 ra13-final11-crops 以 800 dpi 重渲染，p1 三小区及 p3 两族为 1200 dpi。以下坐标相对于 1150 × 1627 的整页显示框，顺序为 x0、y0、x1、y1。实际查看了各 crop 的等比显示版。

| 页 | 定位 | 可复查观察 |
| --- | --- | --- |
| 1 | 01-hypo [70,265,620,520]、01-sums [115,645,575,875]、01-functional [150,1190,775,1515] | Hypo 比较号，首和 $m_i$，中和 $A_j\cap E$，句末 $Z/J$ 与下界 0。 |
| 2 | 02-pencil [60,630,1145,761] | 差式括号只围 $g-f$，边批明确提无穷。 |
| 3 | 03-lines [50,142,675,950]、03-families [190,1237,775,1460] | 历史短句的「有界时」候选，两个族的 A/E 及 $\varphi/\psi$ 笔迹。 |
| 4 | 04-upper [155,145,1068,454]、04-markov [85,1175,740,1560] | $\widetilde\varphi$ 与帽 g，a.e. 等号右边 A，Markov 积分下方短 c 形。 |
| 5 | 05-markov [62,135,733,690]、05-example [26,1170,859,1560] | Markov 证首无乘 c，阈值第二短笔，计数例的无穷笔和页末短句。 |
| 6 | 06-counter [45,897,622,1158] | 三项「子列」「任意」「收敛」，第 (2) 草写用字仍须谨慎。 |
| 7 | 07-comments [54,155,695,924] | 多处箭头、两条 Cor 下旁记。 |
| 8 | 08-caption [105,782,945,1035] | 两阈值均 ≥ 形，括注有实际笔迹。 |
| 9 | 09-box [107,545,922,790]、09-squeeze [209,1257,797,1552] | 尾交的框、双斜线、$G_{i,j}$ 和下标简略，测度比较形似 <。 |
| 10 | 10-sum [90,150,1065,706] | 分块积分内只有 f，同一行前两项明写 $f_n$。 |
| 11 | 11-last [55,1270,661,1567] | 「逐项可积」「用部分和即可」，首积分下缺域标。 |
| 12 | 12-last [66,145,761,234] | 两个「有」、问号和交叉环星状。 |

成稿反查应核对简单积分良定义与非负函数逼近；无限测度时避免无穷差；Markov 比较式用 $c\chi_{\{f\ge c\}}$；有限积分只推出 a.e. 有限；计数测度整空间上 $f\equiv1$ 的积分为 ∞ 而每点有限；依测度与趋于同一 f 的子子列判据；测度挤压及 $c_i=0$ 时 $0\cdot\infty=0$；非负线性的系数、部分和以及有符号函数的可积控制。
