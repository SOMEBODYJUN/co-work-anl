# 显式点查询的两段界与一步记忆势

构造席 v1.1，依 [SPEC v1](../SPEC.md)。本席推导为 `candidate`，由协调席独立判定。固定参数的阶与临界点可由下文自足推出。临界点左侧的最优常数、参数趋近临界时的联合最坏界、新颖性均为 `open`。

设 \(L,R>0\)，\(G=F/L\)，\(\tau=-\rho L\ge0\)，\(x_*\) 是指定零点。全域假设为
\[
 \|G(y)-G(w)\|\le\|y-w\|,\qquad
 \langle G(y),y-x_*\rangle\ge-\tau\|G(y)\|^2,\qquad
 \|x_0-x_*\|\le R .
\]
以下上界只要求上述条件。\(L=0\) 或 \(R=0\) 时在初点即得零。所有范数为有限维实欧氏范数。维数可随预算变化。

## 公共递推

取 \(0\le\tau<a<1,\ s>0\)，令 \(z_0=x_0,\ g_{-1}=0\)。对 \(k=0,\dots,N-1\)，
\[
 y_k=z_k-a g_{k-1},\qquad g_k=G(y_k),\qquad
 z_{k+1}=z_k-sg_k .
 \tag{1}
\]
每次只查一个 \(F(y_k)\)，\(y_0=x_0\)，其余查询均属于 \(x_0+\operatorname{span}\{F(y_i):i<k\}\)。消去 \(z\) 得
\(y_{k+1}=y_k-(a+s)g_k+a g_{k-1}\)，是 OGDA+ 形式。初始化使用虚拟零向量，不假设已知任何零点。下文的 \(g_N\) 在分析中由函数定义，运行时不查询。

<a id="wm-ogda-positive"></a>

## WM-U1　正势证明

取 \(s=(a-\tau)(1-a)/(1+a)\)。令
\[
 e_k=y_k+a g_k-z_k=a(g_k-g_{k-1}),\qquad
 P_k=\|z_k-x_*\|^2+a^{-1}\|e_k\|^2 .
\]
由 \(y_{k+1}-y_k=-s g_k-e_k\) 与 Lipschitz 条件，
\(\|e_{k+1}\|^2\le a^2\|s g_k+e_k\|^2\)。
由 \(z_k=y_k+a g_k-e_k\) 与锚点不等式，
\[
 \|z_{k+1}-x_*\|^2-\|z_k-x_*\|^2
 \le [-2s(a-\tau)+s^2]\|g_k\|^2+2s\langle g_k,e_k\rangle .
\]
合并并配方得
\[
\begin{aligned}
 P_{k+1}-P_k
 &\le[-2s(a-\tau)+(1+a)s^2]\|g_k\|^2
   +2s(1+a)\langle g_k,e_k\rangle-\frac{1-a^2}{a}\|e_k\|^2\\
 &= -s(a-\tau)\|g_k\|^2
  -\frac{1-a^2}{a}\left\|e_k-\frac{sa}{1-a}g_k\right\|^2 .
\end{aligned}
\]
第二行用到配方后 \(\|g_k\|^2\) 的系数为
\(-2s(a-\tau)+s^2(1+a)/(1-a)\)。
因 \(P_0=\|x_0-x_*\|^2+a\|G(x_0)\|^2\le(1+a)R^2\)，累加即得
\[
 \min_{0\le k<N}\|F(y_k)\|^2
 \le\frac1N\sum_{k=0}^{N-1}\|F(y_k)\|^2
 \le\frac{(1+a)^2L^2R^2}{(a-\tau)^2(1-a)N}.
 \tag{2}
\]

<a id="wm-ogda-correction"></a>

## WM-U2 v1.1　相邻差与上一残差的抵消

