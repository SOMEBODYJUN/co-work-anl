# 由同一个二维支撑式导出的四种迭代界

暂定 PL-1 至 PL-3 为候选，均在有限维实欧氏空间。PL-1 给四种更新的共同计算。PL-2 取惯性 PPA 的两条物理方向，给出保留交叉项的亏损门槛。PL-3 在三维单位球面上分离同一势的证书。这里的严格比较限于明确写出的证书族。

<a id="pl1"></a>
## PL-1　一步与记忆项

取 \(\rho\ge0\)。设非空闭集 \(S\subseteq\operatorname{zer}F\)，\(D(x)=d_S^2(x)\)。记 \(p\in P_S(x)\)，\(g\in F(y)\)，\(w=x-y\)。在下述每一步中，须有**同一个** \(p\) 满足
\[
 \langle g,y-p\rangle\ge-\rho\|g\|^2.\tag{W}
\]
单锚条件只保证可取 \(S=\{x_*\}\)。若想用更大的零集，须另证 (W) 对某个当步最近锚成立，或对该集所有锚成立。一般的转接需付 \(\langle g,p-x_*\rangle\) 这项，直接由 \(y-p=(y-x_*)-(p-x_*)\) 看到。

取 \(V=[d,g],\ h=(b,-s)^\top,\ b\ge0,s>0,\ x^+=x+Vh\)。在包含 \(0,h\) 的凸窗上设
\[
 H(t)+t^\top Kt=D(x+Vt)-\|Vt\|^2+t^\top Kt
 \quad\text{凹},\qquad K\succeq0.
\]
则任何实值记忆项 \(B\) 都满足
\[
 \boxed{\ \Delta(D+B)\le bA-2s\langle w,g\rangle+2s\rho\|g\|^2
             +\|Vh\|^2-h^\top Kh+\Delta B.\ }\tag{1}
\]
这里 \(A=2\langle x-p,d\rangle\)。有两种可直接代入的读法。
\[
\begin{array}{ll}
 d=x-x^- & A\le D(x)-D(x^-)+\|d\|^2-K_{11}
          \quad(-e_1\text{ 也在窗内}),\\
 d=u-x   & A=\|u-p\|^2-D(x)-\|d\|^2 .
\end{array}\tag{2}
\]
证明只需用同一锚 \(p\) 在 \(x+\epsilon Vt\) 估距，利用凹函数的割线斜率随 \(\epsilon>0\) 非增，令 \(\epsilon\downarrow0\)，得到
\[
 D(x+Vt)\le D(x)+2\langle x-p,Vt\rangle+\|Vt\|^2-t^\top Kt.
\]
取 \(t=h,-e_1\) 并代入 (W) 即得。此证法允许多投影、秩亏、退化窗和零距离。只有窗内方向受控。下表中每行只切换 \((d,w,b,s,B)\) 和相应的记忆差估计。显式两行假设全域单值、原算子为 \(L\)-Lipschitz，预先把算子换为 \(F/L\)，其 Lipschitz 常数至多 1，(W) 的 \(\rho\) 同步乘 \(L>0\)。

| 更新 | \(d\) | \(w\) | \(b,s\) | \(B\) |
|---|---|---|---|---|
| EG+ | \(F(x)\) | \(a d\) | \(0,s\) | \(0\) |
| OGDA+ | 上次 \(g\) | \(a d\) | \(0,s\) | \(a\|g-d\|^2\) |
| 惯性 PPA | \(x-x^-\) | \(\lambda g-\beta d\) | \(\beta,\lambda\) | \(-\beta D(x^-)+c\|d\|^2\) |
| Halpern 锚定松弛 PPA | \(u-x\) | \(\lambda g\) | \(b,(1-b)\alpha\lambda\) | \(0\) |

