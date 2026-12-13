# 全局线性 DD 的距离表述（讨论稿）

原稿 [DD1](../../../发表成果整理/DD/sections/dd1.tex) 与 [DD2](../../../发表成果整理/DD/sections/dd2.tex) 都在方向条件中写 \(\exists p\in P_S(x)\)。这只是一个见证，算法的更新是 \(x-x^+\in\lambda F(x^+)\)。下文将最近点从新条件中消去，同时保留原能量支和步长支。它是全局原 PPA 的充分定理，近端全域可解作为明示前提。

## 定理

在有限维欧氏空间 \(H\) 中，设 \(F:H\rightrightarrows H\)，\(S\subseteq\operatorname{zer}F\) 非空闭，记 \(d(x)=\operatorname{dist}(x,S)\) 与 \(r_F(y)=\inf_{v\in F(y)}\|v\|\)。固定 \(\lambda,\ell,\eta>0\)，令 \(J=(I+\lambda F)^{-1}\) 和 \(L=\ell/\lambda\)。设 \(J(x)\ne\varnothing\) 对所有 \(x\in H\) 成立，且所有原边 \(x\to y\) 满足
\[
 d(y)\le \ell r_F(y).
\]
对 \(t,u,v\ge0\)，记
\[
 G_t(u,v)=u^2+\max\{v^2,(u-t)^2\}
 =\begin{cases}
 u^2+v^2,& |u-t|\le v,\\
 u^2+(u-t)^2,& |u-t|>v.
 \end{cases}
\]
相应的有符号缺陷是
\[
 \mathcal D(t,v,u)=\tfrac12[G_t(u,v)-t^2]
 =\max\left\{\frac{u^2+v^2-t^2}{2},\ u(u-t)\right\}.
\]
设有限函数 \(D:[0,\infty)\to[0,\infty)\) 满足 \(D(0)=0\)。对每个相邻两步 \(x\to y\to z\)，令 \(t=d(x),a=d(y),b=d(z),s=\|x-y\|,\tau=\|x-z\|\)，假设
\[
 \boxed{\mathcal D(t,a,s)+\eta\mathcal D(t,b,\tau)\le D(t).}\tag{1}
\]
对 \(t>0\)，定义
\[
 \sigma(t)=D(t)/t^2,\qquad
 \Delta(t)=T(L)-\sigma(t),\qquad
 T(L)=\begin{cases}
 (1-L)/L^2,&0<L<1/2,\\
 1/(2L^2),&L\ge1/2.
 \end{cases}
\]
对每个有限 \(R>0\)，要求
\[
 g_R(u)=\inf_{u\le v\le R}\Delta(v)>0\quad(0<u\le R),\qquad
 \int_0^R\frac{du}{\sqrt{g_R(u)}}<\infty.\tag{2}
\]
若 \(\Delta\) 本身非减，(2) 直接用 \(\Delta\) 代入。\(R\) 只是积分上限，初值可以任取在 \(H\)。\(g_R\) 是由两个控制量算出的余量下界。

则从任意初值出发，所有原 PPA 轨道都收敛到 \(S\) 中一点。两步首尾距离可和，实际一步总长度可以无穷。零距离输入自动驻定。固定 \(\lambda\) 的近端全域可解由本定理的覆盖假设提供。

## 证明

记 \(k=1/L\)，取 \(K=2k^2-k\) 于 \(k>2\)，取 \(K=1+k^2\) 于 \(k\le2\)。由原真残差界知 \(s\ge ka\)。对 \(k\le2\)，有 \(G_t(s,a)\ge s^2+a^2\ge Ka^2\)。对 \(k>2\)，有
\[
 G_t(s,a)\ge s^2+(s-t)^2\ge (2-1/k)s^2+(1-k)t^2\ge Ka^2+(1-k)t^2.
\]
中间的不等式由非负平方 \((s-kt)^2/k\) 得到。两式统一为 \(G_t(s,a)\ge Ka^2+[1+2T(L)-K]t^2\)。再用 \(G_t(\tau,b)\ge\tau^2+b^2\)，(1) 给
\[
 \eta\tau^2+2t^2\Delta(t)\le(K+\eta)t^2-Ka^2-\eta b^2.\tag{3}
\]
当 \(t=0\) 时，(1) 和 \(D(0)=0\) 直接给 \(s=\tau=0\)。

