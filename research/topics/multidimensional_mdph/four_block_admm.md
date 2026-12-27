# 四块松弛 ADMM 的锐参数窗与三重边际分离

<a id="admm-four"></a>

**C550-v1。** 在一个带线性等式约束的非凸能量拟合模型上，四个松弛量独立偏离 \(1\) 的全椭球局部单步降距半径恰为 \(7/25\)。当偏差放宽为 \(3/10\) 时，固定任一块为 \(1\) 而放开其余三块仍可收敛，同时放开四块却可在有限步内离开小管。更强地，两组选参过程的任意三个坐标具有相同的全过程分布，一组逐路径收敛，另一组从同一开初值族出发以至少 \(1/8\) 的概率离管。四块指同一等式约束的四组物理坐标，原问题只有两个待最小化的变量。下文区分全椭球上的锐门与真四维曲率证书所用的开角域。

## 原始近端与真残差

令 \(u,v,d\in(\mathbb R^m)^4,\ m\ge2\)，\(P=\mathbf1\mathbf1^\top/4\otimes I_m,\ Q=I-P,\ H=Q-P\)。置
\[
 A=aH,\quad F=I-A,\quad B=I+A,\quad 0<a,\eta<1,\qquad
 f(v)=\tfrac12v^\top Av,\quad
 g(u)=\tfrac{\eta}{4}(u^\top Fu-1)^2-f(u).
\]
考虑 \(\min\{g(u)+f(v):u=v\}\)。消去约束的目标 \(\Phi(v)=\eta(v^\top Fv-1)^2/4\) 的极小集是椭球 \(S_v=\{v:v^\top Fv=1\}\)，驻点集另含 \(0\)。\(A\) 的每个非对角块都等于 \(-aI_m/2\)。即使作可逆线性变换，目标的四次项也不能分成两个独立非零子空间的函数和。事实上，沿任意非零 \(x,y\)，\(\Phi(tx+ly)\) 中 \(t^2l^2\) 的系数为 \(\eta[(x^\top Fx)(y^\top Fy)+2(x^\top Fy)^2]/2>0\)。

罚参数取 \(1\)。给任意输入 \((v,d)\)、任意 \(\lambda\in(0,2)^4\)，写 \(\Lambda=\operatorname{diag}(\lambda_i)\otimes I_m\)，执行
\[
 u=\operatorname{prox}_g(v-d),\qquad
 b=v+\Lambda(u-v),\qquad
 v^+=\operatorname{prox}_f(b+d),\qquad d^+=d+b-v^+ . \tag{1}
\]
这里 \(\operatorname{prox}_j(t)\) 最小化 \(j(x)+\|x-t\|^2/2\)。松弛量在第二次近端和乘子更新中共同作用。等参时即通常的松弛 ADMM。两次近端的 Hessian 分别为
\[
 (1-\eta+\eta u^\top Fu)F+2\eta Fuu^\top F\succeq(1-\eta)F\succ0,\qquad B\succ0.
\]
因此两个近端子问题对每个输入各有唯一全局极小点。给 \(t=v-d\)，令 \(l=\|F^{-1/2}t\|\)，\(\rho\ge0\) 是 \(\rho(1-\eta+\eta\rho^2)=l\) 的唯一非负根。则 \(u=F^{-1}t/(1-\eta+\eta\rho^2)\)，包括 \(l=0\) 的情形，且 \(v^+=B^{-1}(b+d),\ d^+=Av^+\)。

