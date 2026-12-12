# 反驳报告 · 临界余量、尖阶梯与松弛

基准为本次 [SPEC](../SPEC.md) 所列版本。结论状态为 **candidate**，其中“积分有限足以保证任意固定欠松弛收敛”的无附加条件版本为 **refuted**。本报告独立推导数学结论，未核对外部首创性及实测成本。

## 1. 共同量词及原步积分

设 \(H\) 为有限维欧氏空间，\(\varnothing\ne S\subseteq\operatorname{zer}F\) 闭凸，\(P=P_S\)，\(d=d_S\)，\(\lambda=1\)。对每个允许步 \(x-y\in F(y)\) 记
\[
t=d(x),\quad a=d(y),\quad s=\|x-y\|,\quad
j=\|Px-Py\|,\quad n=\|(x-Px)-(y-Py)\|.
\]
假设在每个受检输入及其全部允许输出上
\[
 b(a)\le r_F(y)=\inf_{v\in F(y)}\|v\|\le s,\qquad
 2\langle x-y,y-Px\rangle\ge-(1-\varepsilon(t))b(t)^2.       \tag{1}
\]
\(b(0)=0\)，\(b\) 连续非减且 \(0<b(r)\le Cr\) 于正尺度。\(0\le\varepsilon\le1\)，零点的乘积按零处理。允许关系应在所用输入窗内非空，(1) 必须覆盖可能的首出边。若模只在局部给定，须预先保证实际输出可评价，不能事后用 \(a\le t\) 循环论证。以下全轨道结论先在闭距离管 \(d\le R\) 上陈述。

凸投影给 \(\|y-Px\|^2\ge a^2+j^2\)。令 \(G(t)=t^2+b(t)^2\)，则
\[
 A=G(t)-G(a)\ \ge\ \varepsilon(t)b(t)^2+j^2+s^2-b(a)^2\ \ge0.       \tag{2}
\]
所以 \(a\le t\)，正尺度 \(\varepsilon(t)>0\) 时严格。零输入由 (1) 立即得到 \(s=0\)。

**原步的充分条件。** 现取 \(\varepsilon\) 在正尺度连续、正且非减。令
\[
 h_p(r)=\varepsilon(r)^p b(r),\quad I_p(t)=\int_0^t\frac{r\,dr}{h_p(r)},\quad
 P_p(t)=\int_{(0,t]}\frac{dG(r)}{h_p(r)} .
\]
由 (2) 和 \(s^2\le A+b(t)^2\le 2A/\varepsilon(t)\)，分别得到
\[
 j\le\frac{A}{2h_{1/2}(t)},\qquad
 s\le \frac{\sqrt2 A}{h_1(t)} .
\]
非减性使 \(A/h_p(t)\le\int_{(a,t]} dG/h_p\)。对 \(p=0,\frac12,1\) 有
\[
 P_p(t)=2I_p(t)+2\int_{(0,t]}\varepsilon(r)^{-p}db(r)
             \le 2(1+C^2)I_p(t).                             \tag{3}
\]
这里 \(p=0\) 的权恒为一。后一个积分的每个正超水平集都是始段，因 \(b(v)\le Cv\)，其 \(db\) 测度至多为 Lebesgue 测度的 \(C\) 倍。按水平积分后再用 \(1\le Cr/b(r)\) 即得 (3)。连续性排除端点原子。无需 \(b^2\) 对 \(r^2\) 的 Lipschitz 条件。

原步 \(x^+=y\) 有 \(t_k\downarrow0\)，否则 (2) 给出正的统一势降。\(I_{1/2}(R)<\infty\) 使投影总长至多 \(P_{1/2}(t_0)/2\)，故点收敛。\(I_1(R)<\infty\) 使实际总长至多 \(\sqrt2 P_1(t_0)\)。在位置窗 \(U\) 上，任一确定有限前缀的端点到 \(x^0\) 的距离都不超过 \(2t_0+P_{1/2}(t_0)/2\)，用此量严格小于 \(d(x^0,U^c)\) 可归纳续接。前缀估计必须包括最后一次可能越界的输出。

