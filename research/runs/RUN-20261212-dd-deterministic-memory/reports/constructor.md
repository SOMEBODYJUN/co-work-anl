# 一个标量记忆与任意残差模的查询复杂度

**状态为 candidate，版本 A1。** 输入版本为 [SPEC](../SPEC.md) 的 28f641a，采用 [C515-v1 (OR1)](../../../topics/dd2/optimal_random_relaxation.md#optimal-random-relaxation) 及 [C514-v1](../../../topics/dd2/critical_proximal_relaxation.md#critical-relaxation) 的距离管。以下是本轮推导，未主张更新形式的外部首创性。

## 1. 问题与答案

有限维欧氏空间中，给定 \(\lambda,R>0\) 及 \(F:H\rightrightarrows H\)。设 \(\varnothing\ne S\subseteq\operatorname{zer}F\) 闭凸，\(P=P_S,\ d=d_S\)，且 \(b:[0,R]\to[0,\infty)\) 连续非减，\(b(0)=0,\ b(t)>0\) 于 \(t>0\)。每个 \(d(x)\le R\) 的输入都有允许输出。每个允许输出满足
\[
 x-y\in\lambda F(y),\quad
 t=d(x),\quad a=d(y)\le R,\quad s=\|x-y\|,\qquad
 b(a)\le\lambda r_F(y)\le s,\quad r_F(y)=\inf_{v\in F(y)}\|v\|,
 \qquad 2\langle x-y,y-Px\rangle\ge-b(t)^2.                 \tag{1}
\]
允许选边依赖全部历史。完整预解式适用须对全部输出核验 (1)。给定 \(t_0=d(x_0)\le R\)，固定 \(\sigma>0\)，查询成本是首次得到 \(s\le\sigma\) 的调用序号 \(N_\sigma\)，从 1 计。此时交付该边的 \(y\)，有 \(r_F(y)\le\sigma/\lambda\)。这只是一种可观测证书，不能用选中位移反推真残差下界。

写 \(\log^+ u=\log\max\{1,u\}\)，
\[
 J(t)=\int_0^t\frac{r}{b(r)}\,dr,\qquad
 I_\sigma(t)=\int_0^t\frac{r}{\max\{\sigma^2,b(r)^2\}}\,dr,\qquad
 L_\sigma(t)=\log^+\frac{b(t)}{\sigma}.
\]
存在不需要 \(b,P,r_F\) 的确定规则，逐路径使 \(d(x_k)\to0\)，当 \(J(t_0)<\infty\) 时实际有限长并点收敛。对每个 \(b,\sigma,t_0\)，在每次查询后以 \(x^+=x+\alpha(y-x)\) 作为下一输入的规则中，有
\[
  \inf_{\rm rules}\sup_{\rm models,\ outputs} N_\sigma
  \ \asymp\ 1+I_\sigma(t_0)+L_\sigma(t_0).                     \tag{2}
\]
常数绝对，模型包括三维。上界只用全步与中点。下界容许任意实 \(\alpha\)，即使利用全部历史、已知模和投影、随机性，仍对每条路径成立，因而同样限制最坏期望。规则须始终合法查询，下界例在整个空间提供完整覆盖。这里每次新查询都在线上，未涵盖任意点查询、多点仿射组合或根据现有信息直接返回未经查询的点。

## 2. 上界与留域

\(\rho=\sqrt{4/5}\)。第一次直接取 \(x^+=y\) 并置 \(U=s\)。此后每次仅查询一次。若 \(s\le\rho U\)，则取 \(x^+=y\) 并重置 \(U=s\)。否则取中点且保持 \(U\)。若需要停止证书，每次先检测 \(s\le\sigma\)，成功就输出 \(y\)。分析无限轨道时不设容差，零位移后留在原点位。

令 \(G(t)=t^2+b(t)^2\)。展开平方并用 (1)，得
\[
 a^2+s^2\le \|y-Px\|^2+s^2\le G(t),\qquad G(a)\le G(t).
\]
故 \(a\le t\)，全步与中点均留域。\(s=0\) 蕴含 \(a=t=0\)，反向 \(t=0\) 强迫 \(s=0\)。第一次以后 \(b(t)\le U\) 始终成立，因每次全步有 \(b(a)\le s\)，其余步距离非增。记 \(m=d((x+y)/2)\)，则
\[
 t^2-m^2\ge\langle x-y,x-Px\rangle-s^2/4
 \ge 3s^2/4-b(t)^2/2 .
\]
所以每次选中中点都有
\[
 t^2-m^2\ge s^2/8,\qquad s>\rho U\ge\rho b(t).              \tag{3}
\]
首步后设 \(E=t^2+U^2/2\)，则 \(E_1\le G(t_0)\)。中点由 (3)、全步由 \((U^2-s^2)/2\ge U^2/10\) 得同一式
\[
 E-E^+\ge\max\{s^2/8,U^2/10\}.
\]
故 \(U_k\to0,\ s_k\to0,\ t_k\to0\)。仅需 \(b(t)\ge\mu t\) 即得 \(E^+\le(1-\mu^2/(10+5\mu^2))E\)，无须上侧线性界。

全步实际总长至多 \(s_0/(1-\rho)\)，因重置值依次至多乘 \(\rho\)。每个中点有
\(J(t)-J(m)\ge(t^2-m^2)/(2b(t))\ge \rho s/16\)。因此
\[
 \sum_{k\ge0}\|x_{k+1}-x_k\|
 \le\frac{\sqrt{G(t_0)}}{1-\rho}+\frac8\rho J(t_0).
\]
若 \(J(t_0)<\infty\)，完备性与 \(S\) 闭性给点收敛，所有查询输出也同趋一点。\(t_0>0\) 时 \(J(t_0)\ge t_0^2/(2b(t_0))\)，所以首项也受常数倍的 \(J(t_0)+b(t_0)\) 控制。初距零时全程静止且 \(N_\sigma=1\)。

现在只计失败查询。每次中点由 (3) 给
\[
 I_\sigma(t)-I_\sigma(m)
 \ge\frac{s^2}{16\max\{\sigma^2,b(t)^2\}}\ge\frac1{20}.
\]
失败全步次数至多 \(1+\log^+(\sqrt{G(t_0)}/\sigma)/\log(1/\rho)\)。写 \(D=\max\{\sigma,b(t_0)\}\)，有
\[
 \log^+\frac{\sqrt{G(t_0)}}{\sigma}
 \le L_\sigma(t_0)+\tfrac12\log(1+t_0^2/D^2)
 \le L_\sigma(t_0)+I_\sigma(t_0).
\]
加上终止查询，得到
\[
 N_\sigma\le 2+20 I_\sigma(t_0)
       +\frac{L_\sigma(t_0)+I_\sigma(t_0)}{\log(1/\rho)}.     \tag{4}
\]
若 \(b(r)\le Cr\) 且 \(C>0\)，从 \(\sigma/C\) 到 \(t_0\) 积分（空区间取零）得 \(C^2 I_\sigma(t_0)\ge\log^+(Ct_0/\sigma)\ge L_\sigma(t_0)\)。一般模不能删去对数，见下节。

## 3. 同一完整图同时给出两个下界

固定 \(b,\sigma\)，在 \(R\) 之后常值延拓 \(b\)。取 \(H=\mathbb R\times\mathbb R^2,\ S=\mathbb R\times\{0\}\)，\(Q\) 为平面直角旋转。定义
\[
 B(a)=\max\{b(a),2\min\{a,\sigma\}\},\qquad
 a^2+B(a)^2=t^2+\tfrac12 b(t)^2.                             \tag{5}
\]
两侧是从零到无穷的连续严格增函数，故 \(a=a(t)\) 是半轴同胚，\(0<a<t\) 于 \(t>0\)。记 \(j=b(t)/\sqrt2,\ n=\sqrt{t^2-a^2}\)。对 \(x=(u,v),\,t=\|v\|>0\)，置
\[
 T(u,v)=(u+j,w),\qquad
 w=\frac{a^2 v+anQv}{t^2},\qquad T(u,0)=(u,0).
\]
有 \(\|w\|=a,\ \langle v,w\rangle=a^2\)。给定输出可由 \(\|w\|\) 唯一恢复 \(t\)，减去 \(j\) 并反转非零相似变换得到输入。\(t\to0\) 时 \(a,j\to0\)，逆向 \(a\to0\) 时 \(t,j\to0\)，故 \(T\) 为全域同胚。于是 \(F=(T^{-1}-I)/\lambda\) 是全域连续单值算子，完整预解式唯一且就是 \(T\)，零集恰为 \(S\)。

每边 \(y=Tx\) 满足
\[
 s^2=j^2+n^2=B(a)^2,\qquad
 \lambda r_F(y)=s\ge b(a),\qquad
 \langle x-y,y-Px\rangle=-j^2+\langle v-w,w\rangle=-b(t)^2/2 .
\]
这验证同一固定图的全部边。零距输入也成立。任意实 \(\alpha\) 给下一输入距离 \(m\) 满足
\[
 m^2=a^2+(1-\alpha)^2n^2\ge a^2 .
\]
把积分及对数以已延拓的模定义到整个半轴。每个查询至多降低
\[
 I_\sigma(t)-I_\sigma(m)
 \le\frac{t^2-a^2}{2\max\{\sigma^2,b(a)^2\}}
 \le\frac{B(a)^2}{2\max\{\sigma^2,b(a)^2\}}\le2.             \tag{6}
\]
对 \(K(t)=\log^+(b(t)/(2\sigma))\)，若 \(b(t)\le2\sqrt2\sigma\)，显然 \(K(t)-K(m)\le\log\sqrt2\)。否则 \(B(a)\ge b(t)/\sqrt2>2\sigma\)，故 \(b(m)\ge b(a)=B(a)\ge b(t)/\sqrt2\)，同一界仍成立。

首次成功时 \(s=B(a)\le\sigma\) 蕴含 \(a\le\sigma/2,\ t^2\le a^2+B(a)^2\le5\sigma^2/4\)，且 \(b(t)\le\sqrt2\sigma\)。故此时 \(I_\sigma(t)\le5/8,\ K(t)=0\)。沿任意前缀求和，若 \(N_\sigma<\infty\) 则
\[
 I_\sigma(t_0)+L_\sigma(t_0)
 \le (2+\log\sqrt2)(N_\sigma-1)+5/8+\log 2 .                \tag{7}
\]
无穷次失败时下界自动成立。(4)、(7) 给 (2)。图允许依赖容差，不依赖规则、随机抽样或查询历史。且在此图真残差就是位移除以 \(\lambda\)，所以对要求返回已查询近端输出且真残差不超过 \(\sigma/\lambda\) 的任务，下界也成立。

例如 \(b(t)=\sqrt t\)，\(t_0>0\) 固定，\(I_\sigma(t_0)\le t_0\)，而 \(L_\sigma(t_0)\to\infty\)。在此例取 \(R\le1/4\)，则管内 \(b(a)\ge2a\)，故 (5) 在管内无须容差修正。取 \(B=b\) 于全半轴仍给同一对数下界，得到与容差无关的固定图。

## 4. 基线及待核边界

C515 的零保证以当前查询的 \(G\) 势降为对象。这里第一步可完全没有 \(G\) 下降，其后下降的是带记忆的 \(E\)。因此单步系数和全轨道复杂度可以并存。F181 的每个固定欠松弛比例失败也与此相容。更新形式与已有按残差分类的松弛法需要区分，本报告主张的是 (1) 类的逐路径分析及匹配下界。运行成本只计外层允许预解式调用。

最小复核动作是按 (5) 重建 \(T\) 的逆、真残差、锚等号及全实数松弛的 (6)，再复核容差修正对平台模的作用。更广泛的任意查询点或多步向量记忆类尚未建立下界。对所有容差同时使用一个图的量词强于 (2)。