从任意 \(v\) 以 \(d=Av\) 初始化即可。一般输入经过一步也落在这张图上，以下局部结论此时从入图后满足所列管条件的输入起算。记
\[
 w=F^{1/2}v,\quad S=\mathbb S^{4m-1},\quad
 r=\|w\|,\quad e=r-1,\quad s=w/r\ (r>0),\quad c=\frac{2\eta}{1+2\eta}.
\]
于是 \(l=r\)，在 \(r>0\) 时 \(u=\rho v/r\)。固定正定度量 \(F\) 下 \(v\) 到 \(S_v\) 的距离恰为 \(d_S(w)=|e|\)，在 \(r>1/2\) 时也等于到完整驻点集的距离。以 \(\mathbf e_i\) 表示 \(\mathbb R^4\) 中的第 \(i\) 个标准基向量，定义
\[
 T_\lambda=F^{1/2}B^{-1}\Lambda F^{-1/2},\qquad
 C_s=[cT_{\mathbf e_i}s]_{i=1}^4,\qquad \alpha_s=C_s^\top s,\qquad
 \phi=\frac{r-\rho}{ce}
     =\frac{\eta\rho(\rho+1)}{c[1+\eta\rho(\rho+1)]}.
\]
第二个等式在 \(e=0\) 定义 \(\phi=1\)。由 (1) 得
\[
 \Delta u=u-v=-(r-\rho)F^{-1/2}s,\quad
 \Delta v=v^+-v=B^{-1}\Lambda\Delta u,\qquad
 w^+=w-e\phi C_s\lambda . \tag{2}
\]
在 \(r=0\) 时两原变量与乘子均为零。因 \(\Lambda\) 可逆，(1) 的固定输入恰为 \(v\in S_v\cup\{0\},d=Av\)。若记 \(z=Bv\)，则 \(v=\operatorname{prox}_f(z),u=\operatorname{prox}_g(2v-z),z^+=z+\Lambda(u-v)\)，这也给出了同一迭代与 Douglas–Rachford 分裂的精确连接。

欧氏原变量驻点残差为 \(\|\nabla\Phi(v)\|=\eta|r^2-1|\,r\|F^{1/2}s\|\)。本步实际输出三元组的完整 KKT 残差为
\[
 \begin{aligned}
 R(u,v^+,d^+)
 &=\|(\nabla g(u)+d^+,\,Av^+-d^+,\,u-v^+)\|\\
 &=\|((\Lambda-I)\Delta u-\Delta v,\,0,\,\Delta u-\Delta v)\|. \tag{3}
 \end{aligned}
\]
式 (3) 由两个原始近端的一阶条件直接得到。取第一块与第三块之差给 \(R\ge\|(2I-\Lambda)\Delta u\|/\sqrt2\)。因此在任一紧参数集 \(L\subset(0,2)^4\) 的薄管内，这两个真残差均与 \(|e|\) 一致同阶。

## 锐门及四块同时变化的必要性

**定理 1。** 对任一非空紧集 \(L\subset(0,2)^4\)，存在 \(0<q<1,\ h>0\)，使全部图上输入 \(|e|\le h\) 和全部 \(\lambda\in L\) 均有 \(d_S(w^+)\le q|e|\)，当且仅当
\[
 \boxed{\quad 0\prec c(\Lambda-A\Lambda A)\prec2(1-a^2)B\qquad(\lambda\in L).\quad} \tag{4}
\]
若式 (4) 成立，从上述薄管内出发的允许松弛量可依历史切换。每条路径均有有限长度，两原变量收敛至同一极小点，乘子收敛至对应 KKT 乘子，两真残差几何衰减。

**证明。** 由 (2) 展开 \((r^+)^2-1\) 得
\[
 \frac{r^+-1}{e}=
 \frac{r+1-2r\phi\alpha_s^\top\lambda+e\phi^2\|C_s\lambda\|^2}{r^++1}
 \ \longrightarrow\ 1-\alpha_s^\top\lambda . \tag{5}
\]
极限在单位球面与紧集 \(L\) 上一致。因此锐门是 \(0\prec c\,\operatorname{sym}T_\lambda\prec2I\)，其中 \(\operatorname{sym}T=(T+T^\top)/2\)。用 \(BF^{1/2}\) 合同变换，利用 \(\operatorname{sym}(F\Lambda B)=\Lambda-A\Lambda A,\ B^2F=(1-a^2)B\)，得 (4)。反向可取任意 \(\max_L\|I-c\,\operatorname{sym}T_\lambda\|<q<1\) 并缩管。从每个有限前缀的末点再用一次 (5)，归纳得 \(|e_j|\le q^j|e_0|\)，留管与下一步可解性同时成立。由 (2) 得 \(\|w^+-w\|\le C|e|\)，级数收敛，极限在 \(S\)。再用 \(v=F^{-1/2}w,\ d=Av\)、(2)–(3) 即证。

