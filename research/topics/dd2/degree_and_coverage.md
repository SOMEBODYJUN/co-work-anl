# DD1 严格下降和 DD3 可解性之间的拓扑条件

<a id="dd-degree-coverage"></a>
## C492-v1 · 相同最优 DD 数据下的全部次数与稳健可解性

固定 \(n\ge2,\lambda>0,m\ge3,S=\{0\}\)。以 \(H=I+\lambda F\) 表示输入映射。给
\[
X_m=\{H\in C(\mathbb R^n,\mathbb R^n):H(0)=0,\ \|H(y)\|\ge m\|y\|\}
\]
赋紧开拓扑。每个 \(F=(H-I)/\lambda\) 全域连续单值，完整近端为 \(H^{-1}\)，精确零集为 \(S\)。

1. 每条完整边 \(x=H(y)\) 满足同一 DD1 合同。置 \(t=\|x\|,a=\|y\|,s=\|x-y\|\)。真残差是 \(\rho=s/\lambda\)，且 \(a\le s/(m-1)\)、\(\langle x-y,y\rangle\ge-ta-a^2\ge-(m+1)t^2/m^2\)。可统一取 \(L=1/(m-1),\sigma=(m+1)/m^2\)。DD1 的步帽系数为 \((m+1)/m\)，合用步帽与原误差界给距离上界系数 \((m+1)/(m(m-1))<1\)。本类由定义另有 \(a\le t/m,s\le(1+1/m)t\)。
2. \(X_m\) 强形变收缩到 \(H(ru)=mr f(u)\) 的子空间，其中 \(f:S^{n-1}\to S^{n-1}\) 连续。路径分量恰由球面次数的整数值编号。每个分量都有达到上述**相同最优** \(L,\sigma\) 且实际距比恒为 \(1/m\) 的代表。
3. \(H\) 是 \(X_m\) 内全局满射者集合的内点，当且仅当其次数非零。非零次数情形从任何初值任取完整近端输出均可续接，\(\|x_k\|\le m^{-k}\|x_0\|\)，实际尾长不超过 \((m+1)\|x_k\|/(m-1)\)。次数零同时允许满射和缺像。即使一个次数零的算子满射，也能在任意小的输出球内修改 \(H\)，任意紧开逼近原图，同时破坏零输入附近的覆盖，并保留共同 DD1 预算及 \(F(0)=0\)。

