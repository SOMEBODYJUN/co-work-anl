# 临界缺陷下，松弛能恢复有限长度

<a id="critical-relaxation"></a>
## C514-v1 · 同一次近端查询后的更新

设 \(S\subseteq\operatorname{zer}F\) 为非空闭凸集，\(F:\mathbb R^n\rightrightarrows\mathbb R^n\)，\(\lambda>0\)，\(R>0\)。记 \(d=\operatorname{dist}(\cdot,S)\)，\(P=P_S\)，\(r_F(y)=\inf_{u\in F(y)}\|u\|\)。设 \(b:[0,R]\to[0,\infty)\) 连续非减，\(b(0)=0\)，且 \(b(t)>0\) 于 \(t>0\)。在整个距离窗 \(d\le R\) 上，每个输入至少有一个允许的近端输出。对每个允许的 \(x-y\in\lambda F(y)\)，设 \(t=d(x),a=d(y),s=\|x-y\|\)，要求 \(a\le R\)、\(b(a)\le\lambda r_F(y)\) 及
\[
 \langle x-y,y-Px\rangle\ge-\tfrac12 b(t)^2 .
\]
这里 \(b\) 是原真残差条件给定的下界，并以位移为单位。覆盖是独立前件；可在连续单值见证上另核完整预解式。更新后的点通常没有原近端对的身份，下一次应从更新后的点查询。允许输出须可测，可以依赖全部过去，在随机版本中须先选出 \(y\)，再抽本步的独立公平比特。

1. 每步独立地以一半概率接受 \(y\)、一半概率接受 \((x+y)/2\)，则 \(d(x_k)\to0\) 几乎必然。若
   \[
   J(t_0)=\int_0^{t_0}\frac{r}{b(r)}\,dr<\infty,
   \]
   则期望全长不超过 \(12\sqrt2[2J(t_0)+2b(t_0)]\)，因而几乎必然有限长并收敛到 \(S\) 中一点。
2. 若在窗内 \(b(t)^2-b(a)^2\le L(t^2-a^2)\) 对所有 \(a\le t\) 成立，每步固定取 \((x+y)/2\)。令 \(c=[4\max\{1+L,2\}]^{-1}\)，\(q=(1/c+2L)^{-1}\)。此时 \(d(x_k)\to0\)，若 \(J(t_0)<\infty\)，则全长不超过 \(J(t_0)/\sqrt{cq}\)。两个版本均只需每步调用一次同一允许近端关系，并做一次向量平均或直接赋值。系数与投影只用于证明。界中没有正的净余量参数。

实际调用可写为：

```text
y = allowed_proximal_output(x, λ)
if fair_bit() == 0:
    x = y
else:
    x = (x + y) / 2
```

确定中点版始终执行最后一行。

### 同边证明

记 \(p=Px,q_y=Py,j=\|p-q_y\|,n=\|(x-p)-(y-q_y)\|\)，以及 \(G(r)=r^2+b(r)^2\)。由于 \(\|y-p\|^2\ge a^2+j^2\)，DD 原恒等式与真残差条件给
\[
 G(t)-G(a)\ge j^2+s^2-b(a)^2\ge j^2.
\]
所以 \(a\le t\)。设 \(z=(x+y)/2,m=d(z),\Delta=t^2-a^2\)。用 \((p+q_y)/2\in S\) 比较，有
\[
 \Delta_m=t^2-m^2\ge\Delta/2+n^2/4.
\]
于是全步与中点均留域，且 \(s^2\le2(j^2+n^2)\)。零距输入由第一联合式和原恒等式推出 \(s=0\)。

记随机一步的条件期望势降为 \(A=\mathbb E[G(t)-G(d(x^+))\mid x,y]\)。由前两式，
\[
 A\ge j^2/2+n^2/8\ge s^2/16,\qquad
 A\ge[b(t)^2-b(a)^2]/2.
\]
故 \(b(t)^2\le18A\)，且 \(A\ge s b(t)/(12\sqrt2)\)。条件期望实际步长为 \(3s/4\)。正半径上以 \(U(t)=\int_0^t dG(r)/b(r)=2J(t)+2b(t)\) 作势，非减 \(b\) 给条件期望势降至少 \(A/b(t)\)。第二项积分恒等式由连续单调换元，先从正的截断半径积分，再向零取极限。对前 \(N\) 步取期望并求和，再用单调收敛定理得全长界。独立地，用有界非负势 \(G\) 求和得 \(\sum_k\mathbb E[b(t_k)^2]\le18G(t_0)\)。所以 \(\sum_k b(t_k)^2<\infty\) 几乎必然，即 \(t_k\to0\)。若另有 \(m_0t\le b(t)\le M_0t\)，则 \(\mathbb E[G(t_{k+1})\mid x_k]\le[1-m_0^2/(18(1+M_0^2))]G(t_k)\)。此处只是条件期望的几何界。

确定中点下，\(j^2\le(1+L)\Delta\)，故 \(\Delta_m\ge c s^2\)，且 \(b(t)^2\le s^2+L\Delta\le\Delta_m/q\)。从而 \(\Delta_m\ge\sqrt{cq}s b(t)\)。\(t_k\) 非增，平方势降至少 \(q b(t_k)^2\)，故 \(t_k\to0\)。又 \(J(t)-J(m)\ge\Delta_m/(2b(t))\ge\sqrt{cq}s/2\)，实际步长 \(s/2\)，求和完成。两种有限长结论最后用闭性识别极限于 \(S\)。