**下门的标量等价式。** 写 \(\overline b=\sum_{i=1}^4 b_i/4\)。则
\[
 \Lambda-A\Lambda A\succ0
 \quad\Longleftrightarrow\quad
 \overline\lambda\;\overline{\lambda^{-1}}<
 \frac{(1+a^2)^2}{4a^2}. \tag{6}
\]
确实，左端等价于 \(a\|\Lambda^{1/2}H\Lambda^{-1/2}\|<1\)。去掉张量因子，令 \(p=\mathbf1/2,\ x=\Lambda^{1/2}p,\ y=\Lambda^{-1/2}p\)，则反射矩阵为 \(I-2xy^\top,\ x^\top y=1\)。除去恒等作用的正交补，在包含 \(x,y\) 的二维平面上，两奇异值之积为 \(1\)，平方和为 \(4\|x\|^2\|y\|^2-2\)，故最大奇异值为 \(t+\sqrt{t^2-1}\)，其中 \(t=\sqrt{\overline\lambda\,\overline{\lambda^{-1}}}\)。这也包含 \(x,y\) 共线的情形，解不等式即 (6)。

**以下取 \(a=3/4,\ \eta=1/4,\ c=1/3\)。** 当 \(\|\lambda-\mathbf1\|_\infty\le1/3\) 时上门自动成立。令 \(\Lambda=I+D,\ \|D\|\le1/3\)，有
\[
 \frac{\Lambda-A\Lambda A}{1-a^2}
 =I+PDP+QDQ+\tfrac{25}{7}(PDQ+QDP).
\]
从 \(6B\) 减去右端，两个对角块分别下界为 \(1/2-1/3,\ 19/2-1/3\)，非对角块范数至多 \(25/21\)，而 \((1/6)(55/6)>(25/21)^2\)。

下门右端为 \(625/576\)。若 \(1-\delta\le\lambda_i\le1+\delta,\ 0\le\delta<1\)，则逐项有 \(\lambda_i+(1-\delta^2)/\lambda_i\le2\)。取均值和算术几何均值不等式得
\(\overline\lambda\,\overline{\lambda^{-1}}\le1/(1-\delta^2)\)，两高两低取等。故全盒存在一致 \(q<1\) 的局部单步降距界当且仅当 \(\delta<7/25\)。等号处无一致严格线性单步界。

取 \(\delta=3/10\)，固定任一坐标为 \(1\)，其余三坐标自由。矩阵门 (4) 仿射，只查顶点即可。若三坐标中有 \(k=0,1,2,3\) 个为 \(1+\delta\)，其余为 \(1-\delta\)，则 (6) 左端为
\[
 \frac{[4+(2k-3)\delta][1+k/(1+\delta)+(3-k)/(1-\delta)]}{16},
\]
四值的最大值 \(15577/14560\) 严格小于 \(625/576\)。四个三维截面可共同取 \(q,h\)，每步固定哪一块亦可变化。整个四维盒却包含下述严格扩张的参数。

## 三重边际完全相同的两组随机过程

**定理 2。** 从 \(\{-1,1\}^4\) 中按 \(\prod_i\varepsilon_i=-1\) 或 \(+1\) 条件均匀抽取一次，往后保持该符号，设
\[
 \lambda_{i,j}=1+\tfrac3{10}\varepsilon_i+\xi_{i,j},\qquad j\ge0.
 \tag{7}
\]
可取全部 \(\xi=0\)，也可取各时各块独立、与符号独立的 \([-10^{-4},10^{-4}]\) 均匀变量。两律任取三个固定坐标，其**整个时间过程**同分布。以下以符号积为负、为正分别称为负积律、正积律。相同的是任意三组固定坐标的联合过程分布，并非任意三维线性投影。初值族的开性在原变量 \(v\) 中理解，乘子初始化为 \(d=Av\)。负积律的每条实现均从全椭球充分薄的管内收敛。正积律从下文同一开初态族出发，以至少 \(1/8\) 的概率有限步离开指定小管。离管之后的行为不在结论内。

