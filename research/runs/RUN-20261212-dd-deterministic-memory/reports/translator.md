# 残差记忆的先例与同图边界

**状态**　candidate，输入为 28f641a，算法取本轮公屏公布的版本。[OR1](../../../topics/dd2/optimal_random_relaxation.md) 中 \(s=\|x-y\|\)，\(t=d(x,S)\)，\(a=d(y,S)\)。[C514](../../../topics/dd2/critical_proximal_relaxation.md) 已有随机保证与平方模温和时的确定中点。[F181](../../RUN-20261212-dd-critical-projection/reports/adversary.md) §3 的反例对固定欠松弛有效。下面将反例加强到同一连续单值算子、同一初始点、任意与全步保持正间隔的自适应策略和纯全步。另核对可定义性与真残差的关系。

交接包 `history/sources/DD_Research_Handoff_2026-12-12_research_sources.zip!/PRO_TASK.md` §3–5 要求把算法保证、数学边界和可计算优势分开。就本轮而言，阈值记忆有直接先例。可主张的增量是从一次查询维护未知误差界的上界，并在只对一个最近锚有控制的图上证明确定轨道保证。暂未找到需要这种记忆才能可靠求解的现实问题族。

## 一、最接近的算法和定理

- [Themelis–Patrinos，SuperMann](https://arxiv.org/pdf/1609.06955)，印页 5 Algorithm 1 步 2、3(b)，式 (4)、(6)，Theorems IV.1、IV.3，印页 6 的 KM 保护步讨论。对 Hilbert 空间中有固定点的单值平均映射 \(T\)，记 \(R=I-T\)。当 \(\|Rx_k\|\le c_0\eta_k\) 时把 \(\eta\) 重置为当前残差并作盲步，否则保留 \(\eta\)，可选择对每个固定点 \(w\) 满足 \(\|x^+-w\|^2\le\|x-w\|^2-\sigma\|Rx\|^2\) 的保护步。取 \(T=J\)、\(c_0=\rho\)、\(\eta=U\)，盲步取 \(Jx\)，保护步取中点，不用 3(a)，即得到相同分支。本轮强制首步全取，原算法初始化 \(\eta_0=\|Rx_0\|\)，正残差首步不会通过盲步测试。原定理另需每步可执行，盲步和 3(a) 的位移有 \(D\|Rx\|\) 上界，给残差平方可和及弱收敛。强收敛且极限处 \(R\) 度量次正则时给 R 线性率。OR1 准许多值、依历史的选择，且移动最近锚只控制到集合的距离。§二的例子甚至没有全固定点的中点 Fejér 性。
- [Solodov–Svaiter，修订稿](https://w3.impa.br/~benar/docs/hyb-extrag.pdf)，Algorithm 3.1、Theorem 3.1、Lemma 4.1。极大单调 \(T\) 有零点，\(c_k\ge\underline c>0\)，\(v_k\in T^{\epsilon_k}(y_k)\)，\(\|c_k v_k+y_k-x_k\|^2+2c_k\epsilon_k\le\sigma^2\|y_k-x_k\|^2\)，\(0\le\sigma<1\)，更新 \(x_k-c_kv_k\) 对每个解有平方下降并弱收敛。[Gonçalves–Marques Alves–Melo v2](https://arxiv.org/pdf/1702.06626v2) §2 式 (9)–(12)、Theorem 2.2 已把非负记忆 \(\eta_k\) 加入相对误差不等式，右侧保留 \(\eta_{k-1}\)。其基础是极大单调、解非空、半正定度量相邻可比且相对变化有可和上界。故“给平方势增添一个标量”本身有先例。这里 \(U\) 约束下一次的未知锚缺陷，查询本身精确。
- [Evens–Pas–Latafat–Patrinos v2](https://arxiv.org/pdf/2305.03605v2)，Definition 2.1、Assumption I、Theorem 2.4。外半连续、完整预条件预解式有覆盖，某非空固定解子集的每个 \(w\) 满足全图 \(\langle v,y-w\rangle\ge v^\top Vv\)，预条件和对称矩阵 \(V\) 满足 (2.2)。取原 \(P=I\) 时必须 \(\lambda_{\min}(V)>-1\)，松弛还需 \(0<\lambda_k<2\alpha_k\)、\(\liminf\lambda_k(2\alpha_k-\lambda_k)>0\)。\(\alpha_k\) 用当步的方向二次型计算。§二排除同算子、同单位预条件的整组矩阵。
- [Pethick–Mavrothalassitis–Cevher，ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，Assumption 3.1(iii)、式 (8)、Remark 4.1、Theorem 5.3。非空固定解子集上的全图弱 Minty 常数记为 \(\rho_M\)，符号取 \(\langle v,y-w\rangle\ge\rho_M\|v\|^2\)。隐式方法取 \(\delta\le\rho_M,\ 0\le\sigma<1+\delta/\gamma\)，故 \(\rho_M>-\gamma\)。精确子问题时实际松弛为 \(\lambda_k(1+\delta/\gamma)\)，其中 \(0<\lambda_k<2,\ \liminf\lambda_k(2-\lambda_k)>0\)。Assumption 7.1、Theorem 7.3 再以全图线性误差界和固定 \(\lambda_k\) 给距离平方几何界。式 (8) 的实际非精确更新用图值校正。显式 Algorithm 1 还使用 Lipschitz 前向项、极大单调后向项与相应步长范围。§二在 \(\gamma=1\) 即使精确也达不到所需的固定锚门槛。
- [Alacaoglu–Böhm–Malitsky，JMLR 2023](https://www.jmlr.org/papers/volume24/22-1488/22-1488.pdf)，§5 (WM)、Theorem 8。无约束、局部 Lipschitz 的单值前向场，存在固定零点 \(w\) 使全图 \(\langle Fz,z-w\rangle\ge-\rho_M\|Fz\|^2/2\)，aGRAAL 在 \(\inf_k\alpha_k(1+1/\varphi-\gamma\varphi)-\rho_M>0\) 时控制历史最小残差平方。其步长适应性使用前向信息，不能直接当作相同近端查询的比较。

**最近点和保护步的另三条基线。**

- [Luke–Thao–Tam，MOR 2018](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2017.0898)，Theorem 2.1、(38)–(39) 已允许非空闭 \(S\subset\operatorname{ri}\Lambda\) 和 \(T:\Lambda\rightrightarrows\Lambda\)，\(Ty\subset\operatorname{Fix}T\cap S\) 于 \(y\in S\)。在 \(O\cap\Lambda\subset\operatorname{ri}\Lambda\) 要求对每个 \(y\in S\) 逐点几乎平均，再在去掉解邻域的区域上用 \(\kappa\|(x-x^+)-(y-y^+)\|\) 控制 \(d(x,S)\)。这给出因子平方 \(1+\varepsilon-(1-\alpha)/(\kappa^2\alpha)\)。仅仅允许非凸闭目标或用误差界抵消缺陷均已有先例。
- [Luke–Tam，MOR 刊本](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)，Assumption 2、Theorem 2、式 (27)–(30)。局部闭解集、自映射、局部度量次正则、最大次单调及截断覆盖一同使用，要求 \(\tau(1+\rho/\lambda)^2<1/2\)。式 (30) 先对局部全部零点给原步平方估计，再可选最近点。这里仅比较所需条件，不以其局部覆盖论证替代本轮的明确覆盖。
- [Zhang–O’Donoghue–Boyd，SIAM J. Optim. 2020](https://web.stanford.edu/~boyd/papers/pdf/scs_2.0_v_global.pdf)，Algorithm 3.1 行 12–14、Theorem 4.1、Corollaries 6.1–6.2。残差不超过 \(D\|g_0\|(n_{\rm AA}+1)^{-1-\epsilon}\) 才取 Anderson 步，否则用 KM。§6 允许闭拟非扩张映射，或固定点集相同的时变拟非扩张映射，后者另需 \(z_k\to z,\ z_k-f_k(z_k)\to0\Rightarrow z\in X\)。拟非扩张仍逐个比较全部固定点。

本轮推论是可以改用计数。首步后 \(U_0=s_0\)。若 \(U_0>0\)，预设正可和序列 \(U_N\) 从 \(U_0\) 起非增，且 \(U_{N+1}/U_N\ge\rho\)。仅在 \(s\le U_{N+1}\) 时全步并将计数 \(N\) 加一，否则取 §三保护步。由 \(b(a)\le s\) 仍保持 \(b(t)\le U_N\)。全步总长受序列和控制，保护步仍有 §三的距离下降与积分支付。因此历史控制可以写成残差阈值日程，保留有限长判断。多项式日程不自动继承几何率。


上述核对只限定在明列的版本及定理。没有排除改度量、改算子、投影消元或其他外推。库内 [C287](../../../canonical/rleb_dini_geometry.md) 用多项式有界可定义性和已知严格距离收缩控制实际位移上包络。§三所取的是输出真残差下包络，且允许零净余量。

## 二、一个连续单值图同时阻断两类松弛

令 \(S=\mathbb R^2\times\{0\}\subset\mathbb R^4,\ \lambda=1\)，\(r=4^{-m}\) 遍历 \(m\ge2\)，\(B=r/16,\ \delta=r e^{-1/r}\)。按 [F181 §3](../../RUN-20261212-dd-critical-projection/reports/adversary.md) 在每个 \([r,4r]\) 按序线性连接
\[
 (r,B),\ (r+\delta,\sqrt{2}B),\ (3r/2,\sqrt{2}B),\ (2r,4B),\ (4r,4B).
\]
所得 \(b\) 在零取零，\(1/4\) 以上取 \(t/16\)，有 \(t/32\le b(t)\le t/8\)。取 \(a_0=(I+b)^{-1}\)，令 \(a(t)\) 在以下两类互不相交区间内改用折线连接，其他处保持 \(a_0\)。
\[
\begin{array}{c|ccc}
 [r+\delta,r+B] &(r+\delta,r+\delta-B)&(r+2\delta,r-\delta)&(r+B,r)\\
 [2r,3r] &(2r,a_0(2r))&(5r/2,5r/2)&(3r,11r/4)
\end{array}
\]
第一段的像在 \(b=B\) 的平台。第二段前半斜率大于一，支配 \(1\)-Lipschitz 的 \(a_0\)，后半 \(a_0(t)=t-r/4\)，仍受折线支配。因此 \(a\) 连续严格递增至无穷，\(0\le t-a\le b(a)\)，且 \(a(5r/2)=5r/2\)。

仅在第一类区间取 \(j_0=\sqrt{b(a)^2-(t-a)^2}\)，其余置零。记 \(Q\) 为平面正直角旋转，输入 \(x=(u,te)\)，\(t>0,\|e\|=1\)，定义
\[
 y=Jx=\left(u-\frac{j_0Qu}{\max\{t,\|u\|\}},aR_\phi e\right),\quad
 j=j_0\min\{1,\|u\|/t\},\qquad \|te-aR_\phi e\|=\sqrt{b(a)^2-j^2}.
\]
法向弦在 \([t-a,t+a]\)，故可取唯一 \(\phi\in[0,\pi]\)。在 \(S\) 上取恒等。由输出法向半径反解 \(t\)，切向半径变换 \(\xi\mapsto\sqrt{\xi^2+j_0^2\min(1,\xi/t)^2}\) 连续严格递增至无穷，反解后反旋两块即可。零端由 \(s=b(a)\le t/8\) 连续，故 \(J\) 是全域同胚。令 \(F=J^{-1}-I\)，则 \(J\) 是唯一完整预解式，\(\operatorname{zer}F=S,\ r_F(y)=s=b(a)\)。当 \(j_0>0\) 时 \(s^2+j^2\le 2b(a)^2=b(t)^2\)，否则 \(s^2+j^2\le b(t)^2\)。因 \(2\langle x-y,y-Px\rangle=t^2-a^2-s^2-j^2\)，全图满足 OR1。

取共同初始点 \(\|u_0\|=t_0=5r_0/2\)，\(r_0\) 是任一上述尺度。全步在该正半径作固定非零角旋转。现允许任意历史策略、逐路径选择 \(0\le\alpha_k\le1-\epsilon\)，其中 \(\epsilon>0\) 固定，按 \(x^+=(1-\alpha)x+\alpha y\) 更新。写 \(n=\|te-aR_\phi e\|\)，则
\[
 t^2-(t^+)^2=\alpha(t^2-a^2)+\alpha(1-\alpha)n^2,\quad
 \|u^+\|^2=\|u\|^2+\alpha^2j^2.
\]
故 \(\|u\|\ge t,\ j=j_0\)。若 \(\sum\alpha_k<\infty\)，由 \(t^+\ge(1-\alpha/8)t\) 得正极限。否则 \(t\to0\)，因为连续量 \(t^2-a^2+\epsilon n^2\) 在任一正的紧半径段有正下界。

在每个窄段 \(h=t-r\in[\delta,B]\) 内法向同向，\(h^+\le(1-\alpha)h\)，故该段 \(\sum\alpha\le\log(B/\delta)+1\)，最后一次越界单计。对 \(2\delta\le h\le r/32\)，又有 \(h^++\delta\ge(1-\alpha)(h+\delta)\) 且 \(j\ge r/32\)。每个充分小尺度首次进入 \(h\le r/32\) 时，前一点满足 \(t\le(8/7)(33/32)r\)。其 \(a\) 由严格递增性至少为 \(r-\delta\)，且不能处于第二类折线。若在第一类段外，此处 \(j=0,\ t-a=b(a)\)，仍法向同向。于是进入点 \(h+\delta\ge\epsilon(r/32+\delta)>3\delta\)。到 \(h<2\delta\) 前，由 \(-\log(1-\alpha)\le\alpha/\epsilon\) 得
\[
 \sum\alpha\ \ge\ \epsilon\log\!\left(\frac{\epsilon(r/32+\delta)}{3\delta}\right).
\]
故 \(\sum\alpha j=\infty\)，而 \(\sum(\alpha j)^2<\infty\)，后者每级至多 \(B^2[\log(B/\delta)+1]=O(r)\)。切向半径趋于有限正值，单步转角 \(-\arctan(\alpha j/\|u\|)\) 趋零且同号，累计无界，故有界却不点收敛。该结论未涵盖从下方逼近一的任意策略，也未给记忆最小性。

固定任意 \(w=(w_T,0)\in S\)，在 \(t=r+2\delta\) 取 \(\|u\|=t,\ \langle Qu,w_T\rangle\ge0\)。这时 \(a=r-\delta,\ j^2=B^2-9\delta^2\)，
\[
 \frac{\langle x-y,y-w\rangle}{s^2}\le
 \frac{-j^2+3\delta a}{B^2}\longrightarrow -1 .
\]
这排除了 §一在原参数 1 所需的任意固定弱 Minty 锚，包括矩阵下界 \(\lambda_{\min}(V)>-1\)。任意非零切向更新与远端零点比较，还排除全部固定点的统一 Fejér 下降，因此 \(J\) 也不可能非扩张。另一方面 \(b(t)\ge t/32\)，本轮记忆算法有几何保证。这是同图理论区分，构造本身不提供应用速度证据。

## 三、闭目标与自然模的范围

**闭目标。** OR1 放宽为非空闭 \(S\)，每条实际查询存在一个 \(p\in P_Sx\) 满足锚界。由
\[
 a^2+b(a)^2\le\|y-p\|^2+s^2\le t^2+b(t)^2
\]
得 \(a\le t\)。全步后置 \(U=s\) 保证 \(b(a)\le U\)。在 \(s>\rho U\) 才取保护步 \(z=x+\beta(y-x)\)，此时
\[
 t^2-d(z,S)^2\ge t^2-\|z-p\|^2
 \ge \beta[(2-\beta)s^2-b(t)^2]\ge\beta(2-\beta-\rho^{-2})s^2.
\]
故 \(1/\sqrt2<\rho<1,\ 0<\beta<2-\rho^{-2}\) 即可，保留 \(U\)。只对选中的分支论证留域，不要求整条弦留域。全步的原位移在第一次后按 \(\rho\) 几何衰减。对保护步，记右端系数为 \(c\)，则 \(J(t)-J(d(z,S))\ge c\rho s/2\)，这里 \(J(r)=\int_0^r v/b(v)\,dv\)。这一步与上界记忆都不使用 \(b\) 的计算值。若存在正距离极限，则不可能无限次全步，也不可能以固定正 \(U\) 一直保护。闭性足以识别有限长时的极限。

**HYP-001，可定义图。** 回到凸 \(S\)。若 \(S,F\) 和窗内允许查询图在同一个 o-minimal 实域扩张中可定义，则给定的任意 \(b\) 未必温和，但有可替换的模。取 \(C>b(R)\)，
\[
 B(r)=\inf\bigl(\{C\}\cup\{\lambda r_F(y): (x,y)\text{ 是窗内允许查询},\ d(y,S)\ge r\}\bigr).
\]
它可定义、非减且 \(B\ge b\)，仍满足 \(B(a)\le\lambda r_F(y)\)，故仍可用来放宽锚界。若 \(B(0+)>0\)，则 \(s\le\sqrt{t^2+b(t)^2}\to0\) 迫使近零全步直接到解。否则 \(H(u)=B(\sqrt u)^2\) 在小区间连续，因单调函数间断点至多可数、可定义可数集有限。右上 Dini 导数 \(D^+H\) 为可定义扩展实函数。若在零端无界，则对每个常数 \(M>0\)，超水平集 \(\{D^+H>M\}\) 含整个充分小正区间，因为一维可定义集为有限个区间及点之并。在该区间每个紧子段上 \(H(u)-Mu\) 的最大值只能在右端取得，故 \(B(t)/t\to\infty\)。反之 \(D^+H\le L\) 时考察 \(H(u)-(L+1)u\) 的最小值，得到 \(H\) 在零端 Lipschitz。于是当 \(B=O(t)\) 时必有温和平方模。以上只用可定义性的量词封闭及一维定义。

大模分支不能省略。此时记 \(j=\|Px-Py\|\)，由 \(j\ge s-2t,\ j^2+s^2\le t^2+B(t)^2\) 得 \(s\le(4/5)B(t)\) 于充分小窗，因 \(1/\sqrt2<4/5\)。于是全步使 \(B(a)\) 几何下降。一个不识别分支的确定办法是交替中点与全步。两者均不增距，距离极限若正，则沿中点步 \(t^2-a^2\to0\) 且 \(\|(x-Px)-(y-Py)\|\to0\)，由 C514 联合式及原 \(b\) 连续得 \(j\to0,\ s\to0\)，矛盾。进入小窗后大模分支由全步的几何界和中点 \(s\le\sqrt{t^2+B(t)^2}\) 给有限长。温和分支按中点、全步配对，令 \(D=t_k^2-t_{k+2}^2\)。C514 给 \(cs_k^2,qB(t_k)^2\le D\)，全步有 \(s_{k+1}^2\le D+B(t_k)^2\)。因此 \(J_B(t_k)-J_B(t_{k+2})\ge D/(2B(t_k))\ge\sqrt{qD}/2\) 支付整对步长，\(J_B\le J\)。这是局部有限长判断，不给所有可定义模型的统一进入时间。

**HYP-001，Lipschitz 真残差。** 若凸 \(S\ne H\) 的整个小管 \(d\le d_0\) 上 \(\lambda r_F\) 有限且 \(L\)-Lipschitz，每点均为窗内某条允许边的输出，可改取 \(B(r)=\inf_{r\le d(y,S)\le d_0}\lambda r_F(y)\)。正距离近极小点沿外法线抬至半径 \(r'>r\) 或保持原位，位移至多 \(r'-r\)，故 \(0\le B(r')-B(r)\le L(r'-r)\)。从任意一个外点的投影沿法线出发又得 \(B(r)\le Lr\)，故平方模常数至多 \(L^2\)。完整单值且一致 Lipschitz 的 \(F\) 在足够小管有上述输出覆盖，因 \(x=y+\lambda F(y)\) 仍在原窗。实解析只给局部光滑性。紧解集时单值算子在解集邻域实解析可用有限覆盖和缩管得到统一 Lipschitz 界。无界解集、选定子图或缺少统一邻域时，不能仅凭解析标签套用这个结论。

**下一次最小复核。** 独立核 §二的首次进入、满射和固定锚反向。应用方面需在不借未知解、不显式投影时，从实际模型证明 OR1 的联合不等式，并与直接用温和模、消元和固定松弛比较总成本。所有先行性判断均限于 §一所列原文。