**反向实现。** 设 \(C\le2\) 且 \((1-\varepsilon)b^2\) 也非减。模只给到 \(R\) 时在 \(R\) 后常延拓。取 \(S=\mathbb R^2\times\{0\}\subset\mathbb R^4\)。在输出 \(y=(u,ae)\)，\(\|e\|=1\)，令
\[
 j_0=\tfrac12\sqrt{\varepsilon(a)}b(a),\qquad
 t(a)^2=a^2+\tfrac54\varepsilon(a)b(a)^2.
\]
定义 \(x=H(y)\)，把 \(u\) 旋转 \(2\arcsin(j_0/(2\max\{R_*,\|u\|\}))\) 得到其切向分量，其中 \(R_*>0\) 取至使 \(j_0\le R_*\)。实际切移 \(j=j_0\min\{1,\|u\|/R_*\}\)。法向由 \(ae\) 旋转、缩放至半径 \(t(a)\)，取正向角度使法向弦为 \(\sqrt{b(a)^2-j^2}\)。可行性来自
\[
 (t(a)-a)/b(a)\le(\sqrt6-1)/2<\sqrt3/2,\qquad b(a)\le2a\le t(a)+a .
\]
第一式由 \((\sqrt{1+5z^2/4}-1)/z\) 在 \(0<z\le2\) 上递增得到。零半径时取恒等。因 \(t(a)\) 严增到无穷并保持切向半径，先反解 \(a\)，再逐个反旋，故 \(H\) 是同胚。于是 \(F=H-I\) 全域连续单值，\(\operatorname{zer}F=S\)，完整近端映射为 \(H^{-1}\)，真残差 \(s=b(a)\)。仿射投影给
\[
 t^2-a^2\ge s^2+j^2-(1-\varepsilon(a))b(a)^2
             \ge s^2+j^2-(1-\varepsilon(t))b(t)^2.
\]
这正是 (1)。常延拓时 \(s\) 有界。对 \(z=y+\mu F(y)\)，\(0<\mu\le1\)，
\(2\langle\mu F(y),y-Pz\rangle=\mu[t^2-a^2-s^2+(1-2\mu)j^2]\ge-\mu b(a)^2\)，有共同有限缺陷界。满射已由显式同胚给出。

每条正半径原步轨道均有
\[
 \int_a^t\frac{r\,dr}{h_p(r)}
 \le \tfrac58\varepsilon(a)^{1-p}b(a).
\]
用输出 \(a\) 确定 \(t\)，避免将 \(\varepsilon(t)\) 与 \(\varepsilon(a)\) 默认为同阶。故 \(I_1\) 发散时总长无穷，\(I_{1/2}\) 发散时任一固定正切向半径的累计转角无穷且单角趋零，逐次越过整周与半周给出两个不同聚点。法向初距与切向半径可同时任意小。反向针对给定模下的整个算子类，不能据此否定某个具体算子收敛。

## 2. 无附加光滑性的随机全步和中点

回到 (1)，允许任意 \(0\le\varepsilon\le1\)，包括恒零。先选定可测的允许输出 \(y\)，再独立抛公平币决定 \(x^+=y\) 或 \(x^+=(x+y)/2\)，仅需一次允许近端查询。令 \(u=d((x+y)/2)\)，\(B=G(t)-G(u)\)。对一般 \(0<\alpha\le1\)，凸组合 \((1-\alpha)Px+\alpha Py\) 属于 \(S\)，故
\[
 \Delta_\alpha=t^2-d((1-\alpha)x+\alpha y)^2
       \ge\alpha(t^2-a^2)+\alpha(1-\alpha)n^2 .                 \tag{4}
\]
于是 \(B\ge n^2/4\)，\(A\ge j^2\)，\(A\ge b(t)^2-b(a)^2\)。由 \(s^2\le2(j^2+n^2)\)，
\[
 s^2+b(t)^2\le2s^2+A\le5A+16B\le16(A+B).
\]
给定历史及本次 \(y\)，有
\[
 \mathbb E[G(t)-G(d(x^+))]\ge(s^2+b(t)^2)/32,\qquad
 \mathbb E[P_0(t)-P_0(d(x^+))]\ge s/16.                        \tag{5}
\]
第二式在 \(I_0(R)<\infty\) 时成立，因 \(b\) 非减且 \(s^2+b(t)^2\ge2sb(t)\)。正尺度的退化极限由第一式排除。全管覆盖时逐前缀取期望，得到 \(\mathbb E\sum_k s_k\le16P_0(t_0)\)，故几乎处处实际有限长及点收敛，允许输出也趋同一点。不要求知道 \(P,b,\varepsilon\) 或锚。若只有位置窗，停于首次出窗，出窗概率至多 \(16P_0(t_0)/d(x^0,U^c)\)，确定留域另需论证。若先抽币再让对手选择不同的图边，(5) 的同边论证不适用。

恒取全步在 \(\varepsilon=0\) 下可失败。取平面 \(S=\{0\}\)，\(H\) 为固定角的旋转，\(F=H-I\)，弦半径比为 \(c\in(0,1/4]\)，\(b(r)=cr\)。满足 (1) 等号及 \(I_0(R)<\infty\)，原步保持半径。下节给出同一大类中全部固定欠松弛的反例。