令 \(t_i=d(x^i)\)、\(\tau_i=\|x^{i+2}-x^i\|\)、\(E_i=(K+\eta)t_i^2+\eta t_{i+1}^2\)。由 (3) 得 \(E_i-E_{i+1}\ge\eta\tau_i^2+2t_i^2\Delta(t_i)\)，且 \(E_i\le M t_i^2\)，其中 \(M=(K+\eta)^2/K\)。因此全轨道的距离有界，具体地 \(t_i\le\sqrt{(K+\eta)/K}\,t_0\)。取任一有限的正上界 \(R\)。(2) 在每个正环带上给统一正余量，故 \(t_i\to0\)。

记 \(w_i=\sqrt{E_i/M}\le t_i\)。\(w_i\) 非增，且 \(\Delta(t_i)\ge g_R(w_i)\)。在 \(w_i>0\) 时，(3) 和算术几何平均不等式给
\[
 M(w_i^2-w_{i+1}^2)\ge 2\sqrt{2\eta}\,\tau_i w_i\sqrt{g_R(w_i)}.
\]
利用 \(g_R\) 非减，可得
\[
 \tau_i\le\frac{M}{\sqrt{2\eta}}
 \int_{w_{i+1}}^{w_i}\frac{du}{\sqrt{g_R(u)}}.
\]
求和即知两步首尾距离可和。由 (1) 有 \(\|x^{i+1}-x^i\|^2\le[1+\eta+2T(L)]t_i^2\to0\)，所以奇偶子列的极限相同，闭性及 \(t_i\to0\) 给极限在 \(S\) 中。点误差上界是 \(M/\sqrt{2\eta}\) 乘以 \(\int_0^{t_i}du/\sqrt{g_R(u)}\)。以幂函数下界检查余量时，该积分给出 \(\alpha<2\) 的特例。

## 与原锚定形式的对应

2026-12-13 主文进一步简化 (1)，将首尾项 \(G_t(\tau,b)\) 换为 \(\tau^2+b^2\)，只保留第一条实际近端边上的两支。证明从该项起只使用 \(G_t(\tau,b)\ge\tau^2+b^2\)，所以 (3) 和结论保持。这里的初稿保留原两项形式，读者可在[主文 DD1](../../../发表成果整理/DD/sections/dd1.tex)查看目前采用的陈述。

原锚定版本对某个 \(p\in P_S(x)\) 有 \(\|y-p\|\ge\max\{a,|s-t|\}\)，以及 \(\|z-p\|\ge\max\{b,|\tau-t|\}\)。所以旧两步方向预算 \(A_\eta\ge-D(t)\) 通过平方恒等式自动给出 (1)。这个对应只用来比较两个假设。新定理的证明直接用 (1)，并没有调用最近点。

全局无限长例取 \(S=\{0\}\)、\(\lambda=\eta=1\)，令 \(J(x)=-\operatorname{sgn}(x)f(|x|)\)，其中 \(f(t)=t/(1+t)\) 于 \(t\le1\)，\(f(t)=t/2\) 于 \(t\ge1\)。这是全域同胚，取 \(F=J^{-1}-I\)。每边真残差是 \(t+f(t)\)，最优 \(\ell=1/2\)。两次翻转首尾同向，(1) 可用预算 \(f(t)[t+f(t)]\)。它不超过 \((2-\min\{t,1\})t^2\)，故可直接取后者为 \(D(t)\)，从而 \(\Delta(t)=\min\{t,1\}\)。任意正初距在有限步后进入 \(t\le1\)，此后 \(t_k\) 是调和尺度，总步长发散。

消去最近锚有严格差异。取 \(S=\{0\}\times\mathbb R\)、\(\lambda=1\)，令完整近端 \(J(u,w)=(0.9u,w+\sqrt{99}\,u/10)\)，由全域逆映得到连续单值 \(F\)。真实最优 \(\ell=0.9\)，且 \(a=0.9t,b=0.81t,s=t,\tau=1.9t\)。取 \(\eta=1/10\)，(1) 的最小预算为 \(D(t)=72t^2/125\)，严格小于 \(T(0.9)t^2=50t^2/81\)。若仍使用输入最近点，原两步的第一项及首尾项分别为 \(-0.9t^2\) 和 \(-3.42t^2\)。故任意正权重都无法通过相应的原锚定临界门。本例以解析式验证，算法不求目标集距离或投影。