假设每个被调用的图点存在，局部版本逐个前缀要求上述条件。若在某个状态域上每个状态都有合法输出，且每个允许输出均保持状态域，则可对全部初值及全部允许轨道归纳使用。设 \(E=D+B\ge0\)，(1) 的右端不超过 \(-\gamma\|g\|^2\)，\(\gamma>0\)，则
\[
 \min_{0\le j<N}r_F(y_j)^2\le \frac1N\sum_{j<N}\|g_j\|^2\le\frac{E_0}{N\gamma},
 \qquad r_F(y)=\inf_{v\in F(y)}\|v\|.
\]
显式归一化的结论还原到原算子时，残差平方乘 \(L^2\)。沿无限轨道 \(g_j\to0\)，若全图闭则 \(y_j\) 的聚点为零点。仅有均值估计不能换成同速率末点估计。

### 显式两行

**EG+。** 取 \(0<a\le1\)。由 \(\|g-d\|\le a\|d\|\) 和 \(\|g\|\le(1+a)\|d\|\) 得
\(2\langle d,g\rangle\ge\|g\|^2+(1-a^2)\|d\|^2\ge 2\|g\|^2/(1+a)\)。
故 (1) 给出下降量至少
\[
 s[2a/(1+a)-2\rho-s]\|g\|^2+s^2 K_{22}.\tag{3}
\]
取 \(K=0,\ s=a\bar\alpha\)。用较弱的 \(2a/(1+a)\ge a\) 即得
\(a^2\bar\alpha(1-2\rho/a-\bar\alpha)\)。这对应 [Pethick 等，ICLR 2022，Corollary 3.2，式 (3.3)](https://openreview.net/pdf/2b1d67d765bf24cb72760db6f0bcaff4cefc8032.pdf) 的无约束 \(A=0\) 特例，原文 \(\gamma=a/L,\ \delta=\rho_{\rm paper}=-\rho/L\)，其残差为 \(\gamma\|F_{\rm orig}(y)\|\)。正系数允许 \(\rho<1/2\)，未比较约束、搜索或自适应更新。

**OGDA+。** 写 \(h_0=g-d\)（这里 \(h_0\) 是向量），则 \(y^+-y=-s g-a h_0\)。在 (1) 代入
\(\Delta B\le a\|s g+a h_0\|^2-a\|h_0\|^2\)，配方得下降量至少
\[
 s\left[2(a-\rho)-s\frac{1+a}{1-a}\right]\|g\|^2
 +a(1-a^2)\left\|h_0-\frac{s}{1-a}g\right\|^2+s^2K_{22},\qquad 0<a<1.\tag{4}
\]
消去 \(x\) 得 \(y^+=y-(a+s)g+a d\)。取 \(d_0=F(y_0), x_0=y_0+a d_0\)，\(s=a\gamma\)，\(0<\gamma<1\)，\(2\rho<a\le(1-\gamma)/(1+\gamma)\)，(4) 第一项系数至少 \(s(a-2\rho)\)。故 \(K=0\) 恢复 [Böhm，TMLR 2023，Assumption 1、Algorithm 1、Theorem 3.1](https://openreview.net/pdf?id=Gp0pHyUyrb) 的初值和常数，原文步长为 \(a/L\)，原文 \(\rho_{\rm paper}=2\rho/L\)。此处及 (3) 单锚取 \(S=\{x_*\}\)。

同一行还允许零记忆初值 \(d_0=0\) 与更强的负项势。置 \(U=a-\rho>0,J=1-a^2,s=UJ/(J+2Ua),m=sa/J\)，改用
\[
 E=(1-m)D(x)+m\|g-d\|^2-sa\|d\|^2 .
\]
把 (1) 的距离项乘 \(1-m\)，记忆差用上式中的 Lipschitz 界。利用 \(mJ=sa,\ s=(1-2m)U\) 得
\(\Delta E\le -sU\|g\|^2-(1-m)s^2 K_{22}\)。
写 \(v=y-p\)，则 \(\|v\|\ge\|g\|\)，用 (W) 配方可得
\[
 E\ge \|a d+(1-m)v-(m/a)g\|^2+(mU/a)\|g\|^2.
\]
因此恢复 [WM-U2 v1.1](../../../topics/weak_minty_complexity/explicit_phase.md#wm-ogda-correction) 的 \(\rho<1\) 全区间与 \((J+2Ua)/(JU^2)\) 常数，\(E_0\le D(x_0)\)。此处 \(g^+\) 只用于分析，末尾可由全域函数定义。两条显式行中 \(h\) 只有第二个分量，当前距离势直接读到的曲率也只有 \(K_{22}\)。

### Halpern 锚定松弛 PPA

令 \(\lambda,\alpha>0,\ x_0=u,\ y\in(I+\lambda F)^{-1}(x),\ g=(x-y)/\lambda\)，\(x^+=bu+(1-b)(x-\alpha\lambda g)\)，\(0\le b<1\)。
由 (1) 和 (2) 第二行，
\[
 D(x^+)\le(1-b)D(x)+b\|u-p\|^2-b(1-b)\|d+\alpha\lambda g\|^2
 -(1-b)C\|g\|^2-h^\top Kh,\quad
 C=\alpha\lambda[2(\lambda-\rho)-\alpha\lambda].\tag{5}
\]
若 \(C>0,\ \|u-p_j\|\le R,\ b_j=1/(j+2)\)，则乘 \(j+2\) 累加给
\[
 C\sum_{j<N}(j+1)\|g_j\|^2+\sum_{j<N}(j+2)h_j^\top K_jh_j
 \le (N+1)R^2.
\]
特别地最佳平方残差至多 \(2R^2/(NC)\)。单锚 \(K=0\) 可取 \(R=\|u-x_*\|\)。此界允许 \(\rho<\lambda\)，标准未松弛 \(\alpha=1\) 要求 \(\rho<\lambda/2\)。

**加强前提的边界。** [Alacaoglu、Kim、Wright，arXiv:2402.05071v3，式 (1.3)–(1.4)、§2、§3](https://arxiv.org/pdf/2402.05071v3) 的 Halpern 加速依赖两两条件，弱 Minty 部分使用 KM。对精确根，若所有调用对满足
\(\langle g-g',y-y'\rangle\ge-\rho\|g-g'\|^2\)，则 \(r_j=\alpha\lambda g_j\) 有
\(2\langle r_j-r_i,x_j-x_i\rangle\ge\|r_j-r_i\|^2\) 当 \(0<\alpha\lambda\le2(\lambda-\rho)\)。
置 \(P_j=j(j+1)\|r_j\|^2+2(j+1)\langle r_j,x_j-u\rangle\)。由锚定更新
\[
 P_{j+1}-P_j=(j+1)(j+2)\big[\|r_{j+1}-r_j\|^2-2\langle r_{j+1}-r_j,x_{j+1}-x_j\rangle\big]\le0 .
\]
结合 \(P_0=0\) 与固定零锚 (W)，得 \(\|g_j\|\le2R/[\alpha\lambda(j+1)]\)。这是另加相邻两点信息的推论，不从单锚 (W) 或 (5) 得出，也不包含近似根的调用复杂度。

<a id="pl2"></a>
## PL-2　惯性 PPA 的矩阵亏损门槛

设 \(0\le\beta<1,\ \lambda>0\)，\(d=x-x^-\)，
\[
 x^+=y\in(I+\lambda F)^{-1}(x+\beta d),\qquad
 G=\lambda g=x+\beta d-y,\quad d^+=\beta d-G .
\]
本节把第二列换成 \(G\)，故 \(V=[d,G]\)，\(h=(\beta,-1)^\top\)，\(K\) 按同一列缩放作合同变换。在 \(\operatorname{conv}\{0,-e_1,h\}\) 取曲率证书，(W) 仍以 \(x\) 的最近锚检验。定义
\[
 a=1-2\rho/\lambda,\quad c_0=\beta/(1-\beta),\quad
 E=D(x)-\beta D(x^-)+c\|d\|^2,\qquad c\ge c_0.
\]
由 \(d_S(x^-)\le d_S(x)+\|d\|\) 得
\[
 E\ge(1-\beta)(d_S(x)-c_0\|d\|)^2+(c-c_0)\|d\|^2\ge0.
\]
在 (1) 代入表中第三行，(2) 第一行消去 \(D(x^-)\)，\(2\beta\langle d,G\rangle\) 抵消，得
\[
 \boxed{\Delta E\le
 \beta(1+\beta)\|d\|^2-a\|G\|^2+c(\|d^+\|^2-\|d\|^2)
 -\beta K_{11}-h^\top Kh .}\tag{6}
\]
取 \(c=c_0\)，记 \(H_c=-\langle d,G\rangle,\ W=\beta e_1 e_1^\top+hh^\top\)。若
\[
 (c_0-a)\|G\|^2+2c_0\beta H_c-\operatorname{tr}(WK)
 \le-\eta\|G\|^2\qquad (\eta>0)\tag{7}
\]
在全部允许边上成立，则 \(\sum_{j<N}\|G_j\|^2\le E_0/\eta\)。这给出最佳真平方残差上界 \(E_0/(\lambda^2\eta N)\)。\(G=0\) 时仍直接用 (7)，无需方向比。\(\beta>0\) 时 \(W\succ0\)，收益为 \(\beta(1+\beta)K_{11}+K_{22}-2\beta K_{12}\)。

**零曲率基线。** 记 \(A=\beta(1+\beta),\ c_*=A/(1-\beta)\)。在 (6) 用 \(c=c_*\) 并令 \(K=0\)，得到
\[
 \Delta E\le -\left(a-\frac{A}{(1-\beta)^2}\right)\|G\|^2
             -A\beta\left\|d+\frac{G}{1-\beta}\right\|^2.
\]
对无附加约束的 \((d,G)\)，取 \(d=-G/(1-\beta)\) 即见此证书的门槛在全部常数 \(c\) 中已达最优。\(\rho=0\) 时为 \(\beta<1/3\)。
[Maulén、Fierro、Peypouquet，arXiv:2210.03791v4，Hypotheses A、B、Theorem 4 和式 (29)](https://arxiv.org/pdf/2210.03791v4) 的常参数严格侧同此。确切映射为原文惯性 \(\beta\)、松弛 \(\theta=1/(1+a)\)、映射 \(T=I+(J_{\lambda F}-I)/\theta\)。对全域单值 \(J\)，若 (W) 对所有零锚成立，则对每个 \(p\in\operatorname{Fix}T\)，展开
\(\|Tz-p\|^2=\|z-p-(1+a)G\|^2\le\|z-p\|^2\)，故 \(T\) 准非扩张，\((1-\theta)/\theta=a\)。原文假设全固定点准非扩张。这里的计算只用当步锚，没有导入其额外收敛结论。

**同方向的一维限制。** 每个共同 \(K\) 都能在方向 \(-e_1,h\) 分别给出一维下界 \(K_{11},h^\top Kh\)。允许在两条实际弦上**分别**求最强一维常数时，后者逐项支配 (6)。因此，下节所证是统一二次型相对零曲率、只读两列以及任意单个共同秩一证书的增量。不能据此宣称比任意多次一维查询更强，或把换基后可对角化本身算作数学差异。

<a id="pl3"></a>
## PL-3　球面上的严格分离与切法耦合

取 \(\mathbb R^3=\mathbb C\times\mathbb R\)，北极 \(o=(0,1)\)，单位球面 \(S\)。以下有限小数均为精确有理数。定
\[
 \beta=.45,\quad \lambda=1,\quad e=.01,\quad q=.99999,\quad
 r=.6+.8i,\quad R=qr,\quad s=\frac{\beta R}{(1+\beta)R-\beta},
 \qquad m(z)=\frac{(1-z)(z-\beta)}{z^2}.
\]
定义实线性同构和矩阵
\[
 T(z,n)=(z+.09i n,\ n+.0001\operatorname{Re}z),\qquad
 M=T\operatorname{diag}(m(R),m(q))T^{-1}.
\]
第一块为复乘法。令 \(\Pi_b\) 为投影到以零为心的半径 \(b\) 闭球（实坐标即截断）。对全空间的 \(x=o+(Z,N)\)，定义
\[
 F(x)=M\left(\Pi_{.12d_S(x)} Z,\ \Pi_{1.5d_S(x)} N\right).\tag{8}
\]
因 \(M\) 可逆，且两个半径同时为零恰在球面上，完整零集为 \(S\)。\(T^{-1}(Z,N)=(Z-.09i n,n)\)，\(n=N-.0001\operatorname{Re}Z\)。代入 \(|m(R)|<.729,\ 0<m(q)<.000006\) 得
\(\|M(Z,0)\|\le.73|Z|,\ \|M(0,N)\|\le.066|N|\)。
固定半径的球投影非扩张，固定向量时投影对半径 1-Lipschitz，故 (8) 的 Lipschitz 常数至多 \(.73(1+.12)+.066(1+1.5)=.9826<1\)。任意输入 \(w\) 下，\(y=w-F(y)\) 有唯一根。无截断区上的物理法向对角元
\[
 M_{33}=m(q)+.09\cdot.0001\operatorname{Im}m(R)<-10^{-6}.
\]
若只保留这一法向分量，特征多项式 \((1+M_{33})z^2-(1+\beta)z+\beta\) 在 1 处为负，故有根大于 1。全耦合线性递推的根却是 \(R,s,\bar R,\bar s,q,\beta q/((1+\beta)q-\beta)\)，最大模为 \(q<1\)。此比较说明切法耦合改变物理法向预测。后文的两组证书都在原欧氏度量、原算法和同一 \(F\) 上计算。

**全局两点条件失效。** 取 \(v=T(0,1)=(.09i,1)\)，固定零点 \(p=v/\|v\|\)，令 \(y_\epsilon=o+\epsilon v\)，\(\epsilon>0\)。因 \(d_S(y_\epsilon)\ge\epsilon\)，(8) 的两次截断均不激活，故 \(F(y_\epsilon)=\epsilon m(q)v\)。于是
\[
 \frac{\langle F(y_\epsilon)-F(p),y_\epsilon-p\rangle}
 {\|F(y_\epsilon)-F(p)\|^2}
 =\frac{1-\|v\|+\epsilon\|v\|^2}{\epsilon m(q)\|v\|^2}
 \longrightarrow-\infty\qquad(\epsilon\downarrow0).
\]
这排除了任意有限常数的全局两点共单调下界，也排除了对所有球面零锚统一成立的全图 (W)。下文只在实际输入的最近锚上验证 (W)。

### 初值族、全时留域和图点

置 \(r_0=1.001r\)，
\[
 d_*=(\beta-r_0)^{-1},\quad
 A=\frac{(\beta-s)d_*-1}{R-s},\quad B=d_*-A,\qquad
 Z_j=e\left(\frac{A R^{j+1}}{R-1}+\frac{B s^{j+1}}{s-1}\right).
\]
对全部 \(0<t\le10^{-6}\)，以
\[
 x_j=o+tT(Z_j,q^j),\qquad j=-1,0,1,\ldots\tag{9}
\]
中 \(j=-1,0\) 两点初始化。下列数值界通过有理复数乘除、模平方比较直接验证，可用文末脚本复算。
\[
 |s|<.37,\quad |\beta-s|<.15,\quad
 1.228<|A|<1.229,\quad |B|<.0014,\quad
 .9998<|(\beta-R)A|<1.
\]
对 \(j\ge-1\)，由几何级数项得 \(|Z_j|/q^j<.015\)。于是 \((x_j-o)/(t q^j)=(z,n)\) 满足 \(|z|<.105,\ |n-1|<.0000015\)。有 \(d_S(x_j)\ge t q^j n\)，两截断均不激活。定义式给
\((1+m(R))z^2-(1+\beta)z+\beta=0\) 的两根为 \(R,s\)，实块同理。故 (9) 满足
\((I+M)(x_{j+1}-o)=(1+\beta)(x_j-o)-\beta(x_{j-1}-o)\)。
这正是原生惯性 PPA。全域唯一性保证 (9) 覆盖每个所列初值的全部后继。此例只在本节及末节开初态集产生的状态族主张 (W) 和曲率界。

### 统一窗口与亏损

以下对每个 \(j\ge0\) 用共同长度 \(l=e t q^j\) 归一化，暂记 \(d=(x_j-x_{j-1})/l,\ G=F(x_{j+1})/l\)。记 \(p_j=x_j/\|x_j\|\)，
\[
 P=\|d\|^2,\quad Q=\|G\|^2,\quad H_c=-\langle d,G\rangle,\qquad
 \Gamma=\langle G,(x_j-p_j)/l\rangle.
\]
有
\[
 1.50\le P\le1.52,\quad .998\le Q\le1.002,\quad
 .223\le H_c\le.230,\quad .044\le\Gamma\le.066.\tag{10}
\]
为核对这些全时界，直接差分 (9) 得
\[
 d=T\left(A r^j+B(s/q)^j,\ (1-q^{-1})/e\right),\quad
 G=T\left((\beta-R)A r^j+(\beta-s)B(s/q)^j,\ (1-q)(1-\beta/q)/e\right).
\]
两切分量相对 \(Ar^j,(\beta-R)Ar^j\) 的误差模分别小于 \(.0015,.00027\)。法分量满足 \(|d_3|<.0012,\ .000449<G_3<.000651\)。故
\(\big|H_c-(\operatorname{Re}R-\beta)|A|^2\big|<.0021\)，得到前三界。为得末界，写 \(x_j=o+\delta(z,n),\ \delta=tq^j\)。有
\[
 0\le \frac{d_S(x_j)}{\delta}-n
 =\frac{\delta |z|^2}{\|x_j\|+1+\delta n}<10^{-8},\qquad
 \|p_j-o\|\le 2\delta|z| .
\]
故 \(\|(x_j-p_j)/l-o/e\|<.0002\)，得末界。

以原物理列 \(V=l[d,G]\) 和整个三角窗 \(\operatorname{conv}\{0,-e_1,h\}\) 取
\[
 K=.999 V^\top V.
\]
由 (10) 归一化 Gram 的最小特征值至少 \(.998-.230=.768\)。每个 \(v\in\operatorname{range}V\) 有
\(|v_3|\le\sqrt{(.0012^2+.000651^2)/.768}\|v\|<.002\|v\|\)。
物理三角形为 \(x_{j-1},x_j,x_{j+1}\) 的凸包，整个位于 \(B(o,.000002)\)。对其中每个 \(z\)，令 \(p=z/\|z\|\)，则 \(\|p-o\|<.0000041\)，
\[
 v^\top DP_S(z)v=(\|v\|^2-\langle p,v\rangle^2)/\|z\|
 \ge.999\|v\|^2.
\]
由 \(\nabla^2(D/2)=I-DP_S\) 得整窗证书，且 \(K\succ0,\ K_{12}<0\)。

(W) 用 \(y=x_{j+1}\) 的实际最锐有符号读数为
\[
 a_{\rm act}=1+2\langle G,(y-p_j)/l\rangle/Q
 =-1+2(\Gamma-\beta H_c)/Q\in[-1.12,-1.06].
\]
因此可统一取 \(a=-1.12\)，即 \(\rho=1.06>\lambda\)。将 (7) 左端除以 \(l^2 Q\)，由 (10) 得
\[
 c_0-a-.999-.999\beta(1+\beta)P/Q-2\beta(.999-c_0)H_c/Q<-.07 .
\]
全族遂有 \(\sum_{j<N}\|F(x_{j+1})\|^2\le E_0/.07\)。特别地，(7) 对统一 \(\rho<1.095\) 仍有严格余量。这里 \(\rho\) 是容许亏损上界，改变上界没有改变算法或实际轨道。轨道的显式表达还给出 \(x_j\to o\)，该专例的几何率来自 (9)，一般定理没有给任意算子相同的速率。

### 同一实际 Gram 上的分离

在每个所列初值的首步，\(d\) 的复主坐标恰为 \(d_*\)，\(d^+\) 的复主坐标恰为 \(r_0d_*\)。二者的切向修正模均小于 \(.0001\)，法分量模均小于 \(.0012\)。因 \(.001|d_*|>.0012\)，故 \(\|d^+\|>\|d\|\)。下述比较都保留真实 \(P,Q,H_c\) 和最锐 \(a_{\rm act}\)，且允许任意 \(c\ge0\)。

1. 起点 \(x_j\) 处 \(DP_S(x_j)\preceq I\)。因此两个物理列分别作一维探测，包含起点的非退化方向窗上的最优二次常数至多为 \(P,Q\)（已除去 \(l^2\)）。把它们**乐观地**同时计入且省掉交叉，最多扣 \(\beta(1+\beta)P+Q\)，(6) 右端仍至少 \((-a_{\rm act}-1)Q\ge.06Q\)。这也排除任一同列对角 PSD 证书以及 \(K=0\)。
2. 任一共同整窗证书 \(K'\) 都满足 \(K'/l^2\preceq C=[d,G]^\top[d,G]\)，因为可从三角形内部把 Hessian 界取极限至起点。若 \(\operatorname{rank}K'\le1\)，可扣至多 \(\lambda_{\max}(W^{1/2}CW^{1/2})\)。与 \(\operatorname{tr}(WC)\) 相比至少损失
\[
 \lambda_{\min}(W^{1/2}CW^{1/2})
 \ge\frac{\beta(PQ-H_c^2)}{\beta P+\|d^+\|^2}>.28 .
\]
即便扣足 \(\operatorname{tr}(WC)\)，首步右端仍至少为 \(.06Q-2\beta H_c>-.15\)。故每个共同秩一证书的右端均为正。秩与这项迹差在可逆换基后不变，单纯改变两列的坐标不能消除这一分离。

上述失败指 (6) 的逐步证书。允许分别估计 \(-e_1,h\) 两条弦时，PL-2 所述的一维支配仍然存在。有限初始过渡、其他势、重新设计物理度量或直接解特征方程均不在此排除范围内。

### 六维开初态集

上述分离可同时保持在一整个开集上。记 \(q_2=\beta q/((1+\beta)q-\beta)\)。令 \(A',B'\) 为任意两个复数，\(\mu\) 为实数，满足
\[
 |A'-A|<10^{-8},\qquad |B'-B|<10^{-8},\qquad |\mu|<10^{-10}.
\]
在 (9) 把 \(Z_j\) 中的 \(A,B\) 换为 \(A',B'\)，把法向模态 \(q^j\) 换为 \(q^j+\mu q_2^j\)，仍用 \(l=e t q^j\) 归一。前述 \(|A|,|B|,|(\beta-R)A|\) 开区间界对新系数仍成立。由于 \(.44<q_2<.46<q\)，对 \(j\ge-1\) 有 \(|\mu|(q_2/q)^j<3\cdot10^{-10}\)。故上文 \(|n-1|\) 界放宽成 \(.0000016\) 即可，截断仍不激活，投影误差仍小于 \(.0002\)。新序列也是同一递推的解。

差分公式中，\(T\) 之前的实坐标分别多出
\[
 \frac{\mu}{e}(q_2/q)^j(1-1/q_2),\qquad
 \frac{\mu}{e}(q_2/q)^j(1-q_2)(1-\beta/q_2).
\]
对 \(j\ge0\) 绝对值均小于 \(2\cdot10^{-8}\)，故 (10) 和整窗界原样保留。首步 \(T\) 之前两复坐标相对 \(d_*,r_0d_*\) 的误差小于 \(2\cdot10^{-8}\)，仍有 \(\|d^+\|>\|d\|\)。因而同一亏损余量和两种失败结论适用于全部这些初态。取 \(0<t<10^{-6}\)，六个实系数 \((tA',tB',t,t\mu)\) 遍历开集。由 \(R\ne s,\ q\ne q_2\)，这些系数到 \((x_{-1},x_0)\) 的仿射变换可逆，故初态集在 \(\mathbb R^6\) 中开。没有假设球面每处或每个初态都满足 (W)。

验算脚本见 [check_plane.py](../../../code/multidimensional_mdph/plane/check_plane.py)，在仓库根目录执行
`python3 research/code/multidimensional_mdph/plane/check_plane.py`。仅使用 Python 标准库和有理运算，无随机样本。

## C547-v1 的独立复核

末读 [三算子分裂正文](../../../topics/multidimensional_mdph/three_operator.md#three-operator-profile) 与 [SPL-1、SPL-2 原报告](splitting.md)，(1)–(8) 的对象、量词和公式一致。[原近端核验](../../../code/multidimensional_mdph/splitting/verify.py)及 [Sturm 核验](../../../code/multidimensional_mdph/splitting/verify_gamma.py) 均重跑通过。另作如下独立重构。

- **SPL-1。** 原近端给 \(U^{-\top}(I+A)(I+B)U^{-1}=\left(\begin{smallmatrix}9/4&234/25\\-234/25&9/4\end{smallmatrix}\right)\otimes I_3\)，故 (2) 的旋转符号为正。\(J_0t\perp\operatorname{ran}V\) 与 \(\operatorname{sym}H_0\succeq I/2\) 保证 (4) 在整个立方窗有效。顶点的反交换关系给 (6) 的锐半径 \(0.3069417126\ldots\)。两律各分量边际相同，协方差非对角项随 \(\theta\) 改变。第一律在 \(|e|\le10^{-5}\) 内逐实现收缩。第二律在 \(s_0\) 处有 \(a^\top(-1,1,1)=233/75\)，逐实现的极限距比大于 \(1.64\)。离管前累计角位移至多 \(60\eta\)，保证从指定内邻域径向先退出。未判定离管后的行为。
- **SPL-2。** 全部内步长使用相同 \(\Phi\) 和原变量度量 \(U^\top U\)。逐列解 \((I+\gamma B)\Delta x=-\gamma(I+\gamma A)^{-1}\nabla\Phi(x)\) 得 (8)。径向导数与整段投影误差 \(4c|e|\) 给出严格全环局部单步判据 \(0\prec S_\gamma\prec2I\)。另在 \(\gamma=0,\ldots,8\) 九个有理点插值重建清分母后次数至多八的行列式，多项式系数与正文一致。\(P\) 的四个隔离格按序为 \(1022335,99370403,106552659,3270952753\)，端点异号加 Descartes 四次变号即排除其余正根。\(N,d_B\) 的正根格为 \(100578257,113633886\)，于是得到 (7) 的两个开区间。该标量更新可单独用一维合成方向判定。三维矩阵的严格分离针对逐轴资料。
- **一手比较。** 核对 [Davis–Yin，Algorithm 1](https://ww3.math.ucla.edu/camreport/cam15-13.pdf) 的标量更新。对相同近端次序和单位内步长，[Dao–Pham–Tung，Assumption 3.4、Theorem 3.8(a)](https://arxiv.org/pdf/2405.08485) 的正根条件因 \(\phi(1)>0\) 失效，[Alcantara–Lee–Takeda，Remark 3.1(1)、(3.37)、Proposition 3.15(a)、Theorem 3.18](https://optimization-online.org/wp-content/uploads/2024/06/splitting.pdf) 的许可步长小于等于 \(1/2\)。这些比较只排除列明的充分条件，未把局部全环估计延伸成任意初值收敛。
