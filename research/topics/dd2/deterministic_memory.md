# 用一个可观察记忆量支付临界 DD 更新

临界最近锚界容许原全步没有距离下降。当前边上强制一个共同平方势下降，与跨步骤累计控制是不同问题。本节将上一次被接受的近端位移存成标量：接受较小位移时消耗这个存量，否则中点可保证降距。算法不求解集投影，也不求残差模。它沿用已有的残差保护更新形式，新增的是下述 DD 合同内的证明及[匹配调用复杂度](oracle_complexity.md#dd-memory-complexity)。

<a id="dd-memory-contract"></a>
## 合同：一般闭目标及真残差

设 \(H=\mathbb R^n\)，\(F:H\rightrightarrows H\)，\(\lambda,R>0\)。设 \(\varnothing\ne S\subseteq\operatorname{zer}F\) **闭合，允许非凸**，记 \(d=d_S\)、\(P_S(x)=\operatorname{argmin}_{p\in S}\|x-p\|\) 及
\[
 r_F(y)=\inf\{\|v\|:v\in F(y)\}.
\]
有限维闭集的最近点存在，不要求投影单值。固定连续非减 \(b:[0,R]\to[0,\infty)\)，\(b(0)=0\)，正尺度上 \(b>0\)。\(b\) 的单位是位移。

在整个闭距离管 \(d(x)\le R\) 上，允许近端关系逐点非空。对每条允许边，记
\[
 x-y\in\lambda F(y),\qquad t=d(x),\quad a=d(y)\le R,\quad s=\|x-y\|.
\]
要求
\[
 b(a)\le\lambda r_F(y)\le s,\qquad
 \exists p\in P_S(x):\quad
 2\langle x-y,y-p\rangle\ge-b(t)^2.                    \tag{M1}
\]
同一条边用同一个最近锚。锚可依边变化，输出可依全部历史变化。只有当全部完整近端输出均满足这些条件时，才将结论授予完整预解式；其余为允许子关系结论。覆盖及输出仍在模的定义管内是独立前提。

<a id="dd-deterministic-memory"></a>
## C516-v1 · 确定更新、有限长度与记忆势

固定 \(\rho=2/\sqrt5\)。每步只取一次允许近端输出，执行：

```text
(x = x0，U 尚未初始化)
循环：
    y = allowed_proximal_output(x, λ)
    s = norm(x - y)
    若 s == 0：返回 y
    若要求容差证书且 s <= σ：返回 y
    若 U 尚未初始化 或 s*s <= (4/5)*U*U：
        x = y
        U = s
    否则：
        x = (x + y)/2
```

算法只存一个额外非负实数，不使用 \(S,P_S,b,r_F\) 的数值；理论假设仍须在模型上验证。若设容差 \(\sigma>0\)，返回的 \(y\) 满足 \(r_F(y)\le\sigma/\lambda\)。此处用的是选中位移对真残差的**上界**。

对任意 \(d(x_0)=t_0\le R\)，无容差停止的全部允许轨道均留在该距离管内。在 \(x_k\) 处查询时（\(k\) 从零起），若发现零位移，将该步视作零长全步并置 \(U_{k+1}=0\)；以后 \(x\) 不变且 \(U,s\) 均为零（首步即零时亦如此）。作此静止延拓后，
\[
 d(x_k)\downarrow0,\qquad s_k\to0.
\]
令 \(G(t)=t^2+b(t)^2\)。首步之后，\(U_k\ge b(d(x_k))\)，且
\[
 E_k=d(x_k)^2+\tfrac12U_k^2,\qquad E_1=a_0^2+s_0^2/2\le G(t_0),
 \qquad E_k-E_{k+1}\ge
       \max\{s_k^2/8,U_k^2/10\}\quad(k\ge1).           \tag{M2}
\]
因此 \(\sum_{k\ge1}s_k^2\le8G(t_0)\)。若
\[
 J(t_0)=\int_0^{t_0}\frac{r}{b(r)}\,dr<\infty,
\]
则实际总长度满足
\[
 \sum_{k\ge0}\|x_{k+1}-x_k\|
 \le\frac{s_0}{1-\rho}+\frac8\rho J(t_0)
 \le\frac{\sqrt{G(t_0)}}{1-\rho}+4\sqrt5J(t_0).        \tag{M3}
\]
故输入和所查询的近端输出都收敛到 \(S\) 中同一点。若另有 \(b(t)\ge\mu t\) 于该管，\(\mu>0\)，则从首步后
\[
 E_{k+1}\le\left(1-\frac{\mu^2}{10+5\mu^2}\right)E_k. \tag{M4}
\]
这里只需模的下侧线性界，不需上侧线性界或平方模的 Lipschitz 条件。

### 证明：同一个最近锚即可

令 \(v=x-y\)，取 (M1) 的 \(p\)。恒等式给
\[
 a^2+s^2\le\|y-p\|^2+s^2
   =t^2-2\langle v,y-p\rangle\le G(t).
\]
再用 \(b(a)\le s\)，得到 \(G(a)\le G(t)\)。\(G\) 严格递增，故 \(a\le t\)。若 \(t=0\)，上式使 \(a=s=0\)；若 \(s=0\)，则 \(a=t\) 且 \(b(a)=0\)，亦有 \(t=0\)。每次全步后置 \(U=s\)，就有 \(U\ge b(a)\)。

对中点 \(z=x-v/2\) 及 \(m=d(z)\)，直接用同一个 \(p\in S\) 比较：
\[
 t^2-m^2\ge\langle v,x-p\rangle-s^2/4
  =3s^2/4+\langle v,y-p\rangle
  \ge3s^2/4-b(t)^2/2.                                \tag{M5}
\]
当算法选择中点时，\(s^2>4U^2/5\) 且归纳有 \(U\ge b(t)\)，所以
\[
 t^2-m^2\ge s^2/8>U^2/10.
\]
这证明中点也不增距，保持 \(b(m)\le U\) 并留域。这里从未把两个解点取平均，因而无需 \(S\) 凸性。

接受全步时，\(U^+=s\)、\(s^2\le4U^2/5\)，故存量下降
\((U^2-s^2)/2\ge U^2/10\ge s^2/8\)；距离项非增。中点时存量不变，距离支付这两个量。由此得 (M2)。求和推出 \(U_k\to0,s_k\to0\)，再由 \(b(d(x_k))\le U_k\) 及正尺度上 \(b>0\) 得距离趋零。

全部接受全步的长度（含首步）形成公比至多 \(\rho\) 的几何和。若 \(J(t_0)<\infty\)，对每个中点，非减性给
\[
 J(t)-J(m)\ge\frac{t^2-m^2}{2b(t)}
       \ge\frac{\rho s}{16}.
\]
实际中点长度为 \(s/2\)，以 \(8/\rho\) 倍该势差支付。其他步 \(J\) 非增，有限前缀求和后取极限即得 (M3)。Cauchy 性、闭性及距离趋零给极限属于 \(S\)，而 \(s_k\to0\) 给查询输出同趋此点。若 \(b(t)\ge\mu t\)，则 \(E\le(\mu^{-2}+1/2)U^2\)，与 (M2) 合得 (M4)。

<a id="dd-memory-scope"></a>
## 作用范围与现有结果

[C515](optimal_random_relaxation.md#optimal-random-relaxation) 优化无历史时固定 \(G\) 的单步期望下降；这里初始化全步可能完全没有 \(G\) 下降，此后支付的是带历史的 \(E\)。两者量词不同，C515 的准确系数仍成立。[C514](critical_proximal_relaxation.md#critical-relaxation) 的固定中点保证与随机混合保证也保留；本定理给确定替代，并去掉目标凸性。若 \(b\le2t\) 且 \(J=\infty\)，C514 的完整图反向已覆盖任意逐步 \(\alpha\in[1/2,1]\)，因而包括本政策；不能一般删去有限长度的积分门。

[Themelis–Patrinos, SuperMann](https://arxiv.org/pdf/1609.06955)，算法 1（印页 5，步骤 2、3(b)）、式 (4)、定理 IV.1/IV.3 及印页 6，已有残差下降时接受盲步、否则接受保护步的形式。令其 \(R=I-T\)、\(c_0=\rho\)，关闭 educated 分支，盲步取 \(Tx\)、保护步取中点，在相同状态 (x,η=U) 下递推公式相同；两者初始化不同，轨道不必一致。该文定理要求单值 averaged 映射及对每个固定点的平方 Fejér 保护；(M1) 只要求逐边存在最近锚，允许多值输出、非凸目标且不推出上述全固定点条件。因此本节不主张分支形式首创，新增的是本合同的记忆证书及其数学后果。[文献条件对照](../../LITERATURE.md#lit-dd-deterministic-memory)记录已读范围。

一个非凸目标的范围例是单位圆 \(S\subset\mathbb R^2\)。在闭环管 \(3/4\le\|x\|\le5/4\) 上写 \(x=re\)，令 \(t=|r-1|\)、\(r'=1+3(r-1)/5\)，取任何连续 \(0\le\theta(t)\le12t/25\)、\(\theta(0)=0\)，置 \(Tx=r'R_{\theta(t)}e\)。它在输入环管和输出环管之间为同胚，固定点恰为圆。用这张图定义 \(F=(T^{-1}-I)/\lambda\)，允许关系在整个输入距离管覆盖，完整输出纤维唯一。取 \(b(t)=2t/5\)，有 \(s\ge2t/5\ge b(3t/5)\)。最近锚为 \(p=e\)，且
\[
 \begin{aligned}
 \langle x-Tx,Tx-p\rangle
 &=\frac6{25}t^2-r'(r+1)(1-\cos\theta)\\
 &\ge\left[\frac6{25}-\frac{207}{160}\left(\frac{12}{25}\right)^2\right]t^2
 \ge-\frac12\left(\frac{2t}{5}\right)^2.
 \end{aligned}
\]
故该非凸目标确实满足本合同；原同一映射不属于有非空凸固定点集的全域平均映射类。这个可显式反解的例子只展示范围，不提供困难优化模型的性能优势。

[复杂度模块](oracle_complexity.md#dd-memory-complexity)给任意连续非减模的最坏查询量级、完整连续单值图上的反向及更广确定查询的边界。这里仅计允许预解式调用，尚未将近端内层求解、认证 (M1) 或自然优化模型中的总体成本计入。
