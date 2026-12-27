# 精确预解的步长预算、覆盖与查询下界

**迁移者 v1 · candidate**　以下推导使用 [SPEC v1](../SPEC.md)。有限维实欧氏空间内，\(L,R>0\)，\(F\) 全域 \(L\)-Lipschitz，\(F(x^\star)=0\)，\(\|x_0-x^\star\|\le R\)，且每个 \(x\) 满足
\(\langle F(x),x-x^\star\rangle\ge-t\|F(x)\|^2\)，其中 \(t=-\rho\ge0,\ \tau=Lt\)。
一次隐式查询输入 \(p,\lambda>0\)，输出任意 \(y\in J_{\lambda F}(p)\) 及 \(f=F(y)=(p-y)/\lambda\)。\(\lambda=0\) 约定为一次显式查询 \(y=p,\ f=F(p)\)。两个资源分列为调用数 \(N\) 和步长平方和预算 \(B\)。本节不把一次隐式求解折算成一次显式运算。

## I. 全域覆盖与精确单次界

设 \(H_\lambda=I+\lambda F\)。对下表中每个有全域覆盖保证的区间，每个 \(p\) 和每一支均有
\[
 D(\lambda)\|F(y)\|\le\|p-x^\star\|.
\]

| 类与步长 | 全域覆盖 | 最大统一系数 \(D(\lambda)\) |
|---|---|---|
| \(\tau<1,\ \lambda\ge0\) | 有 | \(\sqrt{L^{-2}+\lambda^2-2\lambda t}\) |
| \(\tau\ge1,\ 0\le\lambda<1/L\) | 有 | \(1/L-\lambda\) |
| \(\tau\ge1,\ 1/L\le\lambda\le t\) | 光滑类亦无统一保证 | 不能保证正系数 |
| \(\tau\ge1,\ \lambda>t\) | 在 \(x^\star\) 可微时有，一般 Lipschitz 类无保证 | \(\lambda-t\)，对存在的每一支成立 |

**证明。** 令 \(u=y-x^\star,\ f=F(y),\ h=u+\lambda f\)。展开得
\(\|h\|^2\ge \|u\|^2+(\lambda^2-2\lambda t)\|f\|^2\)，且 \(\|f\|\le L\|u\|\)。第一行还给
\(\|h\|^2\ge(1-\tau^2)\|u\|^2\)，对同伦 \(H_s,\ 0\le s\le\lambda\) 一致。在以 \(x^\star\) 为心、半径大于 \(\|p-x^\star\|/\sqrt{1-\tau^2}\) 的球上，\(H_s-p\) 的 Brouwer 度恒为 1，故有原像。平面 \(F(y)=L\,\mathrm{Rot}_\theta u\)，\(\cos\theta=-\tau\) 处处取等。第二行由反三角不等式和 \(y\mapsto p-\lambda F(y)\) 的压缩性得出，\(F=-Lu\) 取等。第三行取 \(F=-u/\lambda\)，则 \(H_\lambda\equiv x^\star\)。

第四行由 \(\langle h,f\rangle\ge(\lambda-t)\|f\|^2\) 得出，\(F=-u/t\) 取等。又
\(\|h\|\ge(\lambda-t)\|u\|/(2\lambda-t)\)。
故 \(H_\lambda^{-1}(x^\star)=\{x^\star\}\)，若在该点可微，则导数有同一下界，因而可逆。小球上与导数线性同伦给局部度 \(\pm1\)。扩大到半径大于 \((2\lambda-t)\|p-x^\star\|/(\lambda-t)\) 的球，边界像避开整条 \([x^\star,p]\)，由度的切除性和同伦不变性得覆盖。无可微性时，一维 \(F(x)=L|x|,\ x^\star=0\) 满足条件，所有 \(\lambda\ge1/L\) 均漏掉负输入。此处调用有限维 Brouwer 度的归一化、切除、同伦不变及非零度蕴含存在这四项标准性质。

全类统一单值门为 \(\lambda<1/L\)。反例取一维 \(F(x)=(1-|x-2|)_+/\lambda\) 与支撑在 \((-1/4,1/4)\) 的光滑非负偶概率密度卷积。所得 \(F\) 满足普通 Minty 条件，\(x^\star=0\)，\(\mathrm{Lip}(F)\le1/\lambda\)，而 \(H_\lambda=3\) 在 \([9/4,11/4]\) 上恒成立。以上锐性只指给定一次查询的全支不等式。

## II. 精确 PPA 的保证及极限

记 \(p_1=x_0,\ y_i\in J_{\lambda_iF}(p_i),\ f_i=F(y_i),\ p_{i+1}=p_i-s_i f_i,\ s_i>0\)。假定各次有输出，则
\[
 \|p_{i+1}-x^\star\|^2\le\|p_i-x^\star\|^2-
 s_i[2(\lambda_i-t)-s_i]\|f_i\|^2.
\]
这是展开平方并用 I 中内积界的结果。固定 \(\lambda,s>0\) 时，\(0<s<2(\lambda-t)\) 是此法统一保证 \(\|f_i\|\to0\) 的精确区间（以覆盖为前提）。区间外取 \(F(x)=a\,\mathrm{Rot}_\theta(x-x^\star)\)，其中 \(0<a\le L,\ at<1,\ \cos\theta=-at\)，每个 \(J_{\lambda F}\) 处处唯一，距离式取等，且 \(\|f_i\|=a\|p_i-x^\star\|/\sqrt{1+a^2(\lambda^2-2\lambda t)}\)。非零初始距离下残差不降。故无松弛 \(s=\lambda\) 要求 \(\lambda>2t\)，正松弛可至 \(\lambda>t\)。此障碍只针对该更新。

若 \(\lambda_i>t\)，取 \(s_i=\lambda_i-t\)。令 \(A=\sum_{i=1}^N(\lambda_i-t)^2\)，则
\[
 \min_{1\le i\le N}\|f_i\|^2\le R^2/A,\qquad
 \|f_N\|^2\le R^2/D(\lambda_N)^2 .
\]
前式由求和，后式由距离不增和 I。这里末次指最后一个预解输出。可任选大步时，单次 \(p=x_0,\lambda=t+R/\epsilon\) 就保证 \(\|f\|\le\epsilon\)，前提为覆盖成立。一个步长随预算增长的例子是 \(\lambda_i=t+i/L\)，其末次平方残差至多 \(L^2R^2/N^2\)，且 \(B\) 为 \(N^3/L^2\) 阶。下节量化这项资源。

## III. 任意确定性算法的混合查询下界

设至多 \(N\ge1\) 次查询，\(\lambda_i\ge0\) 可自适应，但 \(\sum_i\lambda_i^2\le B\)。若只规定 \(\lambda_i\le\Lambda\)，可置 \(B=N\Lambda^2\)。设 \(h=0\) 表示只考察每个查询输出 \(y_i\)，\(h=1\) 表示还考察一个完全任意的额外输出 \(\widehat x\)。令 \(m=N+h,\ c=\pi/(2L)\)。

**定理。** 维数 \(d\ge2m\) 时，每个确定性算法，即使可在任意点查询、可获得完整预解纤维，也存在全局 \(L\)-Lipschitz、普通 Minty 且所有正步长预解单值满定义的实例，使所有所考察点同时满足
\[
 \|F(\cdot)\|^2\ \ge\
 \frac{R^2}{(\sqrt B+c\sqrt N)^2+h c^2}.                       \tag{1}
\]
光滑类中任取 \(c'>c\) 替代 \(c\) 成立，因而最坏值上确界仍有 (1)。查询点与额外输出都服从线性张成限制时只需 \(d=m\)。这涵盖确定性的锚定、Halpern 与多步法，无随机算法断言。

**证明。** 平移使 \(x_0=0\)。置 \(\delta=R/\sqrt{(\sqrt B+c\sqrt N)^2+h c^2}\)，取 \(m\) 个正交单位方向组成列矩阵 \(U\)，角度函数的参数为 \(a_i=\lambda_i\delta,\ b_i=a_i+c\delta\)，额外坐标规定 \(\lambda_{N+1}=0\)。若提前停机，用零步长空位补足。于是
\[
 \|b\|^2=\delta^2\sum_{i=1}^m(\lambda_i+c)^2
 \le\delta^2[B+2c\sqrt{NB}+mc^2]=R^2.
\]
令 \(\theta_i(r)=\min(\pi/2,\max(0,L(r-a_i)/\delta))\)。光滑版改用 \(c'>c\)，将宽度为 \(c\delta\) 的同斜率折线平移到 \([a_i,b_i]\) 中央，再用支撑半径小于 \((c'-c)\delta/2\) 的光滑概率密度卷积。两版均从 0 单调升至 \(\pi/2\)，在 \(r\le a_i\) 与 \(r\ge b_i\) 恒定，Lipschitz 常数不超过 \(L/\delta\)。

写 \(z=U^\top x,\ q_i=\theta_i(z_i)\)，定义
\[
 w_i(q)=\cos q_i\prod_{j<i}\sin q_j,\qquad
 F(x)=-\delta U w(q),\qquad x^\star=Ub .
\]
\(F(x^\star)=0\)。因 \(w_i\ge0\) 且正权必有 \(z_i<b_i\)，锚定内积逐项非负。补一维 \(w_{m+1}=\prod_{j=1}^m\sin q_j\)。所得球面映射 \(W_m=(\cos q_1,\sin q_1 W_{m-1})\)，\(W_0=1\)，递推给 \(\|W_m\|=1\)。由 \(W_{m-1}\) 与自身每个偏导正交，归纳得 \(DW_m\) 各列正交，第 \(i\) 列长度为 \(\prod_{j<i}\sin q_j\le1\)。故删去末维后仍为 1-Lipschitz，复合坐标角度图与等距嵌入得 \(\mathrm{Lip}(F)\le L\)。一旦任意坐标 \(z_i\le a_i\)，末维为零，故 \(\|F(x)\|=\delta\)。

