# RA13 · final-04 原图独立读稿

任务线程 /root/ra13_review_04，角色 REVIEW，首次参与 RA13。阶段一仅实际读取原件、原件派生图像、工作合同及合成结构自检结果。协调者派发快照 9f79efc1f53b8a285a88da2026a35a7405462c83fa63d5e3dd839c8a56e1ab32。原 PDF 实测 SHA-256 为 59ef522d79b807cf8cb259856dcc556963b4dc72aca7fea1dd1d4e9b271297fd。整页证据 pages/pNNNN.png；每页先打开独立整页视图，再逐行打开原六区的机械左右拼图（左 c1、右 c2，工具轨迹 /workspace/scratch/1adc8ec08f93/ra13-review-visuals/pNNNN-{whole,row1,row2,row3}.png）。源区域为 regions/pNNNN-rRcC.png。分区记录中的边缘重复属同一笔迹。

## p0001

整页从“勒贝格积分”到唯一性的命题；无正式图，右缘多为空。积分在可测子集上的定义横跨中部，下一页承接这一积分的性质。

- r1c1 从标题、$f\in S^+(E)$ 到积分定义 $\int_E f\,dx=\sum_{i=1}^{\ell} c_i m_i(E_i)$（$m$ 后靠右短笔需回看）；还见 $\operatorname{Hypo}(f)=\{(x,t);t\le f(x)\}$ 起至结括号贴中线。底缘“可测”属下一行。
- r1c2 高处空白，靠左仅见 Hypo 的 $f(x)\}$，下缘有子集积分式上方笔画，与 r2c2 连续。
- r2c1 从“设 $A\subset E$”且包含号加注“可测”到 $A=A\cap E=\bigcup^\ell(A\cap E_j)$、积分求和及 $eg\ \int_{[0,1]}D=0$；求和的测度自变量有像 $A_j\cap E$ 的笔画，区别上行的 $A\cap E_j$。下缘开始可列线性语句。
- r2c2 横跨行开头见“积分”及 $\int_A f\,dx=\int_A f|_A\,dx$，下接可列线性一行的后半。公式之间与右边普通留白。
- r3c1 从 $f\in S^+(E)$ 的可列线性语句，到 $\mathcal I:S^+(E)\to\mathbb R$ 的“满足”、条件 (1) 正线性、(2) 此处字母近 $J(\chi_E)=m(E)$，以及 $\mathcal I(f)$ 求和。底边留空，和右侧“唯一的形式”合读。
- r3c2 从“可列线性运算也成立”到“满足”“唯一的形式”。中部空白对应两项条件均写在左侧。

## p0002

整页由不交并可加、单调性的两条路线转到递增集合命题和可测非负函数积分的一个初拟定义。第二路线伸到右缘，末两个公式保留未完成和原笔重复。

- r1c1 从 $E=A\dot\cup B$、$\int_E f\,dx=\int_A f+\int_B f$，到 $E_i=(A\cap E_i)\dot\cup(B\cap E_i)$ 及 $f,g\in S^+(E)$；判读“由/若”后半接右区。
- r1c2 顶部及右边空；有分割式右括号，以及 $f\le g$ 则 $\int_E f\le\int_E g$ 的条件和结论。
- r2c1 从 ①“细分化简相推”附近字形到 ② $\int_E g-\int_E f=\int_E((g-f)+f)-\int_E f$；其后“设 $E_n$ 是递增系列”、孤立 $\lim E_n$ 和末尾带第二个等号的 $\int_E f\,dx=\lim_{n\to\infty}\int_{E_n}f\,dx=$。
- r2c2 顶缘承单调性，主要是 ② 的式尾及“算术化和无穷的情形”一类字形，右侧几乎贴边；中下区空白，与 r2c1 的递增集合左排相应。
- r3c1 承尾等号，见“但黎曼积分并没有这种性质”；另起 $\forall f\in M^+(E)\ \exists\{\varphi_n\}\subset S^+(E)$ 及 $\lim\varphi_n(x)=f(x)\ \forall x\in E$，然后手写“定义为”和积分极限。
- r3c2 “性质”、$S^+(E)\ \mathrm{s.t.}$ 和两行公式右端；底式视觉上有 $dx)dx$ 两次微分符号。右侧纸面空白。下一页先指出该定义需验证良定义。

## p0003

整页顺序为良定义、Levi-MCT、上确界定义、限制积分、示性函数命题与两类下方简单函数。页尾证明跨 p0004，尾行有记号混用。