另取参数
\[
 u=a-\tau,\quad D=1-a^2,\qquad s=\frac{uD}{D+2ua},\quad
 b=\frac{sa}{D}=\frac{ua}{D+2ua}.
\]
有 \(0<s<u\le a,\ 0<b<1/2,\ bD=sa\)。记 \(d_k=g_k-g_{k-1}\)。
设
\[
 V_k=(1-b)\|z_k-x_*\|^2+b\|d_k\|^2-sa\|g_{k-1}\|^2 .
 \tag{3}
\]
**沿轨道非负，v1.1 订正。** 原 v1 把 \(z_k\) 写成 \(y_{k-1}+(a-s)g_{k-1}\)，遗漏 \(-a d_{k-1}\)。此等式撤回。采用反驳席的当步配方，以下证明不涉及前一步查询的距离。

记 \(w=y_k-x_*,\ g=g_k,\ h=g_{k-1}\)。由 \(z_k-x_*=w+ah\) 及 \(bD=sa\)，(3) 中 \(\|h\|^2\) 的系数为 \((1-b)a^2+b-sa=a^2\)。直接展开得
\[
\begin{aligned}
 V_k={}&\left\|a h+(1-b)w-\frac b a g\right\|^2+
 b(1-b)\|w\|^2+b(1-b/a^2)\|g\|^2+
 \frac{2b(1-b)}a\langle w,g\rangle\\
 \ge{}&\left\|a h+(1-b)w-\frac b a g\right\|^2+
 \frac{bu}a\|g\|^2\ge0 .
\end{aligned}
\]
这里用到 \(\|w\|\ge\|g\|\) 和 \(\langle w,g\rangle\ge-\tau\|g\|^2\)。合并后的系数为
\[
 b\left[2(1-b)\left(1-\frac{\tau}{a}\right)-\frac{bD}{a^2}\right]
 =\frac ba[2(1-b)u-s]=\frac{bu}{a}.
\]
初值 \(h=0\) 给出 \(V_0\le R^2\)。以上只依赖当前查询和合法回答，不要求 (3) 对各自独立的 \(w,g,h\) 半正定。

**递降。** 置
\[
 T_k=s^2\|g_k\|^2+sa(\|g_k\|^2-\|g_{k-1}\|^2)+sa\|d_k\|^2
 =s^2\|g_k\|^2+2sa\langle g_k,d_k\rangle .
\]
重复正势中的距离展开及相邻 Lipschitz 估计得
\[
 \|z_{k+1}-x_*\|^2-\|z_k-x_*\|^2\le-2su\|g_k\|^2+T_k,
 \qquad
 \|d_{k+1}\|^2\le\|s g_k+a d_k\|^2=T_k+a^2\|d_k\|^2 .
\]
分别乘以 \(1-b,b\) 相加，再减 \(sa(\|g_k\|^2-\|g_{k-1}\|^2)\) 得
\[
 V_{k+1}-V_k\le[-2(1-b)su+s^2]\|g_k\|^2+
 [sa-bD]\|d_k\|^2=-su\|g_k\|^2 .
\]
末式使用 \(s=(1-2b)u\)。因此
\[
 \min_{0\le k<N}\|F(y_k)\|^2\le
 \frac1N\sum_{k=0}^{N-1}\|F(y_k)\|^2
 \le \frac{D+2ua}{u^2D}\frac{L^2R^2}{N}.
 \tag{4}
\]
取 \(a=(2+\tau)/3\)，有 \(u=2(1-\tau)/3\)，\(2ua/D=4a/(1+a)<2\)，故 (4) 给出
\(27L^2R^2/[4(1-\tau)^2N]\)。这是 (1) 在此参数下的充分界，未声称常数最优。

**输出与收敛范围。** 两个证明都对全部前缀给出平方可和，从而同一无限运行的 \(F(y_k)\to0\)。对单个固定实例，尾段均值还给最优已查平方残差 \(o(1/N)\)，没有一致的小 \(o\) 声明。若必须最后一次查询达到保证，可将第 \(N\) 次用于重复查询前 \(N-1\) 次中的最优点，\(N\ge2\)，上界中的 \(N\) 改为 \(N-1\)。\(N=1\) 可用 \(L^2R^2\)。原始递推的最后查询没有由均值推出同速率。无需 \(x_*\) 来选最优已查点。