在任意查询 \((p,\lambda)\) 的预解方程中，\(U^\perp\) 分量照抄 \(p\)。依次解
\[
 z_j-\lambda\delta P_j\cos\theta_j(z_j)=(U^\top p)_j,\qquad
 P_j=\prod_{\ell<j}\sin\theta_\ell(z_\ell).
\]
给定前缀后左边严格递增且值域为实线，故完整纤维为单点。若第 \(i\) 次输入与 \(U\) 的第 \(i\) 列正交，则其第 \(i\) 个解坐标 \(z_i\le\lambda_i\delta=a_i\)，于是所有 \(j>i\) 的权重为零。返回值只依赖前 \(i\) 列及前 \(i\) 个角度函数，且残差恰为 \(\delta\)。

现在按算法给出的 \((p_i,\lambda_i)\) 依次确定第 \(i\) 列，选它与已定列和 \(p_1,\ldots,p_i\) 全部正交，至多 \(2i-1\) 个约束。只在此时确定 \(a_i,b_i\)，按上式回答。可把算法在每个历史上的步长截到未用预算，这不改变任何合法运行。若 \(h=1\)，最后再选一列与所有已定列、查询输入及 \(\widehat x\) 正交，至多 \(2N+1\) 个约束。早停时先把未用查询输入补零。所得一个固定 \(F\) 精确复现全过程。额外输出的末坐标为零，故也取等。在线性张成模型直接取标准基，归纳每次输入只含此前坐标即可。证毕。

该族能破坏任意有限的全点对共单调常数。\(m\ge2\) 时取前两坐标 \((a_1,-M)\) 与 \((b_1,0)\)，其余相同。两函数值分别为 \(-\delta U_1,-\delta U_2\)，差内积为 \(\delta(b_1-a_1-M)\)，平方范数差量 \(\|F(x)-F(y)\|^2=2\delta^2\)。令 \(M\to\infty\) 即得。

## IV. 资源结论

1. **固定精确步长** \(\lambda=\Lambda>t\) 且有覆盖时，最优确定性最佳查询平方残差介于
   \(R^2/[N(\Lambda+c)^2]\) 与 \(R^2/[N(\Lambda-t)^2]\) 之间。阶为 \(1/N\)。界对大步长的主常数趋于相同，未给固定 \(\Lambda\) 的精确 minimax 常数。若要求最后一次查询返回，可留一次重查预算。多支时重查未必重复同一支，此技巧只在单值预解或可另作一次显式查询时有效。
2. **可选择步长且有预算**。在 \(\tau<1\) 时，对任意 \(B\ge0\)，混合模型的最坏最佳平方残差为
   \(\Theta_\tau(R^2/(B+N/L^2))\)。下界用 (1)。若 \(\sqrt B>2t\)，单次 \(\lambda=\sqrt B\) 给 \(4R^2/B\)。另有下段独立的显式界，合用即得。若 \(BL^2/N\to\infty\) 且 \(\tau\) 固定，(1) 与 I 的单次界把归一化最坏值 \(B\|F\|^2/R^2\) 的 minimax 极限夹为 1，含额外输出。因此在该模型下达到 \(O(L^2R^2/N^2)\) 的预算门为 \(B=\Omega(N^2/L^2)\)，取同阶已足够。
3. **大步求解代价**。仅用 \(N\) 次点查询，若保证输出 \(y\) 满足 \(\|y+\lambda F(y)-x_0\|\le\alpha R\)，则由 I 和 (1) 的 \(B=0,h=1\) 情形必有
   \[
    N+1\ge \frac{D(\lambda)^2}{c^2(1+\alpha)^2}.
   \]
   对固定 \(\alpha,\tau\) 且 \(\lambda L\to\infty\) 已需 \(\Omega((\lambda L)^2)\) 次点查询。此必要条件只用光滑单支困难族，不声称它足以实现预解。

**显式界的独立证明。** 取 \(\gamma=(t+1/L)/2,\ q=L\gamma<1,\ d_0=\gamma-t>0\)。固定整数 \(n\ge1\) 使 \(\gamma q^n(1+q)/(1-q^{n+1})\le d_0/2\)。给定 \(p\)，从 \(z_0=p\) 做 \(z_{j+1}=p-\gamma F(z_j)\)，读出 \(f=F(z_n)\)。对 \(e=z_n+\gamma f-p\)，压缩性给 \(\|e\|\le q^n\gamma\|F(p)\|\)。又 \(\|F(p)\|\le(1+q)\|f\|+L\|e\|\)，故 \(\|e\|\le(d_0/2)\|f\|\)。于是 \(\langle p-x^\star,f\rangle\ge(d_0/2)\|f\|^2\)，更新 \(p^+=p-(d_0/2)f\) 可降距至少 \(d_0^2\|f\|^2/4\)（平方距离）。用 \(K=\lfloor N/(n+1)\rfloor\ge1\) 轮得到 \(4R^2/(Kd_0^2)\) 的最佳查询界，余下短预算直接返回 \(x_0\) 的残差至多 \(LR\)。此处固定 \(\tau\) 而非常数对 \(\tau\uparrow1\) 一致。

**边界与下一核验。** 结论按最坏情形允许维数随预算增长，未给随机查询下界、固定维数结论或点查询在 \(\tau\ge1\) 的门。下一步独立重构角度映射、三角纤维与预算自适应次序。

## V. 复算与独立复核补记

**IV.3 的统一写法。** 困难族本身满足 \(t=0\)。即使输入合同给了更大的 \(t\)，仍可只在该族上用 \(D_0(\lambda)=\sqrt{L^{-2}+\lambda^2}\)。故点查询实现式可加强为
\[
 N+1\ \ge\ \frac{4[1+(\lambda L)^2]}{\pi^2(1+\alpha)^2}
\]
且无须在一般 Lipschitz 类上预设每个大步都有覆盖。

**数值复算。** 从仓库根目录运行 `python3 research/code/weak_minty_acceleration/implicit/check_spherical.py`。使用[脚本](../../../code/weak_minty_acceleration/implicit/check_spherical.py)中的标准基、折线角度和 \(\lambda_i=\Lambda=1.6\)。\(\Lambda L=2.72>1\)，三角求解按坐标二分，在平坦段直接取端点。每次输入前 \(i-1\) 个坐标在各自角度过渡区间内，其余取零。输出向量和函数值均核对未暴露的尾部。下表每行依次报告调用数、额外输出标志、\(\delta\)、最大完整方程误差、最大范数与 \(\delta\) 的偏差、尾部误差、半径误差、预算误差、最小锚点内积、采样 Jacobian 最大谱范数、与中心差分的最大谱范数差。中心差分步长是过渡区间宽的 \(10^{-5}\)，舍去跨折点的差分。采样只检验有限实例，全局 Lipschitz 性来自 III 的解析证明。

```text
Python 3.12.16, NumPy 2.3.5, float64
L=1.7 R=1.25 cap=1.6 seed=20261226 samples/case=512
N h delta eq_err residual_err tail radius_err budget_err min_inner max_J fd_err
2 0 3.501919e-01 2.220446e-16 0.000000e+00 0.000000e+00 2.220446e-16 0.000000e+00 0.000000e+00 1.700000e+00 1.136891e-10
2 1 3.390174e-01 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 7.709366e-11
3 0 2.859304e-01 0.000000e+00 5.551115e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 8.086067e-11
3 1 2.797501e-01 1.665335e-16 5.551115e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 1.157992e-10
4 0 2.476230e-01 4.710277e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 9.819247e-11
4 1 2.435762e-01 5.087681e-16 0.000000e+00 0.000000e+00 4.440892e-16 0.000000e+00 0.000000e+00 1.700000e+00 7.636203e-11
5 0 2.214808e-01 4.041273e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 7.034937e-11
5 1 2.185709e-01 3.510833e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 1.062685e-10
PASS, atol=2e-13, fd_atol=1e-08 (finite checks only)
```