- r1c1 从“需证明定义是良定义”及“所以要 Levi-MCT”到“给定 $f\in M^+(E)$ 定义 $S_f($”，以及积分上确界的上半；上、左边留白。
- r1c2 主要有 $S_f(E)=\{\varphi\in S^+(E),\varphi\le f\}$，积分末笔在左缘；上半空白。
- r2c1 承 $\sup_{\varphi\in S_f(E)}\int_E\varphi dx$，下见“由这种定义是等价的”“Lebegue: $f$ 有了两种积分”、$A\subset E$ 可测的限制式和下一条命题的开头。
- r2c2 从上式末笔到“积分”的末字与句点，其余为空白，限制式完整留在左区。
- r3c1 从 $A\subset E$ 到 $\int_A f\,dx=\int_E f\chi_A\,dx$、$S_{f|_A}(A)=\{\varphi\in S^+(A)$、$S_{f\chi_A}(A)=\{\varphi\in S^+(E)$ 等左半。左低部结束后是普通页脚白边。
- r3c2 仅两个集合定义尾端。第一行读 $\varphi\le f|_A$；后一行不等式左端草写像 $\varphi$ 或 $u$，$f\chi_A$ 清楚，左半的 $(A)$ 与右端 $S^+(E)$ 存在视觉可查的不协调。

## p0004

整页先以分段零延拓收拢 p0003 的证明，再写推论，转入非负可测积分性质 (1)–(5)。Markov 论证接 p0005 页首。

- r1c1 从“给 $\varphi\in S^+(A)$ 定义”起，旁有 $\bar g:=\to$ 后一组近“把/扩”的墨迹；两分支 $\hat\varphi(x)=\varphi(x)$（$x\in A$），$0$（$x\in E/A$）。继见 $\hat\varphi\in S^+(E)$ 且 $\varphi\le f|_A$、推论开头。
- r1c2 开始是定义尾笔；较低处有 $\forall x\in A\Leftrightarrow\hat\varphi\le f\chi_A\,(\forall x\in E)$ 与子集积分不等式右半，其他为白边。
- r2c1 承推论 $\int_E f\,dx\ge\int_A f\,dx$，标题“性质”，$f\in M^+(E)$，(1) $m(E)=0\Rightarrow\int_E f=0$，(2) $f\le g\Rightarrow\int_E f\le\int_E g$，下缘到 (3)。
- r2c2 顶缘有推论的 $\forall f\in M^+(E)$，底缘有 (3) 等号右端，正中留白。
- r3c1 (3) $E=A\dot\cup B$ 及可加性；(4) $f\le g$ a.e. 于 $E$ 和 Cor $f=g$ a.e. 于 $E$；(5) 标题 Markov、$c>0$、$m(E(f\ge c))\le (1/c)\int f\,dx$ 的左半。集合条件的 $\ge$ 有实际两笔。
- r3c2 依次见 $\int_Af+\int_Bf$、$\le\int_Eg$、$=\int_Eg$、Markov 右端的 $f\,dx$。右下留白，Markov 的论证提示在下一页。

## p0005

整页上半接 Markov、性质 (6)(7)，中后疏开后是完备性练习与自然数上无限测度反例。空行分隔两段。

- r1c1 页首有 $f\ge(\chi_{E(f\ldots)})$ 及“中有可测性”附近墨迹，记号中未见系数 $c$；随后有限积分推出 a.e. 有限，及 $E(f=+\infty)=\bigcap_{n=1}^\infty E(f\ge n)$；下缘到 (7)。
- r1c2 各行在左缘依次为“可测性”末字、“on E 有限”、“a.e. 于 E”，行间及右边为空白。
- r2c1 从 $\int_E f\,dx=0\Leftrightarrow f=0$ a.e. 于 $E$ 到 $\Rightarrow E(f\ne0)=\bigcup^\infty_{n=1}E(f\ge1/n)$ 可测；留空后见 Ex $(X,\mathcal M,m)$ 下证等价、(1) $X$ 完备与 (2) 的开头。
- r2c2 只有 (7) 末端、“可测”末字及底边练习的“则 $g$ 可测”。中间空白对应全页换题。
- r3c1 从 (2) 的 $f=g$ a.e. 于 $X$、$f$ 可测，到“在无限测度这下的积分性质不是完备的”附近原字，接 $f:\mathbb N\to\mathbb R^1$ 映射 $x\mapsto f(x)=1$，下一行另写一个 $f(x)$ 后像 $=0$ 再接 a.e.，页尾“在证明题上可以说任意”附近墨迹。
- r3c2 只见“可测”“性质不是完备的”尾段和 $\mathbb N$ 的边缘。此处页边空白，无图。反例所要对照的几类 MCT 失效在下一页展开。

## p0006

首行推广到乘积测度，层蛋糕等号中有重复的 $dt$，原有 pf 但无证明行；中、下部为 Levi 单调收敛及必须考虑的条件。

- r1c1 从 Prop、$f\in M^+(E)$、$(0,\infty)$ 上的测度 $\lambda$ 开头到 $\int_E f\,dm=\int_0^\infty m(E(f>t)\,dt$ 的左部，接“层饼原理”“pf:”，底缘 Markov 推论回指。
- r1c2 顶有“上的度记为 $\lambda$”后段；等式右部肉眼见 $dt ) dt ) = m\times \lambda(\operatorname{Hypo}(f))$。pf 的同一水平及下方右侧无证明文字，直到底缘“Markov 不等式”尾部。
- r2c1 从“由这个 prop 可以推 Markov 不等式”转 MCT (Levi)、“设 $f_n$ 关于 $n$ 极限收敛，⇒ 积分极限交换顺序”附近字形；“考虑 $f_n,f$”与 (1) $f_n\ge0$ 的条件，(2) $f_n$ 为单调放宽条件，底端见 (3)。
- r2c2 从“Markov 不等式”末尾到“积分极限交换顺序”、低处孤立 $f$ 尾笔，纸面其余为空。
- r3c1 承 (2) 单调；(3) $f_n$ 为逐点收敛至 $f$ 的条件；Prop 设 $f_n$ 与 $f$ 属于 $M^+(E)$ 且满足 (1) $f_n\le f$ 对任意 $n\in\mathbb N^+$，(2) $f_n$ 不必单调而逐点趋于 $f$ a.e.，结 $\lim\int_E f_n=\int_E f$。需保留原命题表达，并用反例检查缺少可积主控的情形。
- r3c2 仅有条件 (3) 的 $f$、标题“满足”和 a.e. 于 $f$ 的尾段，下半空白。证明跨 p0007。

## p0007

整页先处理单调序列的三种收敛表述与依测度收敛推论，再写 $1-1/n$ 的引理和 p0006 命题的重述。证明见后页。

- r1c1 从“若 $f_n$ 对 $n$ ↑，下述等价”到 (1) $f_n\to f$ a.e.、(2) “任意子列…子列”到 $f$ a.e.、(3) $g:=\sup_n f_n\to f$ a.e.，原式使用箭头；最下开 Cor。
- r1c2 只有“等价”末字、(2) 尾“$f$ a.e.”以及 Cor 尾，右上空白。
- r2c1 上接 Cor 的 $f_n\uparrow$ 和 $f_n\xrightarrow{m} f$；两行旁注较接近“有过多有用之处”及“Riesz 定理加强版”；中部 $\sup_{n\in\mathbb N^+}\{1-1/n\}=1$，手写下括标 $a_n$，箭头指 $(1-\alpha)$ 线索；下见 lemma 的 $a,b\in[0,\infty]$。
- r2c2 顶有 Cor 尾 $f_n\to f$ a.e. 于 $E$；中有“极限思想”尾；下接 $a\ge\lambda b$、$\forall\lambda\in(0,1)$、则 $a\ge b$，右边宽白。
- r3c1 从 Th $f_n,f\in M^+(E)$，到 (1) $f_n\le f$ 逐点、(2) 子列的子子列 a.e. 收敛于 $f$，及 $\int_E f\,dx=\lim_{n\to\infty}\int f_n\,dx$。
- r3c2 主要是 (2) 尾和括注“没有说 $f_n\to f$”，以及末积分的 $dx$ 残笔，底部一般留白。

## p0008

整页为 p0007 下方命题证明，先上下极限夹逼，再用简单函数及任意子列抽取。原图有重写测度连续性思路，需保留；具体 $x\in E_i\setminus N$ 的论证续 p0009。

- r1c1 从 pf (1) $\int_E f_n\le\int_E f$ 到“从而”给 $\limsup$ 上界，“下证” $\int_E f\le\liminf\int_E f$（末被积函数手写像 $f$，未见 $n$）。
- r1c2 依次见 $\forall n\in\mathbb N^+$、$\limsup$ 及 $\liminf$ 的积分式右端，帖左；其余空白，底部下一区求和符号顶笔。
- r2c1 从 $\forall\varphi\in S_f^+(E)$、$\varphi=\sum c_i\chi_{E_i}$，任意 $\alpha\in(0,1)$，到 $E_{n,i}=E[f_n\ge\alpha\varphi]\cap E_i=E[f_n\ge\alpha c_i]\cap E_i$，以及“由其刻画可知”括注开头、$\lim m(E_{n,i})=m(E_i)$。
- r2c2 有 $\ell$ 与 $c_i\chi_{E_i}$、集合式最后一交、括注“对于定理极限的性质的改变”附近连笔及 $\forall i\in\overline\ell$，其余空白。
- r3c1 从实数序列引理 $\{a_n\}\subset[0,+\infty]$ 及任取子列再抽子列的条件，到取 $f_{n_k}$ 后取 $f_{n_{k_j}}\to f$ a.e.、存在零测集 $N$，末行“仅取 $x\in E_i/N$”。
- r3c2 引理后半 $a_{n_k}$ 有 $a_{n_{k_j}}\to a$ 的末字草写像 $g$；下面为 $f_{n_{k_j}}\to f$ a.e. 于 $E$ 和 $E\setminus N=\bigcup_{i=1}^{\ell}(E_i\setminus N)$。最底空白。

## p0009

整页从逐点阈值推进到尾交的矩形框及测度夹逼。框跨两列，有两斜连笔标 $G_j$。不存在独立图形。测度限转入 p0010。

- r1c1 从 $\forall x\in E_i\setminus N,\ f(x)\ge c_i$，$c_i>0$ 则 $f(x)>\alpha c_i$，由 (2) 和收敛取得 $j(x)$，于是 $f_{n_{k_j}}(x)\ge\alpha c_i$ 对足够大 $j$，下接 $c_i=0$ 也成立。
- r1c2 见 $\alpha\in(0,1)$ 的尾笔、$f_{n_k}(x)>\alpha c_i$ 和 $\forall j\ge j(x)$ 的两次行尾，其余右边空白。
- r2c1 承零值处理、$x\in\bigcup_j\bigcap_{r\ge j}E_{n_{k_r},i}$，继 $E_i\setminus N\subset\bigcup_j\boxed{\bigcap_{n\ge j}E_{n_{k_n},i}}$，再到 $G_j\subset E_i$、$E_i\setminus N\subset\bigcup_jG_j\subset E_i$、测度比较。矩形左框和两个斜笔与 r2c2 相连。
- r2c2 有 $G_j$ 标注、双斜笔、框尾、“因为 $E_{kn_r}\subset E_i$”附近下标原笔、集合夹逼的 $E_i$ 断笔与测度末端。右侧空白。
- r3c1 承测度比较，写“$N$ 是零测集”、$\lim_jm(G_{i,j})=m(E_i)$、因为 $G_{i,j}\subset E_{n_{k_j}}\subset E_i$，最后测度量夹逼；部份下标在旁式漏 $i$。
- r3c2 依次为测度比较末端、$m(E_i)$、$E_i$ 及最后 $m(E_i)$。最后一行用近集合包含的尖括号比较实数测度，需按非严格比较校验。右下留白。

## p0010

整页先补完阈值集合证明，再回扣 Levi 及依测度版本。上式有跨栏求和，左、中、右的笔序通过等号连起来。末尾原双箭头需核查前提。

- r1c1 由 p0009 夹逼令 $j\to\infty$、$\lim_jm(E_{n_{k_j},i})=m(E_i)$，令 $F_n=\bigcup_iE_{n,i}\subset\bigcup_iE_i=E$，接全域积分与 $F_n$ 上积分的比较。
- r1c2 上部留白，下端接 $\sum_i\int_{E_{n,i}} f\,dx\ge\sum_i\int_{E_{n,i}}\alpha c_i\,dx$；中间求和的被积函数像 $f$，无明确 $n$。右下有下行求和起笔。
- r2c1 承前公式，写 $n\to\infty$ 后为 $\alpha\int_E\varphi\,dx$，随后两个 $\liminf$ 下界，分别带和不带 $\alpha$；“对 $\varphi$ 取上确界即可”。
- r2c2 只有前式尾端、$\alpha\sum_i c_i m(E_{n,i})$ 和两个积分的 $dx$ 尾笔，右下基本空白。
- r3c1 从“由该结果可得 Levi 收敛定理”到 $f_n$ 对 $n$ ↑、“教材可测集合的积分极限”附近字形；$f_n\xrightarrow{m}f$ 也可以得到积分极限同值；最后写“因为 $f_n$ 单调 + $f_n\xrightarrow{m}f$”。
- r3c2 见“定理”“积分极限”尾部、积分等式右端及 $\Leftrightarrow f_n\xrightarrow{\mathrm{a.e.}} f$。右边为空。p0011 转非负积分线性。

## p0011

整页提示习题课从简单积分推广到一般积分，接着线性证明与逐项积分定理。证明有手画下降箭头，末句换页承接。

- r1c1 从课程提示含“习题课用简单…”及另行“定义”，到“证明：积分的线性性质”和 $\int_E (af+bg)=a\int_E f+b\int_Eg$ 的左部。
- r1c2 从“简单函数积分定义一般积分的”后半到式尾 $b\int_Eg$。上右空白，底部为下一行简单函数类的顶笔。
- r2c1 从 pf，$f,g$ 有 $\{\varphi_n\},\{\psi_n\}\subset S^+(E)$，到 $\varphi_n\to f,\psi_n\to g$、逐点式及两个 ↑，再现 $\int_E(a\varphi_n+b\psi_n)=a\int_E\varphi_n+b\int_E\psi_n$。
- r2c2 只有 $S^+(E)$、$g$、$b\int_E\psi_n$ 的右端，其他为空白。
- r3c1 顶承线性式，双笔箭头向下指 $\int_E(af+bg)$。之后 “Th. 逐项可积 设 $f_n\in M^+$”，$\int\sum f_n(x)\,dx=\sum\int_E f_n\,dx$，及“用部分和即可”。
- r3c2 有上一线性式及逐项积分 $f_n\,dx$ 的尾端；右侧空白。末句和 p0012 顶行相邻。

## p0012

整页唯一内容在上部，“但为什么我贡献还有所何收敛呢？”附近的疑问手写，末随闭合环及内部交叉线的小记号。下方为空白，书写形式像紧跟 p0011 的追问。

- r1c1 见自“但为什么”至“所谓何收”前后的笔迹；上、左、下无第二行。
- r1c2 从“收敛呢？”附近尾字到小记号，边界和下方空白。
- r2c1 左半由上一行图下到中部均空白。
- r2c2 右半同一高度无跨过来的续行或标记。
- r3c1 左下及底边无字、无图。
- r3c2 右下及底边无字、无图。没有跨 p0013 的墨迹。

## p0013

整页无字，无标题，无图形。顶、中、底及左右边缘都已用整页和独立区域各检查一次。

- r1c1 左上与左纸边空白。
- r1c2 右上至右纸边空白。
- r2c1 左中空白。
- r2c2 右中空白，无前页追问续行。
- r3c1 左下无页脚。
- r3c2 右下无符号或续页标记。此为末页自然空白。

阶段一覆盖 13/13 整页、78/78 默认区域；对 p0001、p0005、p0012 的紧缩/疑难墨迹另作原件放大复查。

### 720 dpi 定向回看

以下框为源 PDF 的点坐标，派生图临时路径 /workspace/scratch/1adc8ec08f93/ra13-final-04-crops/。显示后再逐笔比较：

- p0001-definition (160.65,147.35,303.45,202.08)：$m$ 旁确有小写 $i$ 的两笔，括号内符号 $E$ 的下标紧缩。保真层保留 $m_i$、学习层用同一个固定测度 $m$；唯一性末行再次只写 $m(E_i)$，所以前后两处不能视作两类不同的测度。
- p0001-sum (101.15,378.90,297.50,446.26)：求和行的确较像 $A_j\cap E$，$A$ 后与 $c_j$ 的下标笔形相近，上行的 $A\cap E_j$ 可提供数学纠正。把 $E$ 按 $E_j$ 分块后，$\int_Af$ 的第 $j$ 项只可能在 $A\cap E_j$ 计重，亦可反验用 $A_j=A\cap E_j$ 为另一篇幅较短的规范。
- p0005-markov (59.50,67.36,339.15,122.09)：$\chi$ 左侧紧接括号，无独立系数 $c$。$f$ 后及集合阈值中的符号均为同形的大于或等于；常数 $c>0$ 时应有 $f\ge c\chi_{\{f\ge c\}}$，原笔不能对 $0<c<1$ 通用，例如一点上 $f=c=1/2$。末词近“中有可测性”，具体中文继续以相邻文字核验。
- p0005-example (71.40,656.76,297.50,749.38)：第二行的 $f(x)=1$ 明确，末行确有 $f(x)=1$ 又重写，以及 $f(x)$ 后的圈状笔墨，草写紧挨 a.e.。不宜从数学背景强行直判其含义。序列 $\chi_{\{n,n+1,\dots\}}$ 只宜作为对同一无限测度讲题的补例，若原笔未见该序列。
- p0012-question-left (24.99,67.36,255.85,120.41) 和 p0012-question-right (196.35,67.36,392.70,128.83)：前“但为什么我”与末“和收敛呢？”较强，中间重连笔可支持“部分和”这一数学对象（前页确有“用部分和即可”），但不能由前页反推每个中文笔画。末端确为独立相交交叉笔构成的小符号。
