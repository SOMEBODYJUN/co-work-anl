# 固定预条件近端点法在临界缺陷下的点收敛

<a id="track-2-1"></a>
## 2.1 正定度量与退化度量

设 \(H\) 为有限维实内积空间，\(F:H\rightrightarrows H\)，非空闭集 \(S\subseteq\operatorname{zer}F\)。固定自伴算子 \(M\succeq0\)，考虑完整近端关系与单位松弛迭代
\[
 J_M(x)=\{y:M(x-y)\in F(y)\},\qquad x^{i+1}\in J_M(x^i).
 \tag{1}
\]
正定时，闭凸目标允许我们控制最近点的移动。一般闭目标则可估计相隔两步的位移。半正定时，这两种估计都只控制商空间中的点，要得到原变量的极限还需控制核分量。

下文沿用[现稿的单步几何](../../../发表成果整理/DD/sections/geometry.tex)与[临界收敛条件](../../../发表成果整理/DD/sections/global.tex)。其中闭凸集的一步结论见 [C522](one_step_point_convergence.md#dd1-one-step-convex)。两步定理采用现稿直接以终点距离表述的条件，并给出与 [C521](two_edge_index.md#dd1-two-edge-index) 的关系。所有收敛均指范数收敛，另有说明时除外。

<a id="track-2-1-geometry"></a>
### 正定度量下的近端对

先设 \(M\succ0\)。记
\[
 \langle u,v\rangle_M=\langle Mu,v\rangle,\qquad
 \|u\|_M^2=\langle u,u\rangle_M,\qquad
 d_M(x)=\inf_{p\in S}\|x-p\|_M,\quad
 P_S^M(x)=\{p\in S:\|x-p\|_M=d_M(x)\}.
\]
闭凸时 \(P_S^M(x)\) 也表示唯一的最近点。记 \(d(\cdot,S)\) 为原范数距离，\(r_F(y)=\inf_{v\in F(y)}\|v\|\)。在 \(M\) 度量下，输出的真残差取对偶范数
\[
 \rho_M(y)=\inf_{v\in F(y)}\|v\|_{M^{-1}},\qquad \inf\varnothing=+\infty.
\]
对 \(y\in J_M(x)\) 写 \(t=d_M(x),\ a=d_M(y),\ s=\|x-y\|_M\)。因 \(M(x-y)\in F(y)\)，有 \(\rho_M(y)\le s\)。更确切地，令 \(B=M^{1/2}\) 和 \(G(w)=B^{-1}F(B^{-1}w)\)，则
\[
 y\in J_M(x)\ \Longleftrightarrow\ By\in(I+G)^{-1}(Bx),\qquad
 d_M(x)=d(Bx,BS),\quad \rho_M(y)=r_G(By),
\]
其中 \(r_G(w)=\inf_{q\in G(w)}\|q\|\)。这是点、目标和整个输出纤维的同时变换。若原范数下有 \(d(y,S)\le\ell r_F(y)\)，由
\(d_M(y)\le\|B\|d(y,S)\) 与 \(r_F(y)\le\|B\|\rho_M(y)\)，可取下式中的 \(L=\ell\|M\|\)。特别地，\(M=\lambda^{-1}I\) 时 \(L=\ell/\lambda\)。

**引理 1（一步几何）。** 对一个近端对，若有 \(p\in P_S^M(x)\) 满足
\(\langle M(x-y),y-p\rangle\ge\Phi(t)\)，则 \(h=\|y-p\|_M\) 满足
\[
 h\ge\max\{a,|s-t|\},\qquad s^2+h^2\le t^2-2\Phi(t),\qquad
 \max\{s,h\}\le \frac{t+\sqrt{t^2-4\Phi(t)}}2 .
 \tag{2}
\]
当 \(t=0,\ \Phi(0)\ge0\) 时有 \(y=x\)。再设 \(L>0\) 且
\[
 a\le L\rho_M(y).
 \tag{3}
\]
对 \(t>0\)，记 \(\sigma(t)=[-\Phi(t)]_+/t^2\) 和 \(\beta(u)=(1+\sqrt{1+4u})/2\)。则
\[
 \frac at\le \min\left\{\beta(\sigma(t)),\ L\beta(\sigma(t)),
 L\sqrt{\frac{1+2\sigma(t)}{1+L^2}}\right\}.
 \tag{4}
\]
右端严格小于 \(1\) 当且仅当 \(\sigma(t)<T(L)\)。以 \(\nu=1/L\) 表示两支阈值和后文所用的系数，
\[
 (T(L),K)=
 \begin{cases}
 (\nu(\nu-1),\,2\nu^2-\nu),&0<L<1/2,\\
 (\nu^2/2,\,1+\nu^2),& L\ge1/2 .
 \end{cases}
 \tag{5}
\]

**证明。** 对三角形 \(x,y,p\) 应用反三角不等式，再展开 \(\|x-p\|_M^2\)，即得 (2) 的前两式。用 \(h\ge|s-t|\) 消去 \(h\)，得到 \(s^2-ts+\Phi(t)\le0\)。交换 \(s,h\) 也成立，故判别式非负且两者均不超过较大根。零输入时锚积为 \(-s^2\)。由 \(a\le h,\ a\le Ls\) 和 \((1+L^{-2})a^2\le h^2+s^2\) 得 (4)。其中 \(\beta\ge1\)，第二项小于 \(1\) 等价于 \(L<1\) 且 \(\sigma<(1-L)/L^2\)，第三项小于 \(1\) 等价于 \(\sigma<1/(2L^2)\)。取两者允许范围的并集即得 (5)。

<a id="track-2-1-convex"></a>
### 闭凸目标的一步定理

对非负缺陷比 \(\xi:(0,\infty)\to[0,\infty)\) 记
\[
 g_R(u;\xi)=\inf_{u\le t\le R}\bigl(T(L)-\xi(t)\bigr),\qquad 0<u\le R.
 \tag{6}
\]
该函数关于 \(u\) 非减。在每个正区间上有严格余量，指每个 \(R>0\) 及 \(0<u\le R\) 都有 \(g_R(u;\xi)>0\)。这允许 \(\xi(t)\) 在 \(t\downarrow0\) 时趋近 \(T(L)\)。

**定理 2。** 设 \(S\) 凸、\(J_M\) 处处非空。固定 \(L>0\)，每个 \(x\) 和每个 \(y\in J_M(x)\) 都满足 (3) 及引理 1 的内积条件，其中 \(\Phi:[0,\infty)\to\mathbb R\) 有限且 \(\Phi(0)\ge0\)。设 \(\xi=\sigma\) 在每个正区间上有严格余量，简记 \(g_R(u)=g_R(u;\sigma)\)。若 \(L\ge1/2\)，另要求每个 \(R>0\) 都满足
\[
 \int_0^R g_R(u)^{-1/2}\,du<\infty .
 \tag{7}
\]
则任取初值和近端输出，(1) 均收敛到 \(x^\infty\in S\)。记 \(p_i=P_S^M(x^i),\ t_i=d_M(x^i)\)。

- 若 \(L\ge1/2\)，则 \(\sum_i\|p_{i+1}-p_i\|_M<\infty\)，且对 \(R\ge t_0,\ R>0\) 有
  \[
  \|x^i-x^\infty\|_M\le t_i+\frac K{\sqrt2}\int_0^{t_i} g_R(u)^{-1/2}\,du .
  \]
- 若 \(0<L<1/2\)，无需 (7)。原轨道有限长，且对每条轨道存在 \(C>0,\ \chi\in(0,1)\) 使 \(\|x^i-x^\infty\|_M\le C\chi^i\)。

**证明。** 以下内积、正交分解和范数均取 \(M\) 度量。由 (2)–(4)，若 \(t_i=0\) 则后续驻定，否则 \(t_{i+1}<t_i\)。固定 \(R>0,\ R\ge t_0\)，在所有正尺度有
\[
 s\ge\nu a,\qquad s^2+h^2\le (1+2T(L))t^2-2t^2g_R(t).
 \tag{8}
\]

若 \(\nu\le2\)，在 \(P_S^M(y)\) 处的投影不等式给出 \(h^2\ge a^2+\|P_S^M(y)-p\|_M^2\)，因而
\[
 \|p_{i+1}-p_i\|_M^2+2t_i^2g_R(t_i)\le K(t_i^2-t_{i+1}^2).
 \tag{9}
\]
求和可知 \(t_i\downarrow0\)，否则左端第二项有正下界。以算术几何平均不等式估计左端，右端用 \(t_i+t_{i+1}\le2t_i\)，得到
\[
 \|p_{i+1}-p_i\|_M\le\frac K{\sqrt2}
 \frac{t_i-t_{i+1}}{\sqrt{g_R(t_i)}}\le
 \frac K{\sqrt2}\int_{t_{i+1}}^{t_i}g_R(u)^{-1/2}\,du .
\]
沿尾段求和，(7) 保证最近点序列有限长。它的极限属于 \(S\)，由 \(\|x^i-p_i\|_M=t_i\to0\) 得点收敛及所述尾界。

若 \(\nu>2\)，定义
\(\delta_i=x^{i+1}-x^i+\nu(x^i-p_i)\)，\(e_i=\|\delta_i\|_M\)。此时保留方向的平方恒等式为
\[
 s^2+h^2=(2-1/\nu)s^2+(1-\nu)t^2+e_i^2/\nu .
\]
结合 (8) 和 (5)，有
\[
 e_i^2/\nu+2t_i^2g_R(t_i)\le K(t_i^2-t_{i+1}^2).
 \tag{10}
\]
故同样有 \(t_i\downarrow0\)。只需考虑各 \(t_i>0\) 的轨道。

记 \(A=\operatorname{aff}S\)，令 \(u_i=P_A^M(x^i),\ v_i=x^i-u_i,\ n_i=u_i-p_i\)。用 \(\parallel,\perp\) 表示沿 \(A-A\) 及其正交补的分量。对 \(N\ge m\)，写 \(B_{m,N}=\sum_{i=m}^Nt_i,\ E_{m,N}=\sum_{i=m}^Ne_i\)，暂记为 \(B_0,E_0\)。由 \(v_{i+1}=(1-\nu)v_i+\delta_i^\perp\) 得
\((\nu-2)\|v_i\|_M\le\|v_{i+1}\|_M-\|v_i\|_M+e_i\)。又由 (10) 有 \(e_i\le\sqrt{2\nu K t_i(t_i-t_{i+1})}\)。求和并用 Cauchy–Schwarz 不等式，
\[
 (\nu-2)\sum_{i=m}^N\|v_i\|_M\le t_m+E_0,\qquad
 E_0^2\le 2\nu K t_m B_0 .
 \tag{11}
\]

在 \(A\) 中取 \(\overline B_A^M(z_*,r_*)\subseteq S,\ r_*>0\)。这样的球存在，因为可在 \(S\) 中取张成 \(A\) 的仿射无关点，其单纯形有相对内点。单点集也满足此条件。固定 \(c>\max\{\nu-2,2K\}\)。对充分大的 \(m\)，有 \(r_m=ct_m\le r_*\)。将该球以 \(p_m\) 为中心按 \(r_m/r_*\) 缩放，凸性保证所得闭球仍包含于 \(S\)，其球心是 \(z_m=p_m+(r_m/r_*)(z_*-p_m)\)。在 \(p_i\) 处以 \(z_m+r_m n_i/\|n_i\|_M\) 作比较点，得
\(\langle n_i,p_i-z_m\rangle_M\ge r_m\|n_i\|_M\)，当 \(n_i=0\) 时该式也成立。因 \(\|n_i\|_M\le t_m\)，
\[
 \|u_i-\nu n_i-z_m\|_M^2
 \le\|u_i-z_m\|_M^2-2\nu r_m\|n_i\|_M+\nu(\nu-2)\|n_i\|_M^2
 \le\|u_i-z_m\|_M^2-\nu r_m\|n_i\|_M .
\]
置 \(q_i=\|u_i-z_m\|_M\)。利用 \(u_{i+1}=u_i-\nu n_i+\delta_i^\parallel\)，得 \(q_{i+1}\le q_i+e_i\) 及
\[
 q_{i+1}^2+\nu r_m\|n_i\|_M\le q_i^2+2q_i e_i+e_i^2.
\]
在右端的乘积中用 \(q_i\le q_m+\sum_{j=m}^{i-1}e_j\)，求和得 \(\nu r_m\sum_{i=m}^N\|n_i\|_M\le(q_m+E_0)^2\)。又 \(q_m\le t_m(1+c\|p_m-z_*\|_M/r_*)\)。由 \(t_i\le\|v_i\|_M+\|n_i\|_M\) 和 (11)，对 \(Y=B_0/t_m\) 有
\[
 Y\le \frac{1+\sqrt{2\nu K Y}}{\nu-2}
 +\frac{(1+c\|p_m-z_*\|_M/r_*+\sqrt{2\nu K Y})^2}{\nu c}.
 \tag{12}
\]
先固定 \(m\)。右端的一次项系数 \(2K/c<1\)，其余项至多按 \(\sqrt Y\) 增长，故 \(Y\) 关于 \(N\) 有界。这证明 \(\sum_i t_i<\infty\)。(8) 给出 \(s_i=\|x^{i+1}-x^i\|_M\le\sqrt{1+2T(L)}\,t_i\)，于是原轨道有限长并收敛到 \(S\) 中一点。此时 \((p_m)\) 已有界，故 (12) 给所有充分晚的 \(m\) 一个共同上界 \(C_*>1\)。令 \(B_m=\sum_{i\ge m}t_i\)，则 \(B_m\le C_*t_m\)，从而 \(B_{m+1}\le(1-1/C_*)B_m\)。由 \(\|x^m-x^\infty\|_M\le\sqrt{1+2T(L)}B_m\) 得所述 R 线性速率。

<a id="track-2-1-two-step"></a>
### 一般闭目标的两步定理

**定理 3。** 设 \(J_M\) 处处非空，每个近端对满足同一 \(L>0\) 的 (3)。固定 \(\eta>0\)，取有限函数 \(D_\eta:[0,\infty)\to[0,\infty)\)，\(D_\eta(0)=0\)。对每个 \(x\)、每个 \(y\in J_M(x)\) 和每个 \(z\in J_M(y)\)，记 \(b=\|x-z\|_M,\ a_2=d_M(z)\)，要求
\[
 s^2+\max\{a^2,(s-t)^2\}+\eta(b^2+a_2^2)
 \le(1+\eta)t^2+2D_\eta(t).
 \tag{13}
\]
令 \(\sigma_\eta(t)=D_\eta(t)/t^2\)（\(t>0\)）。设每个 \(R>0\) 上的 \(g(u)=g_R(u;\sigma_\eta)\) 在 \((0,R]\) 为正且满足 (7)。则 (1) 的任意轨道都收敛到 \(S\) 中一点，且 \(\sum_i\|x^{i+2}-x^i\|_M<\infty\)。

条件 (13) 不要求 \(S\) 凸，也不要求取最近点。若能找到同一个 \(p\in P_S^M(x)\) 使
\[
 \langle M(x-y),y-p\rangle+\eta\langle M(x-z),z-p\rangle\ge-D_\eta(t),
\]
则展开两个内积，再用 \(\|y-p\|_M\ge\max\{a,|s-t|\},\ \|z-p\|_M\ge a_2\)，即得 (13)。因此 [C521 的同锚条件](two_edge_index.md#dd1-two-edge-index) 是一个充分条件。这里 \(b\) 是首尾弦长，通常没有 \(M(x-z)\in F(z)\) 的保证。

**证明。** 由 (3) 得 \(s\ge\nu a\)。若 \(\nu\le2\)，则 \(s^2+a^2\ge Ka^2\)。若 \(\nu>2\)，用
\[
 s^2+(s-t)^2=(2-1/\nu)s^2+(1-\nu)t^2+(s-\nu t)^2/\nu .
\]
故两支都有 \(s^2+\max\{a^2,(s-t)^2\}\ge Ka^2+[1+2T(L)-K]t^2\)。代入 (13)，在 \(t>0\) 时得到
\[
 \eta b^2+2t^2[T(L)-\sigma_\eta(t)]
 \le (K+\eta)t^2-Ka^2-\eta a_2^2 .
 \tag{14}
\]
在 \(t=0\) 时 (13) 给 \(s=b=0\)。无需预先假设 \(a\le t\)。

写 \(b_i=\|x^{i+2}-x^i\|_M\)，并令
\[
 E_i=(K+\eta)t_i^2+\eta t_{i+1}^2,\qquad H_*=(K+\eta)^2/K .
\]
式 (14) 的右端为 \(E_i-E_{i+1}\)，故 \(E_i\) 非增。又 \(Kt_{i+1}^2\le(K+\eta)t_i^2\)，从而
\((K+\eta)t_i^2\le E_i\le H_*t_i^2\)。取 \(R>0,\ R\ge\sqrt{E_0/(K+\eta)}\)。对任意 \(0<\delta\le R\)，每次 \(t_i\ge\delta\) 时能量至少下降 \(2\delta^2g(\delta)>0\)，故 \(t_i\to0\)。

令 \(w_i=\sqrt{E_i/H_*}\)，则 \(w_i\le t_i\)，且 \(w_i\downarrow0\)。当 \(w_i>0\) 时，
\[
 H_*(w_i^2-w_{i+1}^2)
 \ge \eta b_i^2+2w_i^2g(w_i)
 \ge 2\sqrt{2\eta}\,w_i b_i\sqrt{g(w_i)} .
\]
利用 \(w_i+w_{i+1}\le2w_i\) 与 \(g\) 非减并求和，得到
\[
 \sum_{i\ge m} b_i
 \le \frac{H_*}{\sqrt{2\eta}}\int_0^{w_m}\frac{du}{\sqrt{g(u)}} .
 \tag{15}
\]
零能量后各项为零。由 (15) 知奇偶子列各自收敛，又由 (13) 得 \(s_i\le\sqrt{1+\eta+2T(L)}\,t_i\to0\)，故两极限相同。闭性和 \(t_i\to0\) 给 \(x^\infty\in S\)，(15) 还控制 \(\|x^m-x^\infty\|_M\)。

**局部与受限关系。** 两个定理的证明对任意已存在且始终受检的无限轨道成立，(3) 仍用完整 \(F(y)\)。若只检验距离管 \(t\le R\) 内起始的近端对，定理 2 由 (4) 保持该管不变，管内逐点覆盖即可。定理 3 中，另要求管内每个输入有输出，每个这样的输出至少可再走一步，且 (13) 检验从管内起始的全部两步段，包括中间点或终点出管的情形。此时 \(t_0\le R\sqrt{K/(K+\eta)}\) 足够。事实上，对任一从管内出发的边，先延拓一步，用 (14) 得 \(E_i\le H_*t_i^2\)。第一条边给 \(E_0\le(K+\eta)R^2\)，以后只要当前输入在管内，任取下一点并延拓一步便有 \(E_{i+1}\le E_i\)，故 \(t_{i+1}\le R\)。这样可逐步归纳。若另有限制位置的开集，还需单独保证轨道留在该开集。

**一步位移之和可以发散。** 例如在一维取 \(M=mI,\ m>0\)。在坐标 \(u=\sqrt m\,x\) 中令
\[
 J(u)=-\operatorname{sgn}(u) f(|u|),\qquad
 f(t)=\begin{cases}t/(1+t),&t\le1,\\ t/2,&t>1.\end{cases}
\]
取 \(F(y)=\sqrt m\,(J^{-1}-I)(\sqrt m\,y)\)，则 \(J\) 为同胚，(1) 在此坐标中正是 \(J\)，\(S=\{0\}\)。有 \(a=f(t)\)，\(\rho_M(y)=s=t+a\)，最小 \(L=1/2\)。取 \(\Phi(t)=-a(t+a),\ D_\eta(t)=a(t+a)\)。一步锚积取等，且 \(b=t-a_2\) 给 \(b^2+a_2^2\le t^2\)，故 (13) 成立。两种余量均为 \((1-f(t)/t)(2+f(t)/t)\)，非减且在零附近与 \(t\) 同阶。非零轨道进入 \(t_i\le1\) 后 \(1/t_{i+1}=1/t_i+1\)，所以 \(x^i\to0\)，而 \(\sum_i\|x^{i+1}-x^i\|=m^{-1/2}\sum_i(t_i+t_{i+1})=\infty\)。

<a id="track-2-1-quotient"></a>
### 半正定度量的约化与原变量恢复

设 \(0\ne M\succeq0\)，\(B=M^{1/2},\ \mathcal R=\operatorname{ran}M,\ N=\ker M,\ B_{\mathcal R}=B|_{\mathcal R}\)。则 \(\mathcal R=N^\perp\)，\(B_{\mathcal R}\) 在 \(\mathcal R\) 上可逆。令 \(S_r=BS\)，\(Z=\operatorname{zer}F\)。保留 \(\|x\|_M=\|Bx\|\) 与 \(d_M(x)=d(Bx,S_r)\)，此时 \([x]\mapsto Bx\) 是从 \(H/N\) 到 \(\mathcal R\) 的等距同构。约化算子和原变量的输出集分别为
\[
 G(w)=\{q\in\mathcal R:\exists y\in H,\ By=w,\ Bq\in F(y)\},\qquad
 \mathcal H(z)=(M+F)^{-1}Bz,\qquad w,z\in\mathcal R .
\]
这里采用 [Alcantara, arXiv:2611.20523v2，命题 4.2，式 (24)–(26)](https://arxiv.org/pdf/2611.20523v2) 的约化关系，取其 \(P=M,\ C=B|_{\mathcal R}:\mathcal R\to H,\ C^*x=Bx\)，原算子 \(A=F\)。本节的 \(G\) 对应原文的 \(A_C=(C^*A^{-1}C)^{-1}\)，原文的前向算子则是 \(I-(I+G)^{-1}\)。原文第 4 节约定预条件预解式全域有定义。下文直接证明 (16)–(18)，这些等式允许空纤维。再按 [C404 的全纤维真残差](pppa_recovery.md#dd2-pppa-gauges) 检验误差界，将定理 2、3 的临界余量用于有覆盖的约化轨道。

**命题 4（约化）。** 对任意 \(x\in H,\ z=Bx\)，
\[
 J_M(x)=\mathcal H(z),\qquad
 B\mathcal H(z)=(I+G)^{-1}(z),\qquad
 \operatorname{zer}G=BZ .
 \tag{16}
\]
事实上，\(y\in\mathcal H(z)\) 等价于 \(B(z-By)\in F(y)\)，在 \(w=By\) 处这给出 \(z-w\in G(w)\)。反向按定义取实现 \(q=z-w\) 的任一 \(y\) 即可。令 \(q=0\) 得零集等式。故原关系与约化关系的全域覆盖等价。每条完整约化轨道 \(z^{i+1}\in(I+G)^{-1}(z^i)\) 均能从任一 \(Bx^0=z^0\) 的初值实现。每一步可以独立选
\[
 x^{i+1}\in Y_{i+1}:=\{y:By=z^{i+1},\ B(z^i-z^{i+1})\in F(y)\}.
 \tag{17}
\]
下一步只用到 \(Bx^{i+1}\)。对依赖核坐标的受限选择，这种独立性可能消失，不能把两条分别可实现的约化边自动拼成受限的原两步段。

对每条原边和每个 \(p\in S\)，
\[
 Bp\in P_{S_r}(Bx)\ \Longleftrightarrow\ \|x-p\|_M=d_M(x),\qquad
 \langle M(x-y),y-p\rangle=\langle Bx-By,By-Bp\rangle .
\]
两步的所有距离、弦长也逐项相同。真残差为
\[
 r_G(w)=\inf_{By=w}\ \inf_{v\in F(y)\cap\mathcal R}\|B_{\mathcal R}^{-1}v\|.
 \tag{18}
\]
这是因为每个可用的 \(v\) 唯一对应 \(q=B_{\mathcal R}^{-1}v\)，反向每个 \(q\in G(w)\) 也由其中一对 \(y,v\) 实现。因此 \(d(w,S_r)\le Lr_G(w)\) 等价于对该 \(w\) 的每个原像 \(y\)，都有
\(d_M(y)\le L\inf_{v\in F(y)\cap\mathcal R}\|B_{\mathcal R}^{-1}v\|\)。例如若对这些 \(y\) 有 \(d(y,S)\le\ell r_F(y)\)，则任取上述 \(v\)，
\[
 d_M(y)\le \|B\|\ell\|v\|\le\ell\|M\|\|B_{\mathcal R}^{-1}v\|,
\]
故可取 \(L=\ell\|M\|\)。只检查实际选中的 \(y\) 或实际步长，并不能证明 (18) 的误差界。即使 \(G(w)=\{w,w^3\}\)，选择 \(z=2w\) 时也有 \(|w|=|z-w|\)，而 \(S_r=\{0\}\) 时 \(r_G(w)=|w|^3\) 在 \(|w|\le1\) 上没有线性误差界。

**收敛结论。** 设 \(S_r\) 闭，\(J_M\) 处处非空。对每个约化输出检验 \(d(w,S_r)\le Lr_G(w)\)。若 \(S_r\) 凸且定理 2 的锚积与余量假设在约化关系上成立，或定理 3 的两步条件与余量假设成立，则每条 (1) 的轨道满足
\[
 z^i=Bx^i\longrightarrow z^\infty\in S_r,\qquad
 P_{\mathcal R}x^i=B_{\mathcal R}^{-1}z^i\longrightarrow B_{\mathcal R}^{-1}z^\infty .
 \tag{19}
\]
只需将相应定理用于 \(\mathcal R\) 上的 \(G\) 与恒等度量。最近点尾界、R 线性速率或弦长尾界按所选分支对 \(z^i\) 保持原式。由 (16)–(17)，可在完整原图上逐边或逐段核这些条件。零距离时的驻定仅指 \(Bx^{i+1}=Bx^i\)。

全域覆盖时，一步的最近点条件本身就保证 \(S_r\) 闭，即使 \(S\subsetneq Z\) 也成立。事实上，对 \(z\in\overline{S_r}\)，该条件给出距离为零的锚，因而 \(z\in S_r\)。两步检验则利用覆盖取两步，(13) 在 \(t=0\) 强制第一步为 \(z\mapsto z\)，故 \(0\in G(z)\)，由 (16) 得 \(z\in BZ\)。因此 \(S=Z\) 时两步检验也保证 \(S_r\) 闭。对局部窗不可这样推断。另一条有限维充分条件是 \(S\) 闭且 \(\mathcal H\) 在 \(\overline{S_r}\) 各点局部有界。若 \(Bp_j\to z,\ p_j\in S\)，则 \(p_j\in\mathcal H(Bp_j)\) 有界，抽收敛子列即知 \(z\in BS\)。

**命题 5（原变量）。** 固定满足 (19) 的完整约化轨道。其所有原变量选择都收敛到某个解，当且仅当存在 \(x^\infty\in Z\cap B^{-1}(\{z^\infty\})\) 使
\[
 \sup_{y\in Y_{i+1}}\|y-x^\infty\|\longrightarrow0 .
 \tag{20}
\]
充分性直接成立。反之先固定一条收敛选择，记其极限为 \(x^\infty\)。若 (20) 失败，可在无穷多个指标上选取与该极限距离至少为某个 \(\epsilon>0\) 的点，并保留无穷多个原指标上的原选择。由 (17) 拼成的原轨道不收敛，矛盾。

以下两条充分条件便于直接核验。

1. 若所选原轨道有界，且 \(y_j\to y,\ v_j\in F(y_j)\cap\mathcal R,\ v_j\to0\) 蕴含 \(0\in F(y)\)，则其每个聚点均在 \(X_\infty=Z\cap B^{-1}(\{z^\infty\})\)。这是因为 \(B(z^i-z^{i+1})\in F(x^{i+1})\) 趋于零。若 \(X_\infty\) 为单点，有限维紧性便给原轨道收敛。若 \(\mathcal H\) 在 \(z^\infty\) 局部有界，此结论适用于全部选择。由 \(z^\infty\in BS\)，此时唯一极限属于 \(S\)。仅有 \(S\cap B^{-1}(\{z^\infty\})\) 为单点不够。
2. 若有 \(x^\infty\in X_\infty\)，对 \(z^\infty\) 附近所有 \(z\) 与 \(y\in\mathcal H(z)\) 都有 \(\|y-x^\infty\|\le C\|z-z^\infty\|\)，则原变量误差由约化点误差乘 \(C\) 并后移一步控制。若进一步有局部单值 Lipschitz 恢复 \(y=h(z)\)，则对 \(j=1,2\) 及充分大的 \(i\)，\(\|x^{i+j+1}-x^{i+1}\|\le\operatorname{Lip}(h)\|z^{i+j}-z^i\|\)，故对应的有限长度或弦长结论也可传回。单点误差界本身只直接控制到极限的距离。

<a id="track-2-1-counterexamples"></a>
### 退化情形的三个边界

**闭凸零集的像可以不闭。** 取 \(M=\operatorname{diag}(1,1,0)\)，将 \(\mathcal R\) 认作前两个坐标。设
\[
 A=\{(u,w):u>0,\ w\ge1/u\},\quad C=\{(u,0):u\le-1\},
\]
\[
 F(u,v,w)=\bigl(\min\{u_+,|v|\}+\min\{1,(-u)_+\},\ v,\ d((u,w),A\cup C)\bigr),
 \qquad u_+=\max\{u,0\}.
\]
\(A\) 是闭凸集，因为 \(1/u\) 在正半轴凸且在 \(0\) 的右侧趋于无穷。\(F\) 连续，\(S=Z=\{(u,0,w):(u,w)\in A\}\) 闭凸，但 \(S_r=(0,\infty)\times\{0\}\) 不闭。

对约化输入 \((\xi,\tau)\)，原输出必有 \(v=\tau/2\)。当 \(\xi\le0\) 时取 \(u=\xi-1,\ w=0\)。当 \(\xi>0\) 时，唯一的正根 \(u\) 由 \(u+\min\{u,|v|\}=\xi\) 确定，任取 \(w\ge1/u\) 即可。两支分别只产生非正和正的 \(\xi\)，因而完整近端关系全域有解。正输入窗 \(\xi>0\) 保持不变。在该窗内令 \(m_0=\min\{u,|v|\}\)，则 \(G(u,v)=\{(m_0,v)\}\)，输出距离 \(|v|\le r_G(u,v)\)。最近输入锚是 \((\xi,0)\)，锚积为 \(v^2-m_0^2\ge0\)。故 \(L=1,\ \Phi=0\) 在此窗的完整关系上成立。从 \(\xi_0=\tau_0>0\) 出发，两个可见坐标逐步减半，趋于 \((0,0)\notin S_r\)，所有原输出的 \(w\) 都趋于无穷。这说明局部检验中即使最近锚始终存在，仍需保证投影极限属于目标。

**有界但不唯一。** 取 \(M=\operatorname{diag}(1,0)\)，\(F(u,v)=(u,v^2-1)\)。此时 \(G=I,\ S_r=\{0\}\)，\(\mathcal H(z)=\{(z/2,1),(z/2,-1)\}\)。交替取两点可使原变量不收敛。若指定 \(S=\{(0,1)\}\)，始终取负分支则收敛到另一零点 \((0,-1)\notin S\)。

**唯一但无界。** 保持同一 \(M\)，令 \(F(u,v)=(u,(uv-1)^2(u^2+v^2))\)。零集为 \(\{(0,0)\}\)，且
\[
 \mathcal H(z)=
 \begin{cases}
 \{(z/2,2/z)\},&z\ne0,\\
 \{(0,0)\},&z=0.
 \end{cases}
\]
仍有 \(G=I\)。这两个连续算子在约化空间均满足全域 \(L=1,\ \Phi=0\) 的一步条件，且 \(z^i=2^{-i}z^0\)。第二个算子从任意 \(z^0\ne0\) 出发，唯一原轨道无界。

### 空间与参数范围

若 \(M=0\)，则 \(J_M(x)=Z\)，商空间只有一点，原轨道可在零集中任意选取。若 \(H\) 是实 Hilbert 空间，上述正定论证要求 \(M\) 有界自伴且 \(M\succeq mI\) 对某个 \(m>0\) 成立。此时 \(M\) 范数完备且与原范数等价。半正定约化要求 \(M\) 有界自伴且值域闭，使 \(B_{\mathcal R}\) 有有界逆。定理 2 在 \(0<L<1/2\) 时还需相应目标在其闭仿射包中含有正半径相对球，证明中把 \(A\) 换成闭仿射包即可。引理 1 用到的最近点须存在，定理 3 的距离形式无需此条件。命题 5 的 (20) 和 Lipschitz 恢复不依赖有限维紧性。其余用到有界列抽取范数收敛子列之处，在 Hilbert 空间可改用相对范数紧性。仅有原轨道有界时，若零值闭性改为 \(y_j\rightharpoonup y,\ v_j\in F(y_j)\cap\mathcal R,\ v_j\to0\Rightarrow0\in F(y)\)，则可抽弱收敛子列并同样识别每个弱聚点，单点零纤维只据此得到弱收敛。

闭值域的作用可由一个右移例看出。取 \(H=\ell^2\)，\(B e_n=4^{-n}e_n\)，\(M=B^2\)，\(Ue_n=e_{n+1}\)。值域不闭，因为 \(\sum_{n\ge1}16^{-n}e_n\) 的各有限截断都属于 \(\operatorname{ran}M\)，而该向量本身没有平方可和的原像。取 \(F(Ux)=\{M(x-Ux)\}\)，其余点取空值。由 \(M\) 单射可知 \(J_M(x)=\{Ux\}\)，零集为 \(\{0\}\)。因 \(BU=UB/4\)，有 \(a=t/4\)，\(s\ge3t/4\)，且 \(\inf_{v\in F(Ux)}\|B^{-1}v\|=s\)，其中 \(B^{-1}\) 只在其值域上取。故可取 \(L=1/3\)。由 \(s\le5t/4\) 得锚积至少为 \(-5t^2/16\)，远高于临界下界 \(-6t^2\)。然而从 \(e_1\) 出发，\(Bx^i\to0\) 而 \(x^i=e_{i+1}\) 不按原范数收敛。

以上结论固定同一个 \(M\) 和单位松弛。逐步更换度量会改变最近点、距离以及能量，不能直接沿用 (9)、(10) 或 (14) 的求和。