## 3. 确定欠松弛的局部比值门与等号反例

**充分侧。** 设有 \(\eta>0,\ 0<\xi<1\) 使
\[
 0\le a\le t,\quad t^2-a^2\le\eta b(t)^2
       \quad\Longrightarrow\quad b(t)^2\le(2-\xi)b(a)^2.       \tag{6}
\]
可将 \(\eta\) 缩至 \(\eta(2-\xi)\le\xi/2\)。若 \(t^2-a^2\le\eta b(t)^2\)，则
\(j^2\le t^2-a^2+b(t)^2-s^2\le(1-\xi/2)s^2\)，故 \(n\ge s-j\ge(1-\sqrt{1-\xi/2})s\)。此时 \(b(t)^2\le2s^2\)。反之，\(t^2-a^2>\eta b(t)^2\) 直接控制 \(b(t)^2\) 和 \(s^2\le t^2-a^2+b(t)^2\)。由 (4)，任意固定 \(0<\alpha<1\) 都有 \(\Delta_\alpha\ge c_\alpha(s^2+b(t)^2)\)，常数还依赖 \(\eta,\xi\)。积分 \(I_0(R)<\infty\) 时，\(\int_{d(x^+)}^t r\,dr/b(r)\ge c_\alpha s\) 即给出全长。平方模 Lipschitz 通过 \(b(a)^2\ge b(t)^2-L(t^2-a^2)\) 蕴含 (6)。

**等号不能开放。** 下面同一 \(b\) 满足将 (6) 中的 \(2-\xi\) 换成 2 的条件，甚至可取 \(\eta=1\)，同一全域连续单值 \(F\) 对每个固定 \(0<\alpha<1\) 都存在任意小的有界不收敛轨道。取 \(\varepsilon=0\)。在每个 \(r=4^{-m}\ (m\ge2)\)，置 \(B_r=r/16,\ \delta=r\exp(-1/r)\)。将下列五点顺次作线性插值定义 \(b\)
\[
 (r,B_r),\quad(r+\delta,\sqrt2B_r),\quad
 (3r/2,\sqrt2B_r),\quad (2r,4B_r),\quad(4r,4B_r).
\]
端点接合，\(t\ge1/4\) 按 \(t/16\) 延拓，\(b(0)=0\)。有 \(t/32\le b(t)\le t/8\)，故 \(I_0(R)<\infty\)。若 \(t^2-a^2\le b(t)^2\)，则 \(a\ge\sqrt{63/64}\,t\)。若 \([a,t]\) 触及某段 \([r,r+\delta]\)，它包含在 \([r/2,3r/2]\)，故 \(b(t)^2\le2b(a)^2\)。否则斜率至多 \(1/2\)，有 \(b(t)/b(a)\le1+16(t-a)/a<\sqrt2\)。跨越完整窄段可取等，同时 \(b^2\) 对 \(t^2\) 不满足统一 Lipschitz 界。

令 \(a(t)=(I+b)^{-1}(t)\)，但在每个区间 \([r+\delta,r+B_r]\) 上替换为经过三点的折线
\[
 (r+\delta,r+\delta-B_r),\qquad(r+2\delta,r-\delta),\qquad
 (r+B_r,r).
\]
因为 \(b\) 在 \([r/2,r]\) 恒为 \(B_r\)，两端接合，\(a(t)\) 连续严格增加到无穷，\(0<t-a(t)\le b(a(t))\)。记 \(a=a(t)\)，\(j_0=\sqrt{b(a)^2-(t-a)^2}\)。只有替换区间内才可能 \(j_0>0\)，且该区间 \(b(t)^2=2b(a)^2\)。

取 \(S=\mathbb R^2\times\{0\}\)，\(Q\) 为平面逆时针直角旋转。由输入 \(x=(u,te)\) 定义 \(y=Jx\)
\[
 y=\left(u-\frac{j_0Qu}{\max\{t,\|u\|\}},\ aR_\phi e\right),
 \qquad j=j_0\min\{1,\|u\|/t\}.
\]
其中 \(\|e\|=1\)，选择 \(\phi\in[0,\pi]\) 使法向弦等于 \(\sqrt{b(a)^2-j^2}\)。此弦位于 \([t-a,t+a]\)。\(t=0\) 时取恒等。由输出先反解 \(t\)，再利用切半径 \(\rho\mapsto\sqrt{\rho^2+j_0^2\min\{1,\rho/t\}^2}\) 的连续严格递增性反解 \(\rho=\|u\|\)，最后反旋两角，得到连续逆。零端连续性也由位移 \(s=b(a)\le t/8\) 直接得到。故 \(F=J^{-1}-I\) 全域连续单值，\(\operatorname{zer}F=S\)，\(J\) 是全域唯一完整近端映射，每一输出恰有 \(r_F(y)=s=b(a)\)。若 \(j_0>0\)，则 \(s^2+j^2\le2b(a)^2=b(t)^2\)，否则 \(s^2+j^2\le b(t)^2\)，故 (1) 全图成立。任意同伦 \(z=y+\mu F(y)\)，\(0<\mu\le1\)，有 \(d(z)\ge t-s\ge7t/8\)，\(\|y-Pz\|\le s+d(z)\)，故缺陷具有统一二次界。

