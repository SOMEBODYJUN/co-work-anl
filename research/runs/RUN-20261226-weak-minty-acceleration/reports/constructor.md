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

<a id="wm-joint-upper-v2"></a>

## 联合上界与一步记忆法的限制

沿用 (1) 前的问题、零点和归一化，记 \(\delta=1-\tau\in(0,1]\)。在 \(N\) 次确定性跨度查询中，最佳已查点满足如下可达上界，因而同一上界也适用于允许额外跨度输出的 minimax 值。
\[
 \boxed{\ \min_{j<N}\|F(x^j)\|^2
 \le L^2R^2\min\left\{1,\frac{18761}{\delta N}\right\}.\ } \tag{5}
\]
这里 \(x^j\) 指下述分块算法的全部已查点。若要求最后一次查询也达到保证，\(N\ge2\) 时保留一次调用重查前 \(N-1\) 次中的最佳点，(5) 以 \(N-1\) 代 \(N\)。\(N=1\) 查初点。下文给出更直接的取整界与另一个适用于指定容差的停止规则。

**先例与范围。** (5) 是 [LongTails 固定版本](https://github.com/k3nfalt/longtails/tree/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails) 中点值分支的直接推论。具体为 Algorithms/FullRangeWeakMintyHalpern.lean 的 values，Proofs/FullRangeWeakMintyHalpernResidual.lean 的 energy_step、relative_error，Geometry 同系列文件的 moderate、large、project_progress，Execution 的 block、certified、value_accurate 及 Budget 的 value_margin_bound。原文 \(\rho_{\rm LT}=2\tau/L\)，故 \(1-\rho_{\rm LT}L/2=\delta\)。顶层 Theorems 的混合结果使用二阶模型。所取子引理 value_accurate（Execution 第 128 行起）仅要求 Lipschitz、锚点不等式、初距与参数范围。其辅助通道可令 \(J\equiv0\)，算法只用第一通道，既不接收导数，也不使用 \(x_*\)。假设 \(F(x_*)=0\) 在 (5) 只用于平凡上界。对上述两个点值分支及其递归导入的仓库文件作源码检查，未发现额外公理声明或未证占位。未在本机运行 Lean 内核或打印公理依赖。下面独立重构实数算术中的证明。

### 每块算法与相对误差

置 \(t=\delta^{1/4}\)，\(K=\lceil 2+32/\sqrt\delta\rceil\)，\(B=2K+3\)。给定中心 \(c\)，从 \(p_0=c\) 做
\[
 p_{j+1}=c-\frac{j+1}{j+2}G(p_j),\qquad 0\le j<K.
\]
一次内循环返回 \(p_K,G(p_K)\)，含端点共计 \(K+1\) 次点查询。每块从 \(w\) 开始，第一块 \(w=x_0\)。

1. 查 \(b=G(w)\)。在 \(c=w-b/2\) 运行一次内循环，得 \(y,v=G(y)\)。
2. 若 \(t\|v\|\le\|b\|\)，取 \((p,g)=(y,v)\)。否则在 \(m=(w+2y)/3\) 再运行一次内循环，取 \((p,g)=(u,f)\)，其中 \(u\) 为第二个端点，\(f=G(u)\)。
3. 对所取的非零 \(g\)，令
   \[
   d(p,g)=\langle g,w-p\rangle/\|g\|-(1-\delta)\|g\|,
   \qquad w^+=w-d(p,g)g/\|g\|.
   \]
   任一已查零值可直接返回。所有运算只作仿射组合或使用已见回答，保持跨度。每块至多 \(B\) 次调用。

内循环无需假设预解单值或求得精确解。记 \(h_j=p_j-c,\ v_j=G(p_j),\ r_j=h_j+v_j\)，以及
\[
 E_j=\tfrac j2\|r_j\|^2+\langle r_j,h_j\rangle .
\]
代入 \(h_{j+1}=-(j+1)v_j/(j+2)\)，展开内积得
\[
 (j+2)E_{j+1}-(j+1)E_j
 =\tfrac{(j+1)(j+2)}2
 \big(\|v_{j+1}-v_j\|^2-\|h_{j+1}-h_j\|^2\big)\le0 .
\]
由 \(E_0=0\)，有 \((K/2+1)\|r_K\|^2\le\langle r_K,v_K\rangle\)。从而
\[
 \|r_K\|\le\tfrac{2}{K+2}\|v_K\|\le t^2\|v_K\|/16.
 \tag{6}
\]

### 两个端点的几何估计

证明每块均有 \(d(p,g)\ge t\|b\|/16\)。置 \(r=y-c+v\)，\(\mathcal L(p,g;q,h)=\|p-q\|^2-\|g-h\|^2\)，对所用两个图点有 \(\mathcal L\ge0\)。

若 \(t\|v\|\le\|b\|\)，直接代入 \(y-w=r-v-b/2\) 得
\[
 d(y,v)\|v\|=\delta\|v\|^2+\tfrac18\|b\|^2
 -\tfrac23\langle v,r\rangle+\tfrac16\langle b,r\rangle
 -\tfrac16\|r\|^2+\tfrac16\mathcal L(y,v;w,b).
\]
由 (6)，\(\|r\|\le t\|b\|/16\) 且 \(\|v\|\|r\|\le\|b\|^2/16\)。故右侧至少为
\((1/8-5/96-1/1536)\|b\|^2\ge t\|b\|\|v\|/16\)。

若 \(\|b\|<t\|v\|\)，记 \(s=u-m+f\)。代入 \(u-w=s-f+2(y-w)/3\) 得
\[
\begin{aligned}
 d(u,f)\|f\|={}&\delta\|f\|^2+\tfrac16\|b\|^2+\tfrac13\|v\|^2
 -\tfrac19\|y-w\|^2-\tfrac12\|s\|^2-\tfrac23\langle f,r\rangle\\
 &+\tfrac16\mathcal L(u,f;w,b)+\tfrac13\mathcal L(u,f;y,v).
\end{aligned}
\]
有 \(\|y-w\|\le25\|v\|/16\)。由 (6) 分别控制 \(r,s\)，记 \(X=t^2\|f\|,\ V=\|v\|\)，右侧至少为
\[
 \frac{511}{512}X^2+\frac{143}{2304}V^2-\frac{XV}{24}
 \ge \frac{X^2}2+\frac{V^2}{32}-\frac{XV}{24}
 \ge\frac{XV}{16}\ge\frac{t\|b\|\|f\|}{16}.
\]
这就给出所需的统一深度。

由锚点不等式，\(\langle g,w-x_*\rangle\ge d(p,g)\|g\|\)。因此
\[
 \|w^+-x_*\|^2\le\|w-x_*\|^2-d(p,g)^2
 \le\|w-x_*\|^2-\frac{\sqrt\delta}{256}\|G(w)\|^2.
 \tag{7}
\]
在固定 \(N\) 下，不设正容差的算法可完成 \(M=\lfloor N/B\rfloor\) 块，余数可重查最佳点。若 \(M\ge1\)，累加 (7) 给出 \(256L^2R^2/(M\sqrt\delta)\)。因 \(B\le73/\sqrt\delta\)，当 \(\delta N>18761\) 时该界至多为
\[
 \frac{18688L^2R^2}{\delta N-73\sqrt\delta}
 \le \frac{18761L^2R^2}{\delta N}.
\]
更短预算取初点即得 (5)。若采用原文停止规则，遇到范数不超过 \(\epsilon>0\) 的块首或内循环端点就停，未停的每块降距严格大于 \(\sqrt\delta\,\epsilon^2/(256L^2)\)。因而在
\[
 (2K+3)\left(1+\left\lfloor
 \frac{256 L^2R^2}{\sqrt\delta\,\epsilon^2}\right\rfloor\right)
\]
次点调用内必有已查合格点，剩余调用重复该点。两种输出保证都未声称原始未停递推的最后查询同速率。

### 一步记忆算法的已查点障碍

[同一 LongTails 版本](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyFirstOrder.lean) 的 value_execute_accurate 另给 \(8/(\delta^2 N)\) 量级。其步长 \(a=1-\delta/4,\ s=\delta/4\) 和势
\(\|z_k-x_*\|^2+\|g_k-g_{k-1}\|^2-2as\|g_{k-1}\|^2\)
已有相邻差、负历史项和合法状态配方。式 (3) 的参数和权重不同。下列同类下界说明对这类查询点单独优化势函数的局限。

考虑 (1) 的变参数版本，即每次以 \(a_k,s_k\) 代 \(a,s\)，系数可依赖历史。只要
\(1-\delta\le a_k\le1,\ 0\le s_k\le2\delta\)，存在二维全域光滑实例，使所有 \(N\) 个已查点均有
\[
 \|F(y_k)\|^2\ge \frac{L^2R^2}{8192}
     \min\{1,1/(\delta^2N)\}. \tag{8}
\]
若放宽为 \(0\le a_k\le1\)，包括任意时刻取 \(a_k=0\) 清空记忆、保留中心 \(z_k\)，则 (8) 右侧的最小值中再加入 \(1/\sqrt{\delta N}\)，在 \(N\ge\delta^{-3}\) 时仍为原界。

**证明。** 把实平面视作复数，令 \(x_*=0,\ x_0=R,\ G(y)=\mu y\)，其中 \(|\mu|=r\le1/32,\ \Re\mu=-(1-\delta)r^2\)。这使锚点条件恒取等。置 \(u_k=g_k/z_k\)，则
\[
 u_0=\mu,\qquad u_k=\mu-\frac{a_k\mu u_{k-1}}{1-s_{k-1}u_{k-1}},
 \qquad z_{k+1}=(1-s_ku_k)z_k .
\]
归纳中 \(|u_{k-1}|\le2r\) 使分母模至少 \(7/8\)，进而 \(|u_k-\mu|\le3r^2\)，\(r/2\le|u_k|\le2r\)。故所有比值良定。

先取 \(a_k\ge1-\delta\)，用 \(\bar u=\mu/(1+\mu)=\mu-\mu\bar u\) 比较。因
\[
 \left|1-\frac{a_k}{1-s_{k-1}u_{k-1}}\right|
 \le \frac{(1+4r)\delta}{1-4r}\le\tfrac32\delta ,
\]
有 \(|u_k-\bar u|\le r|u_{k-1}-\bar u|+3\delta r^2\)。
初差至多 \(2r^2\)，而 \(\Re\bar u=\delta r^2/|1+\mu|^2\le2\delta r^2\)，所以
\(\Re u_k\le6\delta r^2+2^{1-k}r^2\)。
取 \(r^2=\min\{1,1/(\delta^2N)\}/1024\)。逐项用
\(|1-s_k u_k|^2\ge1-24\delta^2r^2-8\delta r^2 2^{-k}\)，各项扣减总和至多 \(40/1024\)，故 \(|z_k|^2\ge R^2/2\)。再用 \(|u_k|\ge r/2\) 即得 (8)。

若 \(a_k\) 可低至 0，令 \(a_0=0\)（不影响初值）。上面的分母界和 \(|u_k-\mu|\le3r^2\) 给出
\[
 |u_k-\mu+a_k\mu^2|\le8r^3,\qquad
 \left|\frac{u_k}{1-s_k u_k}-\mu-(s_k-a_k)\mu^2\right|\le64r^3 .
\]
第一式直接代回递推，界为 \((3+4)r^3/(1-4r)\)。第二式展开为 \(u_k+s_ku_k^2+s_k^2u_k^3/(1-s_ku_k)\)，误差至多 \((8+18+32/(1-4r))r^3\)。因
\(\Re\mu^2\ge-r^2,\ |\Re\mu^3|\le3r^4\)，再代回递推得 \(\Re u_k\le\delta r^2+70r^4\)。改取
\[
 r^2=\min\{1,1/(\delta^2N),1/\sqrt{\delta N}\}/1024 .
\]
此时各因子扣减总和至多 \(4N\delta^2r^2+280N\delta r^4<1/2\)，同理得证。

此障碍只约束所列递推的已查点。在该平面，两个不共线的回答即可张满空间，不能用 (8) 约束额外跨度输出，更不能用它代替 (5) 对应的全算法下界。

### 与 (5) 匹配的全域分块下界

以下沿用 (5) 的问题类，包括 \(N\) 次查询后的额外跨度输出。令 \(\mathfrak M_N(\tau)\) 为这一输出合同的最坏平方残差 minimax 值。本节给出
\[
 \boxed{\quad
 \frac{L^2R^2}{2500^2(1+64\delta N)}
 \ \le\ \mathfrak M_N(1-\delta)
 \ \le\ L^2R^2\min\{1,18761/(\delta N)\}\quad}
 \qquad (0<\delta\le1,\ N\ge1). \tag{9}
\]
因此联合阶为 \(\Theta(L^2R^2\min\{1,1/(\delta N)\})\)，比较常数与 \(N,\delta\) 无关。没有给出锐乘法常数。构造先用一段圆弧上的多项式估计得到单个块，块间仅通过一个截断标量耦合。关键是同一个块既能使线性跨度延迟增长，又保留足够的 Lipschitz 余量。以下只构造全域 Lipschitz 算子，未声称分块下界也适用于光滑子类。

若 \(\delta\ge1/64\)，[WM-L1](#wm-min-chain) 取 \(d=N+1\) 已给下界。以下令
\[
 0<\delta\le1/64,\quad m=\lfloor (64\delta)^{-1}\rfloor,\quad
 \alpha=3/4,\quad H=1/(4\sqrt\delta),\qquad
 \Gamma=\left\{\lambda=\frac1{\alpha+i v}-1:\ |v|\le H\right\}.
\]
圆弧上有
\[
 \begin{aligned}
 D_\lambda=1-|\lambda|^2&=\tfrac12|1+\lambda|^2>0,\qquad
 |\lambda|\ge 1/3,\\
 \Re\lambda+(1-\delta)|\lambda|^2
 &=\frac{1-\alpha}{\alpha^2+v^2}-\delta|\lambda|^2\ge0 .
 \end{aligned} \tag{10}
\]
第一行用 \(\Re(1+\lambda)=\alpha|1+\lambda|^2\) 与 \(|1+\lambda|\le4/3\)，第二行用 \(\delta(\alpha^2+H^2)\le9/1024+1/16<1/4\)。

**圆弧估计。** 对任意次数至多 \(m\) 的多项式 \(p\) 有
\[
 \max_{|\lambda|\le1/10}|p(\lambda)|
 \le4\max_{\lambda\in\Gamma}|(1+\lambda)^2p(\lambda)|.
 \tag{11}
\]
置 \(Q(\lambda)=(1+\lambda)^2p(\lambda)\)，\(n=m+2\)。考虑
\[
 s(w)=\alpha+(H/2)(w^{-1}-w),\qquad
 B(w)=\frac{w-w_0}{1-w_0w},
\]
其中 \(w_0\in(-1,0)\) 为 \(s(w_0)=0\) 的根。另一根为 \(-1/w_0>1\)。函数
\(B(w)^nQ(1/s(w)-1)\) 在闭单位盘上解析，因 \(w_0\) 处至多 \(n\) 阶极点已抵消，\(1/s\) 在零点可解析延拓。圆周上 \(|B|=1\)，且 \(s(w)\in\alpha+i[-H,H]\)。由最大模原理，盘内函数模至多 \(\max_\Gamma|Q|\)。

对 \(|\lambda|\le1/10\)，令 \(s=1/(1+\lambda)\)，则 \(|s-\alpha|\le1/9+1/4<3/8\)，\(\Re s>\alpha\)。方程 \(s(w)=s\) 的两根乘积为 \(-1\)，均不在圆周上，取盘内根。由 \(\Re(s-\alpha)=(H/2)(|w|^{-2}-1)\Re w\) 知 \(\Re w>0\)。所以
\[
 1-|w|^2\le|1-w^2|\le2|s-\alpha|/H,\quad
 1-w_0^2\le2\alpha/H,\quad |1-w_0w|\ge1 .
\]
因此
\[
 1-|B(w)|^2=\frac{(1-|w|^2)(1-w_0^2)}{|1-w_0w|^2}
 \le18\delta<1/2 .
\]
用 \(-\log(1-u)\le2u\)（\(0\le u\le1/2\)）得
\(|B(w)|^{-n}\le\exp(18\delta n)\le\exp(54/64)<3\)。最后除以 \(|1+\lambda|^2\ge81/100\) 即得 (11)。

**单块与不可见方向。** 取 \(\sigma=1/1024\)。将 (11) 用于实系数多项式。对每个 \(x\in[0,\sigma]\) 用半径 \(1/20\) 的 Cauchy 导数估计，再沿实线段积分，有
\[
 \left|\frac{p(0)-p(\sigma)}{\sigma}\right|
 \le 80\max_{\Gamma}|(1+\lambda)^2 p(\lambda)|.
\]
于是存在有限个 \(\lambda_j\in\Gamma,\ \omega_j\in\mathbb C,\ \sum_j|\omega_j|\le80\)，使
\[
 \frac{p(0)-p(\sigma)}{\sigma}
 =\Re\sum_j \omega_j(1+\lambda_j)^2p(\lambda_j)
 \qquad(\deg p\le m). \tag{12}
\]
事实上，在次数至多 \(m\) 的实多项式空间的对偶中，取
\(p\mapsto\Re[\xi(1+\lambda)^2p(\lambda)]\)，\(|\xi|=1,\ \lambda\in\Gamma\) 生成的凸包。它是紧集，因为任一凸组合有超过 \(m+2\) 项时可用仿射相关性消去一项，直至至多 \(m+2\) 项。若 (12) 左侧的泛函除以 80 不在该凸包，严格分离提供一个违反导数界的实多项式。故可取至多 \(m+2\) 个节点。

把复平面当作实二维内积空间，内积为 \(\Re(\bar u v)\)。设 \(A_h=\operatorname{diag}(\lambda_j)\)，\(D_h=I-A_h^\top A_h\)。选择 \(z_h,q_h\) 使
\[
 \overline{q_{h,j}}z_{h,j}=\omega_j(1+\lambda_j)^2,\qquad
 |q_{h,j}|=|z_{h,j}|=\sqrt{|\omega_j|}|1+\lambda_j|.
\]
由 (10) 及权重和，两个向量的范数都小于 12，乘 \(D_h^{-1/2}\) 后的范数平方都至多 160。在直和中增添一个实坐标，取
\[
 A=\operatorname{diag}(\sigma,A_h),\qquad
 z=(1,z_h/2048),\quad q=(1,2q_h),\qquad D=I-A^\top A .
\]
由 (12)，
\[
 \langle q,p(A)z\rangle=p(0),\quad
 \langle q,z\rangle=1,\quad
 \langle q,A^kz\rangle=0\quad(1\le k\le m). \tag{13}
\]
此外 \(D\succ0\)，\(A\) 可逆，\(\langle Au,u\rangle\ge-(1-\delta)\|Au\|^2\) 对所有 \(u\) 成立。令
\[
 c=\langle Az,z\rangle,\qquad b=A^\top z/c .
\]
以下常数也约束所有节点数和维数。由直和和 (10)，
\[
 \begin{aligned}
 c&\ge1/1024-144/2048^2>1/1100,\qquad \|z\|\le11/10,\\
 \|D^{-1/2}q\|^2&\le1/(1-\sigma^2)+640<26^2,\qquad
 \|A^{-\top}q\|^2\le1024^2+36\cdot144<1100^2,\\
 \|D^{-1/2}Az\|^2&=\|D^{-1/2}A^\top z\|^2
 \le 1/(1024^2-1)+160/2048^2<1/150^2.
 \end{aligned} \tag{14}
\]
特别地，\(\|D^{-1/2}b\|<8\)。因 \(A\) 在各平面为复数乘法且与 \(D\) 可交换，\(\|D^{-1/2}A^\top Az\|\) 和 \(\|Az\|\) 也均小于 \(1/150\)。

**全域拼接。** 取 \(J=1+\lfloor N/(m+1)\rfloor\le1+64\delta N\)，以 \(x_i\) 表示第 \(i\) 个实向量块，\(Z=(z,\ldots,z)\)。记 \([u]_a^b=\min\{b,\max\{a,u\}\}\)。定义
\[
 \begin{aligned}
 h_1&=0,\qquad h_i=[1-2\langle q,x_{i-1}\rangle]_0^1\quad(i>1),\\
 t_i&=\langle b,x_i-z\rangle,\qquad s_i=[t_i]_{-h_i}^{h_i},\\
 \mathcal G_i(x)&=A(x_i-z-s_i z).
 \end{aligned} \tag{15}
\]
显然 \(\mathcal G(Z)=0\)。写 \(u_i=x_i-z-s_i z\)，因 \(\langle b,z\rangle=1\)，有
\[
 \langle \mathcal G_i(x),x_i-z\rangle+(1-\delta)\|\mathcal G_i(x)\|^2
 =\langle Au_i,u_i\rangle+(1-\delta)\|Au_i\|^2+c s_i(t_i-s_i)\ge0 .
\]
末项非负来自对称截断。逐块相加即全域锚点条件。

任取两点，记变化为 \(\Delta\)，\(W^2=\sum_i\|D^{1/2}\Delta x_i\|^2\)。截断分别对输入、半宽均为 1-Lipschitz，故由 (14) 及三角不等式，
\[
 \|\Delta s\|_{\ell^2}\le\|\Delta t\|_{\ell^2}+\|\Delta h\|_{\ell^2}
 \le(8+2\cdot26)W=60W .
\]
展开块平方和，用 \(\langle A\Delta x_i,Az\rangle=
\langle D^{1/2}\Delta x_i,D^{-1/2}A^\top Az\rangle\)，得
\[
 \|\Delta\mathcal G\|^2
 \le\|\Delta x\|^2-W^2+
   2W\|\Delta s\|_{\ell^2}/150+\|\Delta s\|_{\ell^2}^2/150^2
 \le\|\Delta x\|^2-W^2/25 .
\]
所以 (15) 在整个直和空间上非扩张。验证不需把有限回答表延拓成算子。

**查询归纳。** 记 \(E_\ell=\{0\}\)（\(\ell\le0\)），\(E_\ell=\operatorname{span}\{Az,\ldots,A^\ell z\}\)（\(1\le\ell\le m\)），并在 \(\ell>m\) 时令 \(E_\ell\) 为整个单块空间。从零初点开始，\(j\) 次查询后回答所张成空间中任一点的第 \(i\) 块均在
\[
 E_{j-(i-1)(m+1)}. \tag{16}
\]
初始显然。假定 (16) 对 \(j\) 成立，第 \(j+1\) 次查询点在这个空间中。若 \(\ell=j-(i-1)(m+1)\ge0\)，由 \(A x_i-(1+s_i)Az\) 的形式，新回答在 \(E_{\ell+1}\)。若 \(\ell<0\)，必有 \(i>1\)，该块 \(x_i=0\)，前块在 \(E_{\ell+m+1}\subseteq E_m\)。由 (13) 得 \(h_i=1,\ t_i=s_i=-1\)，新回答该块仍为零。结合空间嵌套即得归纳。

取 \(j=N\)，末块的下标 \(N-(J-1)(m+1)\le m\)，故任一允许输出均有 \(\langle q,x_J\rangle=0\)。取首个 \(\langle q,x_i\rangle<1/2\) 的块，则 \(h_i=0\)，由 (14) 得
\[
 \tfrac12<|\langle q,x_i-z\rangle|
 =|\langle A^{-\top}q,\mathcal G_i(x)\rangle|
 \le1100\|\mathcal G_i(x)\|.
\]
最后令 \(r=R/(\sqrt J\|z\|)\)，在原尺度取 \(x_0=0,\ F(x)=Lr\mathcal G(x/r)\)，零点 \(r Z\) 与初点距离为 \(R\)。缩放保持 (16) 的线性空间，且 \(\|F(x)\|\ge LR/(2500\sqrt J)\)。这给出 (9)。总实维数至多 \(J(2m+5)\)。同一算子同时限制全部已查点和额外跨度输出，对自适应系数没有大小限制。

### 有限实例与恒等式复算

从仓库根运行下列命令，环境为 Python 3.12.16、SymPy 1.14.0、NumPy 2.3.5，无随机采样。

```sh
python3 research/code/weak_minty_acceleration/joint_upper/verify_gate.py
python3 research/code/weak_minty_acceleration/joint_upper/verify_halpern.py
```

[分块脚本](../../../code/weak_minty_acceleration/joint_upper/verify_gate.py)对 \(m=1,2,4,8,12,16,20,24,\ \delta=1/(64m)\) 取 \(v_j=(2j-m)/m\)，用 Lagrange 基求 (12) 的高斯有理数权重。为保持有理运算，脚本将每个乘积拆为两个模可不同的因子，直接检查 (13)–(14)。[输出](../../../code/weak_minty_acceleration/joint_upper/gate.txt)中各例权重绝对值和严格小于 \(4,3,3,5,8,19,33,67\)。前 \(m\) 次幂的内积精确为零，第 \(m+1\) 次非零。每例另以 49 个两块输入检查锚点条件及 1176 对全域 Lipschitz 估计，一共 9408 对。有限例的节点选择没有用于一般存在性证明。

[上界脚本](../../../code/weak_minty_acceleration/joint_upper/verify_halpern.py)逐坐标符号展开能量式和两条几何恒等式，余项均为零。取 \(L=R=1,\ 1/\delta=1,16,256,4096\)，对 (8) 所用旋转型算子（另取模 \(1,1/4\)）和 16 维有符号截断链各运行 8 个完整块。浮点比较以 \(2\cdot10^{-10}\) 为绝对容差，内循环误差和深度分别再按 \(1+\|c\|\)、\(1+\|v\|\) 放大。[输出](../../../code/weak_minty_acceleration/joint_upper/halpern.txt)同时给出两条分支和端点调用数，合计每例在 288 至 32824 次之间。数值回归只检查有限轨道。

<a id="wm-blackbox-constructor-v3"></a>

## v3　光滑分块算子的任意点随机查询下界

以 [C543 的问题类和式 (10)–(14)](../../../topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax) 为起点。固定 \(L,R>0,\ 0<\delta=1-\tau\le1,\ N\ge1\)。维数可增长，算法只知公开参数和初点。一次查询在任意有限向量 \(x\) 处精确得到 \(F(x)\)，共至多 \(N\) 次。所有查询点和另一个输出 \(\hat x\) 均可自适应选择，无跨度和范数限制。随机策略为关于内部随机种子及所见历史联合可测的规则。种子独立于问题。令 \(B\) 为全部已查点和输出中最小的真平方残差。提前停止时，可保留原输出并补足查询。

**下界。** 存在仅依赖参数的有限维实例分布，其每个实例都是全域 \(C^\infty\)、\(L\)-Lipschitz 的单值映射，具有唯一零点 \(x_*\)，满足
\[
 \|x_0-x_*\|=R,\qquad
 \langle F(x),x-x_*\rangle\ge-\frac{\tau}{L}\|F(x)\|^2
 \quad(\forall x).
\]
设
\[
 m=\min\{N,\lfloor1/(64\delta)\rfloor\},\qquad
 J=1+\lfloor N/(m+1)\rfloor\le1+64\delta N .
\]
对每个可测策略，均有
\[
 \Pr_{F,\,\mathrm{seed}}\!\left\{B\ge\frac{L^2R^2}{2323^2J}\right\}
 \ \ge\ 15/16 . \tag{B1}
\]
因而对每个随机算法有一个固定实例，使同一事件关于该算法种子仍有至少 \(15/16\) 的概率。特别地，该实例上
\[
 \mathbb E_{\mathrm{seed}} B
 \ \ge\ \frac{15L^2R^2}{16\cdot2323^2 J}
 \ >\ \frac{L^2R^2}{2400^2(1+64\delta N)} .
\]
对任意确定性策略，即使不作可测性假设，也有固定实例使 (B1) 中的事件必然成立。上界沿用 C543 的确定性点值法。这给出任意点算法在光滑类和原全域 Lipschitz 类的同一联合阶。此处的光滑性不另规定高阶导数的统一常数，oracle 不返回导数。

### 加权单块余量

若 \(m\ge1\)，沿用 C543 的圆弧、Blaschke 因子和 \(n=m+2\)。在其式 (11) 的证明中，\(u=1-|B(w)|^2\le18\delta\) 且 \(n\delta\le3/64\)，故
\[
 -n\log|B(w)|\le\frac{9n\delta}{1-18/64}\le27/46<3/5 .
\]
用级数得 \(e^{3/5}\le 1+3/5+(9/50)/(1-1/5)<19/10\)。式 (11) 右侧系数可改为 \((19/10)/(81/100)\)。取 \(\sigma=1/1024\)，在 \([0,\sigma]\) 上用半径 \(99/1000\) 的 Cauchy 估计，该半径加 \(\sigma\) 小于 \(1/10\)。于是式 (12) 的权重和可取
\[
 \sum_j|\omega_j|\le(19/10)/(81/100)/(99/1000)<24 .
\]
仍用原实凸包分离和等模分拆，取 \(p\le 2m+5\) 维的
\(A=\operatorname{diag}(\sigma,A_h),\ z=(1,z_h/2048),\ q=(1,2q_h)\)。
若 \(m=0\)，直接取 \(p=1,\ A=\sigma,\ z=q=1\)。

置 \(D=I-A^\top A,\ c=\langle Az,z\rangle,\ b=A^\top z/c\)。由 C543 的谱公式和矩恒等式，二者都满足
\[
\begin{gathered}
 D\succ0,\quad \|A^{-1}\|\le1024,\quad
 \langle Au,u\rangle+\tau\|Au\|^2\ge0\quad(\forall u),\\
 \langle b,z\rangle=\langle q,z\rangle=1,\qquad
 \langle q,A^kz\rangle=0\quad(1\le k\le m),\\
 c>1/1100,\quad \|z\|<1.01,\quad \|A^{-\top}q\|<1100,\\
 \|D^{-1/2}q\|<14,\quad \|D^{-1/2}b\|<4,\quad
 \max\{\|Az\|,\|D^{-1/2}A^\top Az\|,\|D^{-1/2}Az\|\}<1/275 .
\end{gathered}\tag{B2}
\]
具体地，\(\|z_h\|^2=\|q_h\|^2\le 24(4/3)^2=128/3\)，两者经 \(D_h^{-1/2}\) 加权后的平方范数至多 \(48\)。于是
\(\|D^{-1/2}q\|^2\le1/(1-\sigma^2)+192\)，
\(\|D^{-1/2}Az\|^2\le1/(1024^2-1)+48/2048^2<1/275^2\)。
由正规性，\(A^\top z\) 的加权范数相等，\(A^\top Az\) 的加权范数不增。又 \(c\ge \sigma-(128/3)/2048^2\)，余式随即得到。

### 旋转前的光滑映射

每块空间为 \(\mathcal H=\mathbb R^p\otimes\mathbb R^M\)，用 \(e\) 表示副本空间 \(\mathbb R^M\) 的第一个单位向量。写 \(\bar A=A\otimes I_M,\ \bar D=D\otimes I_M,\ Z=z\otimes e\)。各块中的未知方向稍后独立旋转。令
\[
 M=(N+1)p(1+16J\cdot1792^2),\qquad d=JpM .
\]
这是 \(O(N^3)\) 维的一致选择。事实上 \(Jp\le5(N+1)\)，当 \(J\ge2\) 时用 \((J-1)(m+1)\le N\) 和 \(J(2m+5)\le5[(J-1)(m+1)+1]\) 即得，\(J=1\) 时直接用 \(m\le N\)。

取 \(f(t)=e^{-1/t}\)（\(t>0\)），其余处取零，令
\[
 \theta(t)=\frac{f(t)}{f(t)+f(1-t)},\qquad
 a(r)=\int_0^r[1-\theta(s-1)]\,ds,\qquad
 P(v)=a(\|v\|)\frac{v}{\|v\|},\quad P(0)=0 .
\]
在 \(r\le1\) 时 \(a(r)=r\)，在 \(r\ge2\) 时由反射对称性 \(a(r)=3/2\)。
径向、切向导数 \(a'(r),a(r)/r\) 均在 \([0,1]\) 中，故 \(P\) 为光滑非扩张映射。对所有 \(v\) 有
\[
 \langle P(v)-e,v-P(v)\rangle\ge0 . \tag{B3}
\]
事实上，半径不超过 1 时第二因子为零，否则该内积为
\((a(r)-\langle e,v/r\rangle)(r-a(r))\ge0\)。

以 \(\rho(u)=C f(1-1024u^2)\) 为积分为 1 的非负光滑核，置
\[
 g=\rho*\left[t\mapsto\min\{1,\max\{0,(8/3)(t-3/32)\}\}\right].
\]
于是 \(g\) 光滑非降，导数不超过 \(8/3\)，在 \(t\le1/16\) 时为零，在 \(t\ge1/2\) 时为一。令
\[
 T(X)=\frac{\langle q\otimes e,X\rangle}
 {\sqrt{1+\|\bar D^{1/2}X\|^2/64}},\quad
 h_1=0,\quad h_i=1-g(T(X_{i-1}))\quad(i>1).
\]
定义
\[
 v_i=(b^\top\otimes I_M)X_i,\quad
 w_i=(1-h_i)e+h_iP(v_i),\quad
 \mathcal G_i(X)=\bar A X_i-Az\otimes w_i . \tag{B4}
\]
在 \(h_i=1\) 时，该块回答关于副本空间的正交变换等变，其公式不含 \(e\)。这仍允许算法精确获知线性信息。后面的揭示过程将这些信息全部计入。

**全域锚点与零点。** 置 \(u_i=X_i-z\otimes w_i\)。由 \(\langle b,z\rangle=1\) 得
\[
\begin{aligned}
 \langle\mathcal G_i,X_i-Z\rangle+\tau\|\mathcal G_i\|^2
 &=\langle\bar A u_i,u_i\rangle+\tau\|\bar A u_i\|^2
    + c\langle w_i-e,v_i-w_i\rangle,\\
 \langle w_i-e,v_i-w_i\rangle
 &=h_i\langle P(v_i)-e,v_i-P(v_i)\rangle
   +h_i(1-h_i)\|P(v_i)-e\|^2\ge0 .
\end{aligned}
\]
由 (B2) 逐副本应用并由 (B3) 逐块求和，得到全域 WMVI。由于 \(T(Z)>1/2\)，\(\mathbf Z=(Z,\ldots,Z)\) 为零点。首块 \(h_1=0\)，零回答必有 \(X_1=Z\)，从而 \(h_2=0\)。归纳得唯一性。

**全域双点界。** 对任意两点用 \(\Delta\) 表示差，记 \(W^2=\sum_i\|\bar D^{1/2}\Delta X_i\|^2\)。映射 \(y\mapsto y/\sqrt{1+\|y\|^2/64}\) 的径向和切向导数均不超过 1，故 \(T\) 对加权范数的 Lipschitz 常数至多 14。由 \(\|P(v)-e\|\le5/2\) 和 (B2)，
\[
 \|\Delta w\|_{\ell^2}\le\|\Delta v\|_{\ell^2}+\tfrac52\|\Delta h\|_{\ell^2}
 \le (4+\tfrac52\cdot\tfrac83\cdot14)W<98W\quad(W>0).
\]
展开 (B4) 的双点平方差，交叉项用 \(\|D^{-1/2}A^\top Az\|\) 控制，得到
\[
 \|\Delta\mathcal G\|^2
 \le\|\Delta X\|^2-\big[1-2(98/275)-(98/275)^2\big]W^2
 \le\|\Delta X\|^2 .
\]

**残差判据。** 若 \(T(X_J)<1/2\)，取第一个 \(T(X_i)<1/2\) 的块。此时 \(h_i=0\)。若 \(\|\mathcal G_i(X)\|<1/2300\)，则
\[
 \|X_i\|\le\|Z\|+1024/2300<3/2,\qquad
 \langle q\otimes e,X_i\rangle>1-1100/2300=12/23>25/48 .
\]
分母小于 \(\sqrt{1+(3/2)^2/64}<25/24\)，故 \(T(X_i)>1/2\)，矛盾。于是
\[
 T(X_J)<1/2\quad\Longrightarrow\quad\|\mathcal G(X)\|\ge1/2300 . \tag{B5}
\]

### 独立旋转与条件揭示

令 \(U_i\) 为 \(\mathcal H\) 上独立的 Haar 正交矩阵，\(U=\operatorname{diag}(U_i)\)。取 \(x_0=0\)，原尺度的实例为
\[
 r_*=\frac{R}{\sqrt J\|z\|},\qquad
 F(x)=Lr_* U\mathcal G(U^\top x/r_*),\qquad x_*=r_*U\mathbf Z .
 \tag{B6}
\]
该分布在运行算法之前确定。正交变换和缩放保持全部全域结论。以下把外部点除以 \(r_*\)，将其第 \(i\) 块记为 \(y_i\)，内部坐标为 \(X_i=U_i^\top y_i\)。

取 \(E_t=0\)（\(t\le0\)），\(E_t=\operatorname{span}\{Az,\ldots,A^tz\}\)（\(1\le t\le m\)），\(E_t=\mathbb R^p\)（\(t>m\)）。记
\[
 K(S,t)=\mathbb R^p\otimes S+E_t\otimes e,\qquad
 t_i(j)=j-(i-1)(m+1).
\]
此处 \(E_t\otimes e=\{u\otimes e:u\in E_t\}\)。固定种子构造模拟器，初始各 \(S_i=0\)。经过 \(j\) 次查询后，模拟器已知 \(U_i\) 在 \(K(S_i,t_i(j))\) 上的限制。条件于已揭示信息，其余部分为独立均匀的正交延拓。算法从模拟器只接收点值。

**一次新输入的揭示。** 在第 \(j+1\) 个查询或 \(j=N\) 时的额外输出，先由已见历史确定外部向量。逐块略去下标，令 \(S=S_i,\ t=t_i(j),\ K=K(S,t)\)。把 \(y\) 分解为 \(U(K)\) 中的分量与正交分量。前者的逆像已知，后者非零时，其逆像 \(\xi\) 条件均匀分布于 \(K^\perp\) 中同半径的球面。正交分量为零时置 \(\xi=0\)。取适配 \(E_t\) 的第一因子正交基，令 \(S'\) 为 \(S\) 加上 \(\xi\) 的全部 \(p\) 个副本空间行向量的跨度。则实际输入的逆像 \(X\in K(S',t)\)。继续揭示 \(U\) 在 \(K(S',t)\) 上的限制，令 \(S_i\gets S'\)。

这些条件分布由正交不变性直接给出。给定已知等距限制，延拓相当于两个正交补之间的均匀等距同构。对固定的非零目标向量，右复合任意源正交变换保持分布，故其逆像方向在源球面均匀。给定逆像后，余下映射仍为两个更小正交补之间的均匀等距同构，可等价地先采该球面方向，再均匀补全两个正交标架。此时 \(S'\) 已由逆像确定，继续揭示其余所需基向量的像，余下延拓仍均匀。各种基可对固定坐标顺序作 Gram–Schmidt 选定。所有块的当前外部输入在揭示前已确定，各块条件独立地进行此步骤。

**模拟回答。** 对 \(j<N\)，在 \(t_i(j)<0\) 的块强制 \(h_i=1\)，其它块严格按 (B4) 取值。前一种情形 \(X_i\in\mathbb R^p\otimes S_i\)，因此 \(v_i,P(v_i)\in S_i\)，回答属于 \(\mathbb R^p\otimes S_i\)。后一种情形 \(v_i,P(v_i),w_i\in S_i+\mathbb R e\)，并且 \(A E_t\subseteq E_{t+1}\)、\(Az\in E_{t+1}\)。两种情形均有
\[
 \mathcal G_i^{\rm sim}\in K(S_i,t_i(j+1)).
\]
再揭示 \(U_i\) 在这个稍大空间上的限制，即可按 (B6) 返回模拟点值，条件均匀延拓性质保持。\(j=N\) 的输出只做逆像揭示，无额外点值调用。全过程未对下文的高概率事件作条件化。

**副本方向的投影。** 当 \(\xi\ne0\) 时，可将 \(K^\perp\) 中的标准高斯向量缩放至指定半径得到 \(\xi\)，行跨度不受这一公共缩放影响。缩放前，在适配 \(E_t\) 的基下，前 \(\dim E_t\) 行是 \(S^\perp\cap e^\perp\) 中独立标准高斯向量，其余行为 \(S^\perp\) 中独立标准高斯向量，两组独立。这由
\[
 K^\perp=(E_t\otimes(S^\perp\cap e^\perp))\ \oplus\
          (E_t^\perp\otimes S^\perp)
\]
即得。先加入前一组，\(\|\Pi_S e\|^2\) 不增。对后一组逐行加入，若当时空间为 \(V\)，新行在 \(V^\perp\) 中的正交分量方向均匀，其对投影平方的条件期望增量为
\(\|(I-\Pi_V)e\|^2/(M-\dim V)\)。这是因为单位球面方向的各坐标平方均值相等且和为 1。至多 \(N+1\) 次输入，每次至多加入 \(p\) 行，故每块最终空间 \(S_i^{\rm end}\) 满足
\[
 \mathbb E\|\Pi_{S_i^{\rm end}}e\|^2\le
 \frac{(N+1)p}{M-(N+1)p}.
\]
由 Markov 不等式及 \(J\) 块并集界，以至少 \(15/16\) 的概率同时有
\(\|\Pi_{S_i}e\|\le1/1792\)，且由嵌套性对每次输入揭示后均成立。

**回到真实回答。** 当 \(t\le m\) 时 \(q\perp E_t\)。在 \(X\in K(S,t)\) 上，
\[
 \langle q\otimes e,X\rangle=\langle q\otimes\Pi_S e,X\rangle,\qquad
 |T(X)|\le 8\|D^{-1/2}q\|\,\|\Pi_S e\|\le1/16
\]
在上述事件上成立。第一式是因为被减去的向量与 \(K(S,t)\) 的两个加项都正交。第二式的分母同时控制了任意大的查询范数。当 \(t_i(j)<0\) 时，必有 \(i>1\) 且 \(t_{i-1}(j)=t_i(j)+m+1\le m\)，所以真实的 \(h_i\) 恰好等于 1。取同一组预采旋转与同一算法种子，逐轮归纳，模拟点值和真实点值完全相同，下一次输入及末次输出亦相同。这里不要求算法关于微小误差连续。

最后一块始终有 \(t_J(j)\le t_J(N)=N\bmod(m+1)\le m\)，包括未查询输出。由 (B5)–(B6)，在同一事件上，全部这些点的真残差范数至少为 \(LR/(2300\|z\|\sqrt J)>LR/(2323\sqrt J)\)。固定种子所得概率界一致，关于种子积分得 (B1)。交换两个积分，存在一个固定的 \(U\) 使对算法种子的成功概率至少为 \(15/16\)，其中成功指上述全部残差下界同时成立。该实例无需知道实际种子。

对任意确定性规则，另可仅作等距延拓。在每次新输入时，非零正交分量 \(y_\perp\) 的逆像直接选为 \(\|y_\perp\|(a\otimes f)\)，其中 \(a\) 为第一因子任意单位向量，\(f\) 为 \(S^\perp\cap e^\perp\) 中的单位向量。令 \(S\) 增加 \(\mathbb Rf\)，按以上顺序任意等距补全所需限制。始终 \(S\perp e\)，故每个回答都是真实值。输出处理完毕再延拓为完整正交矩阵，便得到一个与全历史和最终输出一致的固定实例，无需对该规则积分。

本证明用到了副本重数和归一化的光滑门。单纯对原分块作随机旋转时，任意大查询可放大未见分量，精确线性回答也可能被任意重标度。这里每个新输入的全部行跨度均计入揭示，只有跨块门在小归一化投影上严格恒定。上述结论不包含固定维数下界、带导数的 oracle 或锐乘法常数。

### 双副本有理复算

从仓库根运行以下命令，环境为 Python 3.12.16、SymPy 1.14.0，使用有理数和高斯有理数，未作随机抽样。

~~~sh
python3 research/code/weak_minty_acceleration/blackbox_constructor/verify_copies.py
~~~

[脚本](../../../code/weak_minty_acceleration/blackbox_constructor/verify_copies.py)对 (B4) 中的插值恒等式逐坐标符号展开，余项为零。取 \(m=0\) 的标量例和 \(m=1,2,4,8,12,16\) 的 [C543 有理节点](../../../code/weak_minty_acceleration/joint_upper/verify_gate.py)，直接检查 (B2)。在双副本空间中取 \(e=(1,0)\)、\(k=3584\)、\(S=\operatorname{span}\{(2k,k^2-1)\}\)，故 \(\|\Pi_S e\|=2k/(k^2+1)<1/1792\)。每组 9 个前块输入含正负 \(10^{120}\) 倍的分量，最大的未归一化投影绝对值超过 \(10^{116}\)，归一化后全部落入 \(g=0\) 的区间。

[输出](../../../code/weak_minty_acceleration/blackbox_constructor/copies.txt)共 63 个前块门值、189 个块锚点检验、126 个实际双块输入残差和 1,071 对带余量的 Lipschitz 检验。锚点检验包括内部插值 \(h=1/2\)，实际双块输入选择 \(h=0,1\) 的前块和 \(\|v\|\le1\) 或 \(\|v\|\ge2\) 的后块，均能精确求值。双副本例只检验代数和有限输入，高维概率、平滑过渡和所有查询的保证由解析证明承担。