<a id="wm-min-chain"></a>

## WM-L1　每次查询至多揭示一个新坐标的 Minty 例

令初点为原点，\(d=N\) 对应最佳或末次已查输出，\(d=N+1\) 对应 \(N\) 次后可任选张成内输出。记 \(r=R/\sqrt d,\ c=r/2,\ x_*=r{\bf1}\)，方括号表示截断到指定闭区间。对坐标 \(t_i=x_i\) 和虚拟前项 \(t_0=r\)，设
\[
 U(t)=[t]_0^c,\quad W(t)=[r-t]_0^c,\qquad
 G_i(x)=-\min\{U(t_{i-1}),W(t_i)\}.
\]
对任意 \(p<q\)，\(U\) 的变化量是 \([p,q]\cap[0,c]\) 的长度，\(W\) 变化量的绝对值是 \([p,q]\cap[c,r]\) 的长度，二者之和至多 \(q-p\)。故
\(|\Delta U|^2+|\Delta W|^2\le|\Delta t|^2\)。
两元最小值对最大范数非扩张。逐行平方相加，每一输入的 \(U,W\) 各至多出现一次，故 \(G\) 全域 1-Lipschitz。每个非零 \(G_i\) 与 \(t_i-r\) 同号且模至多 \(|t_i-r|\)，从而
\(\langle G(x),x-x_*\rangle\ge\|G(x)\|^2\)。此构造的零集为 \([r,\infty)^d\)。

设 \(E_j=\operatorname{span}(e_1,\dots,e_j)\)。\(G(E_j)\subset E_{j+1}\) 对 \(0\le j<d\) 成立，所以从 \(k=0\) 开始的第 \(k\) 个查询在 \(E_k\)，最后一次查询在 \(E_{N-1}\)，额外输出在 \(E_N\)。按各自的维数选择，需评价点都满足 \(t_d=0\)。首个 \(t_i\le c\) 必有 \(G_i=-c\)。因此所有允许输出满足
\[
 \|F(x)\|^2\ge \frac{L^2R^2}{4d}.
\]
自适应张成系数无法改变此支集归纳。\(d\ge2\) 时取 \(0<t_1<c,\ t_2<0\)，其余坐标负，沿 \((1,M,0,\ldots,0)\) 走足够小的正步 \(\epsilon\)，唯一变化是 \(\Delta G_2=-\epsilon\)。于是
\(\langle\Delta G,\Delta x\rangle/\|\Delta G\|^2=-M\)。\(M\) 任意大，故该锚点性质允许所有有限成对共单调下界失效。

边界 \(\tau\ge1\) 可用循环正交移位 \(Se_i=e_{i+1}\)（末坐标回到首坐标），\(x_*=R e_d,\ G(x)=S(x-x_*)\)。Cauchy 不等式及等距性给出成对下界 \(-1\)。同样支集限制给出 \(\|F(x)\|^2=L^2(\|x\|^2+R^2)\)，初点反复查询实现最坏 \(L^2R^2\)。故对固定 \(\tau<1\)，结合 (2) 即为 \(\Theta_\tau(L^2R^2/N)\)，对固定 \(\tau\ge1\) 则为精确平台。

<a id="wm-cross-review"></a>

## 独立复核反驳席 v1

[反驳席报告](adversary.md) 的有符号截断例给出唯一零点。可避开分片边界求导。令 \(U(t)=[t]_0^c,\ W(t)=[t-r]_{-c}^c\)，则总变化仍满足 \(|\Delta U|+|\Delta W|\le|\Delta t|\)，因为非零斜率只分布在 \((0,c)\) 和 \((c,r+c)\)。函数
\(H(u,v)=\min\{u,\max\{-u,v\}\}\) 对最大范数非扩张，因其由三个 1-Lipschitz 函数作有限极值组成。故 \(H(U(t_{i-1}),W(t_i))\) 的向量化保持上述全域 Lipschitz 证明。前一坐标在 \(r\) 则门宽为正，输出为零迫使当前坐标在 \(r\)，从第一项递推给出唯一性。第一次低于或等于 \(c\) 的位置仍输出 \(-c\)。每次加 \(r e_{j+1}\) 的显式轨道只需已见回答 \(-Lc e_{j+1}\)，故等号在实例上确实能达到。