**证明。** 指定任三个符号后，第四个唯一确定，故两律的这三个符号都均匀独立。相同的冻结和扰动构造给全过程同分布。每一时刻的协方差是 \((9/100+\operatorname{Var}\xi_{1,j})I_4\)。若符号积为负，则一高三低或三高一低，未扰动时 (6) 左端等于 \((1-\delta^2/4)/(1-\delta^2)=391/364\)。加扰动后该值至多乘 \(7001/6999\)，仍低于 \(625/576\)。上门仍自动成立，故定理 1 适用。

仍取 \(\delta=3/10\)。令 \(E=\operatorname{diag}(1,1,-1,-1)\otimes I_m\)，\(m_0=\mathbf1\otimes e_x/2\)，其中 \(e_x,e_y\) 为块内两个正交单位向量，\(t=Em_0\)。取坏符号 \(\varepsilon_*=(1,1,-1,-1)\)，即未扰动时 \(\Lambda=I+\delta E\)。限制在 \(\operatorname{span}\{m_0,t\}\) 上，在正交基 \((m_0,t)\) 下
\[
 T_\lambda=
 \begin{pmatrix}4&4\sqrt7\,\delta\\4\delta/(7\sqrt7)&4/7\end{pmatrix},
 \qquad
 s_*=(m_0-\sqrt7\,t)/\sqrt8,\qquad
 \alpha_{s_*}^\top\lambda=\tfrac13(1-25\delta/7)=-1/42 .
\]
因此 (5) 的极限距比是 \(43/42\)。为了在同一个离管例上得到真正四维的正定证书，改取
\[
 \widehat v_i=\frac{(1-7\varepsilon_{*,i})e_x+e_y/4}{\sqrt{903}/4},
 \qquad \widehat s=F^{1/2}\widehat v .\tag{8}
\]
有 \(\|\widehat s\|=1\)，两个块内方向的平方权重为 \(128/129,1/129\)，故 \(\alpha_{\widehat s}^\top\lambda=(128/129)(-1/42)+(1/129)(4/3)=-4/301\)。扰动至多改动 \(4\sqrt7\,10^{-4}/3<4\cdot10^{-4}\)。由 (5) 的一致性，存在 \(b_0,h_0>0\)，使 \(\|s-\widehat s\|<b_0,\ 0<|e|<h_0\) 内的每个坏符号实现均有 \(|e^+|\ge1.01|e|\)。

缩小 \(h_0\) 至负积律的收缩管内。由 (2) 可取统一常数 \(C\) 使 \(\|s^+-s\|\le C|e|\)。再取 \(101Ch_0<b_0/2\)。从 \(\|s-\widehat s\|<b_0/2,\ 0<|e|<h_0\) 起，每一未离管前缀的输入 \(|e_j|\) 之和至多为 \(101h_0\)，这是把增长下界倒过来求几何和。故角向不能先出界，而径向必在有限步到达 \(|e|\ge h_0\)。坏符号在正积律下概率 \(1/8\)。对负积律若还要求留在这一角域，再把起始管宽缩至 \(C|e_0|/(1-q)<b_0/2\)，与坏符号使用同一开初值族。证毕。

这里的概率陈述依赖跨时间冻结的符号。若逐步重新独立抽符号，三重边际仍相同，但上面的 \(1/8\) 不是由相同证明得到的长期离管概率。

## 同窗曲率与全环退化边界