固定 \(0<\alpha<1\)，从 \(\|u_0\|\ge t_0>0\) 出发。此时 \(j=j_0\)，法向同向。实际松弛步满足
\[
 t^+=(1-\alpha)t+\alpha a,\quad
 \|u^+\|^2=\|u\|^2+\alpha^2 j_0^2,\quad
 \arg(u^+)-\arg(u)=-\arctan(\alpha j_0/\|u\|).
\]
第一式保证 \(t_k\downarrow0\)，故上述条件保持。把 \(h=t-r\)，\(\beta=1-\alpha\)。台阶区间 \(\delta\le h\le B_r\) 上 \(h^+\le\beta h\)，故每个台阶至多 \(1+\log(B_r/\delta)/|\log\beta|\) 步。反过来，在 \(2\delta\le h\le r/32\) 有 \(a\ge r-\delta\)，故
\[
 h^++\delta\ge \beta(h+\delta),\qquad
 j_0\ge \sqrt{B_r^2-(r/32+\delta)^2}\ge r/32 .
\]
映射 \(t\mapsto t^+\) 严格递增。每个充分小台阶首次从上方进入 \(h\le r/32\) 时，\(h+\delta\ge\beta(r/32+\delta)>3\delta\)。降到 \(h<2\delta\) 至少需 \(\log(\beta(r/32+\delta)/(3\delta))/|\log\beta|\) 步。于是每个充分小台阶上有 \(\Theta_\alpha(1/r)\) 步满足 \(j_0\ge r/32\)。实际轨道 \(\sum j_0=\infty\)，而 \(\sum j_0^2=O_\alpha(\sum_{r\le t_0}r)=O_\alpha(t_0)\)。切向半径趋于有限正值，单角趋于零而累计绝对角发散且同号，故点不收敛。取 \(\|u_0\|=t_0\downarrow0\) 即得任意小位置窗中的完整反例。

## 4. \(\int r/b=\infty\) 的路径反向

对任一非减连续 \(0<b(a)\le2a\)，原图甚至可取非负输入锚内积。沿用上节 \(S,Q\)，置 \(\theta=1/2\)。从输出 \(y=(u,ae)\) 定义
\[
 x=H(y)=\left(u+\frac{\theta b(a)Qu}{\max\{a,\|u\|\}}, tR_\phi e\right),\qquad
 t^2=a^2+(1+\theta^2)b(a)^2 .
\]
切移 \(j=\theta b(a)\min\{1,\|u\|/a\}\)，法向弦 \(n=\sqrt{b(a)^2-j^2}\)。由第 1 节弦界及第 3 节径向反解，\(H\) 是同胚，零半径取恒等。\(F=H-I\) 全域连续单值，完整近端映射为 \(H^{-1}\)，精确零集为 \(S\)，\(s=r_F(y)=b(a)\)。仿射投影下 \(t^2-a^2\ge s^2+j^2\)，满足 (1) 的任意余量。

设输入切半径 \(R_x\ge t>0\)。因 \(R_x^2=\|u\|^2+j^2\)，必有 \(\|u\|\ge a\)，\(j=\theta b(a)\)。令 \(z=(1-\alpha)x+\alpha y\)，\(w=d(z)\)，\(0<\alpha\le1\)。仿射目标使 (4) 取等，故
\[
 w^2-a^2=(1-\alpha)(t^2-a^2-\alpha n^2)\ge0,\qquad
 \alpha(1+\theta^2)b(a)^2\le\Delta_\alpha\le\alpha(2+\theta^2)b(a)^2.
\]
切半径平方只降 \(\alpha(2-\alpha)j^2\le[2\theta^2/(1+\theta^2)]\Delta_\alpha\)，故 \(R_z\ge w\) 并有沿轨道统一的正下界。对任意松弛序列 \(0<\alpha_k\le1,\ \sum\alpha_k=\infty\)，有 \(t_k\downarrow0\)，否则 \(a(t)\) 的严格增长和上式给出矛盾。又有
\[
 \int_w^t \frac{r\,dr}{b(r)}
   \le \frac{\Delta_\alpha}{2b(a)}
   \le \tfrac12(2+\theta^2)\alpha b(a).
\]
因此 \(I_0(R)=\infty\) 时 \(\sum\alpha_k s_k=\infty\)。每次切向转角同号，其绝对值为
\[
 \arctan(j/\|u\|)-\arctan((1-\alpha)j/\|u\|)
 \ge \alpha j\|u\|/R_x^2.
\]
这里 \(\|u\|\) 在尾部有正下界，因为 \(j\to0\)，故累计角无穷而单角趋零，轨道有界不收敛。该反例也逐路径覆盖第 2 节的随机算法。起始切半径与初距取相等且趋零即可任意定位。