光滑版本把两段非零斜率区间改成 \((\delta,\delta+c_\delta)\) 及 \((r-c_\delta,r+c_\delta)\)，公共分界 \(s=\delta+c_\delta=r-c_\delta\)。\(\epsilon<\delta<r/3\) 保证 \(\epsilon<c_\delta\)，前项为 \(r\) 时，卷积域中门宽恒为 \(c_\delta\)。本坐标卷积后的截断在 \(r\) 附近有斜率 1，全域单调不减，因积核逐坐标偶对称而在 \(r\) 为零，所以只有这一零点。前项为零时门宽在卷积域中恒零。对首个 \(t_i\le s\)，任一核平移下，门宽与到 \(r\) 的差距均至少 \(c_\delta-\epsilon\)，且符号不变。于是 \(L^2(c_\delta-\epsilon)^2\) 的下界逐点成立，一致趋于 \(L^2R^2/(4d)\) 给出光滑类上确界的下界。未要求任何与 \(d,\epsilon\) 无关的二阶导数常数。

有符号移位满足 \(Q^d=(-1)^{d+1}I\)，首个基向量的前 \(d\) 个幂像张满全空间，所以复谱恰为相应全部根。相邻根间隔 \(2\pi/d\)，\(-1\) 在正中，故最小实部为 \(-\cos(\pi/d)\)，也是实对称部分的最小特征值。\(d=1\) 时 \(Q=I\) 亦成立。改符号不改变支集或等距性。因而 \(\tau\ge\cos(\pi/d)\) 的有限预算平台成立。阈值另一侧的全类精确值留待另证。

已在仓库根运行 [verify_global_chains.py](../../../code/weak_minty_acceleration/lower_pep/verify_global_chains.py)。\(N=2,3,4,5\) 两种输出计数均得到归一化 \(1/(4d)\) 与 \(1\)。该脚本检验有限个前缀值，未靠它证明全域 Lipschitz 界、卷积或谱断言。

**另一项压力测试。** 对平面直角旋转 \(J\)，\(G(x)=Jx/(1+\|x\|^2)\) 的径向与切向导数模为 \(|1-r^2|/(1+r^2)^2\) 与 \(1/(1+r^2)\)，均不大于 1。原点锚内积恒零，\(\dot x=-G(x)\) 在每个非零圆周上周期运行。取 \(x=t e_1,\ y=2t e_2\)，\(Je_1=e_2\)，则 \(\langle G(x)-G(y),x-y\rangle\to-3/2\) 而差范数趋零，成对条件失效。故 (2)、(4) 对这类连续动力有周期轨道的非线性旋转仍适用。相反，鞍点例 \(G=\operatorname{diag}(1,-1)\) 在第二坐标轴要求 \(\tau\ge1\)，落在这两条上界的参数域外。

<a id="wm-bohm"></a>

## OGDA+ 的已有参数范围及常数