令 \(G_s=C_s^\top C_s,\ U_s=G_s-\alpha_s\alpha_s^\top\)，每步用 \(V=-e\phi C_s\) 及统一凸窗 \(\Omega=[0,2]^4\)，目标始终为 \(S\)。在 \(U_s\succ0\) 的任一紧角域上，充分小的 \(h=|e|\) 给出同一步全部参数共享的证书
\[
 K=e^2\phi^2(U_s-40hG_s),\qquad
 d_S(w^+)^2\le e^2[(1-\phi\alpha_s^\top\lambda)^2+
              40h\phi^2\|C_s\lambda\|^2].\tag{9}
\]
非驻定步有 \(K\succ0\)，\(e=0\) 时 \(V=K=0\)。事实上，\(\|C_s\|\le4\sqrt7/3<4,\ \|C_s\tau\|\le(4\sqrt7/3)\|\tau\|_\infty\le8\) 对全窗成立。若 \(h\le1/100\)，由 \(|\rho-1|\le4h/3\) 及 \(\phi=3\rho(\rho+1)/[\rho(\rho+1)+4]\) 得 \(|\phi-1|\le3h\)。窗内每个 \(z=w+V\tau\) 满足 \(\|z-s\|\le10h\)。于是
\[
 -\tfrac12\nabla^2_\tau H_{w,V}
 =V^\top\frac{I-\widehat z\widehat z^\top}{\|z\|}V
 \succeq V^\top(I-ss^\top-40hI)V=K,
 \qquad \widehat z=z/\|z\|.
\]
这里两单位向量投影之差的范数至多为其向量差范数，\(\|\widehat z-s\|\le20h,\ |1/\|z\|-1|\le 10h/(1-10h)\)。用 [共同主定理的单侧式](simplex_master.md#m1) 即得 (9)。故在开角域内，定理 1 的充分性及定理 2 的收缩侧亦由同一四维矩阵直接得到。

在 (8) 处，四个 \(\widehat v_i\) 均非零，故 \(C_{\widehat s}\) 列满秩。若 \(\widehat s\in\operatorname{ran}C_{\widehat s}\)，则 \(B\widehat v\) 每一块平行于 \(\widehat v_i\)。但 \(B\widehat v=(1+a)\widehat v-2aP\widehat v\)，这些块与其非零均值不平行，矛盾。故 \(U_{\widehat s}\succ0\)，可预先把定理 2 的整个闭角域取在这一开集中。

在 \(s_*\) 处则相反，四块共线，\(s_*\in\operatorname{ran}C_{s_*}\)。非驻定时每个 \(w+V\tau\) 仍在同一四维列空间，球面投影导数的径向核在窗内张成该空间，故任何统一 PSD 证书均为零。全椭球锐门使用 (5) 的精确径向式，也可逐条实际弦用一维证书。不能将 (9) 的正定性外推至全椭球。任意方向的最优一维信息仍可逐弦支配本文的支撑估计。

## 两个严格的证书比较

**任意固定正定度量的零曲率支撑。** 取较小的全盒 \(\delta=1/4<7/25\)。即使允许在 \(w\) 上任选一个与步数、输入及参数无关的正定度量 \(N\)，再用该度量下的最近锚 \(p_N\in S\)，也不能在全管上由
\(d_{S,N}(w^+)^2\le\|w^+-p_N\|_N^2\)
统一保证非增。

事实上，固定 \(s\) 令 \(e\to0\)。与锚 \(s\) 比较先得 \(w-p_N=O(|e|)\)，一阶最优性给 \(N(w-p_N)\) 平行于 \(p_N\)，且 \(s^\top(w-p_N)=e+O(e^2)\)。故
\[
 \frac{w-p_N}{e}\longrightarrow
 \frac{N^{-1}s}{s^\top N^{-1}s}.
\]
写 \(g_s=C_s\lambda\)。由 (2) 展开同锚上界，要使其不增，必要条件为
\[
 (g_s^\top Ng_s)(s^\top N^{-1}s)\le2s^\top g_s
 \quad\Longleftrightarrow\quad
 (g_s^\top Ng_s)ss^\top\preceq2(s^\top g_s)N . \tag{10}
\]
右式对 \(N\) 线性。若某个 \(N\) 在所有 \(s,\lambda\) 上满足 (10)，按四块置换和所有块同时进行的块内带符号坐标置换作共轭平均，仍满足 (10)。块内平均把各小矩阵化为标量矩阵，块间平均使对角块相等、非对角块相等，故可取 \(N=xP+yQ,\ x,y>0\)。

在定理 2 的 \(s_*\) 及 \(\Lambda=I+E/4\) 处，\(s_*,T_\lambda s_*\) 在 \(m_0,t\) 上的分量乘积为 \(-3/8,27/56\)。由 Cauchy 不等式，(10) 左端至少为
\[
 \bigl((3/8+27/56)/3\bigr)^2=4/49>1/14=2s_*^\top g_{s_*},
\]
矛盾。这里仅排除固定正定度量中的同锚零曲率支撑。定理 1 在该点取代它的是实际弦的径向估计。

**共同支撑中秩四与秩至多三的分离。** 这里比较同一组原物理列 \(V\)、同一整窗 \([0,2]^4\) 和一次从 \(0\) 到各参数的单侧支撑。取 \(m=2\)，
\[
 v_\circ=\tfrac13((-1,1),(1,-1),(2,0),(2,0)),\quad
 s_\circ=F^{1/2}v_\circ,\qquad
 \alpha_{s_\circ}=\tfrac1{189}(-46,50,100,100)^\top .
\]
直接代入 (2) 得 \(\|s_\circ\|=1\)，且
\[
 U:=U_{s_\circ}=\frac1{35721}
 \begin{pmatrix}
 4112&-3856&-1556&-1556\\
 -3856&3728&1156&1156\\
 -1556&1156&2456&2312\\
 -1556&1156&2312&2456
 \end{pmatrix}\succ I/2000 .
\]
所有归一化列 \(C_s\) 的法向读数均非零，所有六个两两交叉项均非零。写
\[
 X_0=\frac1{250}
 \begin{pmatrix}
 250&250&250&125\\130&30&30&401\\25&75&25&401\\25&25&75&401
 \end{pmatrix},\quad
 b_*=\tfrac{63}{68}\mathbf1,\quad
 \epsilon=10^{-5},\quad X=(1-\epsilon)X_0+\epsilon b_*\mathbf1^\top.
\]
参数集 \(L_*\) 是 \(b_*\) 与 \(X\) 四列的凸包，含四维内点，因为
\(\det(X_0-b_*\mathbf1^\top)=-567/10625\ne0\)。由
\(\alpha_{s_\circ}^\top X_0=(0,0,0,2),\ \alpha_{s_\circ}^\top b_*=1\)，对 \(L_*\) 的所有点都满足
\(\epsilon\le\alpha_{s_\circ}^\top\lambda\le2-\epsilon\)。由连续性，在 \(s_\circ\) 的某闭角邻域及足够小的管内，(9) 对同一步所有 \(\lambda\in L_*\) 给出统一 \(q<1\)。缩小初始角域和管宽，使 \(C|e_0|/(1-q)\) 小于角向余量，逐个有限前缀应用 (9)，得每步留域、有限长度、原变量恢复与真残差几何衰减。

反设存在 \(s\to s_\circ,\ e\to0,\ e\ne0\) 的序列，其每一步都能找一个共同 \(\operatorname{rank}K'\le3\) 证书，使单侧支撑在全部四个列参数上均保证距离不增。由内点 Hessian 界趋向窗的顶点 \(0\)，得
\[
 0\preceq K'/(e^2\phi^2)\preceq U_s/r .
\]
取子列极限 \(D\)，则 \(0\preceq D\preceq U,\ \operatorname{rank}D\le3\)。把四个上界除以 \(e^2\) 再取极限，列 \(x_i=X_{\cdot i}\) 上必须有
\[
 (1-\alpha_{s_\circ}^\top x_i)^2+x_i^\top(U-D)x_i\le1.
\]
相加即 \(\operatorname{tr}X^\top(U-D)X\le4[1-(1-\epsilon)^2]<8/10^5\)。然而
\(X^\top U X\succ I/10^4\)，在 \(X^\top D X\) 的单位核向量上已丢失超过 \(1/10^4\)。矛盾。两个严格矩阵界可直接对所列整数矩阵消元，文末脚本逐个核对顺序主子式。这说明缩小角域和管宽后，非驻定输入上所有秩至多三的共同证书均失败。该结论在可逆换基下不变。

再取第四列 \(x_4\)。即使乐观地将四个独立轴向二阶上限全部放在对角线上，省去交叉项，也会增加
\(x_4^\top(U-\operatorname{diag}(U_{ii}))x_4>0.35\)
的极限平方距比上界，远大于允许余量 \(1-(1-\epsilon)^2\)。这是固定物理列上的分离。不声称同一结论适用于每个参数单独换证书、按实际弦分别取最优一维曲率或改用其他势。

## 等参全局边界及一手比较

若 \(\Lambda=\ell I,\ 0<\ell<2\)，则 \(T_\lambda=\ell B^{-1}\)。由 (4) 得全椭球局部严格单步门为 \(0<\ell<3/2\)。对同一模型，**所有初值收敛至某个驻点**的精确范围是 \(0<\ell\le1/2\)。这允许任意初始乘子，因为一步后必有 \(d^+=Av^+\)。从该图上开始，若 \(r>1\) 且 \(\ell\le1/2\)，则 \(0<1-\rho/r<1\)，故 \(I-\ell(1-\rho/r)B^{-1}\) 的范数严格小于 \(1\)，即 \(r^+<r\)。若 \(0<r<1\)，有
\[
 r<r^+\le r+2(\rho-r)=2\rho-r=(5\rho-\rho^3)/4<1 .
\]
最后的多项式在 \([0,1]\) 上严格递增。由紧性，离开 \(0,1\) 的紧半径区间上相应严格差有一致正下界。因此半径若未命中零点，终将进入定理 1 的薄管并收敛至极小点。命中零点则停在另一个驻点。例如 \(\ell=1/2,\ w\in\operatorname{ran}P,\ r=2\sqrt5\) 时，\(\rho=\sqrt5\)，一步得到 \(w^+=0\)，故不能将全初值结论加强为收敛到极小点。若 \(\ell>1/2\)，取 \(w\in\operatorname{ran}P\)，该空间不变，\(r\to\infty\) 时
\(r^+/r=|1-4\ell(1-\rho/r)|\to4\ell-1>1\)，所有充分大的这类输入均几何发散。

- [Boyd、Parikh、Chu、Peleato、Eckstein，§3.4.2–3.4.3](https://web.stanford.edu/~boyd/papers/pdf/admm_distr_stats.pdf) 的等式矩阵取 \(I,-I\)，右端为零，罚参数为 \(1\)，其松弛量为 \(\ell\) 时即 (1) 的等参支。四块版本仅将两处相同的标量松弛换成 \(\Lambda\)，未改变增广项度量。
- [Themelis–Patrinos，arXiv:1709.05747v4，Theorems 4.1、4.3、4.4](https://arxiv.org/pdf/1709.05747v4) 的 DRS 取 \(\varphi_1=f,\varphi_2=g,\gamma=1\)，两影子分别为 \(v,u\)，状态为 \(z=Bv\)。其光滑项 \(L=3/4,\sigma=-3/4\)，总目标强制且半代数。该步长条件为 \(1<\min\{(2-\ell)/(2\cdot3/4),4/3\}\)，即 \(\ell<1/2\)。上文仅在本模型上补到全局端点并求出更宽的局部界。没有用局部结果替代其一般全局定理。
- [Simões，arXiv:2112.03790v1，式 (4)、Definition III.1、Theorem III.3](https://arxiv.org/pdf/2112.03790v1) 已使用矩阵松弛的固定点迭代。形式上取 \(R(z)=z+2(u-v)\)、松弛矩阵 \(\Lambda/2\) 即得本例。其定理要求闭凸不变域上的非扩张 \(R\) 与受控的矩阵变化。本例完整固定集 \(B(S_v\cup\{0\})\) 非凸。若 \(R\) 在全空间非扩张，则两固定点的中点由三角等号必为固定点，矛盾。任意切换也未假设其矩阵变化条件。

这些比较限定于所列版本和明确的算法输入与假设。矩阵松弛、等参 ADMM 与 DRS 的连接、由法向线性化得到局部判据、奇偶符号的低阶边际性质均不单独作首创主张。

## 复算

仓库根执行
~~~sh
python3 research/code/multidimensional_mdph/four_dimensional/verify.py
~~~
Python 3.12.16、SymPy 1.14.0，有理数和实根式精确计算，无随机采样和浮点容差。全盒阈值处 16 个顶点中 6 个下门奇异，半径 \(3/10\) 的四组三维截面共 32 个顶点的最大乘积为 \(15577/14560\)，负积律为 \(391/364\)。两坏方向的极限距比为 \(43/42,305/301\)，切向 Gram 秩分别为 \(3,4\)。另核固定度量障碍、单纯形主子式与第四列交叉量，并对 \(\rho=1\pm10^{-8}\) 和 21 个参数顶点组合共 42 次回代原始近端一阶条件、消元式和 KKT 恒等式。有限复算不承担整窗或全程证明。