**证明。** 第一项来自 \(t\ge ma\)、\(s\ge t-a\) 和 [DD2.5–7](core.md#dd2-linear-recovery)。若 \(a>0\) 则 \(s>0\)，故零集恰为单点。零输入唯一输出零。

对 \(r>0\) 写 \(H(ru)=r a(r,u)g(r,u)\)，其中 \(a\ge m\)，\(g\) 取值于球面。取
\[
H_\tau(ru)=r[(1-\tau)a(r,u)+\tau m]g((1-\tau)r+\tau,u),\qquad H_\tau(0)=0 .
\]
它逐点固定锥子空间。在零附近统一用 \(\|H_\tau(y)\|\le \|H(y)\|+m\|y\|\) 控制，正半径紧环域用一致连续性，得到关于 \((H,\tau)\) 的紧开连续性。锥子空间拓扑与 \(f\) 的一致拓扑相同，因此使用 Hopf 球面次数分类。任一球面 \(f\) 可经两个互离小帽上的旋转同伦，在指定的不同点分别达到 \(f(u_+)=u_+\) 及 \(f(u_-)=-u_-\)。用支撑在帽内的连续截断乘旋转路径的时间参数，并利用 \(SO(n)\) 的传递作用即可。此时 \(s/a=\|mf(u)-u\|\) 的最小值是 \(m-1\)，归一最小锚积是 \(-(m+1)/m^2\)。两最优常数同时取等。次数零的满射可由两半球折叠得到：在极角 \(\theta\in[0,\pi]\) 取新极角 \(2\min(\theta,\pi-\theta)\)，保持经向，南北反射使次数取负而映射不变。常值 \(f\) 只覆盖一条射线，两者都达到同一最优数据。

每个 \(R>0\) 的边界次数相同。若 \(\|x\|<mR\)，\(H-bx\) 在 \(\partial B_R\) 无零，故 \(\deg(H,B_R,x)=\deg g(R,\cdot)\)。非零次数给任意 \(x\) 的原根，固定球面上一致扰动小于 \(mR-\|x\|\) 也保该根。整个 \(X_m\) 中次数局部常值，在一个固定球面上用直线同伦即可。尾界由距比和步帽求和。

次数零时，任取小 \(\delta>0\)，将 \(g(\delta,\cdot)\) 与常值 \(e\) 的零次数同伦放入 \([\delta/2,\delta]\) 的环带，半径系数在 \(a(\delta,u)\) 和 \(m\) 间插值。内球取 \(H'(ru)=mre\)，球外不变。径向系数仍至少 \(m\)，且 \(\|H'-H\|_\infty\le 2\sup_{\overline B_\delta}\|H\|\to0\)。\(0<\|x\|<m\delta/2\) 的根只能在内球，此处仅射线有根。得到相对紧开拓扑下稳健可解性的必要侧。

Hopf 球面次数分类与零次数延拓见 [Freire, Notes on Manifolds, §15](https://web.math.utk.edu/~afreire/teaching/m562s26/notes_on_manifolds.pdf#page=74)。Brouwer 度使用有限维球上的归一、无边界零同伦不变性及非零度存在性。本结论把 [C478(a)](global_proximal_solvability.md#dd3-fixed-step-obstruction) 的失败边界扩大到原 DD1 严格门通过的算子类。相对逐点扰动有另一种拓扑，本处没有转授必要侧。

<a id="dd-zero-slice-coverage"></a>
## C493-v1 · 最终参数下降与零尺度防穿越给原图覆盖

固定 \(n\ge2\)，将单点目标平移至零。设 \(K=\overline B_R\)，取紧子图 \(X\subseteq\operatorname{gph}(F|_K)\)，投影为 \(\pi(y,v)=y\)，边界图 \(X_\partial=\pi^{-1}(\partial K)\)。在一固定系数域的 Čech 上同调中，设
\(\pi^*\alpha\ne0\in\check H^n(X,X_\partial)\)，其中 \(\alpha\) 是 \(\check H^n(K,\partial K)\) 的生成元。令 \(H_\mu(y,v)=y+\mu v\)。若 \(H_\mu\ne0\) 于 \(X_\partial\) 对全部 \(0\le\mu\le\lambda\) 成立，且 \(b=\min_{X_\partial}\|H_\lambda\|>0\)，则每个 \(\|x\|<b\) 有完整原根，且可在 \(X\) 内取得。

**证明。** 令 \(\omega\) 为边界球面的定向生成元，归一化 \(H_\lambda-x\) 的边界映射记作 \(h_x\)。先沿步长同伦至 \(\lambda\)，再沿输入线段从零到 \(x\)。无边界零，故 \(h_x\) 与归一化投影 \(\pi_\partial/R\) 同伦。长正合列的自然性给 \(\delta_X h_x^*\omega=\pi^*\alpha\ne0\)。若 \(X\) 内无对应根，\(h_x\) 会由同一归一化式延拓到 \(X\)，其相对连接同态便为零，矛盾。连续单值完整球图的投影是同胚。上半连续非空紧纤维若在该系数域 Čech 无环，则 Vietoris–Begle 映射定理分别用于球图和边界图，再用空间对的长正合列和五引理给前件。使用一般相对类时，纤维无须无环：例如圆盘二重分支覆盖的投影在有理相对二次上同调上乘二。将其嵌作图 \((w^2,w)\) 即有多分支的见证子图。见 [Vietoris 导入卡](../../audit/VIETORIS_IMPORT.md) 与 [Begle 1950, §3](https://www.maths.ed.ac.uk/~v1ranick/papers/begle1.pdf)。

在中间参数只需核**零输入在所选边界图没有根**。例如单点锚的原 \(\Phi_\mu(0)=0\) 直接排除边界根，因为其锚积必为 \(-\|y\|^2\)。最终参数若有 \(\|H_\lambda\|\ge MR\) 于 \(X_\partial\)，便给 \(B_{MR}\) 覆盖。取任意大半径且 \(MR\to\infty\) 得全局覆盖。若只核一个球，存在的是球内根；全部远根是否受控仍须单独核。如最终 DD2 只在较小输入窗评价，不能直接把它用到所有边界输入上。

**紧目标及任意近端分支。** 设 \(S\subseteq \operatorname{zer}F\) 紧且非空，\(U=\{y:d(y,S)<R\}\)，\(K=\overline U\)，\(B=K\setminus U=\{d(y,S)=R\}\)。给定紧图 \(X\) 在 \(K\) 上，边界为 \(\pi^{-1}(B)\)。对每个 \(p\in S\)，取由 \(y\mapsto(y-p)/\|y-p\|\) 在 \(B\) 上的映射经连接同态给出的相对定向类 \(\alpha_p\in\check H^n(K,B)\)。它非零：取包含 \(K\) 于内部的大闭球 \(M\)，利用 \(K/B\simeq M/(M\setminus U)\)。相应类进一步映到 \(\check H^n(M,\partial M)\) 时，得到球面关于内点 \(p\) 的次数 \(1\)。若 \(\pi^*\alpha_p\ne0\) 对所有 \(p\in S\) 成立（紧无环纤维足够），且中间参数边界图的 \(H_\mu\) 避开 \(S\)、最终参数边界图的 \(H_\lambda\) 避开 \(U\)，则 \(U\subset H_\lambda(X)\)。证明对 \(x\in U\) 取任一最近点 \(p\in S\)，目标从 \(p\) 到 \(x\) 的线段留在 \(U\)，重复上述不延拓证明。中间参数可由零尺度锚条件认证；终参数可由同一边界图上 \(d(y,S)\le\varphi(d(H_\lambda,S))<d(H_\lambda,S)\) 的正尺度 DD2 条件及零驻定认证，因为边界 \(d(y,S)=R\)。若 \(X\) 是定向 \(n\) 维流形，且其流形边界恰是 \(X_\partial\)、\(H_\lambda\) 在其上光滑，则对认证域内的正则输入，每个分量的签名根数等于拉回相对定向类在该分量基本类上的配对。各分量配对绝对值之和给不同近端输出个数的下界（每个给定 \(x,y\) 的图值唯一）。

**与弱 Minty 的锐衔接。** 对连续单值 \(F\)，只在 \(\partial B_R\) 要求 \(\|F(y)\|\le C R\)，在闭球要求
\[
\langle F(y),y\rangle\ge-\eta\|F(y)\|^2,\qquad
\|y\|\le\ell\|F(y)\|,\qquad \eta C<1 .
\]
边界零根会强迫 \(\mu\le\eta\) 和 \(\mu\ge1/C\) 同时成立。\(C=0\) 时直接无根。若 \(\lambda>2\eta\)，则
\[
\|H_\lambda(y)\|^2\ge \|y\|^2+\lambda(\lambda-2\eta)\|F(y)\|^2
\ge \gamma^2\|y\|^2,\qquad
\gamma=\sqrt{1+\lambda(\lambda-2\eta)/\ell^2}.
\]
所以 \(B_{\gamma R}\) 每个输入有球内根，全部球内根满足 \(a\le t/\gamma\)、\(s\le\sqrt{\lambda/(\lambda-2\eta)}t\)。从 \(B_R\) 出发任取球内根都有限长、线性收敛。若两条图不等式在全域成立，且帽在任意大半径成立，则覆盖和轨道结论属于完整全域近端关系。

阈值 \(\eta C<1\) 的统一覆盖结论不能放到等号。C492 的常值 \(f\) 锥给准确 \(C=(m+1)/\lambda,\eta=\lambda/(m+1)\)，仍有 \(\lambda>2\eta\)。核最小 \(\eta\) 时置 \(c=\langle f(u),u\rangle\)，所需比率 \(\lambda(1-mc)/(m^2+1-2mc)\) 在 \(c=-1\) 取最大。此时只有射线有根。

**与既有工具的关系。** 非零相对类与度数的延拓机制是标准拓扑工具。这里用它拆开 [C477](global_proximal_solvability.md#dd3-global-coverage) 的参数条件，证明在相应原图类里，最终参数的覆盖条件可以改由边界扩张及中间参数的零尺度防穿越给出。已有弱 Minty 平方耗散见 [Evens–Pas–Latafat–Patrinos, arXiv:2305.03605v2](https://arxiv.org/abs/2305.03605)；本节增加上述覆盖条件，未主张它替代通常的全对单调性或给出唯一根。