## 5. 独立补充 · 已知输入锚时的精确凸插值

固定维数至少二。平移 \(Px=0\)，归一 \(\|x\|=1\)，给定 \(x,y,R\ge0\) 中的 \(R\) 为输出距离上界，\(x,y\) 为向量。可行条件是 \(\langle x,y\rangle\le R\)，因为目标必在半空间 \(\langle x,q\rangle\le0\) 中，反向取该半空间即可。对 \(v=x-y,\ z=x-\alpha v,\ 0<\alpha<1\)，有
\[
 \max_{\substack{S\ {\rm closed\ convex}\\ P_Sx=0,\ d_S(y)\le R}} d_S(z)
 =\min_{0\le\tau\le\alpha}\{\|z-\tau y\|+\tau R\}
 =\min_{0\le\beta\le\alpha}
   \frac{(1-\alpha)\|x-\beta v\|+(\alpha-\beta)R}{1-\beta}.       \tag{7}
\]
上界取 \(q=P_S y\)，以 \(\tau q\in S\) 估计。两参数由 \(\tau=(\alpha-\beta)/(1-\beta)\) 互换。对极小 \(\tau\)，若 \(z-\tau y\ne0\) 取 \(N=(z-\tau y)/\|z-\tau y\|\)。内点有 \(\langle N,y\rangle=R\)，右端点因可行条件也取等。若 \(z-\tau y=0\) 且 \(\tau>0\)，左导数给 \(R\le\|y\|\)，可选单位 \(N\) 仍取等。上述各情形令 \(q=y-RN\)。于是 \(N\perp q\)，\((1-\alpha)\langle x,q\rangle=-(\alpha-\tau)\|q\|^2\le0\)，且 \(z-\tau q=(\|z-\tau y\|+\tau R)N\)，故 \(S=[0,q]\) 达到 (7)。

若极小点 \(\tau=0\)，\(z=0\) 时结论直接成立。否则 \(\langle N,y\rangle\le R\)。当 \(\|y\|\le R\) 取 \(S=\{0\}\)，其余情形仍取 \(q=y-RN\)，有 \(\langle N,q\rangle\le0\)、\(\langle y,q\rangle\ge0\)，故 \(\langle x,q\rangle\le0\)，且 \(P_{[0,q]} z=0\)。因而两端点无缺口。

若另给 \(\langle v,y\rangle\ge-\sigma\)，\(s=\|v\|\)，可将 (7) 中的 \(\|x-\beta v\|\) 以 \(\sqrt{1+2\beta\sigma-\beta(2-\beta)s^2}\) 上界。若固定 \(R=\rho s\)，取投影底图再加这一边，得到完整图真残差版的单边见证，具体而言 \(J\) 的图为 \(\operatorname{gph}P_S\cup\{(x,y)\}\)，\(F=J^{-1}-I\)。当 \(y\notin S\) 时其纤维只有 \(v\)，否则真残差为零。凸线段见证与 [C426](../../../../CLAIMS.md#c426) 的单边补全相容。(7) 的最大值仅因固定 \(x,y\) 和输入锚而精确，未断言消去角度后的统一最坏轨道可以逐步达到。

## 6. 待复核边界

1. 第 1 节原步的反向使用 \((1-\varepsilon)b^2\) 非减。若余量不单调，不能直接以相邻端点权替换积分。第 2 至 4 节允许非单调余量。
2. 第 3 节的等号反例限制仅靠 (6) 的统一上界。它没有排除依赖历史的确定松弛，也没有证明随机法比所有其他允许更新更快。
3. 最小复核动作是重建第 3 节两个折线的全部接点，按同一实际轨道核查台阶停留次数和完整纤维，再核第 2 节投币与选边的先后次序。