<a id="critical-relaxation-sharp"></a>
### 基准积分的必要边界

对任意这样的 \(b\) 若还满足 \(b(r)\le2r\)，且 \(J(t_0)=\infty\)，以下连续单值完整图使任何逐步选择 \(\alpha_k\in[1/2,1]\) 的 \(x^+=(1-\alpha)x+\alpha y\) 都可能有界、趋近 \(S\) 而不收敛到点。该图甚至有零方向缺陷下界。可把窗外 \(b\) 常值延拓。

在 \(\mathbb R^2\times\mathbb R^2\) 写 \(y=(v,w)\)，\(a=\|v\|\)，\(S=\{0\}\times\mathbb R^2\)。定义 \(H(y)=x\)。法向半径为 \(t=(a^2+5b(a)^2/4)^{1/2}\)。切向 \(w\) 旋转角 \(2\arcsin(b(a)/[4M(w)])\)，其中 \(M(w)=\max\{M,\|w\|\}\)，\(M>0\) 固定且窗及延拓使 \(b\le M\)。实际切向弦长 \(j=(b(a)/2)\|w\|/M(w)\le b(a)/2\)。选法向旋转角令法向弦长 \(n=(b(a)^2-j^2)^{1/2}\)；此角存在，因为 \(n\le b(a)\le2a\le t+a\)，且
\[
 \frac{t-a}{b(a)}\le\frac{\sqrt6-1}{2}<\frac{\sqrt3}{2}\le\frac{n}{b(a)}.
\]
在 \(a=0\) 置 \(H(y)=y\)。法向半径 \(t(a)\) 严格增且无界，切向半径保持，故从 \(x\) 反解 \(a,\|w\|\)，再反旋两块得到连续逆，两块在 \(a=0\) 处也连续。设 \(F=(H-I)/\lambda\)，完整预解式为 \(H^{-1}\)，完整真残差恰为 \(b(a)/\lambda\)。每边 \(\langle x-y,y-Px\rangle=(t^2-a^2-b(a)^2-j^2)/2\ge0\)。

沿初始切向半径在 \((0,M]\) 的轨道，松弛维持该上界。每步新的法向半径 \(m\) 满足
\[
 a^2\le m^2=t^2-\alpha(t^2-a^2)-\alpha(1-\alpha)n^2,quad
 \tfrac58 b(a)^2\le t^2-m^2\le\tfrac32 b(a)^2 .
\]
第一式用 \(m^2-a^2=(1-\alpha)(5b(a)^2/4-\alpha n^2)\ge0\)。平方和 \(\sum b(a)^2\) 有限，\(t\to0\)，且 \(\int_m^t r/b(r)\,dr\le3b(a)/4\)，于是 \(\sum b(a)=\infty\)。切向半径每步乘 \(\sqrt{1-4\alpha(1-\alpha)\sin^2(\phi/2)}\)，其中 \(\phi=2\arcsin(b(a)/(4M))\)。乘积有正下界；切向转角同向，趋零，且与 \(b(a)\) 同阶，常数对 \(\alpha\in[1/2,1]\) 一致。这由 \(\arg(1-\alpha+\alpha e^{i\phi})/\phi\to\alpha\) 一致成立。无界累计角使全部极限圆周都成为聚点。实际步长至少 \(b(a)/2\)。取初始法向半径任意小即可在任何小管内看到分离。

<a id="critical-relaxation-scope"></a>
### 与原全步及现有方法的比较

例如在 \(0<t\le1\) 取 \(b(t)=t/4\)，正净余量 \(\varepsilon(t)=t^2/4\)。原全步的投影积分 \(\int r/(\sqrt{\varepsilon}b)\,dr\) 和长度积分 \(\int r/(\varepsilon b)\,dr\) 都发散。C513 给同一图上的有界非收敛全步；在该图直接套本节确定中点则有几何距离收缩及有限全长。此例 \(L=1/16\)，\(q=8/65\)，\(d(x^+)^2\le (1-1/130)d(x)^2\)。具体地，C513 的隔一步最坏构造有 \(t_k^2-t_{k+1}^2=\Theta(t_k^4)\)，因此原全步降到距离 \(\tau\) 要 \(\Theta(\tau^{-2})\) 次查询，确定中点至多 \(O(\log(1/\tau))\) 次。两条轨道问同一个完整预解式。比较只计外层查询，没有内层计时数据。

取平均本身是经典松弛。证明用凸投影差和临界原真残差联合支付。对带非零切向位移的仿射目标，任一有限常数的全目标加性 Fejér 误差都无法由一个最近锚的界推出。沿解直线向正负无穷平移锚，平方距离差的一次项没有统一上界。与全固定点近平均、KL 和冗余约束消元的比较见[迁移报告](../../runs/RUN-20261212-dd-critical-projection/reports/translator.md)。固定中点在仅连续的 \(b\) 下存在反例，见[阶梯模](../../runs/RUN-20261212-dd-critical-projection/reports/adversary.md)。


后续 [C516](deterministic_memory.md#dd-deterministic-memory)以一个历史标量给确定替代，不需要温和平方模，并允许一般闭目标。这里的随机保证、固定中点及积分必要边界保持原身份。