**对构造席 v1.1 的复核。** [U1](constructor.md#wm-ogda-positive) 的配方中 \(e_k\) 的平方系数为 \(-(1-a^2)/a\)，消去混合项后 \(g_k\) 的平方系数为 \(-2s(a-\tau)+s^2(1+a)/(1-a)=-s(a-\tau)\)。[U2](constructor.md#wm-ogda-correction) 使用当步 \(w=y_k-x_*,g=g_k,h=g_{k-1}\)。消去 \(h\) 时二次项系数为 \((1-b)a^2+b-sa=a^2\)，由当前两条约束得余项至少 \(b[2(1-b)u-s]\|g\|^2/a=bu\|g\|^2/a\)。递降式中 \(2\langle g,g-h\rangle=\|g\|^2-\|h\|^2+\|g-h\|^2\)，所以差分系数 \(sa-bD=0\)，剩余 \(-2(1-b)su+s^2=-su\)。初值 \(V_0\le R^2\)，末端 \(g_N\) 只出现在证明中。参数 \(a=(2+\tau)/3\) 给 \(2ua/D=4a/(1+a)<2\)。由此确认修正版 \(27/4\) 的上界适用于均值与最佳已查点。原始末次速率不能从均值推出。

## VI. 一手文献的定义与结论范围

下表记录正文命题及变量换算，I–IV 的证明不依赖下表结论。

| 来源与定位 | 与本问题的对应 |
|---|---|
| [Lee–Kim，arXiv:2106.02326v3](https://arxiv.org/pdf/2106.02326v3)，定理 4.1 式 (3) | FEG 需要全点对 \(\rho\)-共单调，\(\rho>-1/(2L)\)。末次平方残差至多 \(4R^2/[(1/L+2\rho)^2k^2]\)。III 的锚定族不满足该全点对假设。 |
| [Diakonikolas–Daskalakis–Jordan，AISTATS 2021](https://proceedings.mlr.press/v130/diakonikolas21a/diakonikolas21a.pdf)，假设 1、定理 3.2 | 原文系数为 \(-\rho_D/2\)，故 \(\rho_D=2t\)。EG+ 所列参数给 \(\tau<1/8\)，\(k+1\) 个预测点的平均、最佳及均匀随机点期望平方残差上界 \(8L^2R^2/[(1-8\tau)(k+1)]\)。 |
| [Pethick 等，ICLR 2022，arXiv:2302.09831v1](https://arxiv.org/pdf/2302.09831v1)，推论 3.2 式 (3.3)、定理 3.4 | \(A=0\) 时 \(H\bar z^k-Hz^k=-\gamma F(\bar z^k)\)。取 \(\gamma=1/L,\delta=-t,\bar\alpha=(1-2\tau)/2\)，得到 \(\tau<1/2\) 时 \(4L^2R^2/[(1-2\tau)^2(m+1)]\) 的最佳预测点界。定理 3.4 约束固定参数 EG+。 |
| [Böhm，arXiv:2201.12247v3](https://arxiv.org/pdf/2201.12247v3)，第 4 页、算法 1、定理 A.1 式 (11) | 第 4 页明确提出弱 Minty 加速问题。其 \(\rho_B=2t\)，令算法步长 \(a_B=a/L\)，\(\lambda_B\gamma=(a+\tau)/a,\ \gamma=(a-\tau)(1-a)/[a(1+a)]\)，则式 (11) 取等，且 \(a_B\lambda_B\gamma>\rho_B\)，覆盖 \(0<\tau<a<1\)。普通 Minty 可放宽为任意小正 \(t\)。其初始化 \(u_{-1}=u_0\) 与 U1 的虚拟零不同。原文式 (12) 的差分项按算法 1 应为 \(-a_B(g_k-g_{k-1})\)，平方后乘 \(\lambda_B\) 即为式 (13)。 |
| [Pethick–Mavrothalassitis–Cevher，ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，定理 6.1、推论 6.3、定理 8.1 | \(A=0\)，固定可行参数与常数松弛，\(\tau<1\) 时含内迭代的最佳平方残差为 \(O_\tau(L^2R^2/N)\)。式中精度指平方残差。定理 8.1 是精确松弛 PPA 特定递推的阈值，II 用平面线性场重构了固定步长的相应界。 |
| [Tran-Dinh–Nguyen-Trung，arXiv:2501.04585v2](https://arxiv.org/pdf/2501.04585v2)，§2.1(a)、定理 4.1(i) 式 (35) | co-hypomonotone 使用全图点对。取 \(T=0,\ \kappa=\hat\kappa=0\) 时需 \(2t\le\beta<\eta\le1/L\)，末次平方残差上界 \(R_0^2/(k+\nu-1)^2\)。第 7 页的开放问题是扩展至 past-extragradient 等方法。 |

**公开但未完整核证的下界。** LongTails 的 [EuclideanWeakMinty](https://github.com/k3nfalt/longtails/blob/main/LongTails/Setups/EuclideanWeakMinty.lean) 与 [FiniteDimensionalWeakMinty](https://github.com/k3nfalt/longtails/blob/main/LongTails/Setups/FiniteDimensionalWeakMinty.lean) 用任意点精确查询与期望范数误差 \(\epsilon\)，参数 \(0\le\tau\le1/20\)。记 \(T=LR/\epsilon\)。公开的 [EuclideanWeakMintyLowerBound](https://github.com/k3nfalt/longtails/blob/main/LongTails/Theorems/EuclideanWeakMintyLowerBound.lean) 定理入口写出预算 \(\lfloor\min\{(T/28)^2,(d/257)^{1/3}\}\rfloor\)，其中 \(T\ge28,d\ge257\)。[DimensionAdaptiveMintyLowerBound](https://github.com/k3nfalt/longtails/blob/main/LongTails/Theorems/DimensionAdaptiveMintyLowerBound.lean) 的预算为 \(\lfloor d\log(1+T^2/d)/2^{22}\rfloor+1\)，其中 \(T>1,d\ge1\)。这是动态分支上未发表的公开声明，仅核了规格和定理入口。未完整读取依赖证明、检查公理或重跑 Lean。既不导入为已证随机下界，也不据此主张本文结果首创。

<a id="wm-prior-closure-v2"></a>

## VII. 公开先例的精确边界（v2）

本节更新第 VI 节末的核验状态。比较对象为 [C541](../../../topics/weak_minty_complexity/explicit_phase.md#wm-span-phase) 与 [C542](../../../topics/weak_minty_complexity/resolvent_budget.md#wm-resolvent-budget) 在 `90245cb` 的陈述。记 \(t=-\rho\ge0,\ \tau=tL,\ \delta=1-\tau,\ T=LR/\epsilon\)。本节 \(\epsilon\) 一律是**范数**容差，\(N\) 是实际调用数。下界若给出期望范数门槛，则任何可测且满足 \(\mathbb E\|F(\widehat x)\|^2\le\epsilon^2\) 的输出都会由 Cauchy–Schwarz 达到该门槛。因此失败也排除期望平方保证。反向换算不成立。

**结论。** 公开源码已经给出普通 Minty 的任意点随机下界、全亚临界区间的单调用负项记忆势，以及更强的 \(O(1/(\delta N))\) 点值上界。固定参数下的平方残差阶、普通 Minty 无法普遍加速、星余强制下界的阶和大步近似预解的二次代价阶均不可声称首创。下表把逐字对应的定理、可直接推得的结果与需要另作构造的部分分开。没有检索命中不能证明全球优先性。

| 锁定结果 | 最接近的公开证明及准确资源 | 可支持的差异 |
|---|---|---|
| C541，全域点查询、最佳已查或自由跨度输出，固定 \(0\le\tau<1\) 的 \(\Theta_\tau(L^2R^2/N)\) | LT1、LT2 下界允许随机任意点和任意额外输出，实例满足 \(t=0\)。上界可配 Böhm、Pethick 等或 LT3。 | 已有下界对每个更大 \(\tau\) 都适用。向该参数的算法硬编码公开参数即可。对某个最佳已查点的下界通过输出该点获得。随机算法的期望下界不等于所有样本路径同时失败。 |
| C541，唯一零点、\(\langle F,x-x_*\rangle\ge \|F\|^2/L\) 的全域截断链，跨度 \(d=N\) 或 \(N+1\)，平方常数 \(1/4\) | LT1 的投影链已隐含星余强制。LT2 的满维球面族还给唯一零点，改取等中心就有 \(4/\pi^2>1/4\) 的跨度常数，角度平滑仍成立。 | C541 的门宽截断、仿射区每列只出现一次和卷积证明是不同实现。星条件、唯一零、光滑变体及 \(1/N\) 阶都不能据此单列为全新障碍。 |
| C541，\(\tau\ge\cos(\pi/d)\) 的精确平台 \(L^2R^2\)，特别是 \(\tau\ge1\) | LT1、LT2 下界不随 \(\tau\) 增强。方法失败例没有全跨度量词。 | GMRES 完全停滞的经典伴随矩阵已直接给出同一移位；取适当相位、计算最小实部并用初点上界，即得有限预算平台。未见原文用 WMVI minimax 语言陈述该式。 |
| C541 的 WM-U2，\(27/(4\delta^2N)\) | LT3 同为 OGDA 型、初始记忆零、势含上一残差负项，归一化均值界 \(8/(\delta^2 N)\)。LT4 仅点值即达 \(O(1/(\delta N))\)。 | 参数和数值系数不同，\(27/4<8\)；比较仅限指定记忆法及证书，不能把 \(\delta^{-2}\) 称为目前最优联合上界。 |
| C542，自适应 \(\lambda_i\ge0,\ \sum_i\lambda_i^2\le B\)，任意确定性混合查询，\(h\in\{0,1\}\)，\(d\ge2(N+h)\) | LT2 已有球面前缀遮蔽。该先例只返回 \(F(x)\)，没有按历史选 \(\lambda_i\) 后请求完整预解的接口。 | 值得区分的部分是按步长在线选择饱和区、三角求逆及单值满定义、全部历史一致和半径结算。这些步骤给 \(R^2/[(\sqrt B+c\sqrt N)^2+hc^2]\)，\(c=\pi/(2L)\)，从而固定 \(\tau<1\) 时有 \(\Theta_\tau(R^2/(B+N/L^2))\) 及大预算主常数 1。已核来源未提供这个完整预算定理。 |
| C542，大步近似方程 \(\|y+\lambda F(y)-x_0\|\le\alpha R\) 的点查询必要成本 | 对任何普通 Minty 实例，该条件蕴含 \(\|F(y)\|\le (1+\alpha)R/\sqrt{L^{-2}+\lambda^2}\)。将此容差代入 LT1 或 LT2，已得固定 \(\alpha\) 下 \(\Omega((\lambda L)^2)\)。 | 同阶为直接推论。C542 给出明确维数、\(N+1\ge 4(1+(\lambda L)^2)/[\pi^2(1+\alpha)^2]\) 与光滑单支见证。点查询这一推论不能反推混合查询下界。 |

### LongTails 的固定版本与计算范围

[Tyurin、Pham、Khrulkov、Oseledets，arXiv:2611.13872v1](https://arxiv.org/pdf/2611.13872v1) 的日期为 2026-11-10，表 53 和表 67 涉及非欧与二阶上界。以下四项应引用**后来的源码**。[固定树](https://github.com/k3nfalt/longtails/tree/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a) 对应提交时间 2026-12-25 13:38:29 UTC。[取证记录](../artifacts/longtails-v2.json) 给出归档 SHA-256、Git 树、核心 blob、导入闭包摘要与按路径查得的历史。两份下界核心由 GitHub Contents API 与该归档交叉核过。核心入口 LT1–LT4 递归覆盖 58 个仓内模块及 51 个直接外部 Mathlib 导入。再计两个配套上界和三项有关下界，共 158 个仓内模块及 86 个外部导入。仓内闭包的文本扫描未命中 axiom、sorry、admit、native_decide 等词，扫描本身不验证类型或传递公理。

[执行模板](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/TemplateLowerBound.lean) 使用严格 \(N<\text{budget}\)。[12 月 16 日的接口变更](https://github.com/k3nfalt/longtails/commit/441214c6b8fa37c681810e1523758554d50408c3) 保留原失败区间。以下两份下界的算法可依赖 \(d,L,\rho_{\rm LT},x_0,R,\epsilon\)，按全部历史和随机种子选择任意点，返回任意点。每次返回精确向量。实例可依算法和预算选择，必须独立于实际种子。失败为残差范数不可积或其期望大于 \(\epsilon\)。输入上都规定 \(0\le\rho_{\rm LT}L\le1/20\)，锚系数为 \(-\rho_{\rm LT}\)。

| 标识与核心源码 | 定理范围及整数预算 |
|---|---|
| LT1，[11 月 17 日](https://github.com/k3nfalt/longtails/commit/98684e93f90740c6e22f46041ffb3d08aebe18d1)，[MintyChainLowerBound.exists_failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainLowerBound.lean#L84) | \(T\ge28,\ d\ge257\)。失败范围 \(0\le N<\lfloor\min\{(T/28)^2,(d/257)^{1/3}\}\rfloor\)。[配套 EG](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/EuclideanWeakMintyExtragradient.lean) 上界 \(2+2\lceil200T^2\rceil\)。 |
| LT2，[11 月 21 日](https://github.com/k3nfalt/longtails/commit/dbb83b0dc6af6c99b665a2186378336842511366)，[MintyDimensionLowerBound.failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyDimensionLowerBound.lean#L66) | \(T>1,\ d\ge1\)。置 \(H=d\log(1+T^2/d)\)，失败范围 \(0\le N\le\lfloor H/2^{22}\rfloor\)。[配套确定性上界](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/DimensionAdaptiveMinty.lean) 为 \(2\lceil1024H\rceil\) 次，适用任意点模型。 |
| LT3，[11 月 25 日](https://github.com/k3nfalt/longtails/commit/2ebc3c38d1d9a0b160137883c0d6142456ac845c)，[value_execute_accurate](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyFirstOrder.lean#L54) | \(0\le\tau=\rho_{\rm LT}L/2<1\)，任意有限维。仅点值，至多 \(\lfloor8T^2/\delta^2\rfloor+1\) 次。达到范数容差后保持该已查点。 |
| LT4，[11 月 26 日](https://github.com/k3nfalt/longtails/commit/220a4a718e0d030371dc96c6da975aa17f563009)，[value_accurate](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernExecution.lean#L128)、[value_margin_bound](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernBudget.lean#L16) | 同 LT3 的 \(\tau\)、维数、点值和输出。\(K=\lceil2+32/\sqrt\delta\rceil\)，充分预算 \((2K+3)(1+\lfloor256T^2/\sqrt\delta\rfloor)\le73/\sqrt\delta+18688T^2/\delta\)。预算引理中的自变量取本节的 \(T^2\)。 |


**实际 Lean 检查。** 使用官方 Lean 4.35.0-rc2（11acb17ec6b07a8f9e9173e6845197929540936b）、固定 Mathlib（7a751b750301cb7ae12b59be70b5fb38b0e2d39a）及其主线二进制缓存，按依赖次序从原样源码逐个编译 LT1–LT4 的全部 58 个 LongTails 模块，四个定理入口及六个核心引理均通过。十次 `#print axioms` 只列出 `propext`、`Classical.choice`、`Quot.sound`。原命令类型、检查文件全文与逐项输出在[同一记录](../artifacts/longtails-v2.json)的 `lean_check` 中。检查范围不含其余五入口的完整编译、从源码重建 Mathlib、独立内核重放或本节中文推论的形式化。原始定理表达什么以及怎样迁移到 C541–C542 仍需数学核对。

### LT1 的构造和直接推论

记 \(K=N+1,\ \kappa=L/6,\ r=28\epsilon/L,\ B_0=2r\sqrt K\)。令 \(u=x-x_0\)，\(p\) 为 \(u\) 到半径 \(B_0\) 的中心球的投影，\(z\) 在 \(K\) 个隐藏有序坐标上为 \(r\)，其余为零。按隐藏顺序记坐标，令 \(a_1=\kappa,\ a_i=\kappa[4p_{i-1}/r-1]_0^1\)，\(g_i=a_i[p_i-r]_{-r}^r\)，非活动坐标的 \(g_i=0\)。[几何文件](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainGeometry.lean#L193) 的算子为
\[
 F(x)=g+\kappa(u-p).
\]
门和截断量的增量给 \(g\) 的 Lipschitz 常数 \(5\kappa\)，投影及投影余量均非扩张，合得 \(6\kappa=L\)。只要某个隐藏投影坐标 \(\le r/2\)，首个此类坐标给 \(\|g\|\ge\kappa r/2\)。令 \(u-p=\beta p\)，其中 \(\beta\ge0\)。由 \(\langle g,p\rangle\ge-r\sqrt K\|g\|\) 和 \(\beta^2\|p\|^2=4Kr^2\beta^2\)，有
\[
 \|F(x)\|^2\ge\tfrac34\|g\|^2\ge3\kappa^2 r^2/16\ge4\epsilon^2.
\]
[遮蔽证明](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainHiding.lean#L85) 对固定种子模拟只公开前缀的 \(N\) 次查询及一次任意输出。每次投影中绝对值大于 \(r/4\) 的坐标至多 \(64K\)。均匀不放回的隐藏坐标中，余下任一坐标进入该集合的概率合计至多 \(K^2(64K)/(d-K)\le1/4\)。未命中时模拟与真实历史吻合，末坐标未见。先对坐标平均，再对种子积分，可积时有实例的期望范数至少 \(3\epsilon/2\)。取 \(\epsilon=LR/(28\sqrt{N+1})\) 和 \(d\ge257(N+1)^3\) 已足以排除整个 \(\tau\ge0\) 的统一加速。

**本次从算子公式读出的加强。** 因 \(\langle g,p-z\rangle\ge\|g\|^2/\kappa\)、\(\langle u-p,p-z\rangle\ge0\)，展开即有
\[
 \langle F(x),u-z\rangle
 \ge\frac{\|F(x)\|^2+\|g\|^2+\kappa^2\|u-p\|^2}{2\kappa}
 \ge\frac1L\|F(x)\|^2 .
\]
故星余强制已经隐含在 LT1 中。隐藏坐标之外在球内可以自由变化，LT1 这里并无唯一零点。

### LT2 的球面前缀与星余强制

记 \(n\) 为活动坐标数，\(m\) 为字母表大小。[MintyDimensionBudget.packing](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyDimensionBudget.lean#L20) 对 \(N>0\) 取 \(n=\min\{d,\lfloor(T/256)^2\rfloor\},\ m=\lfloor T/(32\sqrt n)\rfloor\)，得 \(m\ge8,\ 32m\sqrt n\le T,\ 2\cdot4^N2^n\le m^n\)。\(N=0\) 用两点 \(x_0\pm Re_1\) 和平移的 \(LI\)。令 \(A=4\epsilon,\ s=8\epsilon/L\)，平移初点为零。对 \(w\in\{0,\ldots,m-1\}^n\) 取 \(z_i=4sw_i\)。[球面递推](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixSphere.lean#L32) 和[算子定义](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixField.lean#L14) 为
\[
 \phi_i=[(x_i-z_i)/s]_{-\pi/2}^{\pi/2},\qquad
 F_i(x)=A\sin\phi_i\prod_{j<i}\cos\phi_j .
\]
非活动分量置零。补末项 \(\prod_j\cos\phi_j\) 后归一化向量为单位向量，一项饱和就有 \(\|F(x)\|=A\)，此后坐标不影响回答。每个坐标至多有一个字母处于未饱和区。令 \(C(N,k)\) 表示已知共同前缀后尚有 \(k\) 位、可用 \(N\) 次查询时能在输出处全部不饱和的字数上界。两类饱和回答各消耗一次查询，未饱和分支再看一位。[计数引理](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixSearch.lean#L21) 即
\[
 C(N,k)\le 2 C(N-1,k)+C(N,k-1)\le4^N2^k,
 \qquad C(0,k),C(N,0)\le1 .
\]
至少半数字输出饱和，平均范数至少 \(2\epsilon\)。[some_failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixLower.lean#L110) 再对随机种子积分。这里的失败范围是对所有算法分别给出固定实例。

**直接比较的三个层次。**

1. 取 \(n=d=N+1,\ m=8,\ \epsilon=LR/(256\sqrt d)\) 直接满足 some_failure 的半径和计数条件，无须使用较松的熵预算。逐坐标有 \(F_i(x)(x_i-z_i)\ge(s/A)|F_i(x)|^2\)，且从首坐标归纳知零点唯一。故任意点随机算法在该满维唯一零的星余强制族上也已有同阶下界。这里 \(F\) 被 \(A\) 一致控制，可测算法的范数自动可积。
2. 对角向量的单位球面递推，首项分解的平方弦长精确为 \(4\sin^2((\phi_1-\psi_1)/2)+\cos\phi_1\cos\psi_1\|W_{\rm tail}(\phi)-W_{\rm tail}(\psi)\|^2\)。递推即得 Lipschitz 常数 1，细化了源码给的常数。**固定中心的跨度变体**取 \(s=A/L,\ z_i=\pi s/2,\ A=2LR/(\pi\sqrt d)\)，放弃字母表计数。首个零坐标即饱和，之前的坐标可任意。因此 \(F(E_j)\subset E_{j+1}\)，所有 \(x_d=0\) 的残差平方恰为 \(4L^2R^2/(\pi^2d)\)。\(d=N\) 控制全部已查点，\(d=N+1\) 控制额外跨度输出。此式是基于 LT2 函数形式的短推导，不是其随机预算原文的数值常数。
3. 用支撑于 \([-\eta,\eta]\) 的非负光滑偶概率核对一维角度截断函数作卷积。只要 \(0<\eta<2-\pi/2\)，新角度奇、单调、1-Lipschitz，仅原点为零，在 \(\pi/2+\eta\) 之外饱和。第一项的字母区间仍不相交，计数沿用。第二项改取 \(z_i=(\pi/2+\eta)s\)，相应 \(A=LR/[(\pi/2+\eta)\sqrt d]\)，再令 \(\eta\downarrow0\)。两种变体都保留唯一零与星余强制。由此得到光滑最坏上确界；未声称非光滑端点常数必为某个光滑算子取到。


### LT3、LT4 的值分支为何适用于原模型

两项总定理都在 [WeakMintySecondOrder](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Setups/WeakMintySecondOrder.lean) 下，允许查询精确 Jacobian，要求其 \(L_2\)-Lipschitz。上表指向的**独立引理**没有 \(L_2\) 或可微假设，也没有混合算法的选择条件。取虚设 \(J=0\)，左标签回答 \((F(x),0)\)，右标签恒答 \((0,0)\)，满足引理签名。两个值分支的每次查询都只取左标签，右标签一次也未用。这不声称虚设 \(J\) 满足二阶总定理的假设。

**LT3。** 写 \(G=F/L,\ b=\delta/4,\ a=1-b,\ u=y-x_*,\ g=G(y)\)。[算法](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Algorithms/FullRangeWeakMintyFirstOrder.lean) 从 \(y=x_0,h=0\) 出发，未过精度测试时
\[
 (y^+,h^+)=(y-g+ah,g).
\]
这就是 C541 公共递推取 \(s=b,\ a+s=1\)。令 \(C=1+a^2-2ab\)，将源码的势 \(P=\|u+ah\|^2+\|g-h\|^2-2ab\|h\|^2\) 展开得
\[
 CP=\|Ch+au-g\|^2+(1-2ab)(\|u\|^2-\|g\|^2)
       +2a(\langle g,u\rangle+\tau\|g\|^2)+(b^2+4ab)\|g\|^2\ge0 .
\]
若不提前停止，设 \(v=G(y^+)\)，则
\[
 P^+-P+\tfrac{\delta^2}4\|g\|^2+b^2\|g-h\|^2
 =\|v-g\|^2-\|ah-g\|^2-2b(\langle g,u\rangle+\tau\|g\|^2)\le0 .
\]
\(P_0\le2R^2\) 即给出表中的均值推论。C541 使用不同的权重消去 \(\|g-h\|^2\) 项；两个势与两组参数并非逐式相同。

**LT4。** 设 \(q=\delta^{1/4}\)。在外点 \(w\) 查 \(b=G(w)\)，内循环从 \(u_0=c\) 开始，做 \(u_{j+1}=c-(j+1)G(u_j)/(j+2)\) 至 \(K\)，另查端点。第一次中心 \(c=w-b/2\)，端点记 \(y\)，\(v=G(y)\)。当 \(\|b\|<q\|v\|\) 时再以 \((w+2y)/3\) 为中心做一次内循环。对于选中端点 \(u\) 及 \(f=G(u)\)，更新为
\[
 D=\langle f,w-u\rangle/\|f\|-\tau\|f\|,\qquad w^+=w-Df/\|f\|.
\]
外点或所查端点一旦达标即返回，故除法安全。中心、试探点和更新只使用已查向量的仿射跨度。[内步](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernResidual.lean) 令 \(h_j=u_j-c,\ r_j=h_j+G(u_j),\ P_j=j\|r_j\|^2/2+\langle r_j,h_j\rangle\)，相邻 Lipschitz 给 \((j+2)P_{j+1}\le(j+1)P_j,\ P_0=0\)。因此 \(K\|r_K\|\le2\|h_K\|\)，有 \(\|r_K\|\le q^2\|G(u_K)\|/16\)。[两种端点估计](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernGeometry.lean) 分别使用 \((y,w)\) 和 \((u,w),(u,y)\) 的 Lipschitz 不等式，均得 \(D\ge q\|b\|/16\)。锚点不等式给 \(\langle f,w-x_*\rangle\ge D\|f\|\)，每个未停止块的平方距离降幅超过 \(\sqrt\delta(\epsilon/L)^2/256\)。一个块至多 \(1+2(K+1)\) 次点查询，这就还原 LT4 预算。原文是容差测试出点的保证，不能解释为不带停止测试的每个原始末点都满足相同速率。

### GMRES 完全停滞与 \(\tau=1\) 平台

[Duintjer Tebbens、Meurant、Sadok、Strakoš，On investigating GMRES convergence using unitary matrices，作者稿第 18–19 页命题 10 及其证明](https://www.gerard-meurant.fr/DTMSS_2013.pdf#page=18) 已给酉伴随矩阵 \(Qe_j=e_{j+1},\ Qe_d=e^{i\phi}e_1\) 与右端 \(e_1\)，在 \(k<d\) 时有 \(e_1\perp Q\mathcal K_k(Q,e_1)\)。该文注明同一完全停滞谱结论追溯至 Zavorin、O’Leary、Elman（2003）。[Meurant，定理 5.1–5.2](https://gerard-meurant.fr/stag_gmres_2011.pdf#page=7) 也描述了实正交移位。这里不需假设算法真的运行 GMRES。取 \(e^{i\phi}=(-1)^{d+1}\)，令 \(F(x)=LQ(x-Re_d),\ x_0=0\)。所有 \(N\) 次跨度查询后的额外输出都在 \(\mathcal K_N(Q,e_1)\)。于 \(d=N+1\) 时上面的正交性给下界 \(L^2R^2\)；已查点取 \(d=N\)。又因谱为该相位的 \(d\) 次根，最小实部恰为 \(-\cos(\pi/d)\)。故对 \(\tau\ge\cos(\pi/d)\) 的 WMVI，配合返回初点即得精确 minimax 值。这一步是旧线性系统构造的直接应用。该先例未决定门以下的非线性全类，也未给出任意点随机 WMVI 的平台。

### 混合预解与大步实现的区别

令 \(A\) 表示 C542 的困难残差，取 \(z_i=\langle U_i,x\rangle,\ s=A/L,\ b_i=\lambda_iA+\pi s/2\)。在 LT2 的球面式中把角度改为
\(\phi_i=[(z_i-b_i)/s]_{-\pi/2}^{0}\)，即 \(\phi_i=\theta_i-\pi/2\)。于是 \(\sin\phi_i=-\cos\theta_i\) 且 \(\cos\phi_i=\sin\theta_i\)，精确得到 C542 的球面分量。单侧截断允许每个 \(z_i\ge b_i\) 成为零坐标，故该族一般没有唯一零点。球面递推和对后缀的遮蔽已有直接先例。

LT2 以固定字母间距计数点回答。请求 \(p=y+\lambda F(y)\) 时，未知的 \(y\) 由全部方程决定，点查询下界本身没有限制这类回答。C542 中各标量方程的映射 \(z\mapsto z+\lambda A P_i\sin\phi_i(z)\) 递增且满射，\(P_i\) 是已解前缀的非负余弦积。当 \(U_i\perp p_i\) 时，解坐标满足 \(z_i\le\lambda_i A\)，由此选 \(b_i\) 保证该项饱和并冻结后缀。再由 \(\sum_i(\lambda_i+c)^2\le(\sqrt B+c\sqrt N)^2\) 对实际查询结算半径，额外输出另占 \(c^2\)。这解释了从同一几何构造到自适应全纤维下界所需的额外论证。

另一方面，**仅用显式查询**近似解单次预解时，取 \(S=\sqrt{1+(\lambda L)^2}/(1+\alpha)\)。若 \(S\ge28\) 且 \(d\ge257\lfloor(S/28)^2\rfloor^3\)，LT1 立刻要求 \(N\ge\lfloor(S/28)^2\rfloor\)。若 \(S>1\)，LT2 要求 \(N\ge1+\lfloor d\log(1+S^2/d)/2^{22}\rfloor\)。两者来自把近似方程的输出直接交给点查询任务，均允许自由输出。LT2 的球面场还具有三角单值满定义预解，原因同上。C542 的较强常数来自具体饱和宽度与方向选择，二次增长这个指数本身已经可由先例得到。


### 相邻一手文献的量词与计费

第 VI 节列出的基本上界继续按各自的假设使用。这里专门区分会影响优先性判断的模型。同一行内的 \(k,K\) 指原文迭代数，只有说明每步的实际接口后才可与 \(N\) 对比。

| 文献与命题 | 精确适用范围及结论 | 与本题的边界 |
|---|---|---|
| [Gorbunov–Loizou–Gidel，2022，定理 2.1 式 (5)](https://arxiv.org/pdf/2110.04261v2) | 任意有限维，\(\|F\|^2\le\ell\langle F,x-x_*\rangle\)，GD 取 \(0<\gamma\le1/\ell\)，前 \(K+1\) 个点均匀随机输出，期望平方残差至多 \(\ell R^2/[\gamma(K+1)]\)。 | \(\ell=L,\gamma=1/L\) 给 C541 星余强制子类的单点值上界。此定理未给全算法下界。 |
| [Park–Ryu，ICML 2022，定理 4.1、4.6 及推论 4.2](https://proceedings.mlr.press/v162/park22c/park22c.pdf) | 固定非扩张 \(T\)，在 \(d\ge N+1\) 的跨度类、\(d\ge2N\) 的一般确定性类，\(N\) 次后输出的固定点残差平方下界 \(4R^2/(N+1)^2\)。推论取 \(\mu=0,d\ge N\)，固定 \(J_A=(I+A)^{-1}\) 的跨度迭代，第 \(N\) 个预解点所返图向量平方下界 \(R^2/N^2\)。 | 全点对非扩张或极大单调，预解步长固定。不能将 \(T\) 逐步换成按历史选出的 \(J_{\lambda_iF}\)。 |
| [Pethick 等，ICLR 2022，定理 3.4](https://arxiv.org/pdf/2302.09831v1) 与 [ICLR 2025，定理 8.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf) | 前者为 CEG+ 在 \(A=0\) 的 EG+ 特例，\(d>1,\gamma=1/L,\ 0<\bar\alpha<1,\ \tau\ge(1-\bar\alpha)/2\) 可不收敛。后者为精确松弛 PPA，\(d>1\)、固定 \(\gamma>0\) 与预设 \(\bar\alpha_k>0\)，若每步 \(\rho\le-(1-\bar\alpha_k/2)\gamma\)，则存在满足其假设 3.1(iii) 的不收敛例。 | 均限制给定递推的序列。无法推出任意有限预算、任意算法或自适应预解步长下最佳点的下界。后者也未在该命题指定额外的 \(L\) 上限。 |
| [Gorbunov 等，ICML 2023，定理 3.1–3.3、4.3、4.5](https://proceedings.mlr.press/v202/gorbunov23a/gorbunov23a.pdf) | 原文 \(\rho=t>0\)。固定 PP 步长 \(\gamma>2t\)，\(N\ge\max\{1,t^2/[\gamma(\gamma-2t)]\}\)。二维缩放旋转给 \(\|F(x^{N+1})\|^2\ge R^2/[\gamma(\gamma-2t)N(1+1/N)^{N+1}]\)，其中 \(R\) 取实际初距。其 Lipschitz 常数为 \(1/\sqrt{N\gamma(\gamma-2t)}\)，移用时还需它不超过 \(L\)。定理 4.3 的 \(\tau\ge1/2\) 反例针对固定两步长 EG。 | 定理 4.5 的 OG 声明也只涉及特定递推。附录 C.10 由块矩阵算子范数大于 1 推断幂迭代不收敛的步骤须另审，本表不采用该命题。未将此疑点推广至其他定理。 |
| [Choudhury–Gorbunov–Loizou，NeurIPS 2023，定理 4.5、推论 4.6](https://papers.nips.cc/paper_files/paper/2023/file/ccf02786d28730e8311676ffa842e216-Paper-Conference.pdf) | 确定性 PEG，\(\max\{2t,1/(2L)\}<\gamma<1/L,\ 0<\omega<\min\{\gamma-2t,(1/L-\gamma)/4\}\)，预测点最小平方残差至多 \(48R^2/[\omega\gamma(1-L(\gamma+4\omega))(K-1)]\)。 | 覆盖 \(\tau<1/2\) 的特定算法上界，未给全跨度下界。 |
| [Tran-Dinh–Nguyen-Trung，2025，定理 4.1(i) 式 (35)](https://arxiv.org/pdf/2501.04585v2) | 在其 \(T=0,\ \kappa=\hat\kappa=0\) 的取值下，\(2t\le\beta<\eta\le1/L\)，全图点对共次单调，末次平方残差至多 \(R_0^2/(k+\nu-1)^2\)。 | 固定一个零点的单锚条件无法提供两个移动点之间的负内积控制。 |
| [Alacaoglu–Kim–Wright，2026 修订，定理 3.1、推论 3.2](https://arxiv.org/pdf/2402.05071v3) | \(t<\eta<1/L\)，\(K\) 个外点的 \(\eta^{-1}(I-J_{\eta(F+G)})\) 平均平方范数至多 \(11R^2/[(\eta-t)^2 K]\)，点值等一阶调用数为 \(\widetilde O((1+\eta L)R^2/[\epsilon^2(\eta-t)^2(1-\eta L)])\)。 | \(G=0\) 时外点的 \(\|F(x)\|\) 至多是该预解残差的 \(1+\eta L\) 倍。内步需计费，不能外推到 \(\eta L\gg1\)。 |
| [Lin–Jordan，2024 修订，定理 3.7、3.11](https://arxiv.org/pdf/2205.03202v7) | 有界约束集直径 \(D\) 上，Minty 强解间隙的高阶算法需 \(O((LD^{p+1}/\epsilon)^{2/p})\) 轮。下界取 \(p\ge2,\ d\ge4K+1\) 每侧、凸凹鞍点及指定高阶子问题跨度，鞍点间隙阶 \(K^{-(p+1)/2}\)。 | 上下界的函数类与输出准则不同，均未给原模型中根残差的联合阶。 |
| [Anagnostides 等，2026 修订，定理 4.7](https://arxiv.org/pdf/2504.03432v4) | 有界凸集、弱分离接口、可高效计算且受 \(B_F\) 控制的 Lipschitz 场，Minty 下用 \(\operatorname{poly}(d,\log(B_F/\epsilon),\log L)\) 时间找到 \(\max_{x\in X}\langle F(y),y-x\rangle\le\epsilon\)。 | 这里是约束 SVI 间隙，边界可有非零法向。显式依赖维数，允许利用集合几何。 |
| [Soleymani–Farina–Jaillet，2026，假设 4、定理 9、13、命题 21](https://arxiv.org/pdf/2611.11691v1) | \(X\subset B_R\) 紧凸，给线性优化及固定 \(\eta\) 的精确受约束图选择 \(a=x+\eta(u+n)\)，\(u\in A(x),n\in N_X(x)\)。弱锚误差按间隙平方，\(\eta>4\kappa R^2,\ \epsilon\le R^2/\eta\) 时 \(O(d^2\log(R^2/[(\eta-4\kappa R^2)\epsilon]))\) 轮给 \(\epsilon\)-SVI。普通 Minty 下若任意尺度可用，\(\eta\ge2R^2/\epsilon\) 时一次足够。 | 大步一次给间隙已有直接先例。法锥、图值、维数代价及 \(\kappa\) 的量纲均须保留。命题未给 \(\sum\lambda_i^2\) 的全算法下界。 |
| [Zhang 等，Colombo，2026，§3.3 与第 31 页表 (d)](https://arxiv.org/pdf/2611.23080v3) | 原文参数 \(\rho L\le1/4\)，高维、每次取新样本、条件无偏、方差有界，按期望范数与期望样本量报告 \(\Theta(\epsilon^{-4})\)，允许随机停止。该报告将证明指向单独的未发表项目稿。 | 仅登记公开报告的陈述。正方差噪声构造不能直接充当精确点值的困难实例。 |

**同一固定树的其他入口。** 以下只核规格、入口和静态闭包。形式化实际编译范围仍为 LT1–LT4。[广义 Minty](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/GeneralizedMintyLowerBound.lean) 在 \(L_0=L,L_1=0,\ T\ge1024,\ d\ge8192(1+\lfloor(T/1024)^2\rfloor)^3\) 时也排除 \(N\le\lfloor(T/1024)^2\rfloor\) 的任意点随机算法。[二阶](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/SecondOrderWeakMintyLowerBound.lean) 每次查值或 Jacobian，\(\tau\le1/2,\ M=\min\{L_2R^2/\epsilon,L_1^2R^2/\epsilon^2\}\ge2^{15},\ d\ge M^3\) 时排除 \(N\le\lfloor M/2^{15}\rfloor\)。[随机](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/StochasticWeakMintyLowerBound.lean) 采用独立无偏带噪回答，\(\tau\le1/20,\ T\ge1024,\ d\ge T^6(1+\sigma^2/\epsilon^2)\)，排除 \(N\le\lfloor T^2(1+\sigma^2/\epsilon^2)/2^{19}\rfloor\)。三项均以期望范数计。后二者的门槛也没有 \(\delta\downarrow0\) 的增强。

另逐一核过固定树中的 CappedProximalBudget、ConvexBallProximal、FullRangeResolvent、DiscreteRittResolvent 和 FiniteSumWeakMintyInclusion。其资源依次为凸分量的客户数限制、凸函数固定半径球内极小化、全点对条件下 \(\eta L<1\) 的预解、线性算子的复预解估计、分量点值加辅助单调项的预解。没有一个接口同时提供本题全场预解、可自适应非负步长和步长平方总预算。

### 联合阶下界与线性先例的关系

本轮 (9)–(16) 的比较须把上下两侧分开。上侧 \(O(L^2R^2\min\{1,1/(\delta N)\})\) 从 LT4 逐次调用计数和初点保底即可得到。下侧的全域分块构造同时要求 \(N,\delta\) 一致的正数下界常数，首个非饱和块可在整个可达空间上识别。LT1、LT2 的普通 Minty 界没有这个参数增强。移位的精确平台只覆盖 \(\delta\le1-\cos(\pi/d)=O(d^{-2})\)，并不能给出 \(N\asymp1/\delta\) 处的正常数。

命题 10 的准确前提是给定一对完全停滞到末步的矩阵和右端，刻画能产生同一残差史的酉矩阵谱。逆向证明对旋转单位根谱**选择相配的右端**，并未断言该谱对任意右端都停滞。[Carpentieri，2026，推论 4.4、定理 6.1、注 6.3](https://arxiv.org/pdf/2612.14097v1) 进一步以 \(\chi_k=\sqrt{1-(r_k/r_{k-1})^2}\) 从 GMRES 残差范数史刻画酉代表的最大谱隙和前缀可补全范围。这里的酉代表满足 \(I-U^*U=0\)。即使已有某一残差史的线性实现，也不能据该实现调用 (14) 所需的 \(D^{-1/2}\) 估计。

有理映射消极点、最大模原理、多项式评价泛函的有限凸组合和 Krylov 正交条件都是已有方法。需单独证明的组合是选弧使每个节点同时满足弱锚点条件与严格收缩，获得沿 \(D=I-A^\top A\) 加权且不随 \(\delta\) 发散的证书，再以跨块的截断宽度延迟每个新块的首次非零回答。该非线性拼接还须在**所有输入对**上保持 Lipschitz 常数，在整个域上保持同一个锚点，并经 \(J\) 个块的半径缩放产生 \(1/(1+\delta N)\) 的平方残差。单个线性系统的多项式残差下界没有包含这些结论。已核集合中未找到这套完整联合下界或由上述酉矩阵定理直接推出它的依据。此判断限定于列出的先例，不承担全球首次性证明。

<a id="wm-blackbox-smoothing-v3"></a>

## v3　重复谱块的光滑实现、精确回答与随机旋转的适用条件

**迁移者 v3 · candidate。** 在 [C543-v1](../../../topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax) 的问题类中，固定 \(L,R>0,\ N\ge1,\ 0<\delta=1-\tau\le1\)。维数可依赖预算和参数。下面核对全域 \(C^\infty\) 实现、全空间双点 Lipschitz 界和同一零点的 Weak Minty 不等式，并重建将门的平坦区用于任意点查询的条件。一次查询只返回精确向量 \(F(x)\)。查询范数没有先验上限，算法可给出一个额外未查输出，随机算法按独立种子与历史联合可测地决策。文献对照见末节。

### 收紧 C543 的矩权重

固定 \(\sigma=1/1024,\ m=\min\{N,\lfloor1/(64\delta)\rfloor\}\)。在 \(m\ge1\) 时沿用 C543 式 (10)–(13) 的圆弧，令 \(n=m+2\)。减少多项式次数不影响该证明。原最大模估计给 \(u=1-|B(w)|^2\le18\delta\) 且 \(\delta n\le3/64\)，故
\[
 -n\log|B(w)|\le\frac{nu}{2(1-u)}
 \le \frac{9\cdot3/64}{1-18/64}=\frac{27}{46}<\frac35 .
\]
从二次项起相邻项比值至多 \(1/5\)，所以 \(e^{3/5}\le1+3/5+(9/50)/(1-1/5)=73/40<19/10\)。在半径 \(1/10\) 的盘中，\(|1+\lambda|^2\ge81/100\)。对 \(x\in[0,\sigma]\)，以 \(x\) 为心、半径 \(99/1000\) 的圆盘仍在该盘内。Cauchy 导数估计与原实凸分离证明遂将 (12) 的总变差上限降为
\[
 \sum_j|\omega_j|\le\frac{19/10}{(81/100)(99/1000)}=\frac{190000}{8019}<24.
\]
因此 \(\|z_h\|^2,\|q_h\|^2\le128/3\)，相应 \(D_h^{-1/2}\) 加权范数平方至多 48。仍取 \(z=(1,\sigma z_h/2),\ q=(1,2q_h),\ A=\operatorname{diag}(\sigma,A_h),\ D=I-A^\top A,\ c=\langle Az,z\rangle,\ b=A^\top z/c\)。沿用 \(q^\top z=1\)、\(q^\top A^kz=0\ (1\le k\le m)\) 及 \(A\) 上的锚点不等式。由各复平面的正规性和 \(|\lambda|\ge1/3\)，
\[
\begin{aligned}
 c&\ge\sigma-\tfrac{32}3\sigma^2>1/1100,\qquad
 \|z\|^2\le1+\tfrac{32}3\sigma^2<(101/100)^2,\\
 \|D^{-1/2}q\|^2&\le(1-\sigma^2)^{-1}+192<14^2,\qquad
 \|A^{-\top}q\|^2\le1024^2+1536<1100^2,\\
 \|D^{-1/2}Az\|^2&=\|D^{-1/2}A^\top z\|^2
 \le\sigma^2\big((1-\sigma^2)^{-1}+12\big)<1/275^2 .
\end{aligned}
\]
这也给出 \(\|D^{-1/2}b\|<4\)、\(\|A^{-1}\|\le1024\)，以及 \(\|Az\|,\|D^{-1/2}A^\top Az\|<1/275\)。若 \(\delta>1/64\)，直接取 \(m=0,\ A=\sigma,\ z=q=b=1\)。以上界和锚点条件仍成立，正次矩没有要求。

### 径向饱和与归一化门

令 \(p\) 为 \(A\) 的实维数，\(M\) 为正整数，\(e\in\mathbb R^M\) 为任一单位向量。向量块属于 \(\mathbb R^p\otimes\mathbb R^M\)，下文 \(A,D\) 作用于块时均张量乘 \(I_M\)。设 \(Z=z\otimes e,\ J=1+\lfloor N/(m+1)\rfloor\le1+64\delta N\)。定义
\[
 f(a)=
 \begin{cases}\exp(-1/a),&a>0,\\0,&a\le0,\end{cases}
 \qquad
 \theta(a)=\frac{f(a)}{f(a)+f(1-a)},\quad
 \ell(r)=\int_0^r(1-\theta(s-1))\,ds.
\]
取 \(P(0)=0,\ P(v)=\ell(r)v/r\)（\(r=\|v\|>0\)）。它在 \(r\le1\) 上为恒等，因 \(\theta(a)+\theta(1-a)=1\)，在 \(r\ge2\) 时像的半径恰为 \(3/2\)。两端平坦连接，原点邻域为恒等，故 \(P\) 全域 \(C^\infty\)。径向导数 \(\ell'(r)\) 及切向特征值 \(\ell(r)/r\) 都在 \([0,1]\)，给出全域非扩张性。特别地，\(\|P(v)-e\|\le5/2\)。在 \(r\le1\) 时 \(v-P(v)=0\)，在 \(r\ge1\) 时
\[
 \langle P(v)-e,v-P(v)\rangle
 =(r-\ell(r))\big(\ell(r)-\langle e,v/r\rangle\big)\ge0 ,
\]
因为 \(1\le\ell(r)\le r\)。这一步保证平滑后锚点的符号。

令 \(\psi(u)=C f(1-1024u^2)\)，其中 \(C\) 使积分为 1。取 \(g=\psi*[\,\tfrac83(\cdot-3/32)\,]_0^1\)，方括号表示截断至 \([0,1]\)。原斜坡区间为 \([3/32,15/32]\)。核的支撑半径为 \(1/32\)，故 \(g\) 光滑、非降、\(0\le g'\le8/3\)，在 \(t\le1/16\) 恒为 0，在 \(t\ge1/2\) 恒为 1。定义
\[
\begin{aligned}
 T(x)&=\frac{\langle q\otimes e,x\rangle}
                 {\sqrt{1+\|D^{1/2}x\|^2/64}},
 &v_i&=(b^\top\otimes I_M)x_i,\\
 h_1&=0,\qquad h_i=1-g(T(x_{i-1}))\quad (i>1),
 &w_i&=e+h_i(P(v_i)-e),\\
 u_i&=x_i-z\otimes w_i,
 &G_i(x)&=A u_i .
\end{aligned}
\]
分母处处正。设 \(y=D^{1/2}x\)，映射 \(y\mapsto y/\sqrt{1+\|y\|^2/64}\) 的径向和切向导数分别为 \((1+\|y\|^2/64)^{-3/2}\) 与 \((1+\|y\|^2/64)^{-1/2}\)。因此 \(T\) 对 \(D^{1/2}\) 加权距离的 Lipschitz 常数小于 14。

**全域锚点和唯一零点。** 对每个块，\(b^\top z=1\)，从而
\[
\begin{aligned}
 \langle G_i,x_i-Z\rangle+\tau\|G_i\|^2
 &=\langle Au_i,u_i\rangle+\tau\|Au_i\|^2
        +c\langle w_i-e,v_i-w_i\rangle,\\
 \langle w_i-e,v_i-w_i\rangle
 &=h_i\langle P(v_i)-e,v_i-P(v_i)\rangle
   +h_i(1-h_i)\|P(v_i)-e\|^2\ge0 .
\end{aligned}
\]
第一行的前两项之和按 \(M\) 个副本非负。逐块求和即得全域不等式，系数仍为 \(\tau\)。又 \(T(Z)\ge1/\sqrt{1+(101/100)^2/64}>1/2\)，所以 \((Z,\ldots,Z)\) 为零点。若 \(G=0\)，由 \(h_1=0\) 和 \(A\) 可逆先得 \(x_1=Z\)，再逐块得 \(x_i=Z\)。

**全域双点界。** 对任意两点以 \(\Delta\) 记差，令 \(W^2=\sum_i\|D^{1/2}\Delta x_i\|^2\)。将 \(w_i\) 的差拆成 \(P(v_i)\) 的变动与 \(h_i\) 的变动。按块取 \(\ell^2\) 范数并用三角不等式，
\[
 \|\Delta w\|\le(4+\tfrac52\cdot\tfrac83\cdot14)W=\tfrac{292}3 W<98W
 \quad (W>0).
\]
展开 \(\Delta G_i=A\Delta x_i-Az\otimes\Delta w_i\)。交叉项用 \(D^{1/2}\Delta x_i\) 与 \(D^{-1/2}A^\top Az\otimes\Delta w_i\) 配对，得到
\[
 \|\Delta G\|^2\le \|\Delta x\|^2-
 \big(1-2\cdot98/275-(98/275)^2\big)W^2
 =\|\Delta x\|^2-\tfrac{12121}{75625}W^2 .
\]
相同点时直接取等。这里没有对整个向量场作卷积。

**残差与门的关系。** 只要某块 \(T(x_i)<1/2\)，首个这样的块必有 \(h_i=0\)。若 \(\|G_i\|<1/2300\)，则 \(G_i=A(x_i-Z)\)，所以
\[
 T(x_i)\ge\frac{1-1100/2300}
 {\sqrt{1+(101/100+1024/2300)^2/64}}>\frac12 .
\]
分子用了 \(\|A^{-\top}q\|\)，分母用了 \(\|A^{-1}\|\) 和 \(D\preceq I\)。矛盾给出 \(\|G\|\ge1/2300\)。

### 门关闭时仍须保留的回答

即使 \(i>1\) 的前一块满足 \(T(x_{i-1})\le 1/16\)，使 \(h_i=1\)，第 \(i\) 块的值仍为 \(Ax_i-Az\otimes P(v_i)\)。例如 \(p>1\) 时取 \(0\ne x_i\in\ker(b^\top\otimes I_M)\)，无论该向量多小，回答都是非零的 \(Ax_i\)。删除这个分量会改变精确历史。可在每个谱方向上保留所有已用的副本方向，再逐次揭示它们的旋转像。

记 \(E_r=0\)（\(r\le0\)），\(E_r=\operatorname{span}\{Az,\ldots,A^r z\}\)（\(1\le r\le m\)），\(E_r=\mathbb R^p\)（\(r>m\)）。每块独立取 Haar 正交矩阵 \(U_i\)，令 \(U=\operatorname{diag}(U_i)\)。模拟到第 \(j+1\) 个点时，\(j=0,\ldots,N\)，最后一点是额外输出。第 \(i\) 块的指标为 \(r=j-(i-1)(m+1)\)，已揭示子空间为
\[
 K=\mathbb R^p\otimes S+E_r\otimes e .
\]
这里 \(S\subset\mathbb R^M\) 按块单独记录，初始为零。若已知 \(U_i|_K\)，则该点在 \(U_i K\) 的分量有确定的原像。其正交分量若非零，原像在 \(K^\perp\) 的相应球面上条件均匀。把该原像的 \(p\) 行加入 \(S\) 得 \(S'\)，则整个块原像 \(x_i\) 属于 \(\mathbb R^p\otimes S'+E_r\otimes e\)。以上原像均按归一化尺度计算。

若 \(r<0\)，先在模拟中固定 \(h_i=1\)。此时 \(v_i\in S'\)，径向性给 \(P(v_i)\in S'\)。若 \(r\ge0\)，直接采用真实门，此时 \(v_i,P(v_i),w_i\in S'+\mathbb R e\)，且 \(AE_r+\operatorname{span}\{Az\}\subseteq E_{r+1}\)。两种情形的模拟回答都在 \(\mathbb R^p\otimes S'+E_{r+1}\otimes e\)，揭示 \(U_i\) 在该空间上的限制足以原样返回旋转后的向量。额外输出只需加入行，无须返回值。

**条件分布及概率。** 给定已揭示的等距限制和种子，未定部分在两正交补间条件 Haar。理由是左右乘任意固定已揭示向量的正交变换均保持 Haar 律，纤维上的不变概率唯一。对新点先固定其正交分量的原像，再在包含此原像的扩大空间上揭示限制，两步都保留相同性质。未定部分在各块间仍条件独立。每个新子空间只由已揭示信息选取，模拟规则在坏事件上也有定义。这里不预先条件于未来各门关闭。

在适配 \(E_r\) 的正交行基下，用 \(K^\perp\) 内高斯向量归一化生成上述球面原像。对应 \(E_r\) 的行独立位于 \(S^\perp\cap e^\perp\)，其余行独立位于 \(S^\perp\)，各自在所在空间中为标准高斯。统一归一化不改行跨度。先添加前一组，\(\|\Pi_S e\|^2\) 不变。后一组逐行投影到已扩空间的正交补，每个非零新方向条件均匀，故投影平方的条件期望增量至多 \(1/(M-(N+1)p)\)。零正交分量时没有增量。每点至多加入 \(p\) 行，因此取
\[
 M=(N+1)p(1+16J\cdot1792^2)
\]
时，Markov 不等式及对 \(J\) 个块的并合界给出
\[
 \Pr\{\exists i,\ \|\Pi_{S_i^{\rm end}}e\|>1/1792\}
 \le \frac{J(N+1)p\,1792^2}{M-(N+1)p}=\frac1{16}.
\]
实维数 \(JpM=O(N^3)\) 的系数与 \(\delta\) 无关。事实上 \(p\le2m+5\) 来自至多 \(m+2\) 个复节点及一个实坐标。\(J=1\) 时用 \(m\le N\)，\(J\ge2\) 时用 \(5[(J-1)(m+1)+1]-J(2m+5)=(3J-5)m\ge0\)，均得 \(Jp\le5(N+1)\)。

各 \(S\) 嵌套，因此该坏事件的补集同时控制全部时刻。若 \(r\le m\)，则 \(q\perp E_r\)，从而
\[
 \langle q\otimes e,x_i\rangle=\langle q\otimes\Pi_{S'}e,x_i\rangle,\qquad
 |T(x_i)|\le8\|D^{-1/2}q\|\,\|\Pi_{S'}e\|\le1/16 .
\]
这个界与点的范数无关。对每个 \(r<0\) 的块，前块指标 \(r+m+1\le m\)，真实门确为 \(h_i=1\)。按时间归纳，真实和模拟历史严格相同。末块指标始终至多 \(m\)，故全部 \(N+1\) 个点同时触发上述残差下界。

令 \(a=R/(\sqrt J\|z\|)\)，在实维 \(JpM\) 上取 \(F(X)=La\,U G(U^\top(X-x_0)/a)\)。缩放后唯一零点到 \(x_0\) 的距离为 \(R\)，全域 Lipschitz 常数至多 \(L\)，锚点系数为 \(-\tau/L\)。好事件给出每个点的真残差至少 \(LR/(2323\sqrt J)\)。先对旋转与种子取联合概率，再对旋转平均，故对每个随机算法存在独立于实际种子的固定旋转，使该事件对种子的概率至少 \(15/16\)。期望平方下界至少为
\[
 \frac{15 L^2R^2}{16\cdot2323^2J}>\frac{L^2R^2}{2400^2(1+64\delta N)} .
\]
若只要求确定性算法，可在每次选择原像时取新单位向量 \(d\in S^\perp\cap e^\perp\)，使该正交分量的原像为 \(y\otimes d\)，其中 \(y\in\mathbb R^p\) 的范数等于该分量的范数。它正交于已揭示的 \(K\)，因此可扩充原等距映射。每步每块至多增加一维且始终 \(S\perp e\)，故 \(M=N+2\) 足够。最后补全旋转即可得到同一精确历史，免去对确定性决策的可测性要求。

### CDHS 的先例边界

核对 [Carmon、Duchi、Hinder、Sidford，*Lower bounds for finding stationary points I*，Mathematical Programming 184 (2020), 71–120](https://par.nsf.gov/servlets/purl/10378816)（[DOI](https://doi.org/10.1007/s10107-019-01406-y)）。下表以 \(\eta\) 表示原文的概率误差，\(B_0\) 表示其查询半径，以免与本题的 \(\delta,R\) 混用。

| 位置 | 论文原条件、结论及迁移边界 |
|---|---|
| [§2.2 式 (4)，第 79 页](https://par.nsf.gov/servlets/purl/10378816#page=9)、[定义 4，第 85 页](https://par.nsf.gov/servlets/purl/10378816#page=15) | 独立种子和先前函数值、导数经可测映射产生下个点，允许全部阶导数。标量稳健零链要求若 \(j\ge i\) 的坐标绝对值均小于 \(1/2\)，则在该点的一个邻域内函数只依赖前 \(i\) 项。这给局部信息的精确一致。上面的小向量例表明，仅有光滑标量门无法删除整个向量回答的后缀。 |
| [引理 4，第 90–91 页](https://par.nsf.gov/servlets/purl/10378816#page=20)、[附录 B.3，第 104–110 页](https://par.nsf.gov/servlets/purl/10378816#page=34) | 令 \(U\) 为均匀的 \(d\times T\) 正交列框架。对由旋转函数给出信息的前 \(T\) 个点，若所有范数 \(\le B_0,\ B_0\ge\sqrt T,\ d\ge52T B_0^2\log(2T^2/\eta)\)，则以至少 \(1-\eta\) 的概率同时有 \(\lvert\langle u_j,x^{(t)}\rangle\rvert<1/2\)（\(t\le j\le T\)）。引理 4b 的式 (27) 只需在此前的好事件上，第 \(i\) 点由种子与前 \(i-1\) 列决定。第 107 页其证明末句对第 \(s\) 次回答写到第 \(s-1\) 列，按定义 4 和第 91 页的邻域等式应保留至第 \(s\) 列，仍足以得到式 (27)。 |
| [§5.2 式 (13)、引理 5，第 91–92 页](https://par.nsf.gov/servlets/purl/10378816#page=21)、[§5.3 式 (16)，第 93–94 页](https://par.nsf.gov/servlets/purl/10378816#page=23) | 对特定标量函数先代入 \(x/\sqrt{1+\lVert x\rVert^2/B_0^2}\)，\(B_0=230\sqrt T\)，再加 \(\lVert x\rVert^2/10\)。链式法则保证压缩点仍由原函数信息生成。\(d\ge52\cdot230^2T^2\log(2T^2/\eta)\) 时，前 \(T\) 个任意点的改造后梯度范数同时大于 \(1/2\) 的概率至少 \(1-\eta\)。其分布下界同时对算法与实例取概率。这个外层改造没有提供本题所需的 WMVI 及全局 \(L\) 保持定理。 |

本节只把归一化用于门的输入。回答中的线性作用完整保留，另行证明重复谱子空间的闭合与逐次揭示。由此允许无范数上界的精确点查询。没有将先例中的局部导数 oracle 下界转给本构造，也没有得到固定维数结论。

**相邻先例。** [Shamir，arXiv:2609.10874v1，引理 3–4 和 §3.3，第 5–8 页](https://arxiv.org/pdf/2609.10874v1#page=5) 已对 \(A=UDU^\top\)、独立高斯右端与增强回答 \((Ax,U^\top x)\) 逐次揭示逆像和像，再按实特征值重数控制额外探索方向。[Chen、Epperly、Mahoney、Meyer、Urschel，2026-11-27 作者稿，§6 引理 6.1、定理 1.7 的证明，第 25–27 页](https://math.mit.edu/~urschel/preprints/angle.pdf#page=25) 对复正规矩阵采用 Haar 酉旋转和重复谱，将单侧矩阵向量积的自适应输出与滤波多项式的残差联系起来。[Zhou、Sugiyama、Suzuki，arXiv:2610.02791v1，§6.1 式 (37) 和引理 E.3，第 36–37、91、105–107 页](https://arxiv.org/pdf/2610.02791v1#page=36) 已用光滑前块门延迟正定二次块的右端信息，并在允许预处理和额外输出的模型中重建 Krylov 表示。这些先例覆盖了旋转、谱复制或门控延迟的思路。本节另核在同一 WMVI 系数和全局 Lipschitz 预算下，非线性回答始终落入所揭示的张量空间。

**独立接收范围。** 对照[构造者 v3 的 (B1)–(B6)](constructor.md#wm-blackbox-constructor-v3)，上述重构支持全域光滑、唯一零点、系数 \(-\tau/L\)、任意点及额外输出、精确历史和固定实例上的随机下界。检查包括 \(m=0\)、\(m=N\)、末块指标恰为 \(m\)、零正交分量、大范数和提前停止后补足查询。确定性延拓中两个单位向量的张量积须乘目标分量范数，已核修订式 \(\|y_\perp\|(a\otimes f)\)。概率仅用于可测随机策略，确定性分支不需取平均。CDHS 的比较只确定这里需要独立证明的条件，不判断全球优先性。

**复算。** 仓库根目录运行 [check_margins.py](../../../code/weak_minty_acceleration/blackbox_smoothing/check_margins.py) 所用命令为 `python3 research/code/weak_minty_acceleration/blackbox_smoothing/check_margins.py`。Python 3.12.16 的标准库有理数运算给出[精确输出](../../../code/weak_minty_acceleration/blackbox_smoothing/margins.txt)，其中期望下界与 \(L^2R^2/(2400^2J)\) 的比值下限为 \(5400000/5396329\)。无随机样本或浮点容差。代码复核标量裕量，解析证明承担全域光滑性与条件分布。