[Böhm, arXiv:2201.12247v3](https://arxiv.org/pdf/2201.12247v3)，假设 1 式 (1)、算法 1、定理 3.1 和附录定理 A.1 式 (11)，页 1、6、16–17。原文锚点系数是 \(-\rho_B/2\)。取 \(\rho_B=2\tau/L,\ a_B=a/L,\ \gamma=s/a\)。原文初始化 \(u_{-1}=u_0\)，缓存 \(F(u_0)\)，首步为 \(u_1=u_0-sG(u_0)\)。(1) 的首步查询后改为 \(y_1=y_0-(a+s)G(y_0)\)，以后具有同一递推形式。两者每个新点各一次调用。

定理 3.1 的参数条件给 \(\tau<1/2\)。但定理 A.1 原文的显示条件为
\[
 a_B\lambda\gamma>\rho_B,\quad 0\le\lambda\gamma\le2,\qquad
 a_BL\le\frac{2-\lambda\gamma-\gamma}{2-\lambda\gamma+\gamma}.
\]
直接取 \(\lambda\gamma=1+\tau/a\)，最后一式等价于
\(s\le(a-\tau)(1-a)/(1+a)\)，恰可选 WM-U1 步长，任意 \(0<\tau<1\) 均可。原文假设 \(\rho_B>0\)，\(\tau=0\) 时可按同一不等式证明或用本报告 (2)。定理 A.1 控制已查平方残差平均值，右端为
\(\|u_0+a_B F(u_0)-x_*\|^2/[N a_B\gamma(a_B\lambda\gamma-\rho_B)]\)。
因此分母为 \(Ns(a-\tau)/L^2\)，分子统一至多 \((1+a)^2R^2\)。这里用的是定理的参数不等式，原文随后列出的 \(\rho_B<1/L\) 属较窄充分范围。单调用全范围不能据此主张首创。

进一步，设 \(p=a\lambda\gamma-2\tau\)。定理 A.1 显示条件要求 \(0<p<2u\) 且
\(s\le(2u-p)(1-a)/(1+a)\)，故其归一化分母至多
\[
 ps\le u^2(1-a)/(1+a)\le4(1-\tau)^3/27 .
\]
最后一步对 \(u^2(1-\tau-u)\) 取最大值。原文分子在 \(F(x)=L(x-x_*)\)、初距 \(R\) 时可达 \((1+a)^2R^2\)。由此 WM-U2 的 \((1-\tau)^{-2}\) 改进的是该定理直接给出的最坏上界对参数的依赖。这个比较没有给出 OGDA+ 真实最坏情形的下界，也未排除其他文献的同阶或更好估计。

<a id="wm-iclr-2025"></a>

## ICLR 2025 基线的点查询换算

[Pethick, Mavrothalassitis & Cevher, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，假设 3.1、算法 1、定理 6.1、推论 6.3 和附录 D，页 3、5、8、19、23。其 \(\rho\) 与此处同号同尺度。取 \(A=0\)，预解 \(J_{\gamma A}=I\)，\(S=F\)。令该文 \(\delta=\rho\)，固定松弛 \(\lambda_k=1\) 使 \(\kappa=1\)。定理给 \(K\) 轮外迭代中被接受的外推点 \(\bar z^k\) 的最佳平方残差
\[
 \min_{0\le k<K}\|F(\bar z^k)\|^2
 \le \frac{R^2}{K\gamma^2(1+\rho/\gamma-\sigma)^2}.
\]
推论的 \(\epsilon\) 是**平方**残差容许值。原文列出适合参数下内步上界
\(n=\lceil6(1-\tau)^{-1}\log(3/(1-\tau))\rceil\)。一轮从 \(z^k\) 开始，编号 \(0,\ldots,j\)，第 \(j\) 次内步验收，缓存上次验收测试的函数值，至多需 \(j+1\le n+1\) 次 \(F\)。每个内点和更新都在已见值张成的平移空间内。要输出上述最佳点需记录已查的 \(\bar z^k\)，不用额外调用。原算法的外变量末点并没有由该最小值受控。

**独立显式复算。** 写 \(\eta=1-\tau>0,\ q=1-\eta/2,\ \gamma=q/L,\ \sigma=\eta/(4q)\)。有 \(0<\sigma<1+\rho/\gamma\)。从 \(v_0=z^k\) 取 \(v_j=z^k-\gamma F(v_{j-1})\)，记 \(f_j=F(v_j)\)。若查到零立即终止。否则
\[
 \|f_j-f_{j-1}\|\le q^j\|f_0\|,\qquad
 \|f_0\|\le\|f_j\|+q\|f_{j-1}\|
 \le(1+q)\|f_j\|+q\|f_j-f_{j-1}\|.
\]
取 \(m=\lceil2\eta^{-1}\log(16/\eta)\rceil\le n\)，则 \(q^m\le\eta/16\)，
\(\|f_m-f_{m-1}\|/\|f_m\|\le q^m(1+q)/(1-q^{m+1})\le2\eta/15\le\sigma\)。
所以至迟第 \(m\) 步有 \(\langle f_{j-1},f_j\rangle\ge(1-\sigma)\|f_j\|^2\)，这正是该算法的验收式。置
\(\ell=\gamma\langle f_{j-1},f_j\rangle/\|f_j\|^2+\rho\ge\eta/(4L)\)。
锚点条件给 \(\langle z^k-x_*,f_j\rangle\ge\ell\|f_j\|^2\)，故
\(z^{k+1}=z^k-\ell f_j\) 至少降平方距离 \(\ell^2\|f_j\|^2\)。于是对任意 \(\epsilon>0\)，一次保证最佳平方残差不超过 \(\epsilon\) 的完整整数预算为
\[
 (m+1)\left\lceil\frac{16L^2R^2}{\eta^2\epsilon}\right\rceil
 \quad\text{次点调用}.
\]
范数容差 \(\epsilon_{\rm norm}\) 要代入 \(\epsilon=\epsilon_{\rm norm}^2\)。这项复算取确定参数，未将论文的极限松弛系数用于任意有限前缀。

## 文献与相邻结果边界

- [Tran-Dinh & Nguyen-Trung, arXiv:2501.04585v2](https://arxiv.org/pdf/2501.04585v2)，页 9–10 的成对定义及定理 5.3、式 (56)–(58)。取附加算子为零，其 \(2L\rho_{\rm TD}<1\) 加速结论要求**每对**图点的系数 \(-\rho_{\rm TD}\)，控制最后迭代平方残差。WM-L1 与平面旋转例无法使用该前提。
- [LongTails 的 Euclidean Weak Minty 原始条目](https://k3nfalt.github.io/longtails/setups/EuclideanWeakMinty/) 已声明更宽的随机任意点查询模型下期望范数容差 \(\epsilon\) 所需调用 \(\Omega(\min\{L^2R^2/\epsilon^2,d^{1/3}\})\)，困难例取 \(\rho=0\)。条目有 \(0\le\rho_{\rm LT}L\le1/20,\ d\ge257,\ 28\epsilon\le LR\) 的参数限制。本席仅核公开声明，未独立运行 Lean。此处的自足证明不依赖该条目。
- [迁移席 v1](translator.md) 第 I–IV 节已另行复核。其 \(\tau<1\) 的同伦下界由 \(\lambda^2-2\lambda t\ge-t^2\) 给出。对 \(\lambda>t\)，\(\|u\|\le\|h\|+\lambda\|f\|\le(2\lambda-t)\|h\|/(\lambda-t)\)，足以排除另一锚原像，并在锚点可微时给非零局部度。不可微漏解例成立。旋转取等验证了固定松弛的边界。随预算放大步长须另计资源。球面递推中首列导数与余列正交，余列同乘首角正弦，故删末维后范数仍至多 1。逐坐标的预解方程左边斜率下界为 1（差商意义），满射且单值。第 \(i\) 步的第 \(i\) 个坐标至多 \(\lambda_i\delta\)，令后续权重全零，补充后续方向不改变任何既有回答。公用 \(\delta\) 仅依赖预给预算，方向约束在 \(d\ge2(N+h)\) 时均可满足。由此核得固定步长阶、可增长步长的单次保证及 \(B=0\) 的 \(4/\pi^2\) 下界。后者常数优于 WM-L1，截断变体另具有唯一零点和更强的锚点条件。

下一复核重点为 \(\tau\uparrow1\) 的统一上、下界间隙以及 WM-U2 与后续同类方法的精确比较。这里未宣称任何全球首创性。
